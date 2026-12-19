# Scenario 04 — Autumn Gilt Squeeze

- **Role:** Keir Starmer (Prime Minister)
- **Country & Date:** United Kingdom · `2025-10-14` (`contemporary`)
- **Primary Engines Tested:** `economy-finance`, `domestic-politics`, `society-public-opinion`, `media-information`, `international-organisations`

## Premise

As Prime Minister, you have fifteen days before the Autumn Budget to reconcile a £24bn fiscal hole, restless Labour backbenchers, public-sector wage demands, and a hawkish Bank of England.

## Opening Situation

Rachel Reeves lays two folders on the Cabinet table: Option A cuts £14bn from capital budgets; Option B raises income tax thresholds and risks a 45-MP rebellion.

## Verification Commands

```bash
python3 scripts/sim_cli.py status scenarios/04-pm-economic-crisis/simulation
python3 scripts/sim_cli.py validate scenarios/04-pm-economic-crisis/simulation --strict
```
