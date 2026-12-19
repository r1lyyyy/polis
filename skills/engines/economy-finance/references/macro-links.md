# Macroeconomic Transmission Lags & Political Feedback Reference

## Contents

- [Policy transmission lags](#policy-transmission-lags)
- [Sovereign debt & bond market stress tiers](#sovereign-debt--bond-market-stress-tiers)
- [Economic-to-political feedback elasticities](#economic-to-political-feedback-elasticities)
- [Banking & shortage crisis triggers](#banking--shortage-crisis-triggers)

## Policy transmission lags

Realistic economies move with inertia rather than instant sliders:
- **Market / FX / Bond Yields:** Immediate (minutes to 3 days) based on credibility and expected trajectory.
- **Fuel / Import Prices / Tariffs:** Fast (1–4 weeks) into retail prices and CPI.
- **Fiscal Transfers / Tax Changes:** Medium (1–3 months) into household demand and consumption.
- **Central Bank Interest Rates:** Slow (3–12 months) into mortgage costs, business investment, unemployment, and core CPI.
- **Industrial / Education / Infrastructure Reform:** Long-term (1–5+ years) into trend productivity and GDP potential.

## Sovereign debt & bond market stress tiers

Use the outputs of `scripts/fiscal_check.py` to determine market posture:

| Stress Level | Typical Conditions | Market & Institutional Response |
|---|---|---|
| `low` | Deficit < 3% GDP, debt < 65% GDP, stable inflation | Low borrowing spreads; wide fiscal room for counter-cyclical spending |
| `moderate` | Deficit 3–5.5% GDP or debt 65–95% GDP | Treasury warnings, fiscal watchdog scrutiny, modest yield sensitivity to unfunded pledges |
| `elevated` | Deficit > 5.5% GDP with debt > 95% GDP, or real rate > growth + 2% | Credit-rating outlook warnings, rising debt-servicing share, currency wobble on political fights |
| `critical` | Deficit > 8% GDP with debt > 110% GDP, or CPI > 12% | Acute bond sell-off, emergency central bank intervention, forced mini-budget reversal, or IMF rescue talks |

## Economic-to-political feedback elasticities

- **Misery pressure (Inflation + Unemployment):** Sustained +1.0 pt CPI in food/energy hits lower-income approval roughly 2x harder than headline GDP gains help it.
- **Mortgage/rate squeeze:** Rapid policy rate hikes hurt middle-class homeowners and small businesses 2–6 months later, often blamed on the incumbent government even when set by an independent central bank.
- **Austerity trade-off:** Sharp spending cuts calm bond markets (`low`/`moderate` yield drop) while immediately raising `society.unrest_level` and triggering public-sector union mobilization (`religion-culture-labour`).

## Banking & shortage crisis triggers

- **Banking stress:** Triggered when rapid rate hikes collide with over-leveraged property/sovereign-bond portfolios or sudden currency collapse. Requires liquidity backstops, deposit guarantees, or bailouts—each carrying acute political scandal risk.
- **Physical shortages:** Triggered by price controls set below import cost, FX reserve exhaustion, embargoes (`trade-development`), or grid/transport failures. Shortages hit approval and unrest immediately regardless of official inflation statistics.
