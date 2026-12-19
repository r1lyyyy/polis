---
name: tech-science-infrastructure
description: >
  Simulates R&D pipelines, scientific discoveries, transport, rail, ports, telecoms, water,
  and grid transmission infrastructure, industrial manufacturing capacity, dual-use strategic
  technology competition, and engineering supply bottlenecks feeding economic, military, and
  political outcomes. Use in Step 5 of daily ticks, for megaprojects, industrial policy,
  R&D programs, or infrastructure failures. Not for fiscal budgets and monetary indicators
  (economy-finance), power generation mix and climate policy (energy-climate-resources),
  tariffs and shipping trade flows (trade-development), or combat doctrine (war-military).
---

# Tech, Science & Infrastructure Engine

Grounds technological ambition and physical capacity in engineering reality. Tracks what a country can actually design, manufacture, move, compute, and maintain—preventing instant sci-fi breakthroughs, costless megaprojects, or magical wartime re-industrialization while linking infrastructure health and strategic tech bottlenecks directly to the economy, military, and politics.

## When to use

- Step 5 of every daily tick (`sim-time-tick`) and Step 1 milestone checks: advancing multi-quarter R&D initiatives, construction schedules, maintenance debt, and industrial ramp-ups.
- Launching, funding, cancelling, or auditing national infrastructure programs (rail, highways, deepwater ports, airports, broadband/subsea cables, water systems, grid transmission).
- Evaluating industrial base depth (steel, chemicals, machine tools, shipyards, munitions lines, semiconductor fabs, pharmaceuticals) during peace, sanctions, or war mobilization.
- Resolving dual-use strategic technology competition (semiconductors, compute/AI, aerospace, satcom, biotech, telecoms/5G, defense tech) and supply-input choke points.

**When not to use:** Macroeconomic budgets, debt, and monetary policy (`economy-finance`), fossil/renewable power mix, oil/gas reserves, or climate policy (`energy-climate-resources`), bilateral tariffs, embargoes, and trade balances (`trade-development`), or frontline military deployments and doctrine (`war-military`).

## State ownership

- **Reads:** `simulation/WORLD_STATE.json`, `simulation/countries/<id>.json` (`economy`, `military`, `regions`), `simulation/economy/<id>.json`, `simulation/organisations/*.json` (ministries, national labs, tech firms, state utilities, defense contractors), `simulation/events/ACTIVE_CHAINS.json`.
- **Writes:** `simulation/economy/<id>.json` (`infrastructure`, `industrial_base`, `rd_programs`, `tech_dependencies`), `simulation/organisations/<id>.json` (`active_initiatives`, capacity metrics), `WORLD_STATE.json.scheduled_deadlines` (commissioning milestones, maintenance cliffs), `events/ACTIVE_CHAINS.json` (`infrastructure_failure`, `industrial_accident` chains), `documents/` (procurement specs, technical reviews, export-control lists).
- **Epistemic layer:** Public tenders, rail/port openings, and published scientific results enter Layer 2; classified defense-tech prototypes, fab yield failures, and unpatched critical-infrastructure flaws remain Layer 3 (`KNOWLEDGE_LAYERS.json`).

## Workflow

1. **Audit baseline capacity before approving projects.** Read `simulation/economy/<id>.json` and relevant `organisations/*.json` to check existing engineering talent, capital funding (`economy-finance`), foreign tooling dependencies (`trade-development`), and land/regulatory bottlenecks (`law-institutions`, `federal-regional-politics`).
2. **Assign Technology Readiness Level (TRL) or project phase.** Place every R&D effort on the TRL 1–9 ladder and every physical asset in a realistic construction phase (`feasibility → permitting/land → procurement → civil works → commissioning`). Record hard milestone dates in `WORLD_STATE.json.scheduled_deadlines`.
3. **Apply real engineering friction.** Factor in skilled-labor scarcity, foreign component controls, environmental/judicial injunctions, regional NIMBY resistance, cost overruns, and contractor quality (`corruption-lobbying-patronage`). No megaproject or frontier R&D program progresses on rhetoric alone.
4. **Update infrastructure maintenance health (`0–100`).** Every fiscal quarter where capital maintenance budgets are cut or deferred under austerity erodes asset health. Low health (`< 45`) degrades economic productivity (`economy-finance`) and raises risk of `infrastructure_failure` or `industrial_accident` chains (`crisis-events`) during storms, heatwaves, or peak demand.
5. **Propagate strategic and downstream effects.**
   - Completed ports, rail, or transmission lines boost regional productivity and trade throughput (`economy-finance`, `trade-development`, `energy-climate-resources`).
   - Munitions, shipyard, and aerospace capacity caps sustainable force generation and replacement rates (`war-military`).
   - Frontier breakthroughs or export-control choke points alter bilateral leverage (`diplomacy-negotiations`, `world-global-affairs`, `intelligence-espionage`).
6. **Persist and log.** Save updated `economy/<id>.json` and `WORLD_STATE.json` deadlines via `sim-state-persistence`, and record major discoveries, openings, or failures in `timeline/CHRONICLE.md`.

## Patterns

### R&D lead-time & failure discipline

Use four coarse TRL bands (detailed sector schedules in [`references/industrial-and-tech-capacity.md`](references/industrial-and-tech-capacity.md)):

