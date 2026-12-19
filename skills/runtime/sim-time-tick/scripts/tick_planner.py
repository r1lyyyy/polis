#!/usr/bin/env python3
"""Deterministic daily calendar, multi-day chunk planner, and tick advancer for Polis.

Python 3.10+ standard library only. Handles leap years, scheduled deadlines,
election dates, active crisis escalations, pause protection, and atomic writes.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
from datetime import date, timedelta
from pathlib import Path
from typing import Any


def _parse_iso(value: str) -> date:
    return date.fromisoformat(value)


def _save_atomic(path: Path, data: Any) -> None:
    tmp = path.with_name(path.name + ".tmp")
    bak = path.with_name(path.name + ".bak")
    content = json.dumps(data, indent=2, ensure_ascii=False) + "\n"
    with tmp.open("w", encoding="utf-8") as handle:
        handle.write(content)
        handle.flush()
        os.fsync(handle.fileno())
    if path.exists():
        shutil.copy2(path, bak)
    os.replace(tmp, path)


def collect_events_in_window(sim_dir: Path, start_exclusive: date, end_inclusive: date) -> list[dict[str, Any]]:
    """Gather all scheduled deadlines, elections, and chain escalations in (start, end]."""
    world = json.loads((sim_dir / "WORLD_STATE.json").read_text(encoding="utf-8"))
    found: list[dict[str, Any]] = []

    for dl in world.get("scheduled_deadlines", []):
        if dl.get("status", "pending") != "pending":
            continue
        dl_date = _parse_iso(dl["date"])
        if start_exclusive < dl_date <= end_inclusive:
            found.append(
                {
                    "date": dl["date"],
                    "source": "scheduled_deadline",
                    "id": dl["id"],
                    "engine": dl.get("engine", "unknown"),
                    "title": dl.get("title", dl["id"]),
                    "interrupt_skip": bool(dl.get("interrupt_skip", True)),
                }
            )

    countries_dir = sim_dir / "countries"
    if countries_dir.is_dir():
        for cpath in sorted(countries_dir.glob("*.json")):
            cdata = json.loads(cpath.read_text(encoding="utf-8"))
            next_el = cdata.get("legislature", {}).get("next_election_date")
            if next_el:
                el_date = _parse_iso(next_el)
                if start_exclusive < el_date <= end_inclusive:
                    found.append(
                        {
                            "date": next_el,
                            "source": "election",
                            "id": f"election_{cdata.get('id', cpath.stem)}_{next_el}",
                            "engine": "elections-campaigns",
                            "title": f"General election in {cdata.get('name', cpath.stem)}",
                            "interrupt_skip": True,
                        }
                    )

    chains_path = sim_dir / "events" / "ACTIVE_CHAINS.json"
    if chains_path.is_file():
        chains = json.loads(chains_path.read_text(encoding="utf-8")).get("chains", [])
        for chain in chains:
            if chain.get("status") in {"resolved"}:
                continue
            esc = chain.get("next_escalation_date")
            if esc:
                esc_date = _parse_iso(esc)
                if start_exclusive < esc_date <= end_inclusive:
                    found.append(
                        {
                            "date": esc,
                            "source": "crisis_escalation",
                            "id": chain["chain_id"],
                            "engine": "crisis-events",
                            "title": f"Crisis escalation: {chain.get('title', chain['chain_id'])}",
                            "interrupt_skip": int(chain.get("severity", 1)) >= 3,
                        }
                    )

    found.sort(key=lambda item: (item["date"], item["id"]))
    return found


def plan_ticks(
    sim_dir: Path,
    days: int | None = None,
    to_date: str | None = None,
    ignore_interrupts: bool = False,
) -> dict[str, Any]:
    """Compute a deterministic chunked simulation plan between current_date and target."""
    world_path = sim_dir / "WORLD_STATE.json"
    if not world_path.is_file():
        raise FileNotFoundError(f"Missing WORLD_STATE.json in {sim_dir}")
    world = json.loads(world_path.read_text(encoding="utf-8"))

    current = _parse_iso(world["current_date"])
    if days is not None:
        if days < 1:
            raise ValueError("--days must be >= 1")
        target = current + timedelta(days=days)
    elif to_date is not None:
        target = _parse_iso(to_date)
        if target <= current:
            raise ValueError(f"Target date {target.isoformat()} must be strictly after current date {current.isoformat()}")
    else:
        raise ValueError("Specify either --days or --to-date")

    requested_days = (target - current).days
    events = collect_events_in_window(sim_dir, current, target)

    interrupt_event = None
    effective_target = target
    if not ignore_interrupts:
        for ev in events:
            if ev["interrupt_skip"]:
                interrupt_event = ev
                effective_target = _parse_iso(ev["date"])
                break

    effective_days = (effective_target - current).days
    if effective_days <= 7:
        cadence = "daily"
        step_size = 1
    elif effective_days <= 30:
        cadence = "weekly_checkpoint"
        step_size = 7
    else:
        cadence = "monthly_checkpoint"
        step_size = 30

    chunks: list[dict[str, Any]] = []
    cursor = current
    while cursor < effective_target:
        next_cursor = min(cursor + timedelta(days=step_size), effective_target)
        # Snap chunk boundary to any intermediate event inside this slice
        slice_events = [ev for ev in events if cursor < _parse_iso(ev["date"]) <= next_cursor]
        chunks.append(
            {
                "from_date": (cursor + timedelta(days=1)).isoformat(),
                "to_date": next_cursor.isoformat(),
                "days": (next_cursor - cursor).days,
                "cadence": cadence,
                "events_in_chunk": slice_events,
            }
        )
        cursor = next_cursor

    return {
        "current_date": current.isoformat(),
        "requested_target_date": target.isoformat(),
        "requested_days": requested_days,
        "effective_target_date": effective_target.isoformat(),
        "effective_days": effective_days,
        "paused": bool(world.get("paused", False)),
        "stopped_early": interrupt_event is not None and effective_target < target,
        "interrupt_event": interrupt_event,
        "cadence": cadence,
        "chunks": chunks,
        "events_due": [ev for ev in events if _parse_iso(ev["date"]) <= effective_target],
    }


def apply_advance(
    sim_dir: Path,
    days: int | None = None,
    to_date: str | None = None,
    ignore_interrupts: bool = False,
    unpause: bool = False,
) -> dict[str, Any]:
    """Apply the planned date advance atomically to WORLD_STATE.json."""
    world_path = sim_dir / "WORLD_STATE.json"
    world = json.loads(world_path.read_text(encoding="utf-8"))
    if world.get("paused") and not unpause:
        raise ValueError("Simulation is paused. Run 'resume' or pass --unpause before advancing time.")

    plan = plan_ticks(sim_dir, days=days, to_date=to_date, ignore_interrupts=ignore_interrupts)
    new_date = plan["effective_target_date"]
    world["paused"] = False
    world["current_date"] = new_date
    world["tick_day"] = int(world.get("tick_day", 0)) + int(plan["effective_days"])

    due_ids = {ev["id"] for ev in plan["events_due"] if ev["source"] == "scheduled_deadline"}
    for dl in world.get("scheduled_deadlines", []):
        if dl.get("id") in due_ids and dl.get("status", "pending") == "pending":
            dl["status"] = "resolved"

    _save_atomic(world_path, world)
    plan["applied"] = True
    plan["new_tick_day"] = world["tick_day"]
    return plan


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Plan or apply deterministic daily ticks for Polis.")
    sub = parser.add_subparsers(dest="command", required=True)

    for name, help_text in [
        ("plan", "Compute chunked tick plan and deadline stops without mutating state."),
        ("advance", "Advance WORLD_STATE.json date and tick_day atomically."),
    ]:
        p = sub.add_parser(name, help=help_text)
        p.add_argument("sim_dir", type=Path, help="Path to simulation/ directory.")
        grp = p.add_mutually_exclusive_group(required=True)
        grp.add_argument("--days", type=int, help="Number of days to advance (>= 1).")
        grp.add_argument("--to-date", help="Target future date (YYYY-MM-DD).")
        p.add_argument("--ignore-interrupts", action="store_true", help="Do not stop early on interrupt deadlines.")
        if name == "advance":
            p.add_argument("--unpause", action="store_true", help="Clear paused flag before advancing.")
        p.add_argument("--json", action="store_true", help="Output structured JSON.")

    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.command == "plan":
            result = plan_ticks(args.sim_dir, args.days, args.to_date, args.ignore_interrupts)
        else:
            result = apply_advance(args.sim_dir, args.days, args.to_date, args.ignore_interrupts, args.unpause)
    except (FileNotFoundError, ValueError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        verb = "Advanced" if result.get("applied") else "Planned"
        print(
            f"{verb}: {result['current_date']} -> {result['effective_target_date']} "
            f"({result['effective_days']} day(s), cadence={result['cadence']})"
        )
        if result["stopped_early"]:
            ev = result["interrupt_event"]
            print(f"INTERRUPT STOP on {ev['date']}: [{ev['engine']}] {ev['title']}")
        for ev in result["events_due"]:
            print(f"  DUE {ev['date']} [{ev['engine']}] {ev['title']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
