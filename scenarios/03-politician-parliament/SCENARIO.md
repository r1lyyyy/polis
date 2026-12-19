# Scenario 03 — West Midlands By-Election Bid

- **Role:** Tariq Mahmood (City Councillor & Prospective Parliamentary Candidate)
- **Country & Date:** United Kingdom · `2025-09-10` (`contemporary`)
- **Primary Engines Tested:** `elections-campaigns`, `domestic-politics`, `character-personal-life`, `media-information`

## Premise

You are a city councillor trying to overturn a 6,800-vote Labour majority in a 36-day parliamentary by-election while national polls shift independently.

## Opening Situation

Your campaign agent drops a stack of canvassing clipboards on the folding table: internal returns put you 7 points behind with five weeks to polling day.

## Verification Commands

```bash
python3 scripts/sim_cli.py status scenarios/03-politician-parliament/simulation
python3 scripts/sim_cli.py validate scenarios/03-politician-parliament/simulation --strict
```
