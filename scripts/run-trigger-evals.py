#!/usr/bin/env python3
"""Check and run Polis skill trigger evaluations in evals/triggers.json.

--check validates eval schema and per-skill coverage offline (at least 3 should
prompts and 1 near-miss prompt per non-router skill).
--judge-cmd feeds selector prompts to any external CLI judge printing a JSON list.
Python 3.10+ standard library only.
"""

from __future__ import annotations

import argparse
import json
import re
import shlex
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_EVALS = Path("evals") / "triggers.json"
KINDS = ("should", "near-miss", "combo", "none")
REQUIRED_KEYS = {"id", "prompt", "expected", "kind"}
ALLOWED_KEYS = REQUIRED_KEYS | {"notes"}
MIN_SHOULD = 3
MIN_NEAR_MISS = 1
ROUTER = "polis"
JSON_LIST_RE = re.compile(r"\[[^\[\]]*\]")


def _frontmatter(text: str) -> dict[str, str]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    fields: dict[str, str] = {}
    i = 1
    while i < len(lines) and lines[i].strip() != "---":
        match = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", lines[i])
        i += 1
        if not match:
            continue
        key, value = match.group(1), match.group(2).strip()
        if value in {">", "|", ">-", "|-", ">+", "|+"}:
            block = []
            while i < len(lines) and lines[i].strip() != "---" and (not lines[i].strip() or lines[i][:1] in " \t"):
                if lines[i].strip():
                    block.append(lines[i].strip())
                i += 1
            value = " ".join(block)
        fields[key] = value.strip("\"'")
    return fields


def load_skills(root: Path, include_router: bool = True) -> dict[str, str]:
    files = sorted((root / "skills").rglob("SKILL.md")) if (root / "skills").is_dir() else []
    if include_router and (root / "polis" / "SKILL.md").is_file():
        files.append(root / "polis" / "SKILL.md")
    skills: dict[str, str] = {}
    for path in files:
        fields = _frontmatter(path.read_text(encoding="utf-8"))
        name = fields.get("name") or path.parent.name
        skills[name] = fields.get("description", "")
    return skills


def target_of(item: dict) -> str:
    return str(item.get("id", "")).split(".", 1)[0]


def check_evals(data: object, skill_names: set[str]) -> tuple[list[str], list[str]]:
    if not isinstance(data, list):
        return ["top level must be a JSON list of eval objects"], []

    errors: list[str] = []
    catalog: list[str] = []
    seen: dict[str, int] = {}
    should: dict[str, int] = {name: 0 for name in skill_names}
    near_miss: dict[str, int] = {name: 0 for name in skill_names}

    for index, item in enumerate(data):
        where = f"item {index}"
        if not isinstance(item, dict):
            errors.append(f"{where}: must be an object")
            continue
        item_id = item.get("id")
        duplicate = False
        if isinstance(item_id, str) and item_id:
            where = f"{item_id!r}"
            duplicate = item_id in seen
            if duplicate:
                errors.append(f"{where}: duplicate id (also item {seen[item_id]})")
            seen.setdefault(item_id, index)
        missing = sorted(REQUIRED_KEYS - item.keys())
        if missing:
            errors.append(f"{where}: missing key(s): {', '.join(missing)}")
        extra = sorted(item.keys() - ALLOWED_KEYS)
        if extra:
            errors.append(f"{where}: unknown key(s): {', '.join(extra)}")
        if "id" in item and (not isinstance(item_id, str) or not item_id.strip()):
            errors.append(f"{where}: 'id' must be a non-empty string")
        if "prompt" in item and (not isinstance(item["prompt"], str) or not item["prompt"].strip()):
            errors.append(f"{where}: 'prompt' must be a non-empty string")
        if "notes" in item and not isinstance(item["notes"], str):
            errors.append(f"{where}: 'notes' must be a string")

        kind = item.get("kind")
        if "kind" in item and kind not in KINDS:
            errors.append(f"{where}: 'kind' must be one of {', '.join(KINDS)}")
            kind = None

        expected = item.get("expected")
        if "expected" in item:
            if not isinstance(expected, list) or not all(isinstance(n, str) for n in expected):
                errors.append(f"{where}: 'expected' must be a list of skill names")
                expected = None
            else:
                if len(set(expected)) != len(expected):
                    errors.append(f"{where}: 'expected' lists a skill twice")
                for name in expected:
                    if name == ROUTER:
                        errors.append(f"{where}: do not expect '{ROUTER}'; the runner ignores it when scoring")
                    elif name not in skill_names:
                        catalog.append(f"{where}: unknown skill {name!r}")

        if kind is None or expected is None:
            continue

        target = target_of(item)
        if kind in ("should", "near-miss"):
            if "." not in str(item.get("id", "")):
                errors.append(f"{where}: {kind} ids start with the skill name and a dot")
            elif kind == "should" and target not in expected:
                errors.append(f"{where}: a should prompt must expect its own skill {target!r}")
            elif kind == "near-miss" and target in expected:
                errors.append(f"{where}: a near-miss prompt must not expect its own skill {target!r}")
            elif target not in skill_names:
                if kind == "near-miss":
                    catalog.append(f"{where}: id names unknown skill {target!r}")
            elif not duplicate:
                if kind == "should":
                    should[target] += 1
                else:
                    near_miss[target] += 1
        elif kind == "combo" and len(expected) < 2:
            errors.append(f"{where}: a combo prompt must expect at least 2 skills")
        elif kind == "none" and expected:
            errors.append(f"{where}: a none prompt must have an empty 'expected' list")

    for name in sorted(skill_names):
        if should[name] < MIN_SHOULD:
            catalog.append(f"skill {name!r}: {should[name]} should prompt(s), needs at least {MIN_SHOULD}")
        if near_miss[name] < MIN_NEAR_MISS:
            catalog.append(f"skill {name!r}: {near_miss[name]} near-miss prompt(s), needs at least {MIN_NEAR_MISS}")
    return errors, catalog


