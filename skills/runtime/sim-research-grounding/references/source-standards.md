# Research Authority Hierarchy & Uncertainty Protocol

## Contents

- [Source authority tiers](#source-authority-tiers)
- [Confidence grading rubric](#confidence-grading-rubric)
- [Future scenario projection rules](#future-scenario-projection-rules)
- [Offline host protocol](#offline-host-protocol)

## Source authority tiers

Prefer higher tiers whenever available:

| Tier | Source Type | Examples |
|---|---|---|
| **Tier 1 (Primary Institutional)** | Constitutions, parliaments, election commissions, central banks, statistical bureaus, UN/IMF/World Bank | UK Parliament, ONS, Federal Statistical Office (Destatis), IMF WEO, UN Treaty Series |
| **Tier 2 (Academic & Reference)** | Peer-reviewed history/political science, SIPRI, V-Dem, Freedom House, IISS Military Balance | SIPRI military expenditure database, historical Reichstag archives |
| **Tier 3 (Reputable Journalism)** | Newspapers of record, international wires | Reuters, AP, Financial Times, BBC, Le Monde, FAZ, Asahi Shimbun |
| **Tier 4 (Community Encyclopedias)** | Cross-checked summaries only when primary sources are unavailable | Wikipedia (verify seat counts/dates against Tier 1 where possible) |

## Confidence grading rubric

- **`high`:** Directly verified from Tier 1/2 source or verified local baseline pack matching `start_date`.
- **`medium`:** Secondary synthesis or nearest available annual data interpolated to `start_date` (note the lag in `known_uncertainties`).
- **`low`:** Reconstructed from offline model knowledge or fragmentary historical records; explicitly note what should be confirmed.
- **`projection`:** Post-present future scenario baseline; always state the baseline anchor date and key projection assumptions (e.g. demographic aging, energy transition pace, treaty continuity).

## Future scenario projection rules

When `start_date` lies beyond the host's current date:
1. Anchor real facts at the latest verified contemporary date.
2. Document 3–5 explicit transition assumptions in `research/SOURCES.json.known_uncertainties` (e.g., "Assumes EU single market intact in 2034; assumes no major European interstate war 2027–2033").
3. Tag all baseline chronicle entries `[future_projection]` so the player never mistakes speculative worldbuilding for verified fact.

## Offline host protocol

If web search is unavailable in the user's host environment:
1. Check `research/baselines/` for a bundled verified baseline file first.
2. For other real countries/dates, build the best honest baseline from training knowledge, set `url: null`, assign `confidence: "medium"` or `"low"`, and clearly tell the user which numbers are approximate so they can refine any figure before Day 1.
