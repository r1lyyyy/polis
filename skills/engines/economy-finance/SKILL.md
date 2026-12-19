---
name: economy-finance
description: >
  Simulates national and global macroeconomics: GDP growth, inflation, unemployment, central
  bank interest rates, budgets, taxation, sovereign debt, bond yields, currencies, banking
  stress, living standards, inequality, and economic-to-political feedback. Use for "economy",
  fiscal budgets, monetary policy, recessions, debt crises, or cost-of-living shocks. Not
  for tariffs and trade treaties (trade-development), energy grids (energy-climate-resources),
  or state schema validation (sim-consistency-qa).
---

# Economy & Financial Engine

Connects real macroeconomic arithmetic to political survival. Budgets, central bank rates, bond markets, inflation, unemployment, and household living standards evolve coherently—and directly drive public approval, strikes, and coalition stability.

## When to use

- Running `economy` or inspecting budgets, debt-to-GDP, inflation, unemployment, currency, or market confidence.
- Drafting/amending national budgets, tax reforms, subsidies, stimulus, or austerity packages.
- Resolving central bank rate meetings, sovereign bond sell-offs, banking crises, shortages, recessions, or cost-of-living shocks.

**When not to use:** Bilateral tariffs, embargoes, and supply-chain trade deals (`trade-development`), physical power grids and commodity extraction (`energy-climate-resources`), or IMF loan conditionality politics (`international-organisations`, though both pair during bailouts).

## State ownership

- **Reads:** `simulation/WORLD_STATE.json` (`global_indicators`, `countries`), `simulation/countries/<id>.json` (`economy`, `society`), `simulation/economy/<id>.json`.
- **Writes:** `countries/<id>.json` (`economy`), synchronized `WORLD_STATE.json.countries[<id>]` (`gdp_usd_billions`, `inflation_pct`, `unemployment_pct`, `debt_to_gdp_pct`, `government_approval` feedback), `economy/<id>.json` (budget line items, central bank minutes, market yields).
- **Epistemic layer:** Official statistical releases and market prices are Layer 2 public; confidential Treasury crisis memos or unannounced bank liquidity emergency talks are Layer 3 (`KNOWLEDGE_LAYERS.json`).

## Workflow

1. **Inspect current macroeconomic state.** Read `countries/<id>.json.economy` and `WORLD_STATE.json.global_indicators`. Never invent detached percentages.
2. **Run deterministic fiscal & debt sanity math.** Before committing a budget, tax cut, spending surge, or interest-rate move, run (path relative to this skill folder):
   ```bash
   python3 scripts/fiscal_check.py simulation/countries/<id>.json --json
   ```
   Pass `--revenue-delta`, `--expenditure-delta`, or `--rate-delta` to test proposed policy arithmetic and sovereign debt sustainability before narrating market reactions!
3. **Model central bank independence realistically.**
   - Independent central banks (`judicial_independence >= 65` and statutory mandate) raise rates when inflation stays above target regardless of PM anger—and punish political interference with immediate currency/bond sell-offs.
   - Politically captured central banks can monetize deficits, rapidly accelerating inflation and currency depreciation.
4. **Propagate macroeconomic shifts to households and politics.**
   - Rising inflation + stagnant wages → lowers `government_approval`, raises `society.unrest_level`, fuels `religion-culture-labour` wage strikes.
   - Unfunded deficits at high `debt_to_gdp_pct` (>95%) → spikes bond yields, pressures currency, forces either spending cuts, tax hikes, or `international-organisations` (IMF) talks.
   - Banking/credit crunches → contract GDP over 2–4 quarters rather than disappearing next Tuesday.
5. **Sync and persist.** Update `countries/<id>.json` AND `WORLD_STATE.json.countries[<id>]` atomically so `check_sim_state.py` sees zero divergence.

## Patterns

### Fiscal policy verification CLI

```bash
# Baseline fiscal health & debt trajectory
python3 scripts/fiscal_check.py simulation/countries/UK.json

# Stress-test a $35B unfunded spending package + 0.5% rate hike
python3 scripts/fiscal_check.py simulation/countries/UK.json \
  --expenditure-delta 35 --rate-delta 0.5 --json
```

Consult [`references/macro-links.md`](references/macro-links.md) for lag timings (monetary vs fiscal transmission), sovereign bond stress thresholds, and living-standard political elasticities.

## Check it

1. Run `python3 scripts/fiscal_check.py simulation/countries/<id>.json --json` and verify `fiscal_stress_level`, `deficit_pct_gdp`, and `projected_debt_to_gdp_1y` match the narrated Treasury briefing.
2. Run `python3 skills/runtime/sim-consistency-qa/scripts/check_sim_state.py simulation --strict` to confirm `WORLD_STATE.json` and `countries/<id>.json` economic figures match within `0.05`.

## Gotchas

- **Free-lunch budgets** → cutting taxes and doubling spending simultaneously with zero bond-market or inflation reaction; always run `fiscal_check.py` to expose the deficit and debt trajectory.
- **Instant GDP miracles** → an infrastructure or education bill does not boost GDP by +4% next week; separate immediate fiscal demand effects (1–2 quarters) from supply-side productivity gains (2–5 years).
- **Ignoring currency constraints** → countries borrowing in a foreign currency or pegged exchange rate face far tighter balance-of-payments limits than reserve-currency issuers.
- **Forgetting to sync `WORLD_STATE.json`** → editing only `countries/<id>.json` causes `check_sim_state.py` to fail on metric divergence.

## Resources

- Read [`references/macro-links.md`](references/macro-links.md) for inflation/unemployment transmission lags, bond-vigilante thresholds, banking crisis cascades, and political approval elasticities.
- Run `python3 scripts/fiscal_check.py --help` for deterministic fiscal & debt-trajectory modeling.

## Related skills

- `trade-development`: tariffs, trade balances, FDI, and supply-chain shocks.
- `energy-climate-resources`: energy price shocks, grid outages, and carbon taxation.
- `international-organisations`: IMF bailouts, World Bank loans, Eurozone/regional fiscal rules.
- `society-public-opinion`: cost-of-living resentment, inequality, and strike waves.

## Version notes

Last verified 2026-12-19.

- `fiscal_check.py` uses Python 3.10+ stdlib only and reads `schemas/country_state.schema.json` (`v1`).
