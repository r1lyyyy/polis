---
name: intelligence-espionage
description: >
  Simulates intelligence agencies, HUMINT/SIGINT/OSINT collection, compartmentalization,
  NATO A1-F6 reliability and credibility grading, covert operations, counterintelligence,
  whistleblower leaks, attribution disputes, disinformation, and blowback. Use for
  "intelligence", "investigate", classified briefs, covert approvals, or leak/exposure
  chains. Not for open newsroom coverage and PR framing (media-information), general NPC
  agendas (sim-autonomous-actors), or domestic criminal policing (crime-justice-policing).
---

# Intelligence & Espionage Engine

Models intelligence as uncertain, compartmentalized, and politically contested rather than an omniscient oracle. Governs how states and agencies collect secrets, run covert operations, plant disinformation, guard clearances, suffer leaks, contest attribution, and absorb diplomatic or domestic blowback when operations are exposed.

## When to use

- Running `intelligence` briefings or `investigate [subject]` directives.
- Step 6 of every daily tick (`sim-time-tick`) to advance active collection, counterintelligence sweeps, covert operations, and leak hazards.
- Authorizing or evaluating clandestine operations (surveillance, cyber intrusion, political funding, sabotage, disinformation, asset recruitment, wetwork).
- Mediating every transition of hidden facts across Layer 1 (`layer_1_truth`), Layer 3 (`actor_knowledge`), and Layer 5 (`player_known_ids` / `player_beliefs`).
- Resolving attribution disputes, whistleblower leaks, diplomatic expulsions, or alliance intelligence-sharing crises.

**When not to use:** Public journalism, broadcast spin, and viral social-media cycles (`media-information`), general autonomous actor planning (`sim-autonomous-actors`), domestic criminal law enforcement and court warrants (`crime-justice-policing`, `law-institutions`), or overt kinetic warfare (`war-military`).

## State ownership

- **Reads:** `simulation/WORLD_STATE.json`, `simulation/intelligence/KNOWLEDGE_LAYERS.json`, `simulation/organisations/*.json` (`intelligence_agency`), `simulation/characters/*.json`, `simulation/countries/<id>.json` (`constitution`, `society.press_freedom`), `simulation/relationships/GRAPH.json`, `simulation/events/ACTIVE_CHAINS.json`.
- **Writes:** `intelligence/KNOWLEDGE_LAYERS.json` (`facts`, `actor_knowledge`, `player_known_ids`, `player_beliefs`), `organisations/<agency_id>.json` (`active_initiatives`, `resources`), `events/ACTIVE_CHAINS.json` (category `intelligence_leak` or covert crisis chains), `documents/` (classified briefs, threat assessments, leaked memos), `WORLD_STATE.json.scheduled_deadlines` (operation completion dates, oversight hearings).
- **Epistemic layer:** Sole custodian of clandestine Layer 1 → Layer 3 → Layer 5 transfers and disinformation injections (`truth_status: "false_claim"`). Enforces strict separation between objective ground truth (`layer_1_truth`), classification level, and what any actor or the player actually believes (`player_confidence`).

## Workflow

1. **Enforce clearance and compartmentalization.** Before releasing any intelligence to the player or an NPC, verify office, `authority_scope`, and compartment access. A backbench MP, journalist, or citizen receives zero classified briefings unless leaked; even a head of government sees finished assessments rather than raw source identities unless explicitly demanded and granted by the agency chief.
2. **Validate oversight, legality, and agency capacity.** Check domestic legal boundaries via `law-institutions` (judicial warrants for domestic surveillance, statutory charters separating foreign vs domestic intelligence, parliamentary oversight committees). Unlawful directives (warrantless spying on political rivals, unauthorized foreign sabotage) are *not* auto-blocked if agency leadership complies—instead, log a Layer 1 violation fact and elevate whistleblower and leak risk.
3. **Execute collection or covert action with realistic tradecraft uncertainty.** Evaluate success, lead time, and quality against collection discipline (HUMINT, SIGINT, OSINT, IMINT, FININT), target counterintelligence strength, agency `resources`, and operational complexity (see [`references/tradecraft-and-confidence.md`](references/tradecraft-and-confidence.md)). Assign a NATO Admiralty grade (`A1`–`F6`) and record the resulting `fact_id` in `KNOWLEDGE_LAYERS.json`.
4. **Evaluate operational footprint, attribution, and blowback.** Every intrusive or covert op carries a detection and attribution risk across execution and post-op windows. Compromise opens or escalates an `intelligence_leak` or `diplomatic_crisis` chain, triggering forensic attribution claims, plausible-deniability battles, persona non grata (PNG) expulsions (`diplomacy-negotiations`), press investigations (`media-information`), parliamentary inquiries (`domestic-politics`), and liaison freezes.
5. **Persist epistemic records and present as realistic intelligence product.** Commit updated `KNOWLEDGE_LAYERS.json`, run `check_sim_state.py`, and render Layer 5 output as a daily intelligence brief, station cable, or joint assessment—complete with NATO grading, confidence caveats, intelligence gaps, and dissenting agency notes.

## Patterns

### NATO `A1`–`F6` grading mapped to `KNOWLEDGE_LAYERS.json`

Never equate "intelligence report received" with "objective truth". Pair source reliability (`A` completely reliable → `F` cannot be judged) with information credibility (`1` confirmed → `6` cannot be judged):

