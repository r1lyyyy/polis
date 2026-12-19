#!/usr/bin/env python3
"""Atomic persistent state manager for Polis political roleplaying simulations.

Python 3.10+ standard library only. Zero network calls.
Supports atomic JSON save/load with .bak fallback, campaign initialization,
named backup slots, restore, and versioned schema migrations.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable

CURRENT_SCHEMA_VERSION = 1
REPO_ROOT = Path(__file__).resolve().parents[4]
DEFAULT_TEMPLATE = REPO_ROOT / "templates" / "simulation"


class NewerSchemaError(ValueError):
    """Raised when a state file was created by a newer Polis schema version."""


def _migrate_0_to_1(data: dict[str, Any]) -> dict[str, Any]:
    data["schema_version"] = 1
    data.setdefault("divergence_log", [])
    return data


MIGRATIONS: dict[int, Callable[[dict[str, Any]], dict[str, Any]]] = {
    0: _migrate_0_to_1,
}


def migrate_payload(data: dict[str, Any]) -> tuple[dict[str, Any], bool]:
    """Migrate a JSON payload step-by-step to CURRENT_SCHEMA_VERSION."""
    raw_version = data.get("schema_version", 1)
    if not isinstance(raw_version, int):
        raise ValueError(f"schema_version must be an integer, got {type(raw_version).__name__}")
    if raw_version > CURRENT_SCHEMA_VERSION:
        raise NewerSchemaError(
            f"State schema_version {raw_version} is newer than supported version {CURRENT_SCHEMA_VERSION}"
        )
    migrated = False
    version = raw_version
    while version < CURRENT_SCHEMA_VERSION:
        if version not in MIGRATIONS:
            raise ValueError(f"No migration path from schema_version {version}")
        data = MIGRATIONS[version](data)
        version += 1
        data["schema_version"] = version
        migrated = True
    return data, migrated


def save_json_atomic(path: Path, data: Any) -> Path:
    """Write JSON atomically using .tmp, preserving previous file as .bak."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = path.with_name(path.name + ".tmp")
    bak_path = path.with_name(path.name + ".bak")

    serialized = json.dumps(data, indent=2, ensure_ascii=False) + "\n"
    with tmp_path.open("w", encoding="utf-8") as handle:
        handle.write(serialized)
        handle.flush()
        os.fsync(handle.fileno())

    if path.exists():
        shutil.copy2(path, bak_path)

    os.replace(tmp_path, path)
    return path


def load_json_safe(path: Path) -> tuple[Any, bool, str | None]:
    """Load JSON from path, falling back to .bak if primary is corrupted.

    Returns (data, used_backup, warning_message).
    """
    bak_path = path.with_name(path.name + ".bak")
    candidates = [(path, False), (bak_path, True)]
    last_error: str | None = None

    for candidate, is_backup in candidates:
        if not candidate.is_file():
            continue
        try:
            raw = candidate.read_text(encoding="utf-8")
            parsed = json.loads(raw)
        except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
            last_error = f"{candidate.name}: {exc}"
            continue
        if isinstance(parsed, dict) and "schema_version" in parsed:
            parsed, _ = migrate_payload(parsed)
        warning = (
            f"Primary file {path.name} was unreadable ({last_error}); recovered from {bak_path.name}"
            if is_backup and last_error
            else None
        )
        return parsed, is_backup, warning

    raise FileNotFoundError(f"Could not load valid JSON from {path} or its .bak ({last_error or 'missing'})")


def init_campaign(
    target_dir: Path,
    template_dir: Path,
    campaign_id: str,
    campaign_name: str,
    focus_country_id: str,
    start_date: str,
    scenario_type: str,
    overwrite: bool = False,
) -> dict[str, Any]:
    """Initialize a new persistent simulation/ directory from templates/simulation/."""
    if not template_dir.is_dir():
        raise FileNotFoundError(f"Template directory not found: {template_dir}")
    if target_dir.exists() and any(target_dir.iterdir()) and not overwrite:
        raise FileExistsError(f"Target directory already exists and is non-empty: {target_dir}")

    # Validate ISO date format
    datetime.strptime(start_date, "%Y-%m-%d")

    if target_dir.exists() and overwrite:
        shutil.rmtree(target_dir)
    shutil.copytree(template_dir, target_dir)

    world_path = target_dir / "WORLD_STATE.json"
    world, _, _ = load_json_safe(world_path)
    world["campaign_id"] = campaign_id
    world["campaign_name"] = campaign_name
    world["scenario_type"] = scenario_type
    world["start_date"] = start_date
    world["current_date"] = start_date
    world["tick_day"] = 0
    world["focus_country_id"] = focus_country_id
    save_json_atomic(world_path, world)

    sources_path = target_dir / "research" / "SOURCES.json"
    if sources_path.is_file():
        sources, _, _ = load_json_safe(sources_path)
        sources["baseline_date"] = start_date
        save_json_atomic(sources_path, sources)

    resume_path = target_dir / "memory" / "SESSION_RESUME.md"
    resume_path.write_text(
        f"# Session Resume Brief\n\n"
        f"- **Campaign:** {campaign_name} (`{campaign_id}`)\n"
        f"- **Scenario Type:** `{scenario_type}`\n"
        f"- **Current Date:** `{start_date}`\n"
        f"- **Tick Day:** `0`\n"
        f"- **Focus Country:** `{focus_country_id}`\n"
        f"- **Active Crises / Pending Deadlines:** None yet\n",
        encoding="utf-8",
    )
    return {
        "initialized": True,
        "target": str(target_dir.resolve()),
        "campaign_id": campaign_id,
        "start_date": start_date,
    }


