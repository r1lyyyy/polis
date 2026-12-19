---
name: sim-consistency-qa
description: >
  Runs authoritative state validation and cross-engine invariant checks across simulation/
  before commits: detects date conflicts, dead officeholders, broken legislature seat sums,
  economic divergence, duplicate IDs, broken causal links, territorial share errors, and
  orphaned epistemic facts. Use at Step 9 of every tick, after restores, or when state looks
  contradictory. Not for prose/name cliché auditing (sim-anti-slop) or constitutional
  legality rulings (law-institutions).
---

# Simulation Consistency & Quality Assurance Engine

Enforces the authoritative pipeline: **Actor Decision → Engine Validation → Simulation State Update → QA/Persist → User Presentation.** No mutated state should be committed to disk if cross-engine invariants fail.

## When to use

- Step 9 of every daily tick (`sim-time-tick`) before committing state.
- Immediately after campaign initialization (`sim-session-setup`), backup restoration (`sim-state-persistence`), or cheat overrides (`sim-cheats-sandbox`).
- Whenever the user or an engine suspects contradictory dates, seat arithmetic, cabinet rosters, economic metrics, territorial control, or orphaned knowledge references.

**When not to use:** Checking writing quality, character names, or AI clichés (`sim-anti-slop`), or determining whether a legally valid vs illegal executive order triggers court intervention (`law-institutions`).

## State ownership

- **Reads:** Entire `simulation/` directory (`WORLD_STATE.json`, `SETTINGS.json`, `countries/*.json`, `characters/*.json`, `organisations/*.json`, `political_parties/*.json`, `media/MEDIA_ECOSYSTEM.json`, `intelligence/KNOWLEDGE_LAYERS.json`, `events/ACTIVE_CHAINS.json`, `cheats/AUDIT_LOG.json`).
- **Writes:** Appends audit results to `simulation/logs/VALIDATION_LOG.md`. Never silently mutates game state to hide errors; reports concrete fixes to the owning engine.
- **Epistemic layer:** Operates at Layer 1 (full omniscient consistency check); never leaks Layer 1 diagnostics into in-character player prose.

## Workflow

1. **Run the deterministic state checker** (path relative to this skill folder):
   ```bash
   python3 scripts/check_sim_state.py simulation --strict
   ```
   Use `--json` when capturing structured output for automated triage.
2. **Triage every reported issue:**
   - **Exit `0`:** Clean state. Proceed to `sim-anti-slop` and atomic commit.
   - **Exit `1` (ERROR):** Hard invariant break (corrupt JSON, future-dated realized event, dead minister in cabinet, seat sum mismatch, WORLD_STATE vs country detail desync, duplicate ID, circular causality, territorial control != 100%, orphan `fact_id`). **Block commit**, route back to the owning engine to fix the root cause, and re-run.
   - **Exit `1` (WARNING under `--strict`):** Soft anomaly (tick_day mismatch after time cheat, extreme fiscal ratio, external pre-campaign `caused_by_event_id`). Verify whether justified and document or correct.
   - **Exit `2`:** Missing or malformed `simulation/` directory—route to `sim-state-persistence` recovery.
3. **Run manual narrative/logical checks** that static JSON rules cannot see (see [`references/invariants-checklist.md`](references/invariants-checklist.md)):
   - Impossible physical travel (character in Tokyo at 09:00 and London at 11:00 without `teleport` cheat).
   - Constitutional violations accidentally treated as lawful instead of flagged by `law-institutions`.
   - Player narration mentioning Layer 1/3 facts absent from `player_known_ids`.
4. **Log the audit.** Append date, tick day, file count, error/warning count, and any remediation to `simulation/logs/VALIDATION_LOG.md`.

## Patterns

### Shared checker CLI contract

```bash
# Human-readable diagnostic report
python3 scripts/check_sim_state.py simulation

# Strict CI / pre-commit gate (warnings fail too)
python3 scripts/check_sim_state.py simulation --strict

# Machine-readable JSON report capped to 25 issues
python3 scripts/check_sim_state.py simulation --json --max-issues 25
```

## Check it

1. `python3 scripts/check_sim_state.py simulation --strict` exits `0` with `0 error(s), 0 warning(s)`.
2. `simulation/logs/VALIDATION_LOG.md` records the passing audit for the current `tick_day`.

## Gotchas

- **Editing `WORLD_STATE.json` without updating `countries/<id>.json`** → immediate summary/detail desync error; always update the country detail file first, then sync `WORLD_STATE.json.countries[id]`.
- **Recording future events inside `ACTIVE_CHAINS.json.events[]`** → realized `events[]` must always have `date <= current_date`; future scheduled events belong in `WORLD_STATE.json.scheduled_deadlines` or `chain.next_escalation_date`.
- **Forgetting cabinet succession after an assassination or death** → leaving a dead character in `head_of_state_id`, `head_of_government_id`, or `cabinet[]` triggers an error until `domestic-politics` appoints an acting or permanent successor.
- **Exposing raw Layer 1 validation errors in roleplay prose** → fix state quietly behind the scenes; never tell the player in-character "Error: secret coup fact_id missing".

## Resources

- Read [`references/invariants-checklist.md`](references/invariants-checklist.md) for the complete 14-point invariant matrix covering both automated and semantic checks.
- Run `python3 scripts/check_sim_state.py --help` to inspect CLI flags and exit codes.

## Related skills

- `sim-state-persistence`: commits validated state atomically and recovers damaged JSON from `.bak`.
- `sim-anti-slop`: companion Step 9 gate for linguistic, name, and creative quality.
- `law-institutions`: handles intentional legal/constitutional violations vs engine bugs.
- `sim-time-tick`: invokes this skill at Step 9 of every daily tick.

## Version notes

Last verified 2026-12-19.

- `check_sim_state.py` implements schema `polis.sim-state-check.v1` using Python 3.10+ stdlib only.
