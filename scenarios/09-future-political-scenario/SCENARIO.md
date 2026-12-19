# Scenario 09 — North Sea Grid & Compute Compact (2034)

- **Role:** Priya Subramanian (Secretary of State for Energy & Compute Infrastructure)
- **Country & Date:** United Kingdom · `2034-03-01` (`future`)
- **Primary Engines Tested:** `tech-science-infrastructure`, `energy-climate-resources`, `international-organisations`, `sim-research-grounding`

## Premise

An explicitly projected 2034 future scenario where grid reserve margins, AI datacenter power demand, nuclear interconnectors, and household utility bills collide across the North Sea.

## Opening Situation

Your permanent secretary hands over the 07:00 National Grid forecast: if North Sea wind stays calm past Friday, either three AI training campuses throttle down or industrial tariffs spike.

## Verification Commands

```bash
python3 scripts/sim_cli.py status scenarios/09-future-political-scenario/simulation
python3 scripts/sim_cli.py validate scenarios/09-future-political-scenario/simulation --strict
```
