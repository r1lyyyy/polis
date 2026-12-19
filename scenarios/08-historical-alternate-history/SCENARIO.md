# Scenario 08 — Berlin, Black Tuesday — October 1929

- **Role:** Walter Becker (Reichstag Budget Committee Deputy (Zentrum))
- **Country & Date:** German Reich (Weimar Republic) · `1929-10-29` (`historical`)
- **Primary Engines Tested:** `history-timeline`, `sim-research-grounding`, `domestic-politics`, `economy-finance`, `law-institutions`

## Premise

Anchored strictly on verified October 1929 Weimar baseline facts with zero hindsight railroading: can a Zentrum budget-committee deputy broker a fiscal compromise that keeps the Grand Coalition alive?

## Opening Situation

Telegraph slips from the Berlin Boerse pile up outside Committee Room 4 as SPD and DVP deputies shout over a 0.5% unemployment-insurance surcharge.

## Verification Commands

```bash
python3 scripts/sim_cli.py status scenarios/08-historical-alternate-history/simulation
python3 scripts/sim_cli.py validate scenarios/08-historical-alternate-history/simulation --strict
```
