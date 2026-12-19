# Demographics, Social Cleavages & Civil Unrest Reference

## Contents

- [Social strata and sensitivity matrix](#social-strata-and-sensitivity-matrix)
- [Regional, urban-rural, and identity cleavages](#regional-urban-rural-and-identity-cleavages)
- [Collective-action lifecycle and decay curves](#collective-action-lifecycle-and-decay-curves)
- [Policing posture and repression outcomes](#policing-posture-and-repression-outcomes)
- [Demographic shifts and population movements](#demographic-shifts-and-population-movements)
- [Cross-engine linkage table](#cross-engine-linkage-table)

## Social strata and sensitivity matrix

Do not model public opinion as one homogeneous pool. Map every focus country's population onto its real socioeconomic groups, adapting labels to the era and country:

| Stratum | Primary Material Sensitivities | Typical Political Leverage | Mobilization Pattern |
|---|---|---|---|
| **Urban Salaried & Professional Class** | Income tax, mortgage/rent costs, rule of law, press/civil liberties, school quality | Media influence, donor funding, civil-service compliance, suburban swing votes | Petitions, weekend marches, legal challenges, electoral defection |
| **Industrial, Transport & Service Workers** | Food/fuel/utility inflation, real wages, layoffs, workplace safety, pension age | Strike power over ports, rail, energy, logistics, and manufacturing | Union-led walkouts, wildcat strikes, transport blockades, picket lines |
| **Informal & Precarious Workers** | Staple food prices, transport fares, municipal policing, cash subsidies | Sudden street mass in dense urban districts; low formal union mediation | Flash protests, market closures, looting/riots when subsistence snaps |
| **Rural & Agricultural Producers** | Fuel/fertilizer costs, crop prices, water/drought, import tariffs, land tenure | Highway/capital tractor blockades, food-supply disruption, regional MPs | High-visibility logistical blockades, long-memory partisan realignment |
| **Pensioners & Fixed-Income Households** | CPI inflation, healthcare access, pension indexing, heating/energy bills | High voter turnout, moral framing in national media | Rarely rioting; devastating in elections and approval polls |
| **Youth & University Students** | Youth unemployment, tuition/housing, conscription, civil rights, climate | High time availability, digital virality, rapid street mobilization | Campus sit-ins, evening marches, decentralized digital flashmobs |
| **Business Owners & Asset Holders** | Corporate tax, interest rates, labor unrest, regulatory predictability, property rights | Investment strike, capital flight, party financing, chamber lobbying | Quiet capital reallocation, media op-eds, backroom pressure on ministries |

## Regional, urban-rural, and identity cleavages

Track localized grievances in `countries/<id>.json.regions[]` (`loyalty_to_center`, `unrest`, `autonomy_level`):

- **Capital vs. hinterland divide:** Subsidizing capital-city transit or bread prices while starving provincial infrastructure widens rural alienation and lowers provincial `loyalty_to_center` even if national headline approval looks steady.
- **Resource-producing peripheries:** Regions supplying oil, gas, minerals, or hydro power resent fiscal extraction when local roads, clinics, and jobs lag national averages.
- **Linguistic, religious, or ethnic minorities:** Policies touching language of instruction, policing bias, redistricting, or religious observance trigger sharper, longer-lasting trust erosion than purely fiscal disputes.
- **Post-industrial rust belts:** Plant closures create concentrated multi-generational unemployment; national GDP growth in tech or finance hubs does not offset local collapse.

## Collective-action lifecycle and decay curves

Every entry in `society.active_protests` follows a causal arc rather than staying static forever:

1. **Incubation (days to months):** Structural strain (`inflation_pct`, `unemployment_pct`, `corruption_index`, rights restrictions) builds grievance while `institutional_trust` erodes.
2. **Ignition (1–3 days):** A concrete focal event coordinates shared anger (budget passage, fuel hike, leaked corruption tape, contested election tally, police killing, conscription decree).
3. **Expansion or containment (days 3–21):**
   - **Expands** if multiple strata cross-coalition (e.g., students + transport unions + middle-class professionals), if the government responds with clumsy arrogance or disproportionate violence, or if media coverage amplifies moral shock.
   - **Contained** if grievance stays confined to one small sector, if rival partisan blocs view protesters with hostility (high `polarization`), or if the government offers timely, face-saving concessions.
4. **Rhythm and attrition (weeks 3+):**
   - Weekday crowds drop as wage earners return to work; crowds spike on weekends, holidays, or anniversary dates.
   - Severe winter weather, monsoon rains, or extreme heat depress turnout naturally (`-20%` to `-45%`).
   - Strike funds and household savings deplete after 10–21 days of unpaid walkouts; without visible concessions or fresh triggers, `unrest_level` decays by `2–5` points per quiet week.
5. **Resolution:** Ends via negotiated settlement, partial concession + exhaustion, electoral outlet, successful coercive suppression (leaving high latent resentment and low `institutional_trust`), or escalation into systemic crisis (`crisis-events` / `war-military`).

## Policing posture and repression outcomes

Coordinate directly with `crime-justice-policing` and `law-institutions` whenever the state responds to unrest:

| State Posture | Immediate Turnout Effect | Trust & Legitimacy Delta | Escalation / Backfire Risk |
|---|---|---|---|
| **Negotiated facilitation** (permitted routes, liaison officers) | Slight rise or steady peaceful turnout | `institutional_trust` `+1` to `+3` | Low; denies radicals a martyr narrative |
| **Passive containment** (cordons around ministries, minimal arrests) | Holds steady; relies on attrition | Neutral (`-1` to `+1`) | Low–Moderate; risks perception of weakness if blockades persist |
| **Administrative/legal pressure** (injunctions, fines, strike bans) | Reduces formal union participation; pushes some wildcat defiance | `-2` to `-5` among targeted strata | Moderate; triggers court battles (`law-institutions`) |
| **Heavy riot suppression** (tear gas, batons, mass detentions, curfews) | Short-term drop if coercive monopoly holds; surge if outrage spreads | `-5` to `-15`; sharp `polarization` jump | High backfire if peaceful civilians or students are injured on camera |
| **Lethal force / live fire / communications blackout** | Either terrifies streets quiet (authoritarian shock) or ignites Stage 5 rupture | Catastrophic trust collapse (`-15` to `-35`), severe diplomatic fallout | Extreme; tests military/police loyalty (`war-military`, `crime-justice-policing`) |

## Demographic shifts and population movements

Slow demographic realities reshape politics over months and years, while sudden displacement acts as an immediate shock:

- **Internal urbanization:** Young workers leave rural provinces for metro hubs → rising urban rent/housing resentment + shrinking rural tax base and clinic/school closures.
- **Aging and dependency squeeze:** Growing pensioner share increases fiscal pressure on healthcare and retirement budgets (`economy-finance`) while raising political resistance to pension reforms.
- **Youth bulge with weak job creation:** High cohorts of educated unemployed young adults lower the personal opportunity cost of prolonged street mobilization.
- **Emigration / brain drain:** Sustained economic decay, repression, or conscription drives doctors, engineers, and skilled youth abroad → erodes `tech-science-infrastructure` capacity and public-service delivery.
- **Refugee & IDP inflows (war, famine, disaster):**
  - Immediate pressure concentrates on border regions and low-income urban neighborhoods (housing, emergency shelters, schools, clinics).
  - Manageable with international aid and central fiscal transfers (`trade-development`, `international-organisations`); unmanaged concentration spikes local `regions[].unrest`, `polarization`, and populist electoral salience (`elections-campaigns`).

## Cross-engine linkage table

| Society / Public Opinion Event | Target Engine | Concrete Downstream Effect |
|---|---|---|
| Sustained port, rail, or logistics strike (`>= 3 days`) | `economy-finance`, `trade-development` | Freight backlog, local price upticks, daily GDP output drag |
| Protest clash, curfew, or mass arrest wave | `crime-justice-policing`, `law-institutions` | Police overtime/morale strain, court docket backlog, rights challenges |
| Union-wide general strike or church-backed march | `religion-culture-labour` | Formal federation strike funds, institutional endorsements or splits |
| Regional loyalty drops `< 35` with rising `regions[].unrest` | `federal-regional-politics` | Governor defiance, emergency autonomy demands, separatist organizing |
| Prolonged Stage 3–4 unrest (`unrest_level >= 55`) | `domestic-politics`, `elections-campaigns` | Coalition jitters, political capital drain, approval drop, protest-party polling surge |
| Competing crowd counts or viral crackdown footage | `media-information` | Divergent Layer 4 headlines, partisan framing wars, international scrutiny |
| Unrest crosses Stage 5 with security-force split | `crisis-events`, `war-military` | Escalates `civil_unrest` chain toward insurrection, emergency military deployment, or coup risk |