def _backup_root(sim_dir: Path) -> Path:
    return sim_dir / "backups"


def create_backup(sim_dir: Path, slot: str | None = None) -> dict[str, Any]:
    """Snapshot the live simulation/ directory into simulation/backups/<slot>/."""
    world_path = sim_dir / "WORLD_STATE.json"
    if not world_path.is_file():
        raise FileNotFoundError(f"Not a valid simulation directory (missing WORLD_STATE.json): {sim_dir}")
    world, _, _ = load_json_safe(world_path)
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    slot_name = slot or f"tick-{world.get('tick_day', 0):04d}-{world.get('current_date', 'unknown')}-{timestamp}"
    if "/" in slot_name or "\\" in slot_name or ".." in slot_name:
        raise ValueError(f"Invalid backup slot name: {slot_name!r}")

    dest = _backup_root(sim_dir) / slot_name
    tmp_dest = _backup_root(sim_dir) / f".tmp-{slot_name}"
    dest.parent.mkdir(parents=True, exist_ok=True)
    if tmp_dest.exists():
        shutil.rmtree(tmp_dest)

    def _ignore(directory: str, entries: list[str]) -> set[str]:
        ignored: set[str] = set()
        if Path(directory).resolve() == sim_dir.resolve() and "backups" in entries:
            ignored.add("backups")
        for entry in entries:
            if entry.endswith(".tmp"):
                ignored.add(entry)
        return ignored

    shutil.copytree(sim_dir, tmp_dest, ignore=_ignore)
    manifest = {
        "schema_version": CURRENT_SCHEMA_VERSION,
        "slot": slot_name,
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "campaign_id": world.get("campaign_id"),
        "campaign_name": world.get("campaign_name"),
        "sim_date": world.get("current_date"),
        "tick_day": world.get("tick_day"),
        "player_character_id": world.get("player_character_id"),
    }
    save_json_atomic(tmp_dest / "BACKUP_MANIFEST.json", manifest)

    if dest.exists():
        shutil.rmtree(dest)
    os.replace(tmp_dest, dest)
    return manifest


def list_backups(sim_dir: Path) -> list[dict[str, Any]]:
    root = _backup_root(sim_dir)
    if not root.is_dir():
        return []
    slots: list[dict[str, Any]] = []
    for entry in sorted(root.iterdir()):
        manifest_path = entry / "BACKUP_MANIFEST.json"
        if entry.is_dir() and manifest_path.is_file():
            try:
                manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
                slots.append(manifest)
            except (OSError, json.JSONDecodeError):
                continue
    return slots


def restore_backup(sim_dir: Path, slot: str) -> dict[str, Any]:
    """Validate and restore a named save slot, saving a pre-restore safety snapshot first."""
    src = _backup_root(sim_dir) / slot
    if not src.is_dir() or not (src / "WORLD_STATE.json").is_file():
        raise FileNotFoundError(f"Backup slot not found or incomplete: {slot!r}")

    # Validate snapshot JSON before touching live state
    world_snap, _, _ = load_json_safe(src / "WORLD_STATE.json")
    safety = create_backup(sim_dir, slot=f"pre-restore-{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')}")

    for item in list(sim_dir.iterdir()):
        if item.name == "backups":
            continue
        if item.is_dir():
            shutil.rmtree(item)
        else:
            item.unlink()

    for item in src.iterdir():
        if item.name == "BACKUP_MANIFEST.json":
            continue
        target = sim_dir / item.name
        if item.is_dir():
            shutil.copytree(item, target)
        else:
            shutil.copy2(item, target)

    return {
        "restored_slot": slot,
        "sim_date": world_snap.get("current_date"),
        "tick_day": world_snap.get("tick_day"),
        "safety_backup": safety["slot"],
    }


