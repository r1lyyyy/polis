# Live Simulation Directory (`simulation/`)

This directory is the single source of truth for an active Polis political roleplaying campaign.
Do not rely on chat history alone: at the start of every session, inspect `WORLD_STATE.json`, `CHARACTER.md`, `SETTINGS.json`, and `memory/SESSION_RESUME.md` to reconstruct authoritative state.

## Layout

- `WORLD_STATE.json` — Master world state (date, tick counter, country summaries, relations, conflicts, deadlines)
- `CHARACTER.md` — Active player character sheet & personal status
- `SETTINGS.json` — Difficulty, realism, verbosity, cheat permissions, anti-slop enforcement
- `SIMULATION_RULES.md` — Campaign constitutional rules, house rules, and realism boundaries
- `COMMANDS.md` — Quick player command reference
- `timeline/CHRONICLE.md` — Immutable chronological log (tagged `historical_baseline` vs `divergent_sim`)
- `countries/`, `characters/`, `organisations/`, `political_parties/` — Detailed entity files keyed by stable ID
- `media/MEDIA_ECOSYSTEM.json` — Outlets, journalists, platforms, active stories, public narratives
- `military/`, `economy/`, `diplomacy/` — Domain ledgers, force tables, budgets, treaties
- `intelligence/KNOWLEDGE_LAYERS.json` — Five-layer epistemic separation (objective truth vs player knowledge)
- `events/ACTIVE_CHAINS.json` — Active crisis and causal event chains
- `relationships/GRAPH.json` — Directed actor/character trust, hostility, and leverage edges
- `documents/` — Statutes, cables, leaked memos, court rulings, speeches, manifestos
- `memory/SESSION_RESUME.md` — Fast cold-start state summary refreshed on every commit
- `cheats/AUDIT_LOG.json` — Append-only cheat ledger with pre-mutation rollback snapshots
- `logs/VALIDATION_LOG.md` — Audit trail from `check_sim_state.py` and `check_slop.py`
- `research/SOURCES.json` — Baseline factual sources, dates, confidence levels, and known uncertainties
