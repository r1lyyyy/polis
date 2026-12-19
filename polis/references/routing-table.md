# Full Routing Table — Every Authored Skill

## Contents

- [Runtime skills](#runtime-skills-skillsruntime)
- [Core engine skills](#core-engine-skills-skillsengines)
- [Expansion engine skills](#expansion-engine-skills-skillsexpansions)
- [Multi-skill composition patterns](#multi-skill-composition-patterns)
- [Boundaries and disambiguation traps](#boundaries-and-disambiguation-traps)

Every entry below maps to a real folder at `skills/<category>/<name>/SKILL.md`. Load the primary owner for the active step and add companion skills only when their state domain actually mutates.

## Runtime skills (`skills/runtime/`)

| Skill | Triggers (`says:` / commands / state signals) | Companions |
|---|---|---|
| `sim-session-setup` | "new game", "start a campaign", character creation, choose country/date/role, scenario setup, difficulty selection, cold-start onboarding | `sim-research-grounding`, `sim-state-persistence`, `sim-anti-slop` |
| `sim-time-tick` | `next`, `next day`, `advance N days`, `skip N`, `skip to [date]`, `pause`, `resume`, `slow time`, `fast forward`, `today`, daily tick loop | `sim-autonomous-actors`, `sim-consistency-qa`, `sim-state-persistence` |
| `sim-state-persistence` | `save`, `load`, `saves`, `documents`, backup/recovery, corrupt JSON, schema migration, session resume from `simulation/WORLD_STATE.json` | `sim-consistency-qa` |
| `sim-autonomous-actors` | independent NPC/government/party/foreign actions, "what is the opposition doing?", epistemic layers, subagent delegation for opposing actors | `sim-time-tick`, `intelligence-espionage` |
| `sim-consistency-qa` | validate world state, contradictory dates/seats/budgets/territory, invariant audit, `check_sim_state.py`, post-tick verification | `sim-state-persistence`, `law-institutions` |
| `sim-anti-slop` | name check, prose/headline/dialogue QA, eliminate AI clichés, edit banned-name/phrase DB, `check_slop.py`, character voice continuity | `media-information`, `character-personal-life` |
| `sim-cheats-sandbox` | `cheats`, `enable cheats`, `disable cheats`, `set`, `give`, `trigger`, `spawn`, `teleport`, `god mode`, `rewrite history`, `force outcome`, `undo cheat` | Target domain engine + `sim-consistency-qa` |
| `sim-research-grounding` | real-world baseline lookup, historical snapshot verification, citation audit, uncertainty bounds for future scenarios, `research/SOURCES.json` | `history-timeline`, `sim-session-setup` |

## Core engine skills (`skills/engines/`)

| Skill | Triggers (`says:` / commands / state signals) | Companions |
|---|---|---|
| `world-global-affairs` | `world`, `country [name]`, international order, geopolitics, alliances, rivalries, global shocks, foreign country leadership/stability | `diplomacy-negotiations`, `trade-development`, `international-organisations` |
| `domestic-politics` | `government`, `politics`, cabinet reshuffle, legislation, parliamentary whip, party factions, approval ratings, political capital, no-confidence vote, succession | `law-institutions`, `elections-campaigns`, `federal-regional-politics` |
| `media-information` | `media`, headlines, newspapers, TV/radio, social media, press conference, PR spin, investigative leaks, misinformation, international coverage | `sim-anti-slop`, `society-public-opinion`, `intelligence-espionage` |
| `war-military` | `military`, order of battle, mobilization, war, invasion, fronts, occupation, insurgency, civil war, coup, casualties, ceasefire, armistice, IHL | `intelligence-espionage`, `diplomacy-negotiations`, `economy-finance` |
| `economy-finance` | `economy`, GDP, inflation, unemployment, interest rates, central bank, budget, taxes, public debt, bond crisis, currency, cost of living, recession | `trade-development`, `energy-climate-resources`, `society-public-opinion` |
| `elections-campaigns` | `polls`, election day, constituency race, electoral system (FPTP/PR/MMP/IRV), campaigning, debates, endorsements, financing, coalition talks, recounts, disputed vote | `domestic-politics`, `media-information`, `society-public-opinion` |
| `society-public-opinion` | demographics, social classes, regional sentiment, public trust, polarization, protests, strikes, civil unrest, social movements, cultural shifts | `religion-culture-labour`, `crime-justice-policing`, `media-information` |
| `intelligence-espionage` | `intelligence`, espionage, covert ops, counterintelligence, classified briefs, compartmentalized secrets, leaks, attribution, exposure, humint/sigint | `sim-autonomous-actors`, `war-military`, `diplomacy-negotiations` |
| `law-institutions` | constitution, legality check, courts, judicial review, statutory process, jurisdictional limits, treaties in domestic law, illegal executive orders, impeachment | `domestic-politics`, `crime-justice-policing`, `international-organisations` |
| `diplomacy-negotiations` | `diplomacy`, summits, bilateral/multilateral talks, treaties, ambassadors, foreign leader personas, confidential backchannels, diplomatic leverage | `world-global-affairs`, `international-organisations`, `trade-development` |
| `character-personal-life` | `profile`, `relationships`, `journal`, `meet`, `call`, `message`, `travel to`, `attend`, family, friendships, rivals, personal finances, career, NPC memory | `sim-anti-slop`, `domestic-politics` |
| `crisis-events` | `events`, disasters, pandemics, industrial accidents, grid failures, assassinations, scandals, constitutional crises, multi-stage causal event chains | Affected domain engines + `media-information` |
| `tech-science-infrastructure` | R&D, scientific breakthroughs, telecoms, railways/ports, industrial capacity, AI/semiconductor competition, strategic infrastructure dependencies | `economy-finance`, `energy-climate-resources`, `trade-development` |
| `trade-development` | tariffs, supply chains, embargoes, sanctions impact, foreign direct investment, development aid, resource import dependence, commercial treaties | `economy-finance`, `world-global-affairs`, `international-organisations` |
| `history-timeline` | `timeline`, `history`, chronological chronicle, historical baseline vs alternate-history divergence, counterfactual branching, era transitions | `sim-research-grounding`, `sim-state-persistence` |

## Expansion engine skills (`skills/expansions/`)

| Skill | Triggers (`says:` / commands / state signals) | Companions |
|---|---|---|
| `corruption-lobbying-patronage` | lobbying, campaign donors, oligarchs, kickbacks, patronage networks, regulatory capture, graft investigations, anti-corruption backlash | `domestic-politics`, `law-institutions`, `media-information` |
| `federal-regional-politics` | state governors, provincial premiers, devolved parliaments, municipal mayors, fiscal transfers, regional nullification, separatism/autonomy | `domestic-politics`, `law-institutions`, `society-public-opinion` |
| `energy-climate-resources` | power grid, oil/gas/nuclear/renewables, droughts, climate shocks, carbon taxes, critical minerals, resource curse, environmental regulation | `economy-finance`, `tech-science-infrastructure`, `trade-development` |
| `crime-justice-policing` | police, prosecutors, organized crime, cartels, prisons, surveillance, border/immigration enforcement, civil liberties, martial law policing | `law-institutions`, `society-public-opinion`, `corruption-lobbying-patronage` |
| `religion-culture-labour` | trade unions, general strikes, religious hierarchies, churches/mosques/temples, universities, public health, education systems, civic blocs | `society-public-opinion`, `domestic-politics`, `economy-finance` |
| `international-organisations` | UN, UNSC veto, IMF bailout/conditionality, World Bank, EU, NATO, AU, ASEAN, ICC warrants, WTO trade disputes, multilateral sanctions | `diplomacy-negotiations`, `world-global-affairs`, `trade-development` |

## Multi-skill composition patterns

- **Daily tick (`next`):** `sim-time-tick` + `sim-autonomous-actors` → active domain engines → `media-information` → `sim-consistency-qa` + `sim-anti-slop` → `sim-state-persistence`.
- **Investigative journalist chasing a procurement scandal:** `character-personal-life` + `corruption-lobbying-patronage` + `media-information` + `intelligence-espionage` (epistemic leaks) + `sim-anti-slop`.
- **PM fighting a sovereign bond & inflation crisis:** `economy-finance` + `domestic-politics` + `international-organisations` (IMF if needed) + `society-public-opinion` + `media-information`.
- **Election night & coalition talks:** `elections-campaigns` (`seat_allocator.py`) + `domestic-politics` + `media-information` + `history-timeline`.
- **Civil war / coup emergency:** `war-military` + `law-institutions` + `domestic-politics` + `intelligence-espionage` + `crisis-events`.

## Boundaries and disambiguation traps

- **"Run a poll" vs "Hold a no-confidence vote":** Polling and elections belong to `elections-campaigns`; parliamentary confidence votes and cabinet formation belong to `domestic-politics`.
- **"Arrest an opposition leader":** Legality/warrant authority belongs to `law-institutions`; police/prosecutor execution belongs to `crime-justice-policing`; political fallout belongs to `domestic-politics` and `media-information`.
- **"Leak a cabinet memo to a reporter":** Secrecy/attribution/counterintelligence belongs to `intelligence-espionage`; publication, editorial spin, and public belief belong to `media-information`.
- **"Impose an oil embargo":** Diplomatic decision and sanctions coalitions belong to `diplomacy-negotiations` / `international-organisations`; supply-chain and price impacts belong to `trade-development` and `energy-climate-resources`.
- **"Force election win / add $10B":** Never resolve as normal gameplay; route strictly to `sim-cheats-sandbox`.
