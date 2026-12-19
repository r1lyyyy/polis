#!/usr/bin/env python3
"""Unified deterministic CLI workbench for Polis political roleplaying simulations.

Dispatches to the self-contained scripts inside individual skills without
duplicating business logic. Python 3.10+ standard library only.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent


def _load_module(rel_path: str, mod_name: str) -> Any:
    path = REPO_ROOT / rel_path
    spec = importlib.util.spec_from_file_location(mod_name, path)
    if spec is None or spec.loader is None:
        raise FileNotFoundError(f"Cannot load helper module: {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def cmd_status(sim_dir: Path) -> int:
    store = _load_module("skills/runtime/sim-state-persistence/scripts/sim_store.py", "sim_store")
    world, used_bak, warn = store.load_json_safe(sim_dir / "WORLD_STATE.json")
    if warn:
        print(f"WARNING: {warn}", file=sys.stderr)
    focus = world.get("focus_country_id")
    c_summary = world.get("countries", {}).get(focus, {})
    pending = [d for d in world.get("scheduled_deadlines", []) if d.get("status", "pending") == "pending"]
    summary = {
        "campaign_id": world.get("campaign_id"),
        "campaign_name": world.get("campaign_name"),
        "scenario_type": world.get("scenario_type"),
        "current_date": world.get("current_date"),
        "tick_day": world.get("tick_day"),
        "paused": world.get("paused"),
        "player_character_id": world.get("player_character_id"),
        "focus_country": c_summary.get("name", focus),
        "focus_stability": c_summary.get("stability"),
        "focus_approval": c_summary.get("government_approval"),
        "active_conflicts": len(world.get("active_conflicts", [])),
        "pending_deadlines": len(pending),
        "recovered_from_backup": used_bak,
    }
    print(json.dumps(summary, indent=2))
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Unified Polis simulation CLI (forwards to skill-bundled helpers).",
        epilog="Subcommands: status, init, backup, restore, list-backups, plan-tick, advance-tick, validate, slop-check, cheat, seats, fiscal.",
    )
    parser.add_argument(
        "subcommand",
        choices=[
            "status",
            "init",
            "backup",
            "restore",
            "list-backups",
            "plan-tick",
            "advance-tick",
            "validate",
            "slop-check",
            "cheat",
            "seats",
            "fiscal",
        ],
    )
    parser.add_argument("rest", nargs=argparse.REMAINDER, help="Arguments passed to the subcommand.")
    args = parser.parse_args(argv)

    sub = args.subcommand
    rest = args.rest
    if sub == "status":
        if not rest:
            print("Usage: sim_cli.py status <sim_dir>", file=sys.stderr)
            return 2
        return cmd_status(Path(rest[0]))
    if sub in {"init", "backup", "restore", "list-backups"}:
        mod = _load_module("skills/runtime/sim-state-persistence/scripts/sim_store.py", "sim_store")
        return int(mod.main([sub, *rest]))
    if sub == "plan-tick":
        mod = _load_module("skills/runtime/sim-time-tick/scripts/tick_planner.py", "tick_planner")
        return int(mod.main(["plan", *rest]))
    if sub == "advance-tick":
        mod = _load_module("skills/runtime/sim-time-tick/scripts/tick_planner.py", "tick_planner")
        return int(mod.main(["advance", *rest]))
    if sub == "validate":
        mod = _load_module("skills/runtime/sim-consistency-qa/scripts/check_sim_state.py", "check_sim_state")
        return int(mod.main(rest))
    if sub == "slop-check":
        mod = _load_module("skills/runtime/sim-anti-slop/scripts/check_slop.py", "check_slop")
        return int(mod.main(rest))
    if sub == "cheat":
        mod = _load_module("skills/runtime/sim-cheats-sandbox/scripts/cheat_audit.py", "cheat_audit")
        return int(mod.main(rest))
    if sub == "seats":
        mod = _load_module("skills/engines/elections-campaigns/scripts/seat_allocator.py", "seat_allocator")
        return int(mod.main(rest))
    if sub == "fiscal":
        mod = _load_module("skills/engines/economy-finance/scripts/fiscal_check.py", "fiscal_check")
        return int(mod.main(rest))
    return 2


if __name__ == "__main__":
    sys.exit(main())
