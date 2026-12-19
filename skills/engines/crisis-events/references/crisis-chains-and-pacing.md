# Crisis Chains, Prerequisites & Anti-Repetition Pacing Reference

## Contents

- [Crisis taxonomy and prerequisite matrix](#crisis-taxonomy-and-prerequisite-matrix)
- [Multi-stage chain blueprints](#multi-stage-chain-blueprints)
- [Bounded stochastic rolls and quiet-day discipline](#bounded-stochastic-rolls-and-quiet-day-discipline)
- [Anti-repetition cooldown schedule](#anti-repetition-cooldown-schedule)
- [Compounding cascades and blame attribution](#compounding-cascades-and-blame-attribution)

## Crisis taxonomy and prerequisite matrix

Ground every crisis chain in observable geography, institutional health, or prior causal events rather than arbitrary drama:

| Category | Primary Prerequisites / Vulnerabilities | Early-Stage Fog (Layer 5) | Core Cross-Engine Spillover |
|---|---|---|---|
| `natural_disaster` | Seismic zone, coastal cyclone season, floodplain, drought (`energy-climate-resources`) | Incomplete casualties, blocked roads, patchy rural comms | Reconstruction budget (`economy-finance`), shelter/aid, infrastructure repair |
| `pandemic` | Dense transit hubs, weak public-health surveillance, cross-border outbreaks | Under-counted cases, disputed transmission rate/CFR | Lockdowns vs GDP crash, hospital load, emergency powers (`law-institutions`) |
| `industrial_accident` | Deregulated heavy industry, aging rail/chemical/nuclear plants, deferred safety inspections | Initial corporate minimization, toxic-plume uncertainty | Regulatory inquiry, regional anger, corporate liability, sector shutdown |
| `infrastructure_failure` | High `energy_import_dependency_pct`, aged power grid/telecoms, peak weather load, cyber intrusion | Grid operator vs cyber-attack ambiguity (`intelligence-espionage`) | Blackouts, cold/heat casualties, banking/payment halt, business losses |
| `political_scandal` | High `corruption_index`, donor kickbacks, covert cover-up, cabinet rivalry | Partial leak, rival spin, contested authenticity (`media-information`) | Minister resignations (`domestic-politics`), approval drop, inquiries |
| `assassination` | Extreme `polarization`, active insurgency/extremists, security lapse, foreign wetwork | Conflicting suspect claims, instant conspiracy rumors | Emergency security crackdown (`crime-justice-policing`), `succession_crisis` if leader killed |
| `succession_crisis` | Sudden leader death/incapacity, disputed heir, weak constitutional transfer rules | Factional rumor mill, palace/cabinet silence | Leadership vacuum, military/party maneuvering (`domestic-politics`, `war-military`) |
| `constitutional_crisis` | Executive defying court order, unlawful dissolution, disputed election result (`law-institutions`) | Conflicting legal claims from rival institutions | Bond spread spike, mass demonstrations, civil-service/police loyalty test |
| `economic_shock` | High `debt_to_gdp_pct`, FX reserve depletion, bank leverage, commodity spike | Initial liquidity vs insolvency uncertainty | Austerity/bailout politics (`economy-finance`), IMF talks (`international-organisations`) |
| `civil_unrest` | High `unrest_level`, inflation/fuel spike, police brutality, regional grievance | Crowd-size disputes, agent-provocateur claims | Curfews, strikes, policing escalation (`society-public-opinion`, `crime-justice-policing`) |
| `diplomatic_crisis` | Border clash, exposed espionage, treaty breach, hostage/vessel seizure | Contested incident sequence across capitals | Sanctions, ambassador recalls, backchannel talks (`diplomacy-negotiations`) |
| `military_escalation` | Active mobilization, miscalculated airstrike, proxy attack | Fog-of-war attribution & casualty estimates | `war-military` front activation, `global_tension_index` jump |
| `intelligence_leak` | Wide compartment size, whistleblower outrage, hostile hack | Disputed authenticity vs redaction battles | Liaison freeze, resignations, criminal leak probe (`intelligence-espionage`) |

## Multi-stage chain blueprints

Every crisis in `events/ACTIVE_CHAINS.json` should follow explicit stage branching where player and autonomous-actor decisions genuinely change outcomes:

### Blueprint A — Physical / Infrastructure Shock (`infrastructure_failure`)
- **Stage 1 (`latent`, severity `2`):** Grid regulator submits a departmental warning (Layer 3) about winter reserve margins and transformer backlogs. *Branch:* Funding emergency reserves or gas storage resolves or caps later severity at `2`; ignoring it leaves `next_escalation_date` live during winter cold snaps.
- **Stage 2 (`active`, severity `4`, `interrupt_skip: true`):** Cold snap trips two interconnectors; rolling blackouts hit `3.2M` homes. First 12 hours show conflicting blame (weather overload vs suspected cyber intrusion).
- **Stage 3 (`escalating`, severity `4–5`):** If emergency generators, hospital fuel priority, and neighboring power imports fail within `48–72` hours, water pumping and rail stall, raising `unrest_level` and small-business losses.
- **Stage 4 (`deescalating`, severity `2–3`):** Power restored after `3–9` days; opposition leaks the ignored Stage 1 regulator memo (`media-information`), shifting headlines from rescue to ministerial competence.
- **Stage 5 (`resolved`, severity `1`):** Parliamentary energy inquiry publishes recommendations; energy minister resigns or survives via cabinet reshuffle; grid capex added to next budget.

### Blueprint B — Political / Institutional Shock (`political_scandal`)
- **Stage 1 (`latent`, severity `1`):** Procurement kickback or covert cabinet breach exists solely as Layer 1 / Layer 3 fact (`KNOWLEDGE_LAYERS.json`).
- **Stage 2 (`active`, severity `3`, `interrupt_skip: true`):** Investigative paper publishes leaked invoices (Layer 4). Denial buys `2–4` days only if no deeper paper trail exists.
- **Stage 3 (`escalating`, severity `4`):** Second tranche of emails disproves initial denial ("the cover-up worse than the crime"); junior coalition partner demands an independent inquiry (`law-institutions`).
- **Stage 4 (`deescalating`, severity `2`):** Scapegoat minister sacked or independent prosecutor appointed; polling stabilizes after `2–4` weeks at a lower baseline (`approval -4` to `-10`).
- **Stage 5 (`resolved`, severity `1`):** Ethics statute amended or prosecutorial charges filed (`crime-justice-policing`); `political_capital` recovers slowly.

## Bounded stochastic rolls and quiet-day discipline

Use exogenous `stochastic` checks sparingly so simulated years feel authentic rather than apocalyptic:

1. **Routine Tick Baseline:** On an ordinary non-crisis day, probability of spawning a *brand-new unrelated* `severity >= 3` stochastic crisis in the focus country should remain low (`~0.5%–1.5%` per week, or roughly `1–3` major exogenous shocks per simulated year, scaled by `SETTINGS.json` difficulty).
2. **Seasonal & Geographic Weighting:** Weight exogenous natural hazards to real geography and calendar months (typhoons/hurricanes in late summer–autumn, river floods in spring thaw/monsoon, winter grid peaks in cold climates, wildfires in dry heatwaves). Never trigger a hurricane in a landlocked temperate capital.
3. **Quiet-Day Authenticity:** When skipping `7` or `30` days with no unresolved emergencies, allow uneventful stretches where only routine politics, economic drift, and scheduled deadlines occur.

## Anti-repetition cooldown schedule

Track the `resolved` date of each chain in `events/ACTIVE_CHAINS.json` before permitting a new unrelated chain of the same `category` in the same country:

| Category Group | Minimum Cooldown (Days) | Max Concurrent Active (`severity >= 3`) | Exception Rule |
|---|---|---|---|
| `pandemic`, `assassination`, `succession_crisis` | `180–365` | `1` | Only bypass via direct causal link (`caused_by_event_id`) or active `civil_war` |
| `natural_disaster`, `industrial_accident`, `constitutional_crisis` | `90–180` | `1` | Seasonal aftershocks stay inside the *same* `chain_id`, never a duplicate chain |
| `infrastructure_failure`, `political_scandal`, `intelligence_leak`, `economic_shock` | `60–120` | `1` per category (`2` combined) | Separate scandal allowed only if driven by an explicit new `player_action` violation |
| `civil_unrest`, `diplomatic_crisis`, `military_escalation` | `30–60` | Governed by live political/war state | Escalations of an ongoing dispute append to existing `chain_id` |

- **Anti-Trope Rule:** Never repeat the exact same specific disaster archetype twice in a row (e.g., two consecutive "mysterious substation explosions" or two identical "leaked hot-mic gaffes"); vary mechanisms, affected regions, and institutional actors.

## Compounding cascades and blame attribution

Real crises test institutional trust unevenly depending on perceived preventability:
- **Exogenous Act-of-Nature + Competent Response:** Early warning acted on, swift disaster relief, clear briefings → temporary **competence rally** (`government_approval +3` to `+8`, `institutional_trust +2` to `+5`, decaying over `30–60` days).
- **Exogenous Shock + Botched Response:** Delayed relief, politicized aid distribution, leader photographed on vacation → severe backlash (`approval -8` to `-18`, `unrest_level +10`).
- **Preventable Failure + Cover-Up:** Ignored safety audits or illegal orders exposed during Stage 3–4 → permanent `legitimacy` scar (`-8` to `-20`), coalition defection threat, and formal inquiry (`law-institutions`, `domestic-politics`).
