---
name: character-personal-life
description: >
  Manages player and NPC interpersonal relationships, family ties, friends, mentors, rivals,
  enemies, personal reputation, private finances, non-medical stress and obligations, career
  progression, persistent NPC memory, and grounded voice continuity in direct scenes. Use
  for "profile", "relationships", "journal", "meet", "call", "message", "attend", "travel to",
  or Step 8 of daily ticks. Not for institutional actor agendas and knowledge partitioning
  (sim-autonomous-actors), treaty summits (diplomacy-negotiations), illicit bribery networks
  (corruption-lobbying-patronage), or prose cliché audits (sim-anti-slop).
---

# Character & Personal Life Engine

Anchors the grand political simulation in real human beings. Tracks the player character and recurring NPCs as individuals with private finances, family obligations, ambitions, grudges, persistent memory, distinct speech patterns, and earned career trajectories—ensuring private conversations and personal costs carry weight alongside statecraft.

## When to use

- Running `profile`, `relationships`, `journal`, `meet [person]`, `call [person]`, `message [person]`, `attend [event]`, or `travel to [location]`.
- Step 8 of every daily tick (`sim-time-tick`): updating personal schedules, household/career obligations, `stress_load`, reputation drift, and relationship decay or maintenance.
- Resolving direct private dialogue scenes with family members, aides, journalists, party mentors, rivals, donors, or personal confidants.
- Managing career progression from ordinary citizen, activist, journalist, or junior official upward (or downward after resignation, defeat, or dismissal).

**When not to use:** Autonomous institutional agendas and macro knowledge isolation (`sim-autonomous-actors`), official interstate treaty summits (`diplomacy-negotiations`), illicit kickbacks and oligarchic patronage webs (`corruption-lobbying-patronage`), or prose/name anti-cliché screening (`sim-anti-slop`).

## State ownership

- **Reads:** `simulation/WORLD_STATE.json`, `simulation/CHARACTER.md`, `simulation/characters/*.json`, `simulation/relationships/GRAPH.json`, `simulation/intelligence/KNOWLEDGE_LAYERS.json`, `simulation/events/ACTIVE_CHAINS.json`.
- **Writes:** `CHARACTER.md`, `characters/<id>.json` (`current_location`, `role`, `reputation`, `finances`, `personal_circumstances`, `memory_log`, `voice_profile`, `alive`, `death_date`), `relationships/GRAPH.json` (`edges[]`), `documents/` (personal letters, private notes, journal entries).
- **Epistemic layer:** Private conversations, confidences, and personal dilemmas stay in Layer 3 (`actor_knowledge`) and Layer 5 (`player_known_ids`, `player_beliefs`) unless witnessed, recorded, or leaked into Layer 4 (`media-information`); formal appointments or public speeches enter Layer 2.

## Workflow

1. **Verify physical and epistemic preconditions.** Before starting a `meet`, `call`, `message`, or `attend` scene, check:
   - **Location & travel:** Read `current_location` for both characters. Face-to-face meetings require physical co-location or explicit travel time (`travel to [location]`) plus travel expense if self-funded.
   - **Access & clearance:** Can this player actually get on the NPC's calendar? An ordinary citizen (`clearance_level: "public"`) cannot casually walk into the Prime Minister's study without an intermediary, public event, or earned credentials.
   - **Knowledge ceiling:** Load *only* the NPC's Layer 2 public facts and Layer 3 `actor_knowledge[npc_id]`. Never let an NPC mention secrets they have not learned.
2. **Load character dossier and directed relationship edges.** Read `characters/<npc_id>.json` (`personality`, `voice_profile`, `memory_log`, `personal_circumstances`) and both directed edges in `relationships/GRAPH.json` (`player → npc` and `npc → player`).
3. **Conduct the scene in grounded voice.** Render the interaction using the NPC's specific `register`, `cadence`, and `verbal_habits` (see [`references/relationships-and-voice.md`](references/relationships-and-voice.md)). NPCs pursue their own goals, hedge when distrustful, interrupt, check their watch, or push back when pressed—never act as passive exposition clerks.
4. **Update relationship graph, memory, and personal state.**
   - Adjust directed `trust`, `respect`, `hostility`, and `leverage_held` based on what was promised, delivered, revealed, or betrayed.
   - Append a concise, opinionated entry `{date, event_id, impression}` to the NPC's `memory_log` for any meaningful conversation, favor, or slight.
   - Update `finances`, `reputation`, `role`, and `personal_circumstances` (`obligations`, `stress_load`) as concrete consequences materialize.
5. **Run anti-slop and consistency checks.** Pass new NPC names and dialogue through `sim-anti-slop` and verify character schemas and `CHARACTER.md` parity via `sim-consistency-qa`.

## Patterns

### Asymmetric directed relationship edges

