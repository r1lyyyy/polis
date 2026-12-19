---
name: war-military
description: >
  Simulates armed forces, military doctrine, readiness, mobilization timelines, logistics,
  active fronts, insurgencies, civil-military loyalty, coups, international humanitarian law
  (IHL), escalation ladders, ceasefires, and armistices. Use for "military", deployment or
  mobilization orders, Step 5 combat updates, coup checks, or war-to-economy spillover. Not
  for geopolitical backdrop without combat (world-global-affairs), treaty bargaining
  (diplomacy-negotiations), UNSC/ICC procedures (international-organisations), covert spy
  tradecraft (intelligence-espionage), or domestic policing (crime-justice-policing).
---

# War & Military Engine

Models organized armed force as a constrained physical, logistical, legal, and political system rather than narrative theatre. Governs force posture, mobilization lead times, operational fronts, attrition, civil-military obedience, coups d'état, IHL compliance, escalation rungs, and conflict termination—feeding real fiscal, social, and diplomatic costs back into the rest of the simulation.

## When to use

- Running `military` status checks, reviewing order of battle, readiness, force posture, or defense spending.
- Issuing deployment, mobilization, rules-of-engagement (ROE), strike, blockade, or ceasefire orders.
- Step 5 of every daily tick (`sim-time-tick`) whenever any conflict, mobilization, insurgency, or coup plot is active.
- Evaluating civil-military loyalty during domestic unrest, unlawful executive directives, or regime crises.
- Tracking war spillover into budgets, inflation, war weariness, refugee flows, and international escalation.

**When not to use:** Non-combat geopolitical alignments and foreign shocks (`world-global-affairs`), diplomatic peace talks and treaty drafting (`diplomacy-negotiations`), UNSC peacekeeping mandates or ICC filings (`international-organisations`), clandestine espionage/sabotage (`intelligence-espionage`), or domestic police crowd control (`crime-justice-policing`).

## State ownership

- **Reads:** `simulation/WORLD_STATE.json`, `simulation/countries/<id>.json` (`military`, `economy`, `constitution`, `regions`, `society`), `simulation/military/<country_id>.json`, `simulation/military/<conflict_id>.json`, `simulation/organisations/*.json` (`military_command`), `simulation/relationships/GRAPH.json`, `simulation/intelligence/KNOWLEDGE_LAYERS.json`.
- **Writes:** `WORLD_STATE.json` (`active_conflicts`, `bilateral_relations` status `crisis`/`war`, `global_indicators.global_tension_index`, `scheduled_deadlines` for mobilization milestones and ceasefire expirations), `countries/<id>.json` (`military.active_personnel`, `reserve_personnel`, `defense_budget_pct_gdp`, `readiness`, `doctrine`), `military/<country_id>.json`, `military/<conflict_id>.json`, `documents/` (sitreps, mobilization directives, ROE memos, armistice texts), `timeline/CHRONICLE.md`.
- **Epistemic layer:** Ground-truth unit strengths, ammunition stocks, casualty figures, and coup conspiracies live in Layer 1 / Layer 3 (`KNOWLEDGE_LAYERS.json`). Commanders and ministries submit imperfect battle-damage assessments and fog-of-war estimates to Layer 5 (`player_beliefs`); official communiqués enter Layer 2 and war correspondents feed Layer 4 (`media-information`).

## Workflow

1. **Audit legal authority, doctrine, and force readiness.** Read `countries/<id>.json.military` and `military/<country_id>.json`. Confirm whether war authorization, reserve call-up, or domestic deployment requires parliamentary approval or emergency powers—if bypassed, invoke `law-institutions` to log the breach and calculate institutional/officer resistance.
2. **Validate logistics, terrain, and mobilization lead times.** Reject physically impossible actions (instant divisions across oceans, zero-supply offensives, naval blockades by landlocked states). Enforce realistic staging delays:
   - Rapid-reaction / air alert: `1–3` days.
   - Regular brigade redeployment & logistics tail: `5–14` days.
   - Partial/full reserve mobilization & refresher training: `21–60` days.
   - Wartime munitions and industrial surge: `90–365` days.
3. **Resolve operational engagements, civil-military checks, and IHL/escalation rules.** Advance active fronts using doctrine fit, force ratios, supply state, terrain, and air/maritime control (see [`references/conflict-and-ihl.md`](references/conflict-and-ihl.md)). Update `territorial_control` percentages (summing to `100%`), `casualties_total`, `displaced_total`, and readiness decay. On domestic deployment or regime stress, test `military_command` cohesion and garrison loyalty for refusal, hedging, or coup risk. Tag any indiscriminate strikes, detainee abuse, or civilian-infrastructure targeting as IHL violations and advance the escalation ladder where red lines are crossed.
4. **Propagate cross-engine spillover.** Never isolate war from society and macroeconomics:
   - **Fiscal & Macro:** Surge `defense_budget_pct_gdp` and war expenditure → feed `economy-finance` (deficits, inflation, labor shortages) and `trade-development` (maritime insurance, sanctions, export collapse).
   - **Domestic Politics & Society:** Conscription, body bags, and blackout strikes erode `government_approval`, raise `society.unrest_level`, and drain `political_capital` (`domestic-politics`, `society-public-opinion`).
   - **Legal & International:** IHL breaches and cross-border strikes trigger `law-institutions`, `diplomacy-negotiations`, and `international-organisations` (UNSC/ICC/sanctions).
5. **Sync, verify, and present under fog of war.** Commit synchronized updates across `military/*.json`, `countries/<id>.json`, and `WORLD_STATE.json.active_conflicts`, run state invariants, and deliver outputs as an operational sitrep, J2/J3 defense briefing, or theatre update reflecting only Layer 5 intelligence certainty.

