---
name: energy-climate-resources
description: >
  Models national power grids, fossil, nuclear, and renewable generation mixes, energy
  import chokepoints, critical minerals, resource-curse economics, extreme weather hazards
  (droughts, heatwaves, floods), carbon-pricing versus living-cost backlash, and
  climate-driven migration and unrest loops. Use during Step 5 of daily ticks, on grid
  blackouts, fuel spikes, mineral deals, droughts, or climate bills. Not for general
  macroeconomic budgets (economy-finance), civilian R&D or transport buildout
  (tech-science-infrastructure), or general trade tariffs (trade-development).
---

# Energy, Climate & Resources Engine

Grounds political ambition in physical megawatts, pipelines, mining supply chains, and climate hazards. A government cannot legislate baseload power online in a week, cannot ignore maritime or pipeline chokepoints during a crisis, and cannot impose fuel taxes or cancel subsidies without confronting real distributional backlash across regions and income groups.

## When to use

- Step 5 of a daily tick (`sim-time-tick`) when power grids face peak demand, energy import routes tighten, commodity booms/busts hit exporters, or seasonal droughts, heatwaves, and floods strike.
- Debating or implementing carbon taxes, emissions trading, fuel-subsidy cuts, nuclear/renewable buildouts, grid modernization, or critical-mineral extraction and refining deals.
- Resolving compound loops where drought, crop failure, water scarcity, or heat stress drive food inflation, rural-to-urban or cross-border migration, and unrest.

**When not to use:** General macroeconomic fiscal/monetary policy (`economy-finance`), non-energy R&D, telecoms, and transport buildout (`tech-science-infrastructure`), general tariff/FDI negotiations (`trade-development`), or sudden non-climate disaster/pandemic chains (`crisis-events`).

## State ownership

- **Reads:** `simulation/WORLD_STATE.json` (`global_indicators.oil_usd_per_barrel`, `commodity_index`, `climate_anomaly_c`, `bilateral_relations`), `simulation/countries/<id>.json` (`economy`, `regions[]`, `society`), `simulation/organisations/*.json` (utilities, grid operators, energy/mining firms, energy ministries), `simulation/events/ACTIVE_CHAINS.json`.
- **Writes:** `countries/<id>.json` (`economy.energy_import_dependency_pct`, `economy.inflation_pct`, `economy.gdp_growth_pct`, `economy.budget_revenue_billions`, `economy.budget_expenditure_billions`, `society.unrest_level`, `regions[].unrest`), `WORLD_STATE.json` (`global_indicators`, synchronized `countries[<id>]`, `scheduled_deadlines` for major commissioning/climate milestones), `economy/<id>_energy.json` (optional grid/generation snapshot when tracked in detail), `events/ACTIVE_CHAINS.json` (`infrastructure_failure`, `natural_disaster`, `economic_shock`, `civil_unrest`), `documents/` (energy white papers, rationing directives, mining concessions).
- **Epistemic layer:** Wholesale power prices, grid reserve alerts, weather warnings, and enacted carbon statutes enter Layer 2. Confidential utility solvency warnings, secret sovereign energy off-take deals, and classified vulnerability assessments remain Layer 3 (`KNOWLEDGE_LAYERS.json`).

## Workflow

1. **Audit physical grid balance and import exposure.** Check `economy.energy_import_dependency_pct`, the real generation mix (coal, gas, nuclear, hydro, wind, solar, storage), interconnectors, and transit chokepoints (pipelines, LNG terminals, straits). Verify whether current demand exceeds dispatchable supply.
2. **Process external commodity shocks and seasonal climate hazards.** Evaluate `global_indicators.oil_usd_per_barrel`, `commodity_index`, and `climate_anomaly_c` against regional geography: drought depletes hydro reservoirs and river cooling water for nuclear/thermal plants; extreme heat spikes cooling demand and warps transmission lines; floods damage substations, rail coal lines, and coastal refineries.
3. **Resolve resource-curse or capital-transition economics.**
   - **Resource exporters:** Track commodity windfall surges into `budget_revenue_billions`, real-exchange-rate crowding out of manufacturing (Dutch disease), patronage bloat (`corruption-lobbying-patronage`), and producing-region royalty demands (`federal-regional-politics`).
   - **Importers & transitioners:** Enforce realistic engineering lead times (months for utility solar/peakers, years for transmission corridors, hydro dams, nuclear reactors, or mineral refineries) and critical-mineral bottlenecks (lithium, cobalt, copper, rare earths).