Store relationships in `relationships/GRAPH.json` as **directed** edges (`from_id` → `to_id`) because perception is rarely symmetrical:

```json
{
  "from_id": "char_treasury_sec",
  "to_id": "char_player",
  "relation_type": "political_rival",
  "trust": -22,
  "respect": 40,
  "hostility": 35,
  "leverage_held": ["knows_about_2024_committee_walkout"],
  "last_interaction_date": "2026-04-14"
}
```

- **Asymmetry creates drama:** A mentor may trust the player at `+65` while the player quietly plans a challenge, or an aide may admire the player's policy instincts (`respect: +55`) while fearing their temper (`trust: -10`).
- **Trust builds slowly and breaks fast:** Fulfilling a risky commitment adds `+4` to `+10` trust; leaking a private confidence or breaking a sworn promise drops trust by `-20` to `-45` and creates a lasting `memory_log` scar.

### Non-medical stress load & personal friction (`0–100`)

Track ordinary human strain—long hours, travel exhaustion, relentless press scrutiny, unpaid debts, neglected family commitments—without melodramatic tropes or clinical diagnosis:

- **`0–34` (Steady):** Normal focus, reliable preparation, intact domestic routine.
- **`35–64` (Stretched):** Tight calendar; skipping family or constituency commitments starts cooling personal relationships and creates minor prep slips in hearings or interviews.
- **`65–84` (Overextended):** Short temper in unscripted media exchanges, missed warnings from junior staff, growing friction with spouse/family, higher error risk under simultaneous crises.
- **`85–100` (Exhausted):** Must drop secondary commitments or delegate; visible fatigue draws quiet press commentary (`media-information`) and emboldens rivals eyeing the character's post.

### Earned career progression

Every jump in `role.category` (`citizen` → `activist`/`journalist`/`party_member` → `civil_servant`/`politician`/`diplomat` → `head_of_government`/`head_of_state`) requires concrete institutional steps: joining a local branch, building name recognition (`reputation.public_recognition`), securing nomination or appointment, surviving vetting, and updating `role.clearance_level` only after formal swearing-in or credentialing.

Consult [`references/relationships-and-voice.md`](references/relationships-and-voice.md) for channel leak risk, relationship calibration tables, finance/debt mechanics, and concrete voice-profile construction.

## Check it

1. Run `python3 skills/runtime/sim-consistency-qa/scripts/check_sim_state.py simulation --strict` after editing any character JSON to verify unique IDs, valid `birth_date <= current_date`, `death_date` on deceased characters, and no dead character holding active office.
2. Confirm `CHARACTER.md` matches `characters/<player_character_id>.json` (`current_location`, `role`, `finances`, `clearance_level`).
3. Confirm every newly referenced NPC has a distinct `voice_profile` (`register`, `cadence`, `verbal_habits`) and passed `sim-anti-slop` naming/dialogue checks.
4. Verify no character in a private scene acted on knowledge absent from Layer 2 public facts or their own Layer 3 `actor_knowledge`.

## Gotchas

- **Instant access for low-status players** → a student activist or junior backbencher cannot summon the Foreign Minister for coffee on two hours' notice; require intermediaries, town halls, letters, or earned prominence.
- **Goldfish NPC memory** → an aide humiliated in public or a spouse stood up three anniversaries in a row must remember it weeks later via `memory_log` and shifted `GRAPH.json` edges, not reset to friendly defaults.
- **Identical politician dialogue** → without consulting `voice_profile`, every NPC drifts into smooth, balanced, paragraph-length speeches; differentiate clipped bureaucrats, guarded diplomats, blunt union stewards, and weary family members.
- **Teleporting across continents** → always check `current_location` and apply flight/rail transit hours and jet lag before allowing face-to-face meetings in another city.
- **Cost-free personal life** → legal fees, campaign deposits, maintaining two residences, or losing a salary after resignation must actually deduct from `finances.liquid_assets` or add to `finances.debts`.

## Resources

- Read [`references/relationships-and-voice.md`](references/relationships-and-voice.md) for the directed relationship delta rubric, communication channel security matrix, career-gate checklist, and NPC voice authoring guide.

## Related skills

- `sim-autonomous-actors`: institutional goals, actor initiatives, and strict Layer 3 knowledge isolation.
- `sim-anti-slop`: bans cliché NPC names, flat dialogue tics, and melodramatic prose habits.
- `domestic-politics`: cabinet appointments, parliamentary whips, party leadership bids, and resignations.
- `corruption-lobbying-patronage`: illicit favors, undisclosed donor money, kompromat, and patronage obligations.
- `media-information`: leaked private conversations, profile interviews, and personal scandals hitting press.

## Version notes

Last verified 2026-12-19.

- Targets `schemas/character_state.schema.json` (`v1`) and `simulation/relationships/GRAPH.json` (`v1`).
