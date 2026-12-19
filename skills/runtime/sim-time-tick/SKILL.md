---
name: sim-time-tick
description: >
  Orchestrates the 10-step daily simulation tick, multi-day skips, calendar deadlines,
  speed modes, pause/resume, and interrupt-safe time advancement. Use for "next",
  "next day", "advance N days", "skip 30", "skip to [date]", "pause", "resume",
  "slow time", "fast forward", or "today". Not for session creation (sim-session-setup)
  or manual history rewrites (sim-cheats-sandbox).
---

# Daily Time & Simulation Tick Engine

One in-game day is the atomic unit of Polis. Time advances deterministically through a 10-step causal sequence so autonomous actors, domestic politics, international affairs, markets, crises, and media evolve coherently—even when skipping weeks or months.

## When to use

- Advancing one day (`next`, `next day`) or multiple days (`advance 7 days`, `skip 30`, `skip to 1 January 2027`).
- Pausing/resuming time (`pause`, `resume`), changing simulation speed (`slow time`, `fast forward`), or inspecting today's calendar (`today`).

**When not to use:** Starting a new campaign (`sim-session-setup`), altering past dates via cheats (`sim-cheats-sandbox`), or writing historical essays without advancing time (`history-timeline`).

## State ownership

- **Reads:** `simulation/WORLD_STATE.json`, `simulation/SETTINGS.json`, `simulation/events/ACTIVE_CHAINS.json`, `simulation/countries/*.json`.
- **Writes:** `WORLD_STATE.json` (`current_date`, `tick_day`, `paused`, `time_speed`, `scheduled_deadlines`), triggers commits to `timeline/CHRONICLE.md` and `memory/SESSION_RESUME.md`.
- **Epistemic layer:** Coordinates all 5 layers during tick resolution; presents only Layer 5 (player knowledge) in the daily briefing.

## Workflow

1. **Plan the interval deterministically.** Run:
   ```bash
   python3 scripts/tick_planner.py plan simulation --days <N> --json
   ```
   (or `--to-date YYYY-MM-DD`; path is relative to this skill folder). Inspect `paused`, `stopped_early`, `interrupt_event`, `cadence`, and `chunks`.
2. **Respect pause and interrupts.**
   - If `paused == true`, do not advance time until the user runs `resume` or explicitly confirms unpausing.
   - If `stopped_early == true` (e.g., an election day, budget vote, war declaration, or severity >= 3 crisis hits during a 30-day skip), stop on that exact date, resolve the intervening chunks up to it, and hand control to the player.
3. **Execute the 10-step tick pipeline per chunk** (detailed in [`references/tick-pipeline.md`](references/tick-pipeline.md)):
   1. Resolve scheduled events and deadlines due in this chunk.
   2. Process autonomous actor decisions (`sim-autonomous-actors`).
   3. Resolve domestic developments (`domestic-politics`, `law-institutions`, `elections-campaigns`, regional/lobbying engines as triggered).
   4. Process international developments (`world-global-affairs`, `diplomacy-negotiations`, `international-organisations`, `trade-development`).
   5. Update military, economic, and social conditions (`war-military`, `economy-finance`, `society-public-opinion`, energy/tech/policing/labour as triggered).
   6. Resolve active crises and ongoing event chains (`crisis-events`, `intelligence-espionage`).
   7. Generate relevant media coverage (`media-information`).
   8. Update character circumstances and relationships (`character-personal-life`).
   9. Run continuity, consistency, and anti-slop checks (`sim-consistency-qa` + `sim-anti-slop`).
   10. Apply date advance atomically (`tick_planner.py advance`), commit updated state via `sim-state-persistence`, and append concise chronological records to `timeline/CHRONICLE.md`.
4. **Present a concise briefing.** Match `SETTINGS.json.briefing_verbosity` (`terse` | `standard` | `detailed`). Quiet days are allowed—never invent artificial drama just to fill a tick.

## Patterns

### Multi-day skip chunking (never fabricate retrospective summaries)

- **1–7 days:** Process day by day; stop immediately on player-facing interrupts or urgent messages.
- **8–30 days:** Check deadlines every day; resolve macro/actor/media updates in 7-day chunks; stop early on elections, major crises, or direct player summons.
- **>30 days:** Process in 30-day macro/political checkpoints with exact intermediate deadline stops; log each checkpoint concisely in `CHRONICLE.md` rather than spawning dozens of redundant daily files.

### Causality rule

Every consequential state shift created during a tick must record its `caused_by_event_id` (or `origin: "autonomous_actor"` / `"stochastic"`) so downstream engines (markets, approval, media, diplomacy) react to actual prior-step changes rather than disconnected headlines.

## Check it

1. Run `python3 scripts/tick_planner.py plan simulation --days 1 --json` to verify clean date math before applying.
2. After applying `advance`, run `python3 skills/runtime/sim-consistency-qa/scripts/check_sim_state.py simulation --strict` and confirm `0` errors (especially `tick_day == (current_date - start_date).days` and zero future-dated realized events).

## Gotchas

- **Forcing every engine to fire every day** → produces exhausting crisis fatigue and melodramatic slop; only activate domain engines with scheduled deadlines, active chains, actor initiatives, or causal spillover.
- **Skipping 90 days in one paragraph** → hides elections, central bank decisions, and creeping crises; always run `tick_planner.py` to process intervening chunks and honor `interrupt_skip` stops.
- **Backwards date jumps** → `tick_planner.py` rejects `target <= current_date` by design; historical rewrites belong strictly to `sim-cheats-sandbox`.
- **Advancing while paused** → always respect `paused: true` during multi-turn conversations or summits so dialogue doesn't accidentally eat calendar days.

## Resources

- Read [`references/tick-pipeline.md`](references/tick-pipeline.md) for the exact step-by-step engine invocation order, quiet-day thresholds, and multi-day archive compaction rules.
- Run `python3 scripts/tick_planner.py --help` before planning or advancing simulation dates.

## Related skills

- `sim-autonomous-actors`: Step 2 independent actor decision-making.
- `sim-consistency-qa`: Step 9 invariant verification.
- `sim-anti-slop`: Step 9 prose/name/headline audit.
- `sim-state-persistence`: Step 10 atomic commit and automatic tick backup.
- `history-timeline`: Chronological chronicle formatting and divergence tagging.

## Version notes

Last verified 2026-12-19.

- `tick_planner.py` uses Python 3.10+ `datetime.date` (exact leap-year handling) and schema `v1`.
