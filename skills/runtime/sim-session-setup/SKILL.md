---
name: sim-session-setup
description: >
  Bootstraps a new Polis political roleplaying campaign or resumes an existing one:
  guides character creation, real or fictional country selection, historical/present/future
  start date, starting position, difficulty, realism, and cheat permissions, then
  initializes simulation/ state and launches day 1 immediately. Use for "new game",
  character creation, scenario setup, or starting a campaign. Not for ongoing daily ticks
  (sim-time-tick) or save/backup recovery (sim-state-persistence).
---

# Session Setup & Character Creation

Take a user from zero to an active, grounded Day 1 political simulation immediately after character creation—with authoritative state initialized on disk (or a portable state block in chat-only mode).

## When to use

- Starting a brand-new campaign or scenario.
- Creating the player character, selecting any real-world or supported fictional country, choosing a historical, contemporary, or future date, and setting starting position and realism rules.
- Launching immediately into Day 1 once setup choices are complete.

**When not to use:** Advancing time after setup (`sim-time-tick`), saving/loading/migrating slots (`sim-state-persistence`), or performing deep historical source verification alone (`sim-research-grounding`).

## State ownership

- **Reads:** `templates/simulation/*`, `research/baselines/*` (when matching a preset), existing `simulation/WORLD_STATE.json` (to prevent accidental overwrite).
- **Writes:** Initializes `simulation/WORLD_STATE.json`, `simulation/CHARACTER.md`, `simulation/characters/char_player.json`, `simulation/SETTINGS.json`, `simulation/countries/<focus>.json`, `simulation/media/MEDIA_ECOSYSTEM.json`, `simulation/intelligence/KNOWLEDGE_LAYERS.json`, `simulation/timeline/CHRONICLE.md`, `simulation/memory/SESSION_RESUME.md`, and `simulation/research/SOURCES.json`.
- **Epistemic layer:** Seeds Layer 1 (objective world baseline), Layer 2 (public record as of `start_date`), Layer 3 (initial actor secrets), Layer 4 (outlet slate), and Layer 5 (what the player knows given their starting role and clearance).

## Workflow

1. **Check for existing campaign.** Inspect `simulation/WORLD_STATE.json`. If a campaign already exists, ask whether to resume, archive to a backup slot via `sim-state-persistence`, or overwrite.
2. **Collect character & scenario inputs efficiently.** Gather the required setup parameters in one clean conversational intake (use defaults only if the user says "surprise me" or omits optional preferences):
   - **Character:** Name, age/birth date, nationality, background, occupation, political beliefs/ideology, personality, ambitions, strengths, weaknesses, and personal history.
   - **Country & Date:** Any real-world country or supported fictional baseline (e.g. Republic of Montalvo), plus exact `start_date` (`historical`, `contemporary`, or `future`).
   - **Starting Position:** Ordinary citizen, journalist, politician, party member, diplomat, military officer, businessperson, activist, civil servant, judge, monarch, head of government, or head of state.
   - **Scenario Rules:** Difficulty (`story` | `standard` | `hard` | `ironman`), realism (`strict_historical` | `grounded_realistic` | `dramatic_accelerated` | `sandbox`), cheat mode (`disabled` | `enabled_notified` | `unrestricted`), briefing verbosity, and any custom starting twists.
3. **Ground the world before Day 1.**
   - For real countries and historical/contemporary dates, open `sim-research-grounding` to verify leadership, legislature seats, constitution, macroeconomy, media outlets, and regional tensions as of `start_date`.
   - For future dates, make all post-present baseline assumptions explicit in `research/SOURCES.json` (`confidence: "projection"`).
   - For invented NPCs, parties, or outlets, screen every name through `sim-anti-slop` before committing.
4. **Initialize persistent state.** Run `sim_store.py init` (or copy `templates/simulation/`), populate canonical JSON files and `CHARACTER.md`, and seed at least 3–5 autonomous actors with independent short- and long-term agendas unrelated to the player.
5. **Validate and begin Day 1 immediately.** Run `check_sim_state.py` on `simulation/`, then open directly into Day 1 in the presentation style fitting the player's starting position (e.g. a Cabinet morning red box for a PM, an editor's assignment desk for a journalist, a commuter news feed for a citizen).

## Patterns

### Role-calibrated Day 1 clearance and opening

| Starting Role | Default `clearance_level` | Appropriate Day 1 Opening |
|---|---|---|
| `citizen` / `activist` | `public` | Local headlines, household/workplace realities, grassroots meeting or civic spark |
| `journalist` | `public` | Newsroom morning conference, tip-line lead, editor deadline |
| `politician` / `party_member` | `party_internal` | Constituency mailbag, whip memo, faction caucus friction |
| `diplomat` | `departmental` | Foreign ministry cable, bilateral dossier, embassy reception |
| `military_officer` | `departmental` / `cabinet` | Unit readiness log, staff sitrep, rules-of-engagement memo |
| `head_of_government` / `head_of_state` | `top_secret` | Morning cabinet red box, Treasury note, intelligence digest, press summary |

Consult [`references/character-creation.md`](references/character-creation.md) for the full starting-position capability table and scenario condition presets.

## Check it

1. Run `python3 skills/runtime/sim-consistency-qa/scripts/check_sim_state.py simulation --strict` and confirm exit code `0`.
2. Confirm `simulation/CHARACTER.md` matches `simulation/characters/char_player.json` and `WORLD_STATE.json.player_character_id`.
3. Confirm at least 3 autonomous actors have active goals independent of the player.

## Gotchas

- **Infinite setup interrogation** → asking 15 sequential questions stalls play; gather character, country, date, role, and rules in a single structured prompt and offer sensible defaults for anything left open.
- **Overwriting an existing save** → always check `simulation/WORLD_STATE.json` and trigger a backup via `sim-state-persistence` before initializing a new campaign in the same folder.
- **Center-of-the-universe syndrome** → Day 1 must already contain moving domestic, economic, and international developments that started before the player took control.
- **Present-day anachronisms in historical scenarios** → match institutions, currency, media technology (e.g. print/radio in 1929, no social media), and treaties to `start_date`.

## Resources

- Read [`references/character-creation.md`](references/character-creation.md) when mapping starting positions to realistic authority, income, access, and custom scenario modifiers.

## Related skills

- `sim-research-grounding`: factual baseline verification and provenance logging for real countries and dates.
- `sim-state-persistence`: atomic file creation, backup slots, and session recovery.
- `sim-anti-slop`: mandatory name and opening prose screening before Day 1 commit.
- `character-personal-life`: ongoing personal relationships, family, career, and finances after Day 1.

## Version notes

Last verified 2026-12-19.

- Targets simulation state schema `v1` and `templates/simulation/`.
