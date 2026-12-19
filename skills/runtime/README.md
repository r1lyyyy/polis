# Runtime Skills (`skills/runtime/`)

Eight core operational skills that run the Polis simulation loop, persist canonical state, enforce epistemic layers, validate consistency, eliminate AI slop, manage sandbox cheats, and ground real-world baselines.

| Skill | Responsibility |
|---|---|
| [`sim-session-setup`](sim-session-setup/SKILL.md) | Character creation, country/date/role selection, Day 1 initialization |
| [`sim-time-tick`](sim-time-tick/SKILL.md) | 10-step daily tick orchestrator, multi-day skip chunking, calendar deadlines (`scripts/tick_planner.py`) |
| [`sim-state-persistence`](sim-state-persistence/SKILL.md) | Atomic JSON writes, `.bak` recovery, named save slots, migrations (`scripts/sim_store.py`) |
| [`sim-autonomous-actors`](sim-autonomous-actors/SKILL.md) | Independent actor agendas, 5 epistemic layers, conditional subagent delegation |
| [`sim-consistency-qa`](sim-consistency-qa/SKILL.md) | Authoritative state invariant verification (`scripts/check_sim_state.py`) |
| [`sim-anti-slop`](sim-anti-slop/SKILL.md) | Mandatory creative & linguistic QA gate + researched banned databases (`scripts/check_slop.py`) |
| [`sim-cheats-sandbox`](sim-cheats-sandbox/SKILL.md) | Explicit cheat/sandbox controller, 3 modes, separate audit ledger & undo (`scripts/cheat_audit.py`) |
| [`sim-research-grounding`](sim-research-grounding/SKILL.md) | Historical & contemporary factual baselines, source provenance, uncertainty tracking |