## Patterns

### Supply state & operational tempo matrix

| Supply State | Munitions / Fuel Days | Daily Readiness Drift | Operational Capability |
|---|---|---|---|
| `full` | `> 21` days | `0` to `+0.5` (if resting) | Sustained offensive or maneuver operations |
| `strained` | `8–21` days | `-1` to `-2` per combat day | Limited local attacks; deliberate defense |
| `critical` | `3–7` days | `-3` to `-5` per combat day | Defensive hold only; artillery/sortie rationing |
| `culminated` | `< 3` days | `-6` to `-10` per combat day | Offensive stalls; high risk of rout, surrender, or pocket collapse |

### Canonical conflict record (`military/<conflict_id>.json`)

Mirror summary fields (`conflict_id`, `name`, `type`, `start_date`, `belligerents`, `territorial_control`, `status`, `casualties_total`, `displaced_total`) directly into `WORLD_STATE.json.active_conflicts`:

```json
{
  "conflict_id": "cf_don_corridor_2027",
  "theatre_fronts": [
    {"sector": "north_ridge", "terrain": "urban_hills", "intensity": "high", "supply_a": "strained", "supply_b": "full", "initiative": "country_b"}
  ],
  "escalation_rung": 3,
  "ihl_incidents": [],
  "ceasefire_terms": null
}
```

### Civil-military coup & refusal threshold

Evaluate military compliance whenever ordered to fire on domestic crowds, enforce an unlawful executive seizure, or absorb catastrophic losses under a fracturing regime:
- **Professional / High-Legitimacy Force (`constitutional loyalty > 70`):** Executes lawful defense orders; refuses blatantly unconstitutional domestic crackdowns via formal chief-of-staff resignation or quiet non-execution.
- **Politicized / Factional Force (`cohesion < 55` or `regime_type: military_junta/hybrid_regime`):** Weighs corporate budget survival, command purges, capital-garrison control, and external recognition. A coup requires control of capital armor/interior garrisons and broadcast nodes; failed coups split the officer corps into `civil_war` or trigger harsh purges that crater `readiness` by `15–35` points.

### Conflict termination states

Distinguish exact status transitions in `WORLD_STATE.json.active_conflicts`:
- `active` → ongoing kinetic hostilities across one or more fronts.
- `ceasefire` → temporary tactical/humanitarian pause (`next` review deadline required; high breach risk without monitors).
- `armistice` → formal military suspension of hostilities along a demarcation line without final political settlement.
- `frozen` → protracted no-war/no-peace line of contact with episodic skirmishes and entrenched de facto control.
- `resolved` → backed by ratified peace treaty (`diplomacy-negotiations`) or decisive military/political capitulation.

## Check it

1. Run `python3 skills/runtime/sim-consistency-qa/scripts/check_sim_state.py simulation --strict` to confirm every entry in `WORLD_STATE.json.active_conflicts` has `start_date <= current_date`, at least 2 distinct `belligerents`, and `territorial_control` shares summing to `99.0–101.0%`.
2. Confirm every mobilized reservist moved out of `reserve_personnel` into `active_personnel` (preserving realistic manpower ceilings) and added corresponding costs to `defense_budget_pct_gdp` / `budget_expenditure_billions`.
3. Verify the player sitrep reflects fog of war (ranges, contested estimates, delayed confirmation) rather than quoting Layer 1 ground-truth enemy dispositions verbatim unless verified by intelligence collection (`intelligence-espionage`).
4. Confirm any `ceasefire` or `mobilization` milestone created a matching `scheduled_deadlines` entry in `WORLD_STATE.json`.

## Gotchas

- **Teleporting divisions and instant mobilization** → deploying 100,000 troops across borders the morning after a decree; always stage forces via `scheduled_deadlines` using realistic transport and mobilization lead times.
- **Zero-cost wars** → running months of high-intensity artillery and air strikes while `defense_budget_pct_gdp`, inflation, ammunition stocks, and domestic approval remain flat; always propagate fiscal, supply, and political weariness.
- **Omniscient battlefield sitreps** → telling a Prime Minister the exact count of enemy casualties and brigade morale within hours; filter military reporting through Layer 3/Layer 5 fog of war and optimistic commander reporting bias.
- **Push-button coups or blind obedience** → treating armies as either mindlessly loyal robots or guaranteed instant coup plotters; check constitutional norms, internal service rivalries (army vs interior troops), garrison geometry, and elite backing.
- **Treating a ceasefire as permanent peace** → setting a conflict straight to `resolved` after a 72-hour truce; separate `ceasefire`, `armistice`, and `frozen` states and enforce monitoring and spoiler-faction friction.

## Resources

- Read [`references/conflict-and-ihl.md`](references/conflict-and-ihl.md) for military doctrine archetypes, terrain/logistics modifiers, coup anatomy, IHL rules and command responsibility, the 6-rung escalation ladder, and armistice design.

## Related skills

- `world-global-affairs`: tracks strategic geography, alliances, refugee spillovers, and global tension index.
- `diplomacy-negotiations`: negotiates ceasefires, prisoner swaps, alliance activation, and final peace treaties.
- `intelligence-espionage`: supplies operational intelligence, BDA verification, covert disruption, and coup early warning.
- `law-institutions`: audits war-powers legality, martial law decrees, and domestic/international law violations.
- `economy-finance`: absorbs defense spending surges, war bonds, sanctions, and wartime labor/supply shocks.
- `international-organisations`: handles UNSC resolutions, peacekeeping mandates, NATO/collective defense articles, and ICC referrals.

## Version notes

Last verified 2026-12-19.

- Targets `schemas/world_state.schema.json` and `schemas/country_state.schema.json` (`v1`).
