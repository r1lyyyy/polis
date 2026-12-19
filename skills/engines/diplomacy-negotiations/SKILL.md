---
name: diplomacy-negotiations
description: >
  Simulates bilateral and multilateral negotiations, summit choreography, foreign leader
  personas, BATNA and red lines, confidential backchannels, diplomatic cables, treaties,
  domestic ratification hurdles, and trust/hostility/leverage dynamics. Use for "diplomacy",
  foreign leader calls/meetings, summits, ceasefires, or treaty bargaining. Not for broad
  geopolitical backdrop (world-global-affairs), UNSC/IMF/EU/NATO voting rules
  (international-organisations), or trade tariff modeling (trade-development).
---

# Diplomacy & Negotiations Engine

Models active statecraft as two-level strategic bargaining among self-interested leaders constrained by their own domestic politics, private BATNAs, and reputational memory. Governs bilateral and multilateral talks, summit preparation, ambassadorial signaling, confidential backchannels, treaty drafting, ratification gauntlets, and calibrated trust/hostility/leverage shifts.

## When to use

- Running `diplomacy` status reviews, inspecting treaties, active negotiation tracks, and bilateral `trust`/`hostility` scores.
- Executing `meet`, `call`, `message`, or formal diplomatic proposals with foreign heads of state, foreign ministers, ambassadors, or special envoys.
- Step 4 of every daily tick (`sim-time-tick`) when summits, peace talks, trade rounds, backchannels, or treaty ratifications are underway.
- Drafting bilateral/multilateral agreements, communiqués, démarches, prisoner swaps, or confidential Track-II understandings.

**When not to use:** Indirect foreign domestic politics and macro geopolitical shocks (`world-global-affairs`), formal UNSC/IMF/EU/NATO/WTO institutional votes (`international-organisations`), tariff/supply-chain/FDI economic math (`trade-development`), covert intelligence operations (`intelligence-espionage`), or frontline combat (`war-military`).

## State ownership

- **Reads:** `simulation/WORLD_STATE.json` (`bilateral_relations`, `countries`, `active_conflicts`, `scheduled_deadlines`), `simulation/diplomacy/*.json`, `simulation/countries/*.json`, `simulation/characters/*.json`, `simulation/relationships/GRAPH.json`, `simulation/intelligence/KNOWLEDGE_LAYERS.json`.
- **Writes:** `WORLD_STATE.json` (`bilateral_relations` — `trust`, `hostility`, `status`, `treaties`; `scheduled_deadlines` for summit dates, ratification votes, review clauses), `diplomacy/<track_or_treaty_id>.json`, `relationships/GRAPH.json` (leader-to-leader `trust`, `hostility`, `leverage`), `intelligence/KNOWLEDGE_LAYERS.json` (private BATNAs, fallback offers, backchannel records in Layer 3), `documents/` (diplomatic cables, draft/signed treaties, joint communiqués), `timeline/CHRONICLE.md`.
- **Epistemic layer:** Official communiqués, signed public treaties, and ambassadorial expulsions enter Layer 2; each delegation's true reservation point (BATNA), red lines, internal cabinet split, and confidential backchannels stay strictly in Layer 3 (`actor_knowledge`) until conceded, verified by intel, or leaked.

## Workflow

1. **Assemble the negotiation brief and enforce strict information isolation.** Load `bilateral_relations`, leader dossiers (`characters/`), both nations' domestic constraints (`countries/`), and `relationships/GRAPH.json`. Before opening talks, define the foreign delegation's private Layer 3 dossier: core priorities, non-negotiable red lines, BATNA, and domestic ratification ceiling. For major summits, optionally invoke an isolated subagent (`sim-autonomous-actors`) fed *only* the foreign delegation's Layer 2 + Layer 3 facts.
2. **Apply realistic summit choreography and channel mechanics.** Match channel to stakes: ambassadorial démarche (warning/protest), working-level sherpa drafting (technical clauses), ministerial round (bridging gaps), leader summit (final political trade-offs and optics), or confidential backchannel (high-risk deniable exploration). Complex treaties cannot be finalized in a single cold phone call without drafting rounds.
3. **Resolve bargaining through Two-Level Game dynamics.** Evaluate proposals against *both* the opposing leader's international leverage and domestic survival (parliamentary majority, nationalist press, military/oligarch veto players, approaching elections). Require genuine trade-offs, issue linkage, verification terms, or changed BATNA to close a deal inside the Zone of Possible Agreement (ZOPA); if demands cross red lines, the counterparty counters, stalls, leaks to test public reaction, or walks out (see [`references/negotiation-and-treaties.md`](references/negotiation-and-treaties.md)).
4. **Route signed deals through ratification and verification.** Signing an accord moves it to `pending_ratification`, *not* `in_force`, unless the constitution permits pure executive agreements (`law-institutions`). Register parliamentary/senate ratification votes on both sides in `WORLD_STATE.json.scheduled_deadlines` (`domestic-politics`), and specify verification and snapback mechanisms.
5. **Update relations, save documents, and present under Layer 5 filtering.** Sync `WORLD_STATE.json.bilateral_relations`, `diplomacy/*.json`, and `relationships/GRAPH.json`; store cables or treaties in `documents/`; present outputs as diplomatic cable, verbatim summit transcript, joint communiqué, or private envoy read-out without revealing the opponent's hidden fallback position.

## Patterns

### Two-Level Game & ZOPA evaluation

