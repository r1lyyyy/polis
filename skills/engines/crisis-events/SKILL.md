---
name: crisis-events
description: >
  Orchestrates multi-stage causal and bounded stochastic crises including natural disasters,
  pandemics, industrial accidents, grid and infrastructure failures, political scandals,
  assassinations, succession emergencies, and constitutional crises with prerequisites,
  escalation clocks, resolution paths, and anti-repetition pacing. Use for "events", Step 1
  and Step 6 of daily ticks, emergency coordination, or skip interrupts. Not for routine
  parliamentary politics (domestic-politics), frontline combat (war-military), covert
  tradecraft (intelligence-espionage), or manual cheat triggers (sim-cheats-sandbox).
---

# Crisis & Events Engine

Turns world shocks from isolated one-turn headline flashes into grounded, multi-stage causal chains (`events/ACTIVE_CHAINS.json`) with real prerequisites, uncertain early diagnosis, response-sensitive branching, long-tail inquiries, and strict anti-repetition pacing. Enforces quiet-day discipline so crises carry genuine political weight instead of degenerating into nonstop soap-opera melodrama.

## When to use

- Running `events` to inspect active, latent, escalating, or recently resolved event chains.
- Step 1 and Step 6 of every daily tick (`sim-time-tick`): resolving scheduled escalation dates, advancing ongoing crises, checking latent prerequisites, and running bounded stochastic hazard checks.
- Coordinating multi-ministry emergency responses (natural disasters, pandemics, blackouts, chemical/nuclear spills, assassinations, succession shocks, scandals).
- Setting or evaluating `interrupt_skip: true` breakpoints during multi-day skips (`advance 7 days`, `skip 30`).

**When not to use:** Normal cabinet/legislative governance (`domestic-politics`), kinetic battlefield operations (`war-military`), clandestine collection and espionage tradecraft (`intelligence-espionage`), routine media spin without a structural event chain (`media-information`), or player-requested sandbox event spawning (`sim-cheats-sandbox`).

## State ownership

- **Reads:** `simulation/WORLD_STATE.json`, `simulation/events/ACTIVE_CHAINS.json`, `simulation/countries/*.json`, `simulation/SETTINGS.json`, `simulation/intelligence/KNOWLEDGE_LAYERS.json`, `simulation/media/MEDIA_ECOSYSTEM.json`.
- **Writes:** `events/ACTIVE_CHAINS.json` (`chains[]` — `chain_id`, `title`, `category`, `status`, `started_date`, `current_stage`, `severity`, `involved_countries`, `prerequisites`, `next_escalation_date`, `events[]`), `WORLD_STATE.json` (`scheduled_deadlines` with `interrupt_skip` flags, `countries[<id>].stability`, `global_indicators`), `intelligence/KNOWLEDGE_LAYERS.json` (hidden Layer 1 root causes before investigation), `timeline/CHRONICLE.md`.
- **Epistemic layer:** Latent chains (`status: "latent"`) and hidden root causes live strictly in Layer 1 (`layer_1_truth`). On crisis onset, first responders, ministries, and journalists see partial/conflicting estimates (Layer 3 / Layer 4 / Layer 5) until technical inquiry or intelligence clarifies true cause and toll.

## Workflow

1. **Audit active load, cooldowns, and campaign pacing first.** Read `events/ACTIVE_CHAINS.json` and `SETTINGS.json`. Check current active crisis count, severity distribution, and category cooldowns before generating *any* new chain. Quiet days and routine political weeks are normal and mandatory—never invent a catastrophe just to fill a daily report.
2. **Prioritize causal prerequisites over random shocks.** Evaluate dormant structural pressures before rolling exogenous hazards:
   - Deferred grid/infrastructure maintenance or extreme heat/cold → `infrastructure_failure` (`energy-climate-resources`).
   - High `corruption_index`, weak oversight, or cabinet cover-up → `political_scandal` (`corruption-lobbying-patronage`).
   - Severe `polarization`, extremist cells, or lapsed protection → `assassination` (`crime-justice-policing`).
   - Aging autocrat without clear heir or sudden leader death → `succession_crisis` (`domestic-politics`).
   - Reserve `origin: "stochastic"` strictly for genuinely exogenous shocks (earthquakes, cyclones, novel zoonotic outbreaks, sudden industrial failures) bounded by geography, season, and historical plausibility (see [`references/crisis-chains-and-pacing.md`](references/crisis-chains-and-pacing.md)).