| NATO Grade | Typical `confidence` | `player_confidence` | Operational Meaning |
|---|---|---|---|
| `A1`–`B2` | `0.80–0.95` | `confirmed` | Multi-discipline corroboration (e.g., SIGINT + verified HUMINT); still vulnerable to sophisticated state deception |
| `B3`–`C3` | `0.55–0.79` | `credible` | Single solid access or partially corroborated reporting; actionable with hedging |
| `C4`–`D5` | `0.25–0.54` | `rumor` | Unverified chatter, defector claims, or single-source hearsay; high noise risk |
| `E5`–`F6` | `0.05–0.24` | `suspect` | Untested source, known fabrication mill, or suspected hostile plant (`truth_status` may be `false_claim`) |

### Classification & leak-blast radius

| `classification` | Normal Access Scope | Leak / Compromise Impact |
|---|---|---|
| `party_internal` | Party leadership / whips | Factional scandal, leadership challenge, embarrassment |
| `departmental` | Ministry officials / senior civil service | Policy U-turn, minister resignation pressure |
| `cabinet` | Ministers & cabinet secretariat | Coalition fracture, market front-running, cabinet inquiry |
| `top_secret` | Cleared national-security principals & agency heads | Alliance liaison freeze, military plan compromise, criminal leak probe |
| `clandestine` | Tiny compartment (`2–8` named principals + case officers) | Severe diplomatic rupture, sanctions, assassination/retaliation risk, constitutional crisis |

### Covert action risk tiers

1. **Tier 1 — Passive Collection & OSINT/SIGINT Monitoring:** Low attribution risk; routine diplomatic friction if caught.
2. **Tier 2 — Disinformation & Political Influence:** Medium detection risk via digital forensics/financial trails; backfires domestically if exposed as foreign meddling or state propaganda.
3. **Tier 3 — Cyber Intrusion & Infrastructure Disruption:** High technical forensics trail; risks reciprocal cyber retaliation against domestic grids/banks (`crisis-events`).
4. **Tier 4 — Clandestine Arms, Proxy Funding & Sabotage:** Severe escalation risk (`war-military`), UNSC/sanctions exposure, and loss of asset control.
5. **Tier 5 — Targeted Assassination / Coup Sponsorship:** Extreme blowback; near-certain long-tail attribution risk, alliance revulsion, and `diplomatic_crisis` or `war` escalation.

### Canonical intelligence record (`KNOWLEDGE_LAYERS.json`)

Keep `layer_1_truth` strictly separate from `player_beliefs` so false claims, deceptions, and partial intercepts never overwrite objective world state:

```json
{
  "fact_id": "intel_port_arms_2027_04",
  "created_date": "2027-04-12",
  "truth_status": "disputed_assessment",
  "layer_1_truth": "Commercial vessel carries dual-use radar parts, not ballistic missiles.",
  "publicly_known": false,
  "classification": "top_secret",
  "source_event_id": "ev_customs_tip_09",
  "confidence": 0.62
}
```

When briefing a cleared player, format output as a terse assessment header (`CLASSIFICATION // COMPARTMENT // NATO GRADE B3`), followed by *Key Judgments*, *Dissenting Agency Note* (when agencies split), and *Collection Gaps*—never narrate `layer_1_truth` verbatim.

## Check it

1. Run `python3 skills/runtime/sim-consistency-qa/scripts/check_sim_state.py simulation --strict` to verify zero duplicate `fact_id` values, zero `created_date > current_date`, and zero orphan IDs in `player_known_ids` or `actor_knowledge`.
2. Confirm every new intelligence item shown to the player has a matching `player_beliefs` record specifying `acquired_date`, `channel`, and `player_confidence`.
3. Verify that no `top_secret` or `clandestine` fact entered Layer 2 (`publicly_known: true`) or Layer 4 (`MEDIA_ECOSYSTEM.json`) without an explicit leak, declassification, or compromise event.
4. When planting or encountering false intelligence, verify `truth_status: "false_claim"` preserves the contradicting reality in `layer_1_truth` rather than overwriting world state.

## Gotchas

- **Omniscient spy agencies** → giving a leader verbatim enemy war plans the morning after an `investigate` prompt; enforce collection lead times, blind spots, competing agency estimates, and NATO `A1`–`F6` uncertainty.
- **Breaching clearance boundaries** → letting an opposition MP, business leader, or newly elected minor minister read `top_secret` signals intercepts without a credible leak mechanism.
- **Zero-blowback covert operations** → approving sabotage, bribery, or surveillance with clean instant success and zero trail; always track operational footprint, asset reliability, oversight friction, and delayed exposure windows.
- **Circular reporting** → an agency planting a rumor into a friendly newspaper (`media-information`) and two ticks later treating that press clipping as "independent confirmation" (`A1`); track `source_event_id` provenance carefully.
- **Confusing intelligence with legal proof** → intelligence assessments rarely stand in open court without burning sources and methods; hand off criminal prosecution and admissibility friction to `crime-justice-policing` and `law-institutions`.

## Resources

- Read [`references/tradecraft-and-confidence.md`](references/tradecraft-and-confidence.md) for agency rivalries, collection discipline tradeoffs, the full NATO `A1`–`F6` table, compartmentalization and whistleblower triggers, attribution tiers, and analytical failure modes.

## Related skills

- `sim-autonomous-actors`: enforces Layer 3 actor-knowledge isolation across all independent world actors.
- `media-information`: turns leaked Layer 3 facts and disinformation plants into competing Layer 4 coverage.
- `law-institutions`: audits surveillance warrants, intelligence charters, oversight inquiries, and unlawful orders.
- `war-military`: consumes operational military intel, BDA estimates, and coup early warnings.
- `diplomacy-negotiations`: manages diplomatic expulsions, espionage fallout, and covert negotiation channels.
- `crisis-events`: drives multi-stage `intelligence_leak` and cyber/sabotage blowback chains.

## Version notes

Last verified 2026-12-19.

- Targets `schemas/knowledge_layers.schema.json` and `schemas/actor_state.schema.json` (`v1`).
