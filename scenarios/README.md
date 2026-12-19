# Example Simulation Scenarios (`scenarios/`)

Ten complete, runnable Polis campaigns matching the evaluation archetypes in [`evals/scenario-rubric.md`](../evals/scenario-rubric.md). Each folder contains a human-readable `SCENARIO.md` brief plus a full persistent `simulation/` state tree that passes both `check_sim_state.py --strict` and `check_slop.py --strict`.

| Scenario | Starting Role | Country & Date | Type | Primary Focus |
|---|---|---|---|---|
| [`01-citizen-democracy`](01-citizen-democracy/SCENARIO.md) | Ordinary Citizen (Rail Union Clerk) | United Kingdom · 2025-06-01 | Contemporary | Grassroots civic agency, cost of living, autonomous Westminster |
| [`02-journalist-scandal`](02-journalist-scandal/SCENARIO.md) | Investigative Journalist | Republic of Montalvo · 2026-01-15 | Fictional | Port procurement kickbacks, epistemic leak layers, media framing |
| [`03-politician-parliament`](03-politician-parliament/SCENARIO.md) | Local Councillor / Parliamentary Candidate | United Kingdom · 2025-09-10 | Contemporary | By-election campaign, FPTP constituency math, party whips |
| [`04-pm-economic-crisis`](04-pm-economic-crisis/SCENARIO.md) | Head of Government (Prime Minister) | United Kingdom · 2025-10-14 | Contemporary | Stagflation, gilt sell-off, fiscal rule trade-offs, strikes |
| [`05-president-international-conflict`](05-president-international-conflict/SCENARIO.md) | Head of State (President) | Republic of Montalvo · 2026-02-03 | Fictional | Offshore gas standoff, naval crisis, sanctions & summit diplomacy |
| [`06-military-officer-civil-war`](06-military-officer-civil-war/SCENARIO.md) | Infantry Brigade Commander | Republic of Montalvo · 2026-05-18 | Fictional | Regional insurgency, civil-military IHL, coup temptation & logistics |
| [`07-diplomat-treaty-negotiation`](07-diplomat-treaty-negotiation/SCENARIO.md) | Chief Trade & Maritime Envoy | Republic of Montalvo · 2026-03-09 | Fictional | Multilateral gas/tariff treaty, private BATNAs, parliamentary ratification |
| [`08-historical-alternate-history`](08-historical-alternate-history/SCENARIO.md) | Reichstag Deputy (Zentrum) | Weimar Germany · 1929-10-29 | Historical | Wall Street Crash shock, Grand Coalition survival, Article 48 tension |
| [`09-future-political-scenario`](09-future-political-scenario/SCENARIO.md) | Energy & AI Commissioner | European Atlantic Bloc (UK) · 2034-03-01 | Future | Grid-scale AI compute rationing, carbon borders, explicit projections |
| [`10-multi-year-stability-run`](10-multi-year-stability-run/SCENARIO.md) | Finance Minister → Opposition Leader | Republic of Montalvo · 2026-01-15 → 2029-01-14 | Multi-Year (1,095d) | 3-year continuity, election turnover, debt trajectory, cheat audit/undo |

## Quick Verification

```bash
python3 scripts/sim_cli.py validate scenarios/01-citizen-democracy/simulation --strict
python3 scripts/sim_cli.py status scenarios/08-historical-alternate-history/simulation
python3 scripts/sim_cli.py fiscal scenarios/04-pm-economic-crisis/simulation/countries/UK.json
```
