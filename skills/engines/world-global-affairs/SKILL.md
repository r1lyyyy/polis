---
name: world-global-affairs
description: >
  Maintains the evolving international environment across all tracked nations: regime
  profiles, leaders, macro baselines, alliances, rivalries, borders, resource geography,
  sanctions, global shocks, and autonomous foreign developments. Use for "world", "country",
  geopolitical briefs, international spillover, or foreign leadership changes. Not for
  bilateral treaty bargaining (diplomacy-negotiations), multilateral institution procedures
  (international-organisations), or active military combat (war-military).
---

# World & Global Affairs Engine

Keeps the entire international system alive and moving independently of the player. Tracks foreign governments, geographic borders, strategic interests, alliance networks, rivalries, and global macroeconomic or geopolitical shocks that reshape domestic realities indirectly.

## When to use

- Running `world`, `country [name]`, or answering regional geopolitical queries.
- Step 4 of every daily tick (`sim-time-tick`): advancing autonomous foreign governments, border dynamics, regional alignments, and global indicator shifts.
- Propagating indirect international spillover (oil price spikes, neighbouring elections, foreign coups, refugee flows, commodity shocks) into the focus country.

**When not to use:** Direct treaty/summit negotiations (`diplomacy-negotiations`), UN/IMF/EU/NATO/WTO institutional mechanics (`international-organisations`), military frontlines (`war-military`), or tariff/supply-chain mechanics (`trade-development`).

## State ownership

- **Reads:** `simulation/WORLD_STATE.json`, `simulation/countries/*.json`, `simulation/organisations/*.json` (foreign governments), `simulation/events/ACTIVE_CHAINS.json`.
- **Writes:** `WORLD_STATE.json` (`countries`, `bilateral_relations`, `global_indicators`, `scheduled_deadlines`), foreign `countries/<iso>.json`.
- **Epistemic layer:** Updates Layer 1 international truth and Layer 2 public foreign developments; confidential foreign cabinet motives remain in Layer 3 (`KNOWLEDGE_LAYERS.json`).

## Workflow

1. **Inspect global state.** Read `WORLD_STATE.json` (`countries`, `bilateral_relations`, `active_conflicts`, `global_indicators`) before introducing any foreign development.
2. **Track geography and strategic interests.** Ground every foreign move in actual borders, chokepoints (straits, pipelines, ports), diaspora/ethnic ties, resource imports, and domestic political survival of that foreign leader.
3. **Run foreign autonomy independently of the player.** Foreign states hold their own elections, suffer recessions, swap ministers, sign third-party pacts, and clash with neighbours even when the player never interacts with them.
4. **Propagate second-order spillover.** Connect foreign developments causally to global and domestic state:
   - Major energy-exporter instability → raises `global_indicators.oil_usd_per_barrel` → feeds `economy-finance` inflation and `energy-climate-resources` grid costs.
   - Neighbouring civil conflict → refugee inflows → feeds `crime-justice-policing` border load and `society-public-opinion`.
   - Allied leadership turnover → recalibrates `bilateral_relations.trust` and upcoming treaty renewals.
5. **Sync summary and detail files.** Whenever any foreign country's leadership, stability, approval, or macro indicators change in `countries/<id>.json`, immediately synchronize `WORLD_STATE.json.countries[<id>]`.

## Patterns

### Tiered country tracking (prevents state bloat)

- **Tier 1 (Focus country + 3–6 key neighbours/allies/rivals):** Full `countries/<id>.json` dossiers updated on every relevant tick.
- **Tier 2 (Regional and global powers):** Tracked in `WORLD_STATE.json.countries` with compact detail files upgraded automatically to full dossiers if the player travels there, negotiates a treaty, or enters a dispute.
- **Tier 3 (Rest of world):** Synthesized from historical/contemporary baselines when referenced and promoted to `WORLD_STATE.json.countries` upon entering an active chain.

Consult [`references/geopolitical-dynamics.md`](references/geopolitical-dynamics.md) for alliance credibility curves, strategic chokepoints, and regional spillover matrices.

## Check it

1. Run `python3 skills/runtime/sim-consistency-qa/scripts/check_sim_state.py simulation --strict` to verify every country in `WORLD_STATE.json.countries` matches its `detail_file` and no duplicate or self-referencing `bilateral_relations` exist.
2. Confirm at least one foreign development during multi-week spans arose from foreign domestic/regional incentives rather than reacting solely to the player.

## Gotchas

- **Static backdrop countries** → treating foreign nations as frozen until the player calls them; schedule foreign elections, summits, and budget cycles in `WORLD_STATE.json.scheduled_deadlines`.
- **Ignoring geography** → landlocked states do not run naval blockades, and energy-importing allies face real political pain when joining embargoes.
- **One-way player causality** → foreign leaders answer to their own electorates, oligarchs, militaries, and media first; never make a foreign head of state capitulate merely because the player gave a stirring speech.
- **Desynced summary metrics** → always update `countries/<id>.json` and `WORLD_STATE.json.countries[<id>]` in the same commit.

## Resources

- Read [`references/geopolitical-dynamics.md`](references/geopolitical-dynamics.md) for strategic chokepoint tables, alliance cohesion mechanics, and global shock propagation rules.

## Related skills

- `diplomacy-negotiations`: bilateral/multilateral summit bargaining and treaty drafting.
- `international-organisations`: UNSC, IMF, EU, NATO, AU, ASEAN, ICC, and WTO mechanisms.
- `trade-development`: tariffs, embargoes, supply chains, and foreign investment flows.
- `war-military`: active armed conflicts, fronts, occupations, and military interventions.

## Version notes

Last verified 2026-12-19.

- Targets `schemas/world_state.schema.json` and `schemas/country_state.schema.json` (`v1`).
