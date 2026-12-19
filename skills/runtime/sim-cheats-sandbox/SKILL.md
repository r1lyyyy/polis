---
name: sim-cheats-sandbox
description: >
  Deliberate, auditable cheat and sandbox controller supporting disabled, enabled_notified,
  and unrestricted modes: manipulates money, resources, approval, elections, relationships,
  characters, events, countries, militaries, diplomacy, time, historical timelines, forced
  appointments, and god mode while recording every override in cheats/AUDIT_LOG.json with
  rollback support. Use for "cheats", "enable cheats", "set", "give", "trigger", "spawn",
  "teleport", "god mode", "rewrite history", "force outcome", or "undo cheat". Not for
  ordinary gameplay resolution (domestic-politics, elections-campaigns) or normal time ticks
  (sim-time-tick).
---

# Cheats & Sandbox Mode Engine

Cheats are a first-class sandbox feature—never hacked invisibly into normal simulation logic. Every override is gated by `SETTINGS.json.cheat_mode`, logged with pre-mutation snapshots in `simulation/cheats/AUDIT_LOG.json`, reversible via `undo cheat`, and clearly separated from organic simulation history.

## When to use

- Inspecting cheat status (`cheats`), enabling/disabling cheats (`enable cheats`, `disable cheats`), or reviewing the cheat audit ledger.
- Executing explicit player overrides: `set`, `give`, `trigger`, `spawn`, `teleport`, `god mode`, `rewrite history`, `force outcome`, or `undo cheat`.
- Experimenting with counterfactual "what-if" scenarios, sandbox worldbuilding, or testing extreme crisis states.

**When not to use:** Normal policy proposals, lawful or unlawful in-character actions (`domestic-politics`, `law-institutions`), regular time progression (`sim-time-tick`), or restoring full save slots (`sim-state-persistence`).

## State ownership

- **Reads:** `simulation/SETTINGS.json`, `simulation/WORLD_STATE.json`, `simulation/cheats/AUDIT_LOG.json`, target domain JSON files.
- **Writes:** `SETTINGS.json` (`cheat_mode`, `god_mode`, `allow_history_rewrite`), `cheats/AUDIT_LOG.json` (append-only audit entries + revert flags), target domain JSON files, and explicit `[cheat_rewrite]` entries in `WORLD_STATE.json.divergence_log` / `timeline/CHRONICLE.md` when altering history.
- **Epistemic layer:** Clearly marks sandbox actions out-of-character when `cheat_mode == "enabled_notified"`; never pretends a cheat was a natural historical event.

## Workflow

1. **Check cheat permission first.** Run (path relative to this skill folder):
   ```bash
   python3 scripts/cheat_audit.py status simulation --json
   ```
   - `disabled`: Refuse all cheat mutations politely and explain how to run `enable cheats` (warn if `difficulty == "ironman"`).
   - `enabled_notified`: Permit cheats, record every change in `cheats/AUDIT_LOG.json`, and display `[CHEAT APPLIED — <cheat_id>]` in the response.
   - `unrestricted`: Permit all overrides (including `god_mode` and `rewrite history`) cleanly while still logging every mutation in `cheats/AUDIT_LOG.json` so `undo cheat` works.
2. **Execute mutations cleanly through `cheat_audit.py`.**
   - For direct state edits (`set`, `give`, approval, military, diplomacy, relationships), run `cheat_audit.py apply-set` so the exact `previous_value` is snapshotted atomically before overwriting!
   - Remember summary-detail sync: when editing a country's `gdp_usd_billions`, `inflation_pct`, `unemployment_pct`, `debt_to_gdp_pct`, or `head_of_government_id`, update both `countries/<id>.json` and `WORLD_STATE.json.countries[<id>]`.
3. **Never silently rewrite history.** When executing `rewrite history`, **never** delete prior lines from `timeline/CHRONICLE.md`. Append an explicit `[cheat_rewrite]` entry explaining what changed, record the diff in `cheats/AUDIT_LOG.json`, and run `sim-consistency-qa` to reconcile downstream state.
4. **Support clean undo/reversal.** When the user runs `undo cheat <cheat_id>` (or `undo cheat last`), execute `cheat_audit.py undo` to restore `previous_value` and mark the audit record `reverted: true` without erasing the log entry.
5. **Revalidate post-cheat consistency.** Run `check_sim_state.py simulation` after any structural cheat (spawning entities, forcing appointments, rewriting elections) so state files never corrupt.

## Patterns

### Auditable cheat & rollback CLI

```bash
# Enable notified cheats
python3 scripts/cheat_audit.py set-mode simulation enabled_notified

# Override approval with automatic pre-value capture in cheats/AUDIT_LOG.json
python3 scripts/cheat_audit.py apply-set simulation \
  --file WORLD_STATE.json --path countries.UK.government_approval \
  --value 72.5 --command "set UK approval 72.5" --reason "Sandbox test"

# Inspect audit log and revert the last cheat cleanly
python3 scripts/cheat_audit.py log simulation
python3 scripts/cheat_audit.py undo simulation --cheat-id last
```

Consult [`references/cheat-catalog.md`](references/cheat-catalog.md) for all 14 cheat families, permission rules, and downstream side-effect reconciliation.

## Check it

1. Confirm `cheats/AUDIT_LOG.json` contains an entry for every cheat executed, including `previous_value` and `new_value`.
2. Confirm `check_sim_state.py simulation` exits `0` after every cheat or undo operation.
3. Confirm `timeline/CHRONICLE.md` never had prior history silently deleted.

## Gotchas

- **Silent cheats bypassing `AUDIT_LOG.json`** → breaks rollback and mixes sandbox edits with normal simulation causality; always route overrides through `cheat_audit.py`.
- **Editing only `WORLD_STATE.json` on a country cheat** → leaves `countries/<id>.json` out of sync and trips `check_sim_state.py`; update both files and tag both entries.
- **Unchecked `spawn` names introducing AI slop** → even sandbox-spawned characters, parties, or outlets should pass `sim-anti-slop` unless the user explicitly supplied the exact name.
- **Disabling cheats erasing the audit trail** → `disable cheats` turns off future cheats while preserving `cheats/AUDIT_LOG.json` intact.

## Resources

- Read [`references/cheat-catalog.md`](references/cheat-catalog.md) for the complete 14-category cheat matrix, `god mode` rules, and `rewrite history` reconciliation procedure.
- Run `python3 scripts/cheat_audit.py --help` to inspect all subcommands.

## Related skills

- `sim-consistency-qa`: verifies post-cheat structural integrity.
- `sim-state-persistence`: create a full backup slot before running sweeping `rewrite history` or `god mode` experiments.
- `history-timeline`: logs `[cheat_rewrite]` divergence transparently alongside real/simulated history.
- `sim-anti-slop`: screens names generated for `spawn` unless user-specified.

## Version notes

Last verified 2026-12-19.

- Targets `schemas/cheat_audit.schema.json` and `schemas/settings.schema.json` (`v1`).
