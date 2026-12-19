---
name: sim-research-grounding
description: >
  Establishes factual real-world country profiles, constitutions, leadership, electoral
  systems, economies, militaries, treaties, media outlets, and historical snapshots for any
  selected starting date, recording citations, confidence levels, and uncertainties in
  research/SOURCES.json. Use during campaign setup for real countries, historical lookups,
  or verifying baseline political facts. Not for post-divergence simulated chronicle entries
  (history-timeline) or prose style checks (sim-anti-slop).
---

# Research Grounding & Factual Baselines

Realism begins with accurate baselines. This skill gathers verified real-world political, constitutional, economic, military, demographic, and media facts matching the chosen `start_date`, logs provenance in `simulation/research/SOURCES.json`, and strictly separates factual history from simulated divergence.

## When to use

- Initializing a real-world country for a historical, contemporary, or near-future campaign (`sim-session-setup`).
- Looking up authentic constitutional rules, electoral formulas, treaties, real media outlets, or historical events prior to `start_date`.
- Documenting explicit assumptions and confidence levels for future scenarios.

**When not to use:** Recording post-`start_date` alternate-history divergence (`history-timeline`), inventing fictional countries without real-world claims (`sim-session-setup` + `sim-anti-slop`), or validating JSON state invariants (`sim-consistency-qa`).

## State ownership

- **Reads:** Existing `research/baselines/*.json` (when available), web/archive sources via host research tools.
- **Writes:** `simulation/research/SOURCES.json`, initial baseline blocks in `simulation/countries/*.json`, `simulation/media/MEDIA_ECOSYSTEM.json`, and `[historical_baseline]` entries in `simulation/timeline/CHRONICLE.md`.
- **Epistemic layer:** Establishes Layer 1 & Layer 2 pre-`start_date` ground truth with explicit confidence grades (`high` | `medium` | `low` | `projection`).

## Workflow

1. **Anchor strictly to `start_date`.** Never use 2026 leaders, borders, currencies, or laws in a 1929 or 1975 scenario, and never inject knowledge of post-`start_date` real-world events into NPCs.
2. **Prioritize authoritative sources** (see [`references/source-standards.md`](references/source-standards.md)):
   - Official constitutions, parliamentary records, election commissions, central banks, and national statistical offices (ONS, BEA, Eurostat, IMF, World Bank).
   - International treaty registries (UN Treaty Series, NATO/EU/AU/ASEAN primary documents).
   - Academic histories and reputable newspapers of record.
3. **Verify before asserting.** If the host has web search, run targeted queries for the exact country and `start_date`. If the host has **no network access**, use local `research/baselines/` if available or clearly flag recalled baseline figures as `confidence: "medium"` or `"low"` in `SOURCES.json`—never fabricate URLs or pretend a live search ran.
4. **Log provenance in `research/SOURCES.json`.** Every baseline claim set records `source_id`, `title`, `publisher`, `retrieved_date`, `confidence`, `claims_supported`, and `known_uncertainties`.
5. **Mark future scenarios transparently.** For dates after the host's present date, anchor from the latest verified contemporary snapshot and mark every projected trend (demographics, climate, leaders, debt) as `confidence: "projection"` in `SOURCES.json` and `[future_projection]` in `divergence_log`.

## Patterns

### Minimum baseline profile checklist for a real country

- **Constitutional & Political:** Regime type, written/uncodified constitution, head of state, head of government, cabinet structure, legislative chambers, electoral system, exact seat counts from the last election before `start_date`, next scheduled election date.
- **Economic & Fiscal:** Currency, GDP, growth, CPI inflation, unemployment, central bank policy rate, revenue/expenditure, debt-to-GDP, major export/import dependencies.
- **Military & Security:** Active/reserve personnel, defense budget % GDP, nuclear/alliance posture, active deployments or border disputes as of `start_date`.
- **Media & Society:** 4–6 real major newspapers/broadcasters/outlets with genuine ownership and editorial slants, major unions/churches/regional blocs, key demographic/regional tensions.

## Check it

1. Confirm `simulation/research/SOURCES.json` parses cleanly and lists `baseline_date == WORLD_STATE.json.start_date`.
2. Confirm no simulated post-`start_date` event is presented as real history and no fabricated URL appears in `SOURCES.json`.

## Gotchas

- **Hindsight contamination in historical scenarios** → in October 1929 Germany, nobody knows the 1930 or 1933 election outcomes; restrict all NPC expectations to what was known on `start_date`.
- **Invented citations** → never fabricate URLs, IMF report numbers, or parliamentary vote totals; mark uncertain items in `known_uncertainties` with honest `confidence` grades.
- **Outdated contemporary baselines** → always check the host's current date and verify who holds office on `start_date` rather than assuming multi-year-old leaders remain in power.
- **Forcing real history after `start_date`** → once Day 1 begins, future events must emerge causally from simulation state, not railroaded real-world scripts.

## Resources

- Read [`references/source-standards.md`](references/source-standards.md) for the source authority hierarchy, confidence rubric, and offline/future scenario protocol.

## Related skills

- `sim-session-setup`: consumes verified baselines to populate Day 1 state.
- `history-timeline`: tracks divergence once the simulation moves past `start_date`.
- `sim-anti-slop`: ensures real historical names and authentic organisations are exempted from banned-name triggers while invented extras stay grounded.

## Version notes

Last verified 2026-12-19.

- Targets `schemas/research_sources.schema.json` (`v1`).
