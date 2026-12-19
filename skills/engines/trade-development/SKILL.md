---
name: trade-development
description: >
  Simulates bilateral and multilateral trade flows, supply-chain bottlenecks, maritime and
  overland shipping corridors, tariffs, quotas, export controls, embargoes, sanctions and
  sanctions evasion, foreign direct investment (FDI), development assistance, and sovereign
  resource or market dependencies. Use in Step 4 of daily ticks, for trade wars, sanctions
  packages, customs shocks, or FDI/aid deals. Not for domestic fiscal budgets and central
  banks (economy-finance), WTO/IMF institutional governance (international-organisations),
  diplomatic summit bargaining (diplomacy-negotiations), or domestic factory/R&D tooling
  (tech-science-infrastructure).
---

# Trade & Development Engine

Governs the cross-border movement of goods, capital, industrial inputs, and economic coercion. Models how tariffs, embargoes, maritime bottlenecks, foreign investment, and development finance transmit real costs and leverage across borders—including the asymmetric pain, transshipment workarounds, and political retaliation that make economic statecraft messy in practice.

## When to use

- Step 4 of every daily tick (`sim-time-tick`): updating trade flows, freight bottlenecks, sanctions compliance/evasion, FDI sentiment, and disbursement of bilateral development loans or aid.
- Imposing, negotiating, or lifting tariffs, import quotas, export bans, technology export controls, financial sanctions, or maritime blockades.
- Resolving supply-chain disruptions (strait closures, port strikes, canal droughts, pipeline halts, fertilizer/grain/chip shortages).
- Evaluating foreign direct investment decisions, capital flight, tied infrastructure loans, sovereign debt restructurings with bilateral creditors, and foreign aid leverage.

**When not to use:** Domestic tax budgets, inflation accounting, and central bank rates (`economy-finance`), WTO dispute panels, IMF conditionalities, or UNSC sanctions resolutions (`international-organisations`), diplomatic summit protocol and treaty text drafting (`diplomacy-negotiations`), or domestic industrial plant/R&D construction (`tech-science-infrastructure`).

## State ownership

- **Reads:** `simulation/WORLD_STATE.json` (`countries`, `bilateral_relations`, `active_conflicts`, `global_indicators`), `simulation/countries/<id>.json` (`economy`), `simulation/economy/<id>.json`, `simulation/diplomacy/*.json`, `simulation/organisations/*.json` (trade ministries, multinationals, state trading firms, development banks).
- **Writes:** `simulation/economy/<id>.json` (`trade_balance`, `major_trade_partners`, `tariffs`, `sanctions_exposure`, `fdi_inflows`, `supply_vulnerabilities`), `simulation/diplomacy/*.json` (tariff schedules, sanctions regimes, aid/loan pacts), `WORLD_STATE.json.bilateral_relations` (`status` transitions such as `strained`/`sanctioned`, `trust`/`hostility`), `events/ACTIVE_CHAINS.json` (`economic_shock` supply chains), `documents/` (customs decrees, sanctions lists, aid MOUs).
- **Epistemic layer:** Official customs schedules, public sanctions lists, and published trade statistics enter Layer 2; shell-company evasion networks, illicit transshipment routes, and confidential sovereign loan collateral clauses stay in Layer 3 (`KNOWLEDGE_LAYERS.json`) until exposed by `intelligence-espionage` or `media-information`.

## Workflow

1. **Map bilateral dependence before moving levers.** Inspect `simulation/economy/<id>.json` and `WORLD_STATE.json.bilateral_relations` to identify who exports what, who depends on whom for non-substitutable inputs (energy, grain, fertilizer, pharma APIs, semiconductors, rare earths), and which domestic constituencies rely on export markets.
2. **Validate legal and multilateral constraints.** Check existing free-trade pacts, customs unions, and WTO/regional rules (`law-institutions`, `international-organisations`). Unilateral breaches are not auto-blocked—they proceed while triggering legal challenges, partner retaliation, or customs-union crises.
3. **Resolve incidence, lags, and third-party rerouting.**
   - **Tariffs & quotas:** Calculate domestic pass-through to consumer prices and industrial input costs (`economy-finance`), plus targeted foreign retaliation against politically pivotal export regions (`domestic-politics`, `elections-campaigns`).
   - **Sanctions & embargoes:** Distinguish unilateral from coalition measures, assess financial-clearing and maritime-insurance reach, and model third-country transshipment hubs, shadow fleets, and black-market markups (see [`references/trade-and-supply-chains.md`](references/trade-and-supply-chains.md)).
   - **Supply-chain & corridor shocks:** Apply shipping delays, war-risk insurance spikes, and inventory-runway depletion (typically `2–12 weeks` depending on commodity).
4. **Update FDI, aid, and creditor leverage.** Adjust private FDI inflows for expropriation risk, judicial predictability (`law-institutions`), infrastructure reliability (`tech-science-infrastructure`), and conflict proximity. Track bilateral development loans and aid conditions that create future diplomatic leverage.
5. **Propagate downstream shocks and persist.** Hand macro inflation, GDP, and fiscal tariff-revenue deltas to `economy-finance`, energy import shocks to `energy-climate-resources`, component cutoffs to `tech-science-infrastructure`, and bilateral strain to `world-global-affairs`. Commit via `sim-state-persistence` and log major decrees in `timeline/CHRONICLE.md`.

## Patterns

### Substitutability lag determines leverage

