#!/usr/bin/env python3
"""Authoritative simulation state invariant & consistency validator for Polis.

Follows the shared read-only checker CLI contract:
  check_sim_state.py TARGET [--json] [--strict] [--max-issues N]

Exit codes:
  0 — clean (no errors; and no warnings if --strict)
  1 — errors found (or warnings with --strict)
  2 — target missing or not a Polis simulation directory
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path
from typing import Any

TOOL_NAME = "check_sim_state"
SCHEMA_ID = "polis.sim-state-check.v1"
CURRENT_SCHEMA_VERSION = 1


def _parse_iso(value: Any) -> date | None:
    if not isinstance(value, str):
        return None
    try:
        return date.fromisoformat(value)
    except ValueError:
        return None


class Checker:
    def __init__(self, root: Path) -> None:
        self.root = root.resolve()
        self.files_checked = 0
        self.errors: list[dict[str, Any]] = []
        self.warnings: list[dict[str, Any]] = []

    def error(self, rel: str, message: str, fix: str, line: int = 1) -> None:
        self.errors.append({"severity": "ERROR", "path": rel, "line": line, "message": message, "fix": fix})

    def warn(self, rel: str, message: str, fix: str, line: int = 1) -> None:
        self.warnings.append({"severity": "WARNING", "path": rel, "line": line, "message": message, "fix": fix})

    def load_json(self, path: Path) -> Any | None:
        rel = path.relative_to(self.root).as_posix()
        self.files_checked += 1
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
            self.error(rel, f"Invalid or unreadable JSON: {exc}", "Recover from .bak or fix syntax before continuing.")
            return None
        if isinstance(data, dict) and "schema_version" in data:
            sv = data["schema_version"]
            if not isinstance(sv, int) or sv > CURRENT_SCHEMA_VERSION:
                self.error(
                    rel,
                    f"Unsupported schema_version {sv!r} (max supported {CURRENT_SCHEMA_VERSION})",
                    "Run sim_store.py migrate or check version compatibility.",
                )
        return data

    def run(self) -> None:
        world_path = self.root / "WORLD_STATE.json"
        world = self.load_json(world_path)
        if not isinstance(world, dict):
            return

        # 1. Core World State & Dates
        start_d = _parse_iso(world.get("start_date"))
        curr_d = _parse_iso(world.get("current_date"))
        if start_d is None:
            self.error("WORLD_STATE.json", "Missing or invalid ISO start_date", "Set YYYY-MM-DD start_date.")
        if curr_d is None:
            self.error("WORLD_STATE.json", "Missing or invalid ISO current_date", "Set YYYY-MM-DD current_date.")
        if start_d and curr_d:
            if curr_d < start_d:
                self.error(
                    "WORLD_STATE.json",
                    f"current_date ({curr_d}) precedes start_date ({start_d})",
                    "Ensure current_date >= start_date.",
                )
            expected_ticks = (curr_d - start_d).days
            actual_ticks = world.get("tick_day")
            if isinstance(actual_ticks, int) and actual_ticks != expected_ticks:
                self.warn(
                    "WORLD_STATE.json",
                    f"tick_day ({actual_ticks}) does not match calendar days elapsed ({expected_ticks})",
                    f"Align tick_day to {expected_ticks} or verify intentional time warp in cheats/AUDIT_LOG.json.",
                )

        # 2. Settings check
        settings_path = self.root / "SETTINGS.json"
        if settings_path.is_file():
            settings = self.load_json(settings_path)
            if isinstance(settings, dict):
                if settings.get("cheat_mode") not in {"disabled", "enabled_notified", "unrestricted"}:
                    self.error("SETTINGS.json", f"Invalid cheat_mode: {settings.get('cheat_mode')!r}", "Use disabled, enabled_notified, or unrestricted.")
        else:
            self.warn("SETTINGS.json", "Missing SETTINGS.json", "Copy templates/simulation/SETTINGS.json.")

        # 3. Load Characters
        characters: dict[str, dict[str, Any]] = {}
        char_dir = self.root / "characters"
        if char_dir.is_dir():
            for cpath in sorted(char_dir.glob("*.json")):
                cdata = self.load_json(cpath)
                if not isinstance(cdata, dict):
                    continue
                rel = cpath.relative_to(self.root).as_posix()
                cid = cdata.get("id")
                if not cid:
                    self.error(rel, "Character missing 'id'", "Assign a unique character id.")
                    continue
                if cid in characters:
                    self.error(rel, f"Duplicate character id {cid!r}", "Ensure every character dossier has a unique id.")
                characters[cid] = cdata
                bdate = _parse_iso(cdata.get("birth_date"))
                if bdate and curr_d and bdate > curr_d:
                    self.error(rel, f"Character {cid} birth_date ({bdate}) is in the future relative to {curr_d}", "Fix birth_date.")
                if cdata.get("alive") is False and not cdata.get("death_date"):
                    self.warn(rel, f"Deceased character {cid} has no death_date", "Record death_date (YYYY-MM-DD).")

        player_id = world.get("player_character_id")
        if characters and player_id not in characters:
            self.error(
                "WORLD_STATE.json",
                f"player_character_id {player_id!r} not found in characters/",
                "Create matching character JSON or update player_character_id.",
            )

        # 4. Countries & Government Consistency
        countries_index = world.get("countries", {})
        focus_cid = world.get("focus_country_id")
        if focus_cid and focus_cid != "TEMPLATE" and focus_cid not in countries_index:
            self.error(
                "WORLD_STATE.json",
                f"focus_country_id {focus_cid!r} is missing from WORLD_STATE.json.countries",
                "Register focus country in countries index and create its detail file.",
            )

        for cid, summary in sorted(countries_index.items()):
            detail_rel = summary.get("detail_file")
            if not detail_rel:
                self.error("WORLD_STATE.json", f"Country {cid} missing detail_file", "Point detail_file to countries/<id>.json.")
                continue
            detail_path = self.root / detail_rel
            if not detail_path.is_file():
                self.error("WORLD_STATE.json", f"Country {cid} detail_file missing: {detail_rel}", "Create the country detail file.")
                continue
            detail = self.load_json(detail_path)
            if not isinstance(detail, dict):
                continue

            # Sync checks between WORLD_STATE summary and country detail
            if detail.get("id") != cid:
                self.error(detail_rel, f"Country detail id {detail.get('id')!r} != index key {cid!r}", "Align country id.")
            if detail.get("regime_type") != summary.get("regime_type"):
                self.error(detail_rel, f"regime_type mismatch with WORLD_STATE.json for {cid}", "Sync regime_type in both files.")
            exec_block = detail.get("executive", {})
            for field in ("head_of_state_id", "head_of_government_id"):
                if exec_block.get(field) != summary.get(field):
                    self.error(detail_rel, f"{field} mismatch with WORLD_STATE.json for {cid}", f"Sync {field} across WORLD_STATE and {detail_rel}.")
                holder = exec_block.get(field)
                if holder in characters and characters[holder].get("alive") is False:
                    self.error(detail_rel, f"Deceased character {holder!r} still listed as {field} in {cid}", "Trigger succession and update officeholder.")

            # Cabinet checks
            seen_portfolios: set[str] = set()
            for minister in exec_block.get("cabinet", []):
                port = minister.get("portfolio", "")
                if port in seen_portfolios:
                    self.error(detail_rel, f"Duplicate cabinet portfolio {port!r} in {cid}", "Remove duplicate minister entry.")
                seen_portfolios.add(port)
                mcid = minister.get("character_id")
                if mcid in characters and characters[mcid].get("alive") is False:
                    self.error(detail_rel, f"Deceased character {mcid!r} holds cabinet portfolio {port!r}", "Appoint a living replacement.")
                adate = _parse_iso(minister.get("appointed_date"))
                if adate and curr_d and adate > curr_d:
                    self.error(detail_rel, f"Cabinet appointment date {adate} is after current_date {curr_d}", "Fix appointed_date.")

            # Legislature seat sum invariant
            leg = detail.get("legislature", {})
            total_seats = leg.get("total_seats", 0)
            seats_map = leg.get("seats_by_party", {})
            if isinstance(total_seats, int) and total_seats > 0 and isinstance(seats_map, dict):
                seat_sum = sum(v for v in seats_map.values() if isinstance(v, int))
                if seat_sum != total_seats:
                    self.error(
                        detail_rel,
                        f"Legislature seats_by_party sums to {seat_sum}, expected total_seats {total_seats}",
                        "Reconcile seat counts so every seat is accounted for (including vacant/independent).",
                    )
                for rparty in exec_block.get("ruling_coalition_party_ids", []):
                    if rparty not in seats_map:
                        self.warn(
                            detail_rel,
                            f"Ruling coalition party {rparty!r} has no entry in legislature.seats_by_party",
                            "Add party to seats_by_party or verify extra-parliamentary appointment.",
                        )

            # Economic sanity & sync checks
            econ = detail.get("economy", {})
            for efield in ("gdp_usd_billions", "inflation_pct", "unemployment_pct", "debt_to_gdp_pct"):
                if efield in econ and efield in summary:
                    if abs(float(econ[efield]) - float(summary[efield])) > 0.05:
                        self.error(
                            detail_rel,
                            f"Economic field {efield} ({econ[efield]}) diverges from WORLD_STATE summary ({summary[efield]})",
                            "Synchronize WORLD_STATE summary metrics from country detail file.",
                        )
            unemp = econ.get("unemployment_pct")
            if isinstance(unemp, (int, float)) and not (0 <= unemp <= 100):
                self.error(detail_rel, f"Invalid unemployment_pct {unemp}", "Clamp unemployment_pct to 0..100.")
            rev = econ.get("budget_revenue_billions")
            exp = econ.get("budget_expenditure_billions")
            if isinstance(rev, (int, float)) and isinstance(exp, (int, float)) and rev > 0 and exp > rev * 3.0:
                self.warn(
                    detail_rel,
                    f"Extreme fiscal imbalance in {cid}: expenditure ({exp}) > 3x revenue ({rev})",
                    "Verify units (billions) or ensure an active sovereign debt/war crisis reflects this.",
                )

        # 5. Bilateral Relations & Conflicts
        seen_pairs: set[tuple[str, str]] = set()
        for rel_entry in world.get("bilateral_relations", []):
            a, b = rel_entry.get("country_a", ""), rel_entry.get("country_b", "")
            if a == b:
                self.error("WORLD_STATE.json", f"Self bilateral relation for {a!r}", "Remove self-referencing relation.")
                continue
            pair = tuple(sorted((a, b)))
            if pair in seen_pairs:
                self.error("WORLD_STATE.json", f"Duplicate bilateral relation between {a!r} and {b!r}", "Merge into a single canonical edge.")
            seen_pairs.add(pair)

        for conflict in world.get("active_conflicts", []):
            cf_id = conflict.get("conflict_id", "<unnamed>")
            c_start = _parse_iso(conflict.get("start_date"))
            if c_start and curr_d and c_start > curr_d:
                self.error("WORLD_STATE.json", f"Conflict {cf_id!r} start_date ({c_start}) is after current_date ({curr_d})", "Correct conflict start_date.")
            bells = conflict.get("belligerents", [])
            if len(set(bells)) < 2:
                self.error("WORLD_STATE.json", f"Conflict {cf_id!r} must have at least 2 distinct belligerents", "Add opposing belligerent ID.")
            tctrl = conflict.get("territorial_control", {})
            if isinstance(tctrl, dict) and tctrl and all(isinstance(v, (int, float)) for v in tctrl.values()):
                total_pct = sum(float(v) for v in tctrl.values())
                if not (99.0 <= total_pct <= 101.0):
                    self.error(
                        "WORLD_STATE.json",
                        f"Conflict {cf_id!r} territorial_control sums to {total_pct:.1f}% (expected 100%)",
                        "Rebalance territorial control shares to sum to 100%.",
                    )

        # 6. Event Chains & Causal Links
        all_event_ids: set[str] = set()
        chains_path = self.root / "events" / "ACTIVE_CHAINS.json"
        if chains_path.is_file():
            chains_data = self.load_json(chains_path)
            if isinstance(chains_data, dict):
                seen_chains: set[str] = set()
                causal_refs: list[tuple[str, str]] = []
                for chain in chains_data.get("chains", []):
                    chid = chain.get("chain_id", "")
                    if chid in seen_chains:
                        self.error("events/ACTIVE_CHAINS.json", f"Duplicate chain_id {chid!r}", "Make chain_id unique.")
                    seen_chains.add(chid)
                    for ev in chain.get("events", []):
                        eid = ev.get("event_id", "")
                        if eid in all_event_ids:
                            self.error("events/ACTIVE_CHAINS.json", f"Duplicate event_id {eid!r}", "Make event_id unique.")
                        all_event_ids.add(eid)
                        edate = _parse_iso(ev.get("date"))
                        if edate and curr_d and edate > curr_d:
                            self.error(
                                "events/ACTIVE_CHAINS.json",
                                f"Event {eid!r} date ({edate}) is after current_date ({curr_d})",
                                "Move future events to scheduled_deadlines instead of realized events.",
                            )
                        caused_by = ev.get("caused_by_event_id")
                        if caused_by:
                            causal_refs.append((eid, caused_by))
                for eid, parent_id in causal_refs:
                    if parent_id == eid:
                        self.error("events/ACTIVE_CHAINS.json", f"Event {eid!r} causes itself", "Break circular causal link.")
                    elif parent_id not in all_event_ids:
                        self.warn(
                            "events/ACTIVE_CHAINS.json",
                            f"Event {eid!r} references external/untracked caused_by_event_id {parent_id!r}",
                            "Ensure pre-campaign historical causes are documented in research/SOURCES.json or timeline/CHRONICLE.md.",
                        )

        # 7. Epistemic Layers (KNOWLEDGE_LAYERS.json)
        kl_path = self.root / "intelligence" / "KNOWLEDGE_LAYERS.json"
        if kl_path.is_file():
            kl = self.load_json(kl_path)
            if isinstance(kl, dict):
                fact_ids: set[str] = set()
                for fact in kl.get("facts", []):
                    fid = fact.get("fact_id", "")
                    if fid in fact_ids:
                        self.error("intelligence/KNOWLEDGE_LAYERS.json", f"Duplicate fact_id {fid!r}", "Ensure fact_id is unique.")
                    fact_ids.add(fid)
                    fdate = _parse_iso(fact.get("created_date"))
                    if fdate and curr_d and fdate > curr_d:
                        self.error("intelligence/KNOWLEDGE_LAYERS.json", f"Fact {fid!r} created_date ({fdate}) is after current_date ({curr_d})", "Correct created_date.")
                for pfid in kl.get("player_known_ids", []):
                    if pfid not in fact_ids:
                        self.error("intelligence/KNOWLEDGE_LAYERS.json", f"player_known_ids references unknown fact_id {pfid!r}", "Add fact to facts[] or remove orphan ID.")
                for actor_id, known_list in kl.get("actor_knowledge", {}).items():
                    for afid in known_list:
                        if afid not in fact_ids:
                            self.error("intelligence/KNOWLEDGE_LAYERS.json", f"actor_knowledge[{actor_id!r}] references unknown fact_id {afid!r}", "Add fact to facts[] or remove orphan ID.")

        # 8. Media Ecosystem
        media_path = self.root / "media" / "MEDIA_ECOSYSTEM.json"
        if media_path.is_file():
            media = self.load_json(media_path)
            if isinstance(media, dict):
                outlet_ids = {o.get("id") for o in media.get("outlets", []) if o.get("id")}
                seen_stories: set[str] = set()
                for story in media.get("active_stories", []):
                    sid = story.get("story_id", "")
                    if sid in seen_stories:
                        self.error("media/MEDIA_ECOSYSTEM.json", f"Duplicate story_id {sid!r}", "Use unique story_id.")
                    seen_stories.add(sid)
                    if outlet_ids and story.get("outlet_id") not in outlet_ids:
                        self.error("media/MEDIA_ECOSYSTEM.json", f"Story {sid!r} references unknown outlet_id {story.get('outlet_id')!r}", "Register outlet in outlets[].")
                    sdate = _parse_iso(story.get("date"))
                    if sdate and curr_d and sdate > curr_d:
                        self.error("media/MEDIA_ECOSYSTEM.json", f"Story {sid!r} date ({sdate}) is after current_date ({curr_d})", "Fix publication date.")

        # 9. Divergence log date sanity
        for div in world.get("divergence_log", []):
            ddate = _parse_iso(div.get("date"))
            if ddate and curr_d and ddate > curr_d:
                self.error("WORLD_STATE.json", f"divergence_log entry dated {ddate} is after current_date ({curr_d})", "Remove future divergence entry.")

        # 10. Organisations & Political Parties duplicate ID check
        seen_org_ids: set[str] = set()
        for folder in ("organisations", "political_parties"):
            fdir = self.root / folder
            if not fdir.is_dir():
                continue
            for opath in sorted(fdir.glob("*.json")):
                odata = self.load_json(opath)
                if not isinstance(odata, dict):
                    continue
                rel = opath.relative_to(self.root).as_posix()
                oid = odata.get("id")
                if not oid:
                    self.error(rel, "Actor file missing 'id'", "Assign a unique actor id.")
                elif oid in seen_org_ids:
                    self.error(rel, f"Duplicate actor id {oid!r}", "Use globally unique IDs across organisations and parties.")
                else:
                    seen_org_ids.add(oid)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate a Polis simulation/ state directory for consistency invariants.")
    parser.add_argument("target", type=Path, help="Path to simulation/ directory.")
    parser.add_argument("--json", action="store_true", help="Emit machine-readable JSON report.")
    parser.add_argument("--strict", action="store_true", help="Treat warnings as errors.")
    parser.add_argument("--max-issues", type=int, default=100, help="Maximum issues displayed (default: 100).")
    args = parser.parse_args(argv)

    if not args.target.is_dir() or not (args.target / "WORLD_STATE.json").is_file():
        print(f"ERROR: Target is missing or not a Polis simulation directory (no WORLD_STATE.json): {args.target}", file=sys.stderr)
        return 2

    checker = Checker(args.target)
    checker.run()

    all_issues = checker.errors + checker.warnings
    shown = all_issues[: args.max_issues]
    truncated = len(all_issues) > args.max_issues
    shown_errors = [i for i in shown if i["severity"] == "ERROR"]
    shown_warnings = [i for i in shown if i["severity"] == "WARNING"]

    if args.json:
        report = {
            "tool": TOOL_NAME,
            "schema": SCHEMA_ID,
            "root": str(checker.root),
            "files_checked": checker.files_checked,
            "error_count": len(checker.errors),
            "warning_count": len(checker.warnings),
            "errors": shown_errors,
            "warnings": shown_warnings,
            "truncated": truncated,
        }
        print(json.dumps(report, indent=2))
    else:
        for issue in shown:
            print(f"{issue['severity']} {issue['path']}:{issue['line']}: {issue['message']}")
            print(f"  fix: {issue['fix']}")
        if truncated:
            print(f"... truncated to --max-issues {args.max_issues}")
        print(
            f"Summary: checked {checker.files_checked} file(s), "
            f"{len(checker.errors)} error(s), {len(checker.warnings)} warning(s)."
        )

    if checker.errors:
        return 1
    if args.strict and checker.warnings:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