def migrate_directory(sim_dir: Path) -> dict[str, Any]:
    """Run schema migrations on every versioned JSON file in sim_dir."""
    if not sim_dir.is_dir():
        raise FileNotFoundError(f"Simulation directory not found: {sim_dir}")
    checked = 0
    upgraded: list[str] = []
    for path in sorted(sim_dir.rglob("*.json")):
        if "backups" in path.relative_to(sim_dir).parts:
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        checked += 1
        if isinstance(data, dict) and "schema_version" in data:
            new_data, changed = migrate_payload(data)
            if changed:
                save_json_atomic(path, new_data)
                upgraded.append(path.relative_to(sim_dir).as_posix())
    return {"checked": checked, "upgraded": upgraded, "target_version": CURRENT_SCHEMA_VERSION}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Atomic persistence manager for Polis simulation state.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_init = sub.add_parser("init", help="Initialize a new simulation/ directory from templates.")
    p_init.add_argument("target", type=Path, help="Destination simulation/ directory.")
    p_init.add_argument("--template", type=Path, default=DEFAULT_TEMPLATE, help="Template directory path.")
    p_init.add_argument("--campaign-id", required=True, help="Unique campaign slug.")
    p_init.add_argument("--name", required=True, help="Human-readable campaign title.")
    p_init.add_argument("--country", required=True, help="Focus country ID (e.g. UK, DEU, MONTALVO).")
    p_init.add_argument("--start-date", required=True, help="Starting date (YYYY-MM-DD).")
    p_init.add_argument(
        "--scenario-type",
        choices=["historical", "contemporary", "future", "fictional"],
        default="contemporary",
    )
    p_init.add_argument("--overwrite", action="store_true", help="Replace existing target directory.")

    p_save = sub.add_parser("save-json", help="Atomically write a JSON file with .bak preservation.")
    p_save.add_argument("target", type=Path, help="Target JSON file path.")
    src_group = p_save.add_mutually_exclusive_group(required=True)
    src_group.add_argument("--data", help="Inline JSON string.")
    src_group.add_argument("--from-file", type=Path, help="Read JSON payload from file.")

    p_load = sub.add_parser("load-json", help="Load a JSON file with automatic .bak recovery.")
    p_load.add_argument("target", type=Path, help="Target JSON file path.")

    p_bak = sub.add_parser("backup", help="Create a named snapshot backup of a simulation directory.")
    p_bak.add_argument("sim_dir", type=Path, help="Path to simulation/ directory.")
    p_bak.add_argument("--slot", help="Optional human-readable slot name.")

    p_list = sub.add_parser("list-backups", help="List available backup slots.")
    p_list.add_argument("sim_dir", type=Path, help="Path to simulation/ directory.")

    p_res = sub.add_parser("restore", help="Restore a named backup slot.")
    p_res.add_argument("sim_dir", type=Path, help="Path to simulation/ directory.")
    p_res.add_argument("--slot", required=True, help="Backup slot name to restore.")

    p_mig = sub.add_parser("migrate", help="Migrate all versioned JSON files to the current schema.")
    p_mig.add_argument("sim_dir", type=Path, help="Path to simulation/ directory.")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        if args.command == "init":
            result = init_campaign(
                args.target,
                args.template,
                args.campaign_id,
                args.name,
                args.country,
                args.start_date,
                args.scenario_type,
                overwrite=args.overwrite,
            )
            print(json.dumps(result, indent=2))
            return 0
        if args.command == "save-json":
            raw = args.from_file.read_text(encoding="utf-8") if args.from_file else args.data
            payload = json.loads(raw)
            save_json_atomic(args.target, payload)
            print(json.dumps({"saved": str(args.target.resolve())}, indent=2))
            return 0
        if args.command == "load-json":
            data, used_backup, warning = load_json_safe(args.target)
            if warning:
                print(f"WARNING: {warning}", file=sys.stderr)
            print(json.dumps({"used_backup": used_backup, "data": data}, indent=2))
            return 0
        if args.command == "backup":
            manifest = create_backup(args.sim_dir, args.slot)
            print(json.dumps(manifest, indent=2))
            return 0
        if args.command == "list-backups":
            print(json.dumps(list_backups(args.sim_dir), indent=2))
            return 0
        if args.command == "restore":
            result = restore_backup(args.sim_dir, args.slot)
            print(json.dumps(result, indent=2))
            return 0
        if args.command == "migrate":
            result = migrate_directory(args.sim_dir)
            print(json.dumps(result, indent=2))
            return 0
    except (FileNotFoundError, FileExistsError, ValueError, json.JSONDecodeError, NewerSchemaError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 1


if __name__ == "__main__":
    sys.exit(main())