3. **Advance active chains along explicit stages and causal DAG links.** When `next_escalation_date <= current_date` or an actor's action/neglect alters trajectory:
   - Append a new entry to `chain.events[]` with unique `event_id`, `date == current_date`, `origin`, and valid parent `caused_by_event_id`.
   - Transition `status` (`latent` → `active` → `escalating` / `deescalating` → `resolved`), increment `current_stage`, adjust `severity` (`1–5`), and set the next `next_escalation_date` (or `null` when resolved).
   - Never place future dates inside `events[]`; schedule upcoming escalation milestones via `next_escalation_date` and `WORLD_STATE.json.scheduled_deadlines`.
4. **Emit cross-engine spillover cleanly without circular loops.** Write direct crisis state updates and let downstream engines process secondary effects in their scheduled tick slots: `economy-finance` (GDP/fiscal/insurance shock), `energy-climate-resources` (grid/fuel shortage), `society-public-opinion` (panic, solidarity, or anger), `law-institutions` (emergency powers, public inquiries), `media-information` (breaking news & blame cycles), and `character-personal-life` (casualties or personal jeopardy). Set `interrupt_skip: true` for any `severity >= 3` shock affecting the focus country.
5. **Commit, verify DAG integrity, and brief with realistic early uncertainty.** Run `check_sim_state.py`, confirm cooldown compliance, and present the crisis as a situation-room / COBRA / emergency-services brief showing confirmed facts, unconfirmed reports, and immediate operational bottlenecks rather than omniscient hindsight.

## Patterns

### Canonical crisis categories (`schemas/event_chain.schema.json`)

Use ONLY these exact 13 enum values in `events/ACTIVE_CHAINS.json`:
`political_scandal`, `constitutional_crisis`, `economic_shock`, `natural_disaster`, `pandemic`, `industrial_accident`, `infrastructure_failure`, `assassination`, `diplomatic_crisis`, `military_escalation`, `civil_unrest`, `succession_crisis`, `intelligence_leak`.

### Five-stage crisis lifecycle

| Stage | Status | Typical Window | Key Dynamics |
|---|---|---|---|
| **1. Latent / Early Warning** | `latent` | Days to months | Structural stress or early lab/safety memos exist in Layer 1 / Layer 3; preventable if caught early |
| **2. Onset & Fog** | `active` | Hours to `3` days | Acute shock hits; contradictory tolls, misattributed causes, emergency mobilization, `interrupt_skip: true` |
| **3. Acute Cascade** | `escalating` | `3–21` days | Secondary failures (supply runs, hospital overload, market freeze, cover-up leaks) test state capacity |
| **4. Stabilization & Blame** | `deescalating` | `2–12` weeks | Emergency containment succeeds or stalls; press/parliament shift from rescue to accountability & inquiries |
| **5. Resolution & Scar** | `resolved` | Permanent tail | Chain closes, leaving lasting state deltas (debt, new statutes, resignations, lowered trust, or competence boost) |

### Anti-repetition & pacing caps

Enforce strict guardrails so campaigns stay credible over multi-year spans:
- **Concurrent cap (focus country):** At most `1` active crisis at `severity 4–5`, and at most `2` active chains at `severity >= 3` unless an unresolved catastrophe directly triggers a causal compound chain (e.g., severe earthquake → `infrastructure_failure` → `civil_unrest`).
- **Category cooldowns:** After a chain resolves, block new unrelated chains in the same category for:
  - `180–365` days: `pandemic`, `assassination`, `succession_crisis`.
  - `90–180` days: `natural_disaster`, `industrial_accident`, `constitutional_crisis`.
  - `60–120` days: `infrastructure_failure`, `political_scandal`, `intelligence_leak`, `economic_shock`.
- **Competence vs Cover-Up asymmetry:** Fast, transparent emergency response to an exogenous shock (`natural_disaster`, `pandemic`) can produce a modest temporary legitimacy/approval bump (`+3` to `+10`). Conversely, denying warnings, hiding casualties, or diverting relief funds flips the chain into a `political_scandal` with double the political damage.