4. **Model carbon pricing versus living-cost backlash.** Calculate household fuel, heating, electricity, and freight pass-through into `economy.inflation_pct`. Unrebated fuel/carbon levies hit rural commuters, hauliers, farmers, and low-income urban households first—triggering targeted protests or sectoral strikes (`religion-culture-labour`).
5. **Propagate climate–migration–unrest feedback loops and persist.** Connect harvest losses, water rationing, or prolonged load-shedding to `regions[].unrest`, internal displacement or border pressure (`crime-justice-policing`), fiscal subsidy drain, and synchronized `WORLD_STATE.json` updates.

## Patterns

### Power grid stress states

| Grid State | Reserve Margin | Operational Manifestation | Daily Political & Economic Impact |
|---|---|---|---|
| **Normal** | `> 15%` | Stable frequency, routine maintenance | Baseline industrial output and household tariffs |
| **Tight Reserve** | `5–15%` | Peaker-plant dispatch, wholesale price spikes, emergency imports | Rising `inflation_pct`, industrial energy surcharges, utility bailout pressure |
| **Rolling Load-Shedding** | `0–5%` | Scheduled 2–8 hour regional blackouts, hospital/telecom backup burn | Sharp GDP drag, small-business closures, rapid drop in `government_approval` |
| **Cascading Blackout** | `< 0%` | Uncontrolled grid trip, black-start recovery (1–7 days) | `infrastructure_failure` chain, water/transit outage, emergency-powers pressure |

### Carbon policy & subsidy-reform backlash matrix

| Policy Design | Fiscal Impact | Living-Cost & Backlash Profile | Political Durability |
|---|---|---|---|
| **Unrebated Fuel / Carbon Tax** | Immediate revenue boost | High rural/haulier/low-income anger; strong protest and strike trigger | Low unless paired with visible transit alternatives |
| **Carbon Fee-and-Dividend** | Revenue-neutral | Cushions lower-income households; heavy industry still lobbies intensely | Medium-High if rebate cheques arrive *before* or simultaneously with hike |
| **Industrial Cap-and-Trade / CBAM** | Moderate auction revenue | Lower direct household visibility initially; export-sector competitiveness clashes | High domestically; triggers WTO/trade friction (`international-organisations`) |
| **Clean-Tech Subsidy Blitz** | Heavy `budget_expenditure_billions` rise | Popular with construction/industry; risks fiscal deficit and grid-queue bottlenecks | High until interest rates or debt ceilings force retrenchment (`economy-finance`) |
| **Abrupt Fuel-Subsidy Removal** | Rapid deficit relief | Immediate transport/food price jump; historic trigger for mass urban unrest | Very Low unless phased with targeted cash transfers to vulnerable households |

### Compound climate–migration–unrest loop

`Multi-month drought or flood` → `Hydro/grid squeeze + crop yield drop` → `Food & utility inflation spike` → `Rural livelihood collapse & internal/border migration` → `Urban housing/water strain + regional fiscal clash` → `Sustained unrest_level rise` (hands off to `federal-regional-politics`, `crime-justice-policing`, and `society-public-opinion`).

### Engineering lead times & chokepoint constraints

Enforce physical timelines whenever a government launches emergency power builds or sanctions energy suppliers:

| Intervention / Project | Realistic Delivery Horizon | Physical Constraint |
|---|---|---|
| **Strategic Petroleum Reserve (SPR) Release** | 3–14 days | Buffers only 30–90 days of net oil imports; does not solve natural-gas or grid shortages |
| **Floating LNG Regasification Terminal (FSRU)** | 12–24 months | Requires berth dredging, pipeline tie-in, and competitive spot-cargo bidding |
| **Utility Solar / Wind + Grid Batteries** | 12–30 months | Curtailed without high-voltage transmission upgrades and permitting clearance |
| **Gas Peaker / CCGT Thermal Plant** | 18–36 months | Retains fuel import exposure and wholesale gas price volatility |
| **High-Voltage Transmission / Hydro Dam** | 4–10 years | Prone to provincial/local siting vetoes (`federal-regional-politics`) |
| **Nuclear Power Plant (Large / SMR)** | 7–14 years (large); 5–8 years (SMR) | High upfront capex, regulatory licensing, and river-cooling heatwave vulnerability |