Economic coercion bites hardest when the target cannot swap suppliers quickly:
- **Fast swap (`2–8 weeks`):** Fungible bulk commodities with liquid spot markets (wheat, coal, standard crude oil if tankers exist)—coercion adds a `10–30%` freight/discount penalty rather than a total cutoff.
- **Medium swap (`3–12 months`):** Refined fuels, specialized fertilizers, consumer electronics, LNG cargos—creates painful seasonal or sectoral squeezes while new contracts and terminals come online.
- **Slow / structural lock-in (`1–5+ years`):** Pipeline natural gas, proprietary defense/aviation spares, leading-edge lithography/chips, sovereign USD/EUR clearing rails—inflicts compounding industrial and fiscal degradation.

### Sanctions effectiveness & evasion curve

Sanctions are a slow vise, not an instant off-switch:
1. **Shock phase (`Days 1–30`):** Currency volatility, payment-clearing freezes, panic hoarding, halted cargo bookings.
2. **Adaptation phase (`Months 2–9`):** Target sets up third-country shell importers, parallel trade corridors, local-currency barter, and shadow tankers; unit import costs rise `15–60%`, eroding real living standards and spares quality.
3. **Compounding attrition (`Year 1+`):** Capital investment, aviation/rail maintenance, and high-tech R&D slowly degrade unless the sender coalition fractures under its own energy or inflation pain.

### Secondary sanctions & coalition cohesion

Threatening third-country banks or ports with secondary penalties extends reach dramatically—but drains diplomatic `trust` with neutral states (`world-global-affairs`, `diplomacy-negotiations`) and incentivizes alternative clearing networks over multi-year horizons.

### Supply-vulnerability & corridor record

Store structural external exposures inside `simulation/economy/<id>.json` so crises, tariffs, and embargoes hit concrete dependencies rather than generic percentages:

```json
{
  "item": "lng_winter_imports",
  "top_suppliers": ["QAT", "USA", "NOR"],
  "corridor_chokepoints": ["strait_of_hormuz", "lng_regas_terminals"],
  "stockpile_days": 42,
  "substitutability_tier": "medium_3_to_12m",
  "sanctions_exposure": "low"
}
```

### FDI & development-finance triggers

- **Credibility shock (uncompensated nationalization, capital controls, court capture, or acute war risk):** Halts new greenfield FDI within `7–30 days`, triggers portfolio outflows, and widens sovereign bond yields (`economy-finance`).
- **Concessional bilateral loans & tied aid:** Finance ports, rail, or grids that domestic markets will not fund—at the cost of foreign contractor mandates, debt-service pressure, and diplomatic leverage during future refinancing negotiations (`diplomacy-negotiations`, `international-organisations`).

Consult [`references/trade-and-supply-chains.md`](references/trade-and-supply-chains.md) for tariff retaliation tables, maritime chokepoint profiles, evasion channels, and FDI/development-finance patterns.

## Check it

1. Run `python3 skills/runtime/sim-consistency-qa/scripts/check_sim_state.py simulation --strict` after altering `WORLD_STATE.json.bilateral_relations` or `events/ACTIVE_CHAINS.json` to ensure no duplicate or self-referencing country pairs.
2. Verify every major tariff hike, embargo, or corridor disruption propagates measurable second-order effects to **both** the target and the imposing state (consumer prices, input shortages, or exporter losses) in `economy-finance`.
3. Confirm sanctions regimes differentiate public Layer 2 designations from covert Layer 3 evasion networks in `KNOWLEDGE_LAYERS.json`.
4. Confirm landlocked or sanction-constrained states do not magically bypass geography without a named transit corridor, friendly intermediary, or smuggling cost markup.

## Gotchas

- **Painless unilateral sanctions** → cutting off a major trading partner or energy supplier hurts the sender's own importers, farmers, or factories too; model reciprocal pain and domestic lobby pushback.
- **Instant economic collapse from one embargo** → states hold inventories, ration foreign exchange, and reroute trade via neutral hubs; model inventory runways and gradual degradation rather than Day-2 bankruptcy.
- **Tariffs paid solely by foreigners** → import duties raise landed costs immediately for domestic firms and consumers unless domestic substitutes already have spare capacity (`tech-science-infrastructure`).
- **Ignoring maritime insurance and clearing banks** → even without a naval blockade, London/New York/EU insurance bans and correspondent-bank compliance freezes stop commercial shipping fast.
- **Free foreign aid without strings** → bilateral donors and sovereign lenders attach procurement ties, diplomatic votes, resource off-take agreements, or policy conditions; log those strings as future leverage.

## Resources

- Read [`references/trade-and-supply-chains.md`](references/trade-and-supply-chains.md) for substitutability lags, tariff incidence and retaliation patterns, sanctions evasion channels, maritime chokepoints, and FDI/creditor dynamics.

## Related skills

- `economy-finance`: domestic inflation pass-through, exchange rates, fiscal tariff revenues, and GDP shocks.
- `international-organisations`: WTO disputes, IMF bailouts, World Bank loans, EU single-market rules, and UNSC sanctions.
- `diplomacy-negotiations`: bilateral trade-agreement talks, sanctions relief bargaining, and summit concessions.
- `world-global-affairs`: global commodity indices, geopolitical chokepoints, and neutral-state alignment shifts.
- `tech-science-infrastructure`: port/rail logistics capacity and dual-use component export-control bottlenecks.
- `energy-climate-resources`: oil, gas, LNG, coal, and critical-mineral import dependencies.
- `intelligence-espionage`: tracking shell-company evasion networks and illicit dual-use smuggling.

## Version notes

Last verified 2026-12-19.

- Targets `schemas/world_state.schema.json` (`bilateral_relations`, `global_indicators`), `simulation/economy/<id>.json`, and `simulation/diplomacy/` (`v1`).
