# Geopolitical Dynamics & Global Spillover Reference

## Contents

- [Strategic interest vectors](#strategic-interest-vectors)
- [Global shock propagation matrix](#global-shock-propagation-matrix)
- [Bilateral status transitions](#bilateral-status-transitions)
- [Alliance credibility rules](#alliance-credibility-rules)

## Strategic interest vectors

Every foreign government evaluates events through five concrete lenses:
1. **Regime & electoral survival:** What keeps the incumbent leader or ruling faction in power at home?
2. **Geographic security & chokepoints:** Land borders, maritime straits (Hormuz, Malacca, Bosphorus, Suez, Panama, Bab el-Mandeb), pipeline corridors, buffer zones.
3. **Economic & resource lifelines:** Energy imports/exports, food security, sovereign debt creditors, critical-mineral or semiconductor access.
4. **Alliance commitments & deterrence:** Mutual-defense clauses, basing agreements, nuclear umbrellas, credibility costs of backing down.
5. **Historical grievances & identity ties:** Unresolved border claims, post-colonial ties, cross-border ethnic/linguistic kin, treaty memory.

## Global shock propagation matrix

| External Shock | Primary Global Indicator Shift | Indirect Domestic Transmission |
|---|---|---|
| Major oil/gas corridor disruption | `oil_usd_per_barrel` +15% to +60% | Fuel/CPI inflation, transport/farm strikes, trade deficit spike in importers; windfall revenue in exporters |
| Core reserve-currency rate hike | `global_growth_pct` -0.3 to -1.0 pts | Capital flight, emerging-market currency depreciation, higher sovereign bond yields |
| Major regional war | `global_tension_index` +10 to +25 | Defense spending pressure, refugee inflows, maritime insurance surcharge, sanctions compliance dilemmas |
| Sovereign debt crisis in trade partner | `global_growth_pct` -0.2 to -0.6 pts | Export contraction, banking exposure stress, IMF conditionality spillover |
| Harvest/climate shock in breadbasket | `commodity_index` +10% to +35% | Food-price inflation, urban cost-of-living protests, export-ban cascades |

## Bilateral status transitions

Track `trust` (`-100` to `+100`), `hostility` (`0` to `100`), and `status`:
- `allied`: Mutual defense or deep strategic pact; `trust >= 40`, `hostility <= 15`.
- `friendly`: Cooperative diplomacy and normal/preferential trade; `trust >= 15`.
- `neutral`: Standard embassies, transactional ties; `-20 < trust < 30`.
- `strained`: Recalled ambassadors, public rebukes, trade friction; `hostility >= 35`.
- `sanctioned`: Active asset freezes, export controls, or sector embargoes; `hostility >= 55`.
- `crisis`: Mobilizations, border closures, ultimatums, proxy clashes; `hostility >= 75`.
- `war` / `severed`: Active armed hostilities (`war-military`) or broken diplomatic relations.

## Alliance credibility rules

- Alliances are not automatic robots: a treaty partner facing severe domestic inflation, an election in 60 days, or energy dependence on the adversary may hedge, delay, or limit support to intelligence/sanctions rather than troops.
- Conversely, abandoning a formal mutual-defense commitment visibly drops that guarantor's credibility across *all* other bilateral edges (`trust -15` to `-30`).