def selector_prompt(skills: dict[str, str], request: str) -> str:
    catalog = "\n".join(f"- {name}: {desc}" for name, desc in sorted(skills.items()))
    return (
        "You are deciding which Polis political simulation skills to load for a turn.\n"
        "Pick every skill whose description fits the request, or [] if none fits.\n\n"
        f"Installed skills:\n{catalog}\n\n"
        "Request:\n"
        "----- request start -----\n"
        f"{request}\n"
        "----- request end -----\n\n"
        'Reply with only a JSON list of skill names, e.g. ["domestic-politics"] or [].\n'
    )


def parse_selection(output: str) -> list[str] | None:
    for candidate in reversed(JSON_LIST_RE.findall(output)):
        try:
            value = json.loads(candidate)
        except json.JSONDecodeError:
            continue
        if isinstance(value, list) and all(isinstance(n, str) for n in value):
            return sorted({n.strip().lstrip("$").lower() for n in value if n.strip()})
    return None


def score_item(item: dict, selection: list[str]) -> dict:
    chosen = {n for n in selection if n != ROUTER}
    expected = set(item["expected"])
    kind = item["kind"]
    target = target_of(item)
    if kind == "none":
        passed = not chosen
    elif kind == "near-miss":
        passed = target not in chosen and expected <= chosen
    else:
        passed = expected <= chosen
    return {
        "id": item["id"],
        "kind": kind,
        "expected": sorted(expected),
        "selected": sorted(chosen),
        "missed": sorted(expected - chosen),
        "extra": sorted(chosen - expected),
        "passed": passed,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate or execute Polis trigger evals.")
    parser.add_argument("--evals", type=Path, help="Eval JSON file path.")
    parser.add_argument("--root", type=Path, default=REPO_ROOT, help="Repository root.")
    parser.add_argument("--check", action="store_true", help="Validate eval file offline.")
    parser.add_argument("--list", dest="list_cases", action="store_true", help="List matching cases.")
    parser.add_argument("--skill", action="append", metavar="NAME", help="Filter by skill name.")
    parser.add_argument("--kind", choices=KINDS, action="append", help="Filter by eval kind.")
    parser.add_argument("--judge-cmd", help="External judge command reading selector prompt on stdin.")
    parser.add_argument("--jobs", type=int, default=1, help="Parallel judge jobs.")
    parser.add_argument("--timeout", type=float, default=120.0, help="Per-call judge timeout.")
    parser.add_argument("--json", action="store_true", help="JSON output.")
    args = parser.parse_args(argv)

    if not (args.check or args.list_cases or args.judge_cmd):
        parser.error("choose --check, --list, or --judge-cmd")

    root = args.root.resolve()
    evals_path = (args.evals or root / DEFAULT_EVALS).resolve()
    if not evals_path.is_file():
        print(f"Eval file not found: {evals_path}", file=sys.stderr)
        return 2
    data = json.loads(evals_path.read_text(encoding="utf-8"))
    all_skills = load_skills(root)
    schema_problems, catalog_problems = check_evals(data, {n for n in all_skills if n != ROUTER})
    problems = schema_problems + catalog_problems if args.check else schema_problems
    if problems:
        if args.json:
            print(json.dumps({"valid": False, "errors": problems}, indent=2))
        else:
            print(f"FAILED: {evals_path} has {len(problems)} problem(s):")
            for p in problems:
                print(f"  - {p}")
        return 1

    selected = set(args.skill or ())
    items = [
        item
        for item in data
        if (not args.kind or item["kind"] in args.kind)
        and (not selected or target_of(item) in selected or not selected.isdisjoint(item["expected"]))
    ]
    if args.list_cases:
        print(json.dumps(items, indent=2) if args.json else "\n".join(f"{i['id']} [{i['kind']}] {i['prompt']}" for i in items))
        return 0
    if args.check and not args.judge_cmd:
        counts = {k: sum(1 for i in data if i["kind"] == k) for k in KINDS}
        if args.json:
            print(json.dumps({"valid": True, "evals": len(data), "kinds": counts}, indent=2))
        else:
            detail = ", ".join(f"{counts[k]} {k}" for k in KINDS)
            print(f"{evals_path.name}: {len(data)} evals OK ({detail}) for {len(all_skills) - (ROUTER in all_skills)} skills.")
        return 0

    argv_cmd = shlex.split(args.judge_cmd)

    def _run(item: dict) -> dict:
        proc = subprocess.run(
            argv_cmd,
            input=selector_prompt(all_skills, item["prompt"]),
            capture_output=True,
            text=True,
            timeout=args.timeout,
            check=False,
        )
        sel = parse_selection(proc.stdout) if proc.returncode == 0 else None
        return score_item(item, sel or []) if sel is not None else {"id": item["id"], "passed": False, "error": proc.stderr[-200:]}

    with ThreadPoolExecutor(max_workers=max(1, args.jobs)) as pool:
        results = list(pool.map(_run, items))
    passed = sum(1 for r in results if r.get("passed"))
    print(json.dumps({"passed": passed, "total": len(results), "results": results}, indent=2))
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
