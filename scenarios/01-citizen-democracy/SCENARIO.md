# Scenario 01 — Manchester Commuter Rail Ballot

- **Role:** Hannah Kowalski (Rail Union Branch Clerk)
- **Country & Date:** United Kingdom · `2025-06-01` (`contemporary`)
- **Primary Engines Tested:** `sim-session-setup`, `society-public-opinion`, `character-personal-life`, `media-information`, `religion-culture-labour`

## Premise

You are an ordinary citizen and rail union branch clerk in Manchester with zero cabinet clearance, navigating household bills and local transit organizing while Westminster governs independently.

## Opening Situation

Graham Byrne leaves a handwritten overtime rota on your desk before the depot meeting: rumor says Treasury wants to freeze northern track upgrades next week.

## Verification Commands

```bash
python3 scripts/sim_cli.py status scenarios/01-citizen-democracy/simulation
python3 scripts/sim_cli.py validate scenarios/01-citizen-democracy/simulation --strict
```
