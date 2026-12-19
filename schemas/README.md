# Simulation State Schemas

Every persistent JSON file in a live `simulation/` campaign directory conforms to a versioned schema (`schema_version: 1`) defined here. All engines read and mutate state against these contracts, and `skills/runtime/sim-consistency-qa/scripts/check_sim_state.py` validates live saves against their invariants.

| Schema | Target File(s) | Purpose |
|---|---|---|
| [`world_state.schema.json`](world_state.schema.json) | `simulation/WORLD_STATE.json` | Single authoritative master world state, date, tick, country index, deadlines |
| [`country_state.schema.json`](country_state.schema.json) | `simulation/countries/<id>.json` | Full per-country regime, legislature, cabinet, economy, military, regions, unrest |
| [`character_state.schema.json`](character_state.schema.json) | `simulation/characters/<id>.json` | Player or NPC dossier: bio, role, traits, voice, finances, location, memory |
| [`actor_state.schema.json`](actor_state.schema.json) | `simulation/organisations/<id>.json`, `simulation/political_parties/<id>.json` | Autonomous institutional/party/corporate/union/NGO actors |
| [`media_ecosystem.schema.json`](media_ecosystem.schema.json) | `simulation/media/MEDIA_ECOSYSTEM.json` | Media outlets, journalists, social platforms, narratives, truth vs reporting |
| [`event_chain.schema.json`](event_chain.schema.json) | `simulation/events/ACTIVE_CHAINS.json` | Active causal event chains, prerequisites, escalation stages, deadlines |
| [`knowledge_layers.schema.json`](knowledge_layers.schema.json) | `simulation/intelligence/KNOWLEDGE_LAYERS.json` | Five-layer epistemic separation (truth, public, actor private, media, player) |
| [`settings.schema.json`](settings.schema.json) | `simulation/SETTINGS.json` | Difficulty, realism, presentation verbosity, cheat mode, host capabilities |
| [`cheat_audit.schema.json`](cheat_audit.schema.json) | `simulation/cheats/AUDIT_LOG.json` | Append-only cheat ledger with pre-mutation snapshots for rollback |
| [`research_sources.schema.json`](research_sources.schema.json) | `simulation/research/SOURCES.json` | Verified real-world sources, snapshot dates, confidence, and divergence log |