### Resource curse & critical-mineral rules

- **Boom-bust fiscal trap:** For oil, gas, or mineral exporters (`> 25%` fiscal revenue from commodities), treat temporary price surges as volatile—locking windfalls into permanent public payrolls or patronage (`corruption-lobbying-patronage`) guarantees severe deficit shock when `commodity_index` falls `30%+`.
- **Midstream refining choke:** Owning raw lithium, cobalt, copper, or rare-earth mines does not grant supply-chain autonomy if chemical processing and refining remain concentrated in a rival state (`trade-development`, `world-global-affairs`).
- **Regional extraction friction:** Producing provinces bear localized water and land damage; unilateral central capture of mining/oil royalties rapidly lowers producing-region `loyalty_to_center` (`federal-regional-politics`).

Consult [`references/energy-grids-and-climate-loops.md`](references/energy-grids-and-climate-loops.md) for generation lead-time tables, chokepoint disruption profiles, critical-mineral refining bottlenecks, and resource-curse stabilization formulas.

## Check it

1. Run `python3 skills/runtime/sim-consistency-qa/scripts/check_sim_state.py simulation --strict` after updating energy-driven macro, fiscal, or stability fields to confirm exact sync with `WORLD_STATE.json`.
2. Verify `economy.energy_import_dependency_pct` stays in `0–100` and no large generation/grid project completes faster than real engineering lead times without an explicit sandbox cheat (`sim-cheats-sandbox`).
3. Verify price freezes or emergency utility subsidies increment `economy.budget_expenditure_billions`, while unbuffered fuel/power price shocks propagate into `economy.inflation_pct`.
4. Verify multi-week droughts, floods, or blackouts have an active causal chain in `events/ACTIVE_CHAINS.json` with linked downstream effects.

## Gotchas

- **Instant energy transitions** → declaring "the country switched to 80% renewables/nuclear this quarter" ignores transmission queues, siting permits (`federal-regional-politics`), storage needs, and 5–12 year nuclear construction timelines.
- **Costless subsidy freezes** → capping electricity or petrol prices during a global oil spike prevents immediate street protests, *only* by shifting massive hidden losses onto the national treasury or bankrupting state utilities.
- **Ignoring water–energy coupling** → droughts do not merely hurt farmers; low river levels and warm water simultaneously curtail hydroelectric dams and force nuclear/coal thermal plants to derate output.
- **Uncontested resource windfalls** → oil, gas, or lithium booms invariably trigger Dutch disease, provincial royalty fights, and patronage rent-seeking (`corruption-lobbying-patronage`) unless counteracted by a disciplined sovereign stabilization fund.
- **Sanctioning an energy supplier without a replacement route** → cutting pipeline gas or crude imports before LNG regasification, port capacity, or alternative contracts exist triggers immediate winter/summer grid stress.

## Resources

- Read [`references/energy-grids-and-climate-loops.md`](references/energy-grids-and-climate-loops.md) when sizing generation build timelines, modeling strategic energy chokepoints and critical minerals, calibrating resource-curse swings, or designing climate-hazard chains.

## Related skills

- `economy-finance`: inflation transmission, fiscal subsidies, sovereign debt, and macroeconomic output.
- `tech-science-infrastructure`: grid engineering R&D, port/rail corridors, and industrial manufacturing base.
- `trade-development`: commodity exports, LNG/mineral supply chains, embargoes, and foreign mining FDI.
- `federal-regional-politics`: resource-royalty splits, pipeline/transmission siting vetoes, and regional climate impact.
- `crisis-events`: acute disaster onset, industrial accidents, and multi-stage hazard escalation chains.

## Version notes

Last verified 2026-12-19.

- Targets `schemas/world_state.schema.json`, `schemas/country_state.schema.json`, and `schemas/event_chain.schema.json` (`v1`).