### Canonical chain record (`events/ACTIVE_CHAINS.json`)

Every active crisis must conform strictly to `schemas/event_chain.schema.json` with monotonic event dates (`<= current_date`) and acyclic causal links:

```json
{
  "chain_id": "ch_grid_freeze_2027",
  "title": "Northern Interconnector Winter Blackout",
  "category": "infrastructure_failure",
  "status": "active",
  "started_date": "2027-01-14",
  "current_stage": 2,
  "severity": 4,
  "involved_countries": ["gbr"],
  "prerequisites": ["deferred_grid_capex", "arctic_cold_snap"],
  "next_escalation_date": "2027-01-17",
  "events": [
    {"event_id": "ev_grid_warn_01", "date": "2027-01-14", "summary": "Reserve margin drops below 2%; regulator alerts Energy Secretary.", "origin": "causal", "caused_by_event_id": null},
    {"event_id": "ev_grid_trip_02", "date": "2027-01-15", "summary": "Two northern substations trip; 1.8M households lose power.", "origin": "causal", "caused_by_event_id": "ev_grid_warn_01"}
  ]
}
```

## Check it

1. Run `python3 skills/runtime/sim-consistency-qa/scripts/check_sim_state.py simulation --strict` to verify unique `chain_id` and `event_id` values, zero `events[].date > current_date`, and zero self-referencing or broken `caused_by_event_id` links.
2. Confirm every active chain uses one of the 13 schema `category` values, has `severity` in `1..5`, and specifies either a valid future `next_escalation_date` or `null` when `status == "resolved"`.
3. Verify no new crisis violated the concurrent severity cap or category cooldown without an explicit parent causal link (`caused_by_event_id`).
4. Confirm any `severity >= 3` crisis added a matching `interrupt_skip: true` entry in `WORLD_STATE.json.scheduled_deadlines` when advancing multi-day skips.

## Gotchas

- **Crisis-of-the-week fatigue** → firing an earthquake, assassination, blackout, and minister scandal in the same month; enforce concurrent caps, cooldown windows, and genuine quiet stretches.
- **Unmotivated bolts from the blue** → spawning a coup, assassination, or cabinet scandal with zero prior warning or `prerequisites`; ground political/institutional crises in accumulated state pressures and `caused_by_event_id` chains.
- **Amnesia crises** → narrating a massive blackout or chemical spill on Tuesday and forgetting it completely on Thursday; always advance active chains through containment, inquiry, and structural scars until `status: "resolved"`.
- **Future events stuffed into `events[]`** → logging tomorrow's expected riot or inquiry ruling inside `chain.events[]`; `events[]` holds realized history (`date <= current_date`), while future triggers belong in `next_escalation_date` and `WORLD_STATE.json.scheduled_deadlines`.
- **Instant omniscient root-cause diagnosis** → revealing exact death tolls, sabotage perpetrators, or pathogen genomic origins within two hours of onset; gate discovery behind Layer 3 investigation and realistic forensic lag.

## Resources

- Read [`references/crisis-chains-and-pacing.md`](references/crisis-chains-and-pacing.md) for the full 13-category prerequisite matrix, physical vs institutional chain blueprints, bounded stochastic pacing rules, cooldown schedules, and blame/rally mechanics.

## Related skills

- `sim-time-tick`: invokes `crisis-events` in Steps 1 and 6 and honors `interrupt_skip` stops during skips.
- `media-information`: drives breaking-news framing, rumors, and accountability cycles around active chains.
- `society-public-opinion`: converts crisis response, casualties, and hardship into solidarity, panic, or unrest.
- `law-institutions`: governs emergency powers, statutory inquiries, and `constitutional_crisis` rulings.
- `energy-climate-resources`: supplies physical triggers for grid blackouts, droughts, floods, and energy shocks.
- `economy-finance`: absorbs disaster reconstruction, pandemic shutdowns, and market contagion.
- `sim-cheats-sandbox`: exclusively handles player-invoked `trigger [event]` overrides (`origin: "cheat"`).

## Version notes

Last verified 2026-12-19.

- Targets `schemas/event_chain.schema.json` and `schemas/world_state.schema.json` (`v1`).
