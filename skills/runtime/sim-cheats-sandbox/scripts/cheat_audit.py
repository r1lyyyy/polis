#!/usr/bin/env python3
"""Auditable cheat manager, pre-mutation logger, and rollback utility for Polis.

Python 3.10+ standard library only. Enforces SETTINGS.json.cheat_mode, writes
atomically with .bak preservation, records every mutation in cheats/AUDIT_LOG.json,
and supports clean undo without silently erasing prior audit history.
"""

from __future__ import annotations

import argparse
import copy
import json
import os
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

VALID_MODES = ("disabled", "enabled_notified", "unrestricted")


def _save_atomic(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    bak = path.with_name(path.name + ".bak")
    raw = json.dumps(data, indent=2, ensure_ascii=False) + "\n"
    with tmp.open("w", encoding="utf-8") as handle:
        handle.write(raw)
        handle.flush()
        os.fsync(handle.fileno())
    if path.exists():
        shutil.copy2(path, bak)
    os.replace(tmp, path)


def _load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def _resolve_dotted(obj: Any, dotted_path: str) -> tuple[Any, str | int]:
    parts = dotted_path.split(".")
    curr = obj
    for part in parts[:-1]:
        if isinstance(curr, list):
            curr = curr[int(part)]
        elif isinstance(curr, dict):
            if part not in curr:
                raise KeyError(f"Path segment {part!r} not found in {dotted_path!r}")
            curr = curr[part]
        else:
            raise TypeError(f"Cannot traverse into {type(curr).__name__} at {part!r}")
    leaf: str | int = int(parts[-1]) if isinstance(curr, list) else parts[-1]
    return curr, leaf


def _get_path(obj: Any, dotted_path: str) -> Any:
    parent, leaf = _resolve_dotted(obj, dotted_path)
    return parent[leaf]


def _set_path(obj: Any, dotted_path: str, value: Any) -> Any:
    parent, leaf = _resolve_dotted(obj, dotted_path)
    prev = copy.deepcopy(parent[leaf]) if (isinstance(parent, list) and 0 <= int(leaf) < len(parent)) or (isinstance(parent, dict) and leaf in parent) else None
    parent[leaf] = value
    return prev


def _audit_path(sim_dir: Path) -> Path:
    return sim_dir / "cheats" / "AUDIT_LOG.json"


def _load_audit(sim_dir: Path) -> dict[str, Any]:
    path = _audit_path(sim_dir)
    if not path.is_file():
        return {"schema_version": 1, "entries": []}
    return _load_json(path)


def cmd_status(sim_dir: Path) -> dict[str, Any]:
    settings = _load_json(sim_dir / "SETTINGS.json")
    audit = _load_audit(sim_dir)
    entries = audit.get("entries", [])
    return {
        "cheat_mode": settings.get("cheat_mode", "disabled"),
        "god_mode": bool(settings.get("god_mode", False)),
        "allow_history_rewrite": bool(settings.get("allow_history_rewrite", False)),
        "difficulty": settings.get("difficulty", "standard"),
        "total_cheats_logged": len(entries),
        "active_unreverted": sum(1 for e in entries if not e.get("reverted")),
    }


def cmd_set_mode(sim_dir: Path, mode: str, god_mode: bool | None = None, allow_rewrite: bool | None = None) -> dict[str, Any]:
    if mode not in VALID_MODES:
        raise ValueError(f"Invalid cheat mode {mode!r}; choose from {VALID_MODES}")
    settings_path = sim_dir / "SETTINGS.json"
    settings = _load_json(settings_path)
    settings["cheat_mode"] = mode
    if mode == "disabled":
        settings["god_mode"] = False
        settings["allow_history_rewrite"] = False
    elif mode == "unrestricted":
        settings["allow_history_rewrite"] = True if allow_rewrite is None else allow_rewrite
        if god_mode is not None:
            settings["god_mode"] = god_mode
    else:
        if god_mode is not None:
            settings["god_mode"] = god_mode
        if allow_rewrite is not None:
            settings["allow_history_rewrite"] = allow_rewrite
    _save_atomic(settings_path, settings)
    return cmd_status(sim_dir)


def cmd_apply_set(
    sim_dir: Path,
    rel_file: str,
    dotted_path: str,
    raw_value: str,
    command_text: str,
    reason: str,
) -> dict[str, Any]:
    settings = _load_json(sim_dir / "SETTINGS.json")
    mode = settings.get("cheat_mode", "disabled")
    if mode == "disabled":
        raise PermissionError("Cheats are disabled in SETTINGS.json. Enable cheats first before applying overrides.")

    target_path = (sim_dir / rel_file).resolve()
    if not target_path.is_relative_to(sim_dir.resolve()):
        raise ValueError(f"Target file escapes simulation directory: {rel_file!r}")
    if not target_path.is_file():
        raise FileNotFoundError(f"Target file not found: {target_path}")

    world = _load_json(sim_dir / "WORLD_STATE.json")
    sim_date = world.get("current_date", "1970-01-01")
    new_val = json.loads(raw_value)

    target_data = _load_json(target_path)
    prev_val = _set_path(target_data, dotted_path, new_val)
    _save_atomic(target_path, target_data)

    audit = _load_audit(sim_dir)
    next_num = len(audit["entries"]) + 1
    cheat_id = f"cheat-{next_num:04d}"
    entry = {
        "cheat_id": cheat_id,
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "sim_date": sim_date,
        "command": command_text,
        "reason": reason,
        "target_file": rel_file,
        "target_path": dotted_path,
        "previous_value": prev_val,
        "new_value": new_val,
        "reverted": False,
        "reverted_at_utc": None,
    }
    audit["entries"].append(entry)
    _save_atomic(_audit_path(sim_dir), audit)
    return {"mode": mode, "entry": entry}


def cmd_undo(sim_dir: Path, cheat_id: str) -> dict[str, Any]:
    settings = _load_json(sim_dir / "SETTINGS.json")
    if settings.get("cheat_mode", "disabled") == "disabled":
        raise PermissionError("Cheats are disabled in SETTINGS.json. Enable cheats to revert a logged cheat.")

    audit = _load_audit(sim_dir)
    entries = audit.get("entries", [])
    target_entry = None
    if cheat_id == "last":
        for entry in reversed(entries):
            if not entry.get("reverted"):
                target_entry = entry
                break
    else:
        for entry in entries:
            if entry.get("cheat_id") == cheat_id:
                target_entry = entry
                break

    if target_entry is None:
        raise KeyError(f"No unreverted cheat found matching {cheat_id!r}")
    if target_entry.get("reverted"):
        raise ValueError(f"Cheat {target_entry['cheat_id']!r} was already reverted")

    target_path = (sim_dir / target_entry["target_file"]).resolve()
    data = _load_json(target_path)
    _set_path(data, target_entry["target_path"], target_entry["previous_value"])
    _save_atomic(target_path, data)

    target_entry["reverted"] = True
    target_entry["reverted_at_utc"] = datetime.now(timezone.utc).isoformat()
    _save_atomic(_audit_path(sim_dir), audit)
    return {"reverted_cheat_id": target_entry["cheat_id"], "restored_value": target_entry["previous_value"]}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Polis auditable cheat and rollback controller.")
    sub = parser.add_subparsers(dest="action", required=True)

    p_st = sub.add_parser("status", help="Show cheat permissions and audit count.")
    p_st.add_argument("sim_dir", type=Path)
    p_st.add_argument("--json", action="store_true")

    p_mode = sub.add_parser("set-mode", help="Set cheat_mode (disabled | enabled_notified | unrestricted).")
    p_mode.add_argument("sim_dir", type=Path)
    p_mode.add_argument("mode", choices=VALID_MODES)
    p_mode.add_argument("--god-mode", choices=["true", "false"])
    p_mode.add_argument("--allow-rewrite", choices=["true", "false"])

    p_apply = sub.add_parser("apply-set", help="Apply a logged JSON override with rollback capture.")
    p_apply.add_argument("sim_dir", type=Path)
    p_apply.add_argument("--file", required=True, help="Relative JSON file inside simulation/ (e.g. WORLD_STATE.json).")
    p_apply.add_argument("--path", required=True, help="Dotted key path inside the JSON file.")
    p_apply.add_argument("--value", required=True, help="JSON-encoded replacement value.")
    p_apply.add_argument("--command", required=True, help="Human-readable cheat command issued.")
    p_apply.add_argument("--reason", default="User sandbox override", help="Reason recorded in audit log.")

    p_log = sub.add_parser("log", help="Display cheats/AUDIT_LOG.json.")
    p_log.add_argument("sim_dir", type=Path)
    p_log.add_argument("--json", action="store_true")

    p_undo = sub.add_parser("undo", help="Revert a logged cheat by cheat_id or 'last'.")
    p_undo.add_argument("sim_dir", type=Path)
    p_undo.add_argument("--cheat-id", required=True, help="Cheat ID (e.g. cheat-0001) or 'last'.")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.action == "status":
            res = cmd_status(args.sim_dir)
            print(json.dumps(res, indent=2))
            return 0
        if args.action == "set-mode":
            gm = None if args.god_mode is None else (args.god_mode == "true")
            rw = None if args.allow_rewrite is None else (args.allow_rewrite == "true")
            res = cmd_set_mode(args.sim_dir, args.mode, gm, rw)
            print(json.dumps(res, indent=2))
            return 0
        if args.action == "apply-set":
            res = cmd_apply_set(args.sim_dir, args.file, args.path, args.value, args.command, args.reason)
            print(json.dumps(res, indent=2))
            return 0
        if args.action == "log":
            audit = _load_audit(args.sim_dir)
            if args.json:
                print(json.dumps(audit, indent=2))
            else:
                entries = audit.get("entries", [])
                if not entries:
                    print("No cheats logged.")
                for e in entries:
                    state = "REVERTED" if e.get("reverted") else "ACTIVE"
                    print(
                        f"{e['cheat_id']} [{state}] {e['sim_date']} {e['command']} "
                        f"({e['target_file']}:{e['target_path']} {e['previous_value']!r} -> {e['new_value']!r})"
                    )
            return 0
        if args.action == "undo":
            res = cmd_undo(args.sim_dir, args.cheat_id)
            print(json.dumps(res, indent=2))
            return 0
    except (FileNotFoundError, PermissionError, KeyError, ValueError, TypeError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 1


if __name__ == "__main__":
    sys.exit(main())
