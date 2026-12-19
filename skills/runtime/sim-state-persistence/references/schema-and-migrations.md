# Schema Layout, Migrations & Chat-Only Persistence

## Contents

- [Authoritative file map](#authoritative-file-map)
- [Schema migration rules](#schema-migration-rules)
- [Recovery from corrupted files](#recovery-from-corrupted-files)
- [Chat-only portable fallback](#chat-only-portable-fallback)

## Authoritative file map

| Path | Authoritative For | Mutated By |
|---|---|---|
| `WORLD_STATE.json` | Date, tick, country summaries, bilateral relations, conflicts, deadlines, divergence log | `sim-time-tick`, all core engines |
| `SETTINGS.json` | Difficulty, realism, verbosity, cheat mode, anti-slop level | `sim-session-setup`, `sim-state-persistence`, `sim-cheats-sandbox` |
| `CHARACTER.md` + `characters/*.json` | Player and NPC dossiers, locations, roles, finances, voice, memory | `character-personal-life`, `domestic-politics` |
| `countries/*.json` | Detailed per-country constitution, cabinet, legislature, economy, military, society, regions | `domestic-politics`, `economy-finance`, `elections-campaigns`, `war-military`, `society-public-opinion`, `federal-regional-politics` |
| `organisations/*.json` & `political_parties/*.json` | Autonomous actors, goals, resources, initiatives | `sim-autonomous-actors`, `domestic-politics`, expansion engines |
| `media/MEDIA_ECOSYSTEM.json` | Outlets, platforms, active stories, public narratives | `media-information` |
| `intelligence/KNOWLEDGE_LAYERS.json` | Five epistemic layers (`facts`, `actor_knowledge`, `player_known_ids`, `player_beliefs`) | `sim-autonomous-actors`, `intelligence-espionage`, `media-information` |
| `events/ACTIVE_CHAINS.json` | Active causal crises and event chains | `crisis-events`, `sim-time-tick` |
| `relationships/GRAPH.json` | Directed trust/hostility/leverage edges | `character-personal-life`, `diplomacy-negotiations` |
| `timeline/CHRONICLE.md` | Immutable chronological history | `history-timeline`, `sim-time-tick` |
| `cheats/AUDIT_LOG.json` | Separate cheat audit ledger and rollback diffs | `sim-cheats-sandbox` |
| `logs/VALIDATION_LOG.md` | State QA and anti-slop pass/fail records | `sim-consistency-qa`, `sim-anti-slop` |
| `research/SOURCES.json` | Verified real-world citations, snapshot dates, uncertainties | `sim-research-grounding` |
| `memory/SESSION_RESUME.md` | Cold-start summary reconstructed from canonical disk state | `sim-state-persistence` |

## Schema migration rules

1. Every JSON file carries integer `"schema_version"` from Day 1.
2. Newer versions (`file.schema_version > CURRENT_SCHEMA_VERSION`) are refused cleanly with an error—never half-loaded.
3. Older versions run sequential pure migration functions (`0 -> 1`, `1 -> 2`, ...) and write back atomically.
4. Additive changes provide deterministic defaults; renames preserve old keys until mapped; destructive drops require a backup snapshot first.

## Recovery from corrupted files

If `WORLD_STATE.json` (or any domain JSON) is truncated or malformed:
1. Run `sim_store.py load-json <path>`—it automatically checks `<path>.bak`.
2. If `.bak` recovers valid data, write it back atomically to `<path>`, log the recovery in `logs/VALIDATION_LOG.md`, and run `check_sim_state.py`.
3. If both primary and `.bak` are unreadable, inspect `sim_store.py list-backups simulation` and restore the latest validated slot after telling the user which ticks will be replayed.

## Chat-only portable fallback

When running in a chat interface without disk access:
- Maintain a compact `STATE_SNAPSHOT` JSON block in conversation memory updated at the end of each major turn.
- On `save`, output a single fenced `json` block containing `WORLD_STATE`, `CHARACTER`, `SETTINGS`, and `ACTIVE_CHAINS` so the user can paste it into a future chat to resume.
- Never write "Saved to `simulation/WORLD_STATE.json`" when no write tool ran.
