---
name: sim-state-persistence
description: >
  Manages the canonical persistent simulation/ directory: atomic JSON writes with .tmp and
  .bak crash safety, named save slots, load/restore, backup rotation, corrupt-file recovery,
  schema versioning and migrations, and cold-start session resume. Use for "save", "load",
  "saves", "documents", "settings", session reconstruction, or corrupted state files.
  Not for simulation logic or state invariant checks (sim-consistency-qa).
---

# Persistent State, Saves & Recovery

Disk state inside `simulation/` is the single source of truth—never conversational memory. This skill owns file integrity, atomic commits, save slots, schema migrations, and clean cross-session recovery.

## When to use

- Reconstructing simulation state at the start of a new conversation or after an interruption.
- Committing end-of-turn state updates safely.
- Running `save [slot]`, `load [slot]`, `saves`, `documents`, `settings`, or `difficulty`.
- Recovering from a truncated/corrupted JSON file or migrating older `schema_version` saves.

**When not to use:** Checking domain consistency invariants like seat sums or dead ministers (`sim-consistency-qa`), or creating a brand-new campaign (`sim-session-setup`).

## State ownership

- **Reads & Writes:** All files under `simulation/` via `scripts/sim_store.py`, plus `simulation/backups/<slot>/` and `simulation/memory/SESSION_RESUME.md`.
- **Epistemic layer:** Preserves separation across files; never merges Layer 1 truth into `CHARACTER.md` or public `documents/`.

## Workflow

1. **Cold-start session resume.** On the first turn of any session with an existing `simulation/` folder:
   - Load `simulation/WORLD_STATE.json` and `simulation/SETTINGS.json` via `python3 scripts/sim_store.py load-json ...` (automatically recovers from `.bak` if primary is damaged).
   - Read `simulation/CHARACTER.md` and `simulation/memory/SESSION_RESUME.md`.
   - Report current date, tick day, character location, and any `.bak` recovery warning before accepting actions.
2. **Atomic writes on every commit.** Never edit critical JSON in place without a `.bak`. Use `sim_store.py save-json` (writes `.tmp`, fsyncs, copies previous file to `.bak`, atomically replaces target).
3. **Named save slots & pre-tick backups.**
   - Manual `save [slot]` runs `python3 scripts/sim_store.py backup simulation --slot <name>`.
   - If `SETTINGS.json.auto_backup_on_tick` is `true`, snapshot before major multi-day skips or irreversible crisis turns.
   - `load <slot>` runs `python3 scripts/sim_store.py restore simulation --slot <name>` (which validates the backup and captures a `pre-restore-*` safety slot first).
4. **Refresh resume brief.** After every committed state change, update `simulation/memory/SESSION_RESUME.md` with current date, tick day, player location/role, active crises, and open conversation hooks.
5. **Honest host-capability reporting.** In a chat-only host without filesystem write access, never claim a file was saved to disk—emit a clean copyable `WORLD_STATE.json` checkpoint block instead.

## Patterns

### Core CLI commands (paths relative to this skill directory)

```bash
# Atomic write with .bak preservation
python3 scripts/sim_store.py save-json simulation/WORLD_STATE.json --from-file /tmp/next_world.json

# Safe load with automatic .bak fallback
python3 scripts/sim_store.py load-json simulation/WORLD_STATE.json

# Create, list, and restore named save slots
python3 scripts/sim_store.py backup simulation --slot before-budget-vote
python3 scripts/sim_store.py list-backups simulation
python3 scripts/sim_store.py restore simulation --slot before-budget-vote

# Upgrade older schema versions step by step
python3 scripts/sim_store.py migrate simulation
```

Consult [`references/schema-and-migrations.md`](references/schema-and-migrations.md) for the full file map, migration contract, and chat-only fallback format.

## Check it

1. Run `python3 scripts/sim_store.py load-json simulation/WORLD_STATE.json` after every commit and confirm valid JSON with `used_backup: false`.
2. After restoring a backup, run `python3 skills/runtime/sim-consistency-qa/scripts/check_sim_state.py simulation`.

## Gotchas

- **Claiming "Saved!" after a failed or unavailable write** → strictly forbidden; verify the tool exit code and file presence before confirming persistence to the user.
- **In-place truncation on crash** → direct overwrites destroy saves if interrupted; always use `save_json_atomic` (`.tmp` + `.bak` + `os.replace`).
- **Deleting old schema migrations** → strands older campaign saves; keep every `v -> v+1` migration function permanently in `sim_store.py`.
- **Relying on chat scrollback after compaction** → always re-read `WORLD_STATE.json`, `CHARACTER.md`, and `memory/SESSION_RESUME.md` whenever context is compacted or a session resumes.
- **Spawning per-day micro-files** → keep daily summaries in `timeline/CHRONICLE.md` and structured ledgers in JSON rather than hundreds of tiny one-day files.

## Resources

- Read [`references/schema-and-migrations.md`](references/schema-and-migrations.md) when adding fields to schemas, writing migrations, or running in a chat-only environment without disk access.
- Run `python3 scripts/sim_store.py --help` to inspect all subcommands.

## Related skills

- `sim-consistency-qa`: validates invariants after load/restore and before commit.
- `sim-session-setup`: creates a new `simulation/` folder from `templates/simulation/`.
- `sim-time-tick`: invokes persistence on Step 10 of every daily tick.
- `sim-cheats-sandbox`: stores separate audit diffs in `simulation/cheats/AUDIT_LOG.json`.

## Version notes

Last verified 2026-12-19.

- Current state schema version: `1` (`CURRENT_SCHEMA_VERSION = 1` in `scripts/sim_store.py`).