Every diplomatic round checks four concrete constraints before a foreign counterparty concedes:
- **BATNA (Best Alternative):** What happens if talks fail? A counterparty with alternative energy buyers, rich creditors, or battlefield momentum has a strong BATNA and concedes little.
- **Domestic Win-Set:** Can the foreign leader survive ratifying this deal at home? Leaders facing imminent elections or hawkish coalitions have narrow win-sets and need visible face-saving concessions.
- **Issue Linkage:** Deadlocked single-issue talks can unlock by linking side payments (debt relief, visa waivers, tariff quotas, security assurances, prisoner releases).
- **Credibility & Verification:** Low-`trust` rivals (`trust < 0`) reject "trust-me" pledges and demand phased compliance, third-party verification, escrow, or automatic snapback penalties.

### Canonical track & treaty record (`diplomacy/<id>.json`)

```json
{
  "id": "tr_maritime_transit_2027",
  "title": "Strait Transit and Customs Protocol",
  "channel": "bilateral_formal",
  "parties": ["country_a", "country_b"],
  "stage": "pending_ratification",
  "secret_protocol": false,
  "verification_clause": "joint_maritime_commission_quarterly",
  "ratification_status": {"country_a": "pending", "country_b": "ratified"},
  "expiry_or_review_date": "2032-06-01"
}
```

### Trust, hostility, and leverage separation

Never collapse diplomacy into a single friendliness bar:
- **`trust` (`-100` to `+100`):** Reliability of word. Decays steeply (`-20` to `-40`) on treaty breaches, surprise walkouts, or leaked backchannels (plus `-5` to `-15` reputation penalty with observing third states); rebuilds slowly (`+3` to `+8`) via kept commitments.
- **`hostility` (`0` to `100`):** Active geopolitical/ideological antagonism. Two rivals can hold `hostility: 72` while maintaining pragmatic backchannel `trust: +10` on crisis deconfliction.
- **`leverage` (tracked per edge in `relationships/GRAPH.json`):** Asymmetric dependency (energy, credit, security umbrella, chokepoints, escalation dominance). High leverage extracts concessions without raising `trust`—and often breeds resentment (`hostility +5` to `+15`) once pressure eases.

### Confidential backchannel hazard

Backchannels require an explicit intermediary (neutral third state, trusted envoy, intelligence liaison) and a tiny cleared list in `KNOWLEDGE_LAYERS.json`. If discovered by excluded foreign ministries, opposition hawks, or hostile SIGINT (`intelligence-espionage`), exposure triggers immediate `political_scandal` or `diplomatic_crisis` backlash and collapses negotiating cover.

### Diplomatic presentation & cable discipline

Match narration format strictly to the active channel and Layer 5 visibility:
- **Embassy Cable / Readout:** `FROM: EMBASSY [CAPITAL] // TO: FOREIGN MINISTRY // CLASSIFICATION` covering observed tone, concrete counter-offers, domestic press signals in the host capital, and ambassadorial assessment (which can misread hidden Layer 3 motives).
- **Summit Room Dialogue:** Render foreign principals in distinct voice anchored to their persona (`characters/*.json`)—interruptions, protocol friction, interpreter pauses, and explicit domestic red-line references.
- **Joint Communiqué / Démarche:** Use calibrated diplomatic phrasing (`warm and constructive` vs `frank and candid`) so the player reads real signaling between the lines.

## Check it

1. Run `python3 skills/runtime/sim-consistency-qa/scripts/check_sim_state.py simulation --strict` to confirm zero duplicate or self-referencing `bilateral_relations` entries and valid `scheduled_deadlines`.
2. Verify any formal treaty requiring legislative approval is set to `pending_ratification` with ratification dates in `WORLD_STATE.json.scheduled_deadlines`, rather than taking immediate effect on signature.
3. Confirm the foreign delegation acted consistently with its own Layer 3 knowledge, domestic political constraints, and BATNA—never handing over unreciprocated concessions after one flattering speech.
4. Confirm any private backchannel or secret protocol stays `publicly_known: false` in `KNOWLEDGE_LAYERS.json` unless explicitly disclosed or leaked.

## Gotchas

- **Rollover foreign leaders** → having a rival head of state fold immediately because the player sounded persuasive; enforce BATNA, domestic hawk constraints, and reciprocal trade-offs.
- **Signature equals law** → treating a leader's summit handshake as binding entry into force while skipping senate/parliament ratification, constitutional review (`law-institutions`), and implementation lag.
- **Omniscient bargaining table** → narrating the foreign delegation's exact bottom line directly to the player; keep their reservation point in Layer 3 unless obtained through `intelligence-espionage` or deduced from bargaining moves.
- **Single-axis relationship math** → raising `trust` just because a weaker state capitulated under coercive sanctions; coercion uses `leverage` and usually raises long-term `hostility`.
- **Risk-free secret backchannels** → running covert concessions behind a cabinet's and press's back with zero leak or domestic betrayal risk; always track compartment size and exposure hazards.

## Resources

- Read [`references/negotiation-and-treaties.md`](references/negotiation-and-treaties.md) for Two-Level Game rules, five foreign-leader bargaining personas, diplomatic communiqué code phrases, backchannel protocols, treaty ratification lifecycles, and trust/hostility calibration tables.

## Related skills

- `world-global-affairs`: maintains baseline foreign country states, alliances, and indirect global shocks.
- `international-organisations`: handles formal UNSC, EU, NATO, IMF, WTO, and regional-bloc proceedings.
- `law-institutions`: governs treaty ratification procedures, monist/dualist incorporation, and breach legality.
- `trade-development`: calculates concrete tariff, quota, embargo, aid, and supply-chain trade-offs.
- `war-military`: ties battlefield momentum to ceasefire and armistice leverage.
- `intelligence-espionage`: collects foreign fallback positions and models backchannel leaks or espionage expulsions.
- `sim-autonomous-actors`: enforces isolated foreign-delegation deliberation for major summits.

## Version notes

Last verified 2026-12-19.

- Targets `schemas/world_state.schema.json` and `schemas/actor_state.schema.json` (`v1`).
