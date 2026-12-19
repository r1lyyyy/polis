#!/usr/bin/env python3
"""Deterministic Anti-AI-Slop name, phrase, headline, and prose structure linter.

Reads editable researched JSON databases bundled alongside this skill:
  ../assets/banned-names.json
  ../assets/banned-phrases.json

Python 3.10+ standard library only. Zero network calls.
Exit codes:
  0 — clean (no prohibited hits; and no discouraged/structural warnings under --strict)
  1 — prohibited hit found (or discouraged/structural warning under --strict)
  2 — invalid CLI arguments or missing target
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path
from typing import Any

SKILL_DIR = Path(__file__).resolve().parent.parent
DEFAULT_NAMES_DB = SKILL_DIR / "assets" / "banned-names.json"
DEFAULT_PHRASES_DB = SKILL_DIR / "assets" / "banned-phrases.json"

# Structural AI prose smells (empirical: WP:AISIGNS, Sam Paech slop-forensics, linguistic audits)
STRUCTURAL_PATTERNS: list[dict[str, str]] = [
    {
        "id": "negative_parallelism",
        "regex": r"\b(?:(?:it|this|that)\s+(?:isn't|wasn't|is not|was not)|it's\s+not)\s+(?:just|merely|simply|only)\b[^.!?\n]{3,90}(?:—|--|;|,|\.\s+)\s*(?:it(?:'s| is| was)|but(?: also)?|this (?:is|was))",
        "reason": "Negative parallelism ('not just X, it's Y') — high-frequency LLM rhetorical crutch.",
        "source": "WP:AISIGNS; Sam Paech slop-forensics",
        "policy": "discouraged",
    },
    {
        "id": "tailing_significance_clause",
        "regex": r",\s+(?:marking|underscoring|highlighting|reflecting|signaling|demonstrating|cementing)\s+(?:a|the|an)\s+(?:pivotal|major|historic|broader|wider|significant|new|growing|critical)",
        "reason": "Tailing participial significance padding — AI asserting importance instead of stating facts.",
        "source": "Wikipedia:Signs of AI writing (WP:AISIGNS)",
        "policy": "prohibited",
    },
]

SENTENCE_SPLIT_RE = re.compile(r"(?<=[.!?])\s+")
WORD_RE = re.compile(r"[A-Za-z][A-Za-z'-]*")


def load_db(path: Path) -> list[dict[str, Any]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    return list(data.get("entries", []))


def scan_text(
    text: str,
    names_db: list[dict[str, Any]],
    phrases_db: list[dict[str, Any]],
    allowlist: set[str] | None = None,
    check_names: bool = True,
    check_phrases: bool = True,
    source_label: str = "<input>",
) -> list[dict[str, Any]]:
    allow_lower = {a.strip().lower() for a in (allowlist or set()) if a.strip()}
    findings: list[dict[str, Any]] = []

    def _is_allowed(entry_text: str, match_context: str) -> bool:
        e_low = entry_text.lower()
        c_low = match_context.lower()
        return e_low in allow_lower or any(a in c_low for a in allow_lower)

    if check_names:
        for item in names_db:
            entry = item["entry"]
            pattern = re.compile(rf"(?<!\w){re.escape(entry)}(?!\w)", re.IGNORECASE)
            for match in pattern.finditer(text):
                start = max(0, match.start() - 30)
                end = min(len(text), match.end() + 30)
                ctx = text[start:end].replace("\n", " ").strip()
                if _is_allowed(entry, ctx):
                    continue
                findings.append(
                    {
                        "source_file": source_label,
                        "kind": "banned_name",
                        "category": item["category"],
                        "entry": entry,
                        "matched": match.group(0),
                        "context": ctx,
                        "severity": item["severity"],
                        "policy": item["policy"],
                        "reason": item["reason"],
                        "research_source": item["source"],
                        "exceptions": item.get("exceptions", []),
                    }
                )

    if check_phrases:
        for item in phrases_db:
            rx = item.get("regex") or rf"\b{re.escape(item['entry'])}\b"
            pattern = re.compile(rx, re.IGNORECASE)
            for match in pattern.finditer(text):
                start = max(0, match.start() - 30)
                end = min(len(text), match.end() + 30)
                ctx = text[start:end].replace("\n", " ").strip()
                if _is_allowed(item["entry"], ctx):
                    continue
                findings.append(
                    {
                        "source_file": source_label,
                        "kind": "banned_phrase",
                        "category": item["category"],
                        "entry": item["entry"],
                        "matched": match.group(0),
                        "context": ctx,
                        "severity": item["severity"],
                        "policy": item["policy"],
                        "reason": item["reason"],
                        "research_source": item["source"],
                        "exceptions": item.get("exceptions", []),
                    }
                )

        # Structural AI prose checks
        for sp in STRUCTURAL_PATTERNS:
            for match in re.finditer(sp["regex"], text, re.IGNORECASE):
                ctx = match.group(0).replace("\n", " ").strip()
                findings.append(
                    {
                        "source_file": source_label,
                        "kind": "structural_tic",
                        "category": sp["id"],
                        "entry": sp["id"],
                        "matched": ctx,
                        "context": ctx,
                        "severity": "high" if sp["policy"] == "prohibited" else "medium",
                        "policy": sp["policy"],
                        "reason": sp["reason"],
                        "research_source": sp["source"],
                        "exceptions": [],
                    }
                )

        # Consecutive identical sentence openers (3+ in a row) on prose sentences
        prose_lines = []
        for raw_line in text.splitlines():
            line = raw_line.strip()
            if not line or line.startswith("#"):
                continue
            # Strip bullet markers, leading ISO dates, and backticked classification tags
            line = re.sub(r"^[-*+]\s+", "", line)
            line = re.sub(r"^\*\*\d{4}-\d{2}-\d{2}\*\*\s*", "", line)
            line = re.sub(r"`\[[^\]]+\]`\s*", "", line)
            if line:
                prose_lines.append(line)
        prose_text = " ".join(prose_lines)
        sentences = [s.strip() for s in SENTENCE_SPLIT_RE.split(prose_text.strip()) if len(WORD_RE.findall(s)) >= 4]
        if len(sentences) >= 3:
            openers = [WORD_RE.findall(s)[0].lower() for s in sentences]
            streak = 1
            for i in range(1, len(openers)):
                if openers[i] == openers[i - 1]:
                    streak += 1
                    if streak == 3:
                        findings.append(
                            {
                                "source_file": source_label,
                                "kind": "structural_tic",
                                "category": "repetitive_sentence_openers",
                                "entry": f"3+ consecutive sentences starting with '{openers[i]}'",
                                "matched": openers[i],
                                "context": " | ".join(sentences[i - 2 : i + 1])[:140],
                                "severity": "medium",
                                "policy": "discouraged",
                                "reason": "Formulaic consecutive sentence openers signal mechanical prose cadence.",
                                "research_source": "Stylistic cadence & LLM prose diagnostics",
                                "exceptions": ["Intentional rhetorical anaphora in a campaign speech"],
                            }
                        )
                else:
                    streak = 1

        # Uniform sentence-length cadence check (>= 8 sentences)
        if len(sentences) >= 8:
            lengths = [len(WORD_RE.findall(s)) for s in sentences]
            mean = sum(lengths) / len(lengths)
            variance = sum((x - mean) ** 2 for x in lengths) / len(lengths)
            stdev = math.sqrt(variance)
            if 12.0 <= mean <= 24.0 and stdev < 2.2:
                findings.append(
                    {
                        "source_file": source_label,
                        "kind": "structural_tic",
                        "category": "uniform_sentence_cadence",
                        "entry": f"mean={mean:.1f}, stdev={stdev:.2f}",
                        "matched": f"{len(sentences)} sentences",
                        "context": "Very flat medium-length declarative cadence across paragraph.",
                        "severity": "low",
                        "policy": "discouraged",
                        "reason": "Low sentence-length variance is a measurable statistical marker of LLM prose.",
                        "research_source": "LLM stylistic cadence studies",
                        "exceptions": ["Structured tables or bullet digests"],
                    }
                )

    return findings


def scan_simulation_dir(
    sim_dir: Path,
    names_db: list[dict[str, Any]],
    phrases_db: list[dict[str, Any]],
    allowlist: set[str],
) -> list[dict[str, Any]]:
    findings: list[dict[str, Any]] = []

    # Check entity names in JSON files
    for folder, key in [("characters", "name"), ("organisations", "name"), ("political_parties", "name")]:
        fdir = sim_dir / folder
        if not fdir.is_dir():
            continue
        for jpath in sorted(fdir.glob("*.json")):
            data = json.loads(jpath.read_text(encoding="utf-8"))
            name = data.get(key, "")
            if name:
                findings.extend(
                    scan_text(
                        name,
                        names_db,
                        phrases_db,
                        allowlist=allowlist,
                        check_names=True,
                        check_phrases=False,
                        source_label=jpath.relative_to(sim_dir).as_posix(),
                    )
                )

    # Check media outlets and headlines
    media_path = sim_dir / "media" / "MEDIA_ECOSYSTEM.json"
    if media_path.is_file():
        media = json.loads(media_path.read_text(encoding="utf-8"))
        for outlet in media.get("outlets", []):
            findings.extend(
                scan_text(
                    outlet.get("name", ""),
                    names_db,
                    phrases_db,
                    allowlist=allowlist,
                    check_names=True,
                    check_phrases=False,
                    source_label="media/MEDIA_ECOSYSTEM.json:outlets",
                )
            )
        for story in media.get("active_stories", []):
            blob = f"{story.get('headline', '')}. {story.get('framing', '')}"
            findings.extend(
                scan_text(
                    blob,
                    names_db,
                    phrases_db,
                    allowlist=allowlist,
                    check_names=True,
                    check_phrases=True,
                    source_label=f"media/MEDIA_ECOSYSTEM.json:{story.get('story_id', 'story')}",
                )
            )

    # Check timeline chronicle and saved in-world documents
    chronicle = sim_dir / "timeline" / "CHRONICLE.md"
    if chronicle.is_file():
        findings.extend(
            scan_text(
                chronicle.read_text(encoding="utf-8"),
                names_db,
                phrases_db,
                allowlist=allowlist,
                check_names=False,
                check_phrases=True,
                source_label="timeline/CHRONICLE.md",
            )
        )
    docs_dir = sim_dir / "documents"
    if docs_dir.is_dir():
        for doc in sorted(docs_dir.glob("*.md")):
            if doc.name == "README.md":
                continue
            findings.extend(
                scan_text(
                    doc.read_text(encoding="utf-8"),
                    names_db,
                    phrases_db,
                    allowlist=allowlist,
                    check_names=True,
                    check_phrases=True,
                    source_label=doc.relative_to(sim_dir).as_posix(),
                )
            )
    return findings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Polis Anti-AI-Slop name, headline, and prose quality scanner.")
    src = parser.add_mutually_exclusive_group(required=True)
    src.add_argument("--text", help="Inline text or candidate name to scan.")
    src.add_argument("--file", type=Path, help="Path to a text/markdown file to scan.")
    src.add_argument("--sim-dir", type=Path, help="Path to a Polis simulation/ directory to audit.")
    parser.add_argument("--names-only", action="store_true", help="Check only against banned-names.json.")
    parser.add_argument("--phrases-only", action="store_true", help="Check only against banned-phrases.json and structural tics.")
    parser.add_argument("--allow", action="append", default=[], help="Legitimate historical/established name or phrase exception (repeatable).")
    parser.add_argument("--names-db", type=Path, default=DEFAULT_NAMES_DB, help="Custom banned-names JSON database.")
    parser.add_argument("--phrases-db", type=Path, default=DEFAULT_PHRASES_DB, help="Custom banned-phrases JSON database.")
    parser.add_argument("--strict", action="store_true", help="Fail on discouraged hits as well as prohibited hits.")
    parser.add_argument("--json", action="store_true", help="Emit structured JSON output.")
    args = parser.parse_args(argv)

    if not args.names_db.is_file() or not args.phrases_db.is_file():
        print("ERROR: Anti-slop JSON databases not found.", file=sys.stderr)
        return 2

    names_db = load_db(args.names_db)
    phrases_db = load_db(args.phrases_db)
    allowlist = set(args.allow)

    if args.sim_dir:
        if not args.sim_dir.is_dir():
            print(f"ERROR: Simulation directory not found: {args.sim_dir}", file=sys.stderr)
            return 2
        findings = scan_simulation_dir(args.sim_dir, names_db, phrases_db, allowlist)
    else:
        if args.file:
            if not args.file.is_file():
                print(f"ERROR: File not found: {args.file}", file=sys.stderr)
                return 2
            content = args.file.read_text(encoding="utf-8")
            label = str(args.file)
        else:
            content = args.text or ""
            label = "<inline>"
        findings = scan_text(
            content,
            names_db,
            phrases_db,
            allowlist=allowlist,
            check_names=not args.phrases_only,
            check_phrases=not args.names_only,
            source_label=label,
        )

    prohibited = [f for f in findings if f["policy"] == "prohibited"]
    discouraged = [f for f in findings if f["policy"] != "prohibited"]

    if args.json:
        print(
            json.dumps(
                {
                    "tool": "check_slop",
                    "prohibited_count": len(prohibited),
                    "discouraged_count": len(discouraged),
                    "passed": len(prohibited) == 0 and (not args.strict or len(discouraged) == 0),
                    "findings": findings,
                },
                indent=2,
            )
        )
    else:
        for f in findings:
            tag = "PROHIBITED" if f["policy"] == "prohibited" else "DISCOURAGED"
            print(f"{tag} [{f['category']}] {f['source_file']}: {f['entry']!r} -> {f['reason']}")
            if f.get("exceptions"):
                print(f"  exceptions: {', '.join(f['exceptions'])}")
        print(f"Summary: {len(prohibited)} prohibited, {len(discouraged)} discouraged.")

    if prohibited or (args.strict and discouraged):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