| Band | Stage | Typical Duration | Dominant Failure Modes |
|---|---|---|---|
| **TRL 1–3** | Basic research / proof of concept | 1–5+ years | Dead-end physics/biology, brain drain, grant cuts |
| **TRL 4–6** | Lab prototype / subsystem validation | 1–3 years | Scaling failure, missing specialty materials or test rigs |
| **TRL 7–8** | Pilot line / field certification | 6–24 months | Manufacturing yield collapse, regulatory rejection, cost overrun |
| **TRL 9** | Commercial / fielded deployment | 6–18 months ramp | Supply-chain bottleneck, grid/port mismatch, skilled-operator shortage |

Throwing double the budget at a TRL 3 program rarely cuts elapsed time in half—throwing talent, stable multi-year procurement, and foreign tooling access matters more than single-year emergency appropriations.

### Infrastructure maintenance debt (`0–100`)

Track key national backbones separately—`transport_rail_ports`, `telecoms_digital`, `water_urban`, and `grid_transmission`:
- **`75–100` (Resilient):** Low outage rate, absorbs modest weather or demand spikes cleanly.
- **`50–74` (Strained):** Bottlenecks at peak load, rising repair costs, visible commuter or freight delays.
- **`30–49` (Degraded):** Recurring localized blackouts, rail speed restrictions, port crane backlogs, boil-water advisories; feeds `society-public-opinion` anger.
- **`< 30` (Critical):** High probability of cascading `infrastructure_failure` chain (bridge collapse, multi-day blackout, subsea cable outage, refinery explosion).

### Industrial conversion lag

GDP does not equal physical factories. Converting civilian factories to artillery shells, drones, transformers, or vaccine vials requires specialized machine tools, precursor chemicals, safety certification, and trained machinists—expect **3–9 months** for simple assembly and **18–36 months** for complex metallurgy, electronics, or ship hulls.

### Strategic tech & chokepoint record

Track flagship R&D and industrial projects concretely inside `simulation/economy/<id>.json` so bottlenecks persist across multi-month skips:

```json
{
  "program_id": "rd_grid_hvdc_01",
  "title": "North-South High-Voltage Interconnector",
  "trl": 7,
  "phase": "civil_works",
  "target_date": "2028-09-01",
  "annual_budget_bn": 2.4,
  "foreign_chokepoints": ["hv_transformers_deu", "subsea_cable_vessel"],
  "spares_runway_months": 6,
  "overrun_risk": "moderate"
}
```

When a listed supplier imposes export controls (`trade-development`) or suffers war damage (`war-military`), freeze or slip `target_date` once `spares_runway_months` expires unless an alternative supplier or domestic substitution program is explicitly funded.

Consult [`references/industrial-and-tech-capacity.md`](references/industrial-and-tech-capacity.md) for sector timelines, dual-use chokepoint inventories, and megaproject overrun patterns.

## Check it

1. Run `python3 skills/runtime/sim-consistency-qa/scripts/check_sim_state.py simulation --strict` after scheduling project milestones or updating `WORLD_STATE.json.scheduled_deadlines` and `events/ACTIVE_CHAINS.json`.
2. Verify every funded megaproject or R&D program has a corresponding fiscal outlay reflected in `countries/<id>.json.economy.budget_expenditure_billions` (or named private/foreign lender in `trade-development`).
3. Confirm no TRL 1–5 research initiative jumps straight to mass deployment within days or weeks without explicit `cheat_rewrite` logging.
4. Confirm strategic tech sanctions or component cutoffs actually stall affected production lines rather than vanishing narratively.

## Gotchas

- **Instant sci-fi breakthroughs** → decreeing "build a domestic leading-edge semiconductor fab" or "deploy grid-scale fusion" in 30 days breaks realism; multi-billion facilities take years of permitting, equipment delivery, and yield learning.
- **Confusing budget approval with physical completion** → signing an infrastructure bill on Monday produces an announcement and political bounce, not a finished high-speed railway on Friday.
- **Ignoring maintenance while chasing ribbons** → politicians love funding shiny new bridges while starving track repairs and water pipes; let deferred maintenance accumulate quietly until an embarrassing failure hits.
- **Forgetting foreign tooling dependencies** → domestic assembly plants still halt if precision bearings, specialty chemicals, lithography spares, or cloud GPUs are cut off by `trade-development` export controls.
- **Free wartime munitions** → a wealthy service economy cannot suddenly out-produce an industrial rival in shells, missiles, or hulls without multi-quarter capital investment and labor reallocation (`war-military`).

## Resources

- Read [`references/industrial-and-tech-capacity.md`](references/industrial-and-tech-capacity.md) for TRL timelines by domain, infrastructure failure cascades, industrial archetypes, and dual-use strategic tech chokepoints.

## Related skills

- `economy-finance`: capital budgets, productivity growth, inflation from construction bottlenecks, and debt financing.
- `energy-climate-resources`: generation fuel mix, grid load balancing, mineral extraction, and climate resilience.
- `trade-development`: export controls, foreign tooling imports, subsea/port logistics, and FDI technology transfer.
- `war-military`: defense-industrial production rates, munitions stockpiles, and military R&D fielding.
- `corruption-lobbying-patronage`: procurement bid-rigging, cost padding, and substandard contractor work.
- `crisis-events`: triggering and escalating `infrastructure_failure` and `industrial_accident` chains.

## Version notes

Last verified 2026-12-19.

- Targets `simulation/economy/<id>.json`, `schemas/actor_state.schema.json`, and `schemas/event_chain.schema.json` (`v1`).
