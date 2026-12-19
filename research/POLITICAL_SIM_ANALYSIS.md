# Comparative Political Simulator Analysis

Before designing Polis's skill taxonomy, we examined how prominent political simulators, geopolitical strategy games, and narrative political RPGs model statecraft—and where each hits structural blind spots.

## 1. Comparative Systems Breakdown

| Title | Core Paradigm | Mechanical Strength | Structural Blind Spot |
|---|---|---|---|
| **Suzerain** | First-person narrative political drama | Makes fiscal and constitutional trade-offs deeply personal; cabinet ministers resign or betray over concrete decisions | Fixed storyline endpoints; lobbying and corruption handled via scripted events rather than ongoing patronage networks |
| **Victoria 3** | POP-driven socio-economic grand strategy | Politics downstream of material class, production chains, and interest-group clout | Unitary national law model; weak sub-national federalism and thin character-level diplomacy |
| **Democracy 4** | Policy-to-voter feedback web | Transparent cause-and-effect between tax/policy levers, voter groups, and political capital | Abstracted macroeconomics, sovereign debt markets, and geopolitics |
| **Geo-Political Simulator** | Hyper-detailed real-world database sandbox | Granular real budgets, intelligence, treaties, and contemporary statistics | Opaque feedback loops, fragile balance, weak narrative/media differentiation |
| **Crisis in the Kremlin** | Ideological survival & factional tightrope | Intense Politburo/faction balancing, republic autonomy pressure, coup risk | Narrow late-Cold-War scope; limited legal/judicial institutions |
| **Shadow President** | Cold War / post-Cold War executive sandbox | CIA World Factbook baseline grounding, 7-advisor filtered intelligence, tiered foreign aid | US-centric; minimal non-executive character roles |
| **Lawgivers** | Parliamentary floor & party whip sim | Individual lawmaker loyalty, floor voting, bribery, coalition arithmetic | Thin international affairs, media framing, and social unrest dynamics |
| **Rogue State Revolution** | Coup-prone micro-state management | **Minister Paradox** (competent popular ministers become coup/election rivals) and provincial demographics | Small regional scope; limited multilateral governance |
| **Hidden Agenda** | Post-revolutionary transition committee | Dialogue-driven faction triage between radical movements, military, unions, and foreign powers | Short static scenario without open-ended persistence |
| **Tropico** | Authoritarian island city-builder | Concrete trade-off between rigged/free elections, martial law, and rebel uprisings | Satirical abstraction rather than constitutional/macro realism |

## 2. How Polis Combines Their Strengths and Closes Five Genre Blind Spots

Polis adapts the best proven systems into modular skills:
- From *Suzerain* & *Hidden Agenda*: character-anchored narrative consequences, personal stakes, and cabinet friction (`character-personal-life`, `domestic-politics`).
- From *Victoria 3* & *Democracy 4*: demographic/class/material foundations driving political approval and unrest (`society-public-opinion`, `economy-finance`).
- From *Lawgivers* & *Rogue State Revolution*: parliamentary arithmetic (`seat_allocator.py`), minister-rivalry paradox, and provincial/regional tensions.
- From *Shadow President*: real-world baseline provenance (`sim-research-grounding`) and advisor/epistemic filtering (`sim-autonomous-actors`, `intelligence-espionage`).

To resolve the **six major systemic gaps** identified across the genre, Polis adds six dedicated expansion engines (`skills/expansions/`):
1. **`corruption-lobbying-patronage`** — Models transactional donors, oligarchs, regulatory capture, kickbacks, and the anti-corruption stability paradox instead of a flat modifier.
2. **`federal-regional-politics`** — Models governors, devolved legislatures, fiscal equalization fights, sub-national legal nullification, and separatism.
3. **`energy-climate-resources`** — Treats grids, energy chokepoints, critical minerals, carbon pricing, droughts, and climate migration as endogenous political-economic variables.
4. **`crime-justice-policing`** — Models police, prosecutors, organized crime, prisons, surveillance, border/immigration enforcement, and civil-liberties trade-offs.
5. **`religion-culture-labour`** — Gives trade unions, religious hierarchies, universities, and public health/education systems genuine autonomous mobilizing capacity.
6. **`international-organisations`** — Models UNSC vetoes, IMF bailout conditionality, EU/NATO/AU/ASEAN rules, ICC warrants, and WTO dispute panels.
