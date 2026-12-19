---
name: religion-culture-labour
description: >
  Models organized civic institutions and public-service ecosystems acting as autonomous
  political mobilizers: trade unions and sectoral or general strikes, religious hierarchies
  and faith blocs, universities and student movements, public health and education service
  delivery, and cultural institutions. Use during Step 5 of daily ticks, when wage disputes
  spark walkouts, clergy or campuses mobilize, or hospital and school strain erodes
  legitimacy. Not for raw demographic polling (society-public-opinion), partisan cabinet
  procedure (domestic-politics), or riot policing (crime-justice-policing).
---

# Religion, Culture & Labour Engine

Gives civil society real institutional muscle. Unorganized public frustration flares and fades; organized institutions—trade unions with strike funds and infrastructure chokepoints, religious hierarchies with weekly pulpits and welfare networks, universities with concentrated youth cohorts, and health/education workforces—sustain pressure across months, reshape elections, and paralyze governments that misjudge them.

## When to use

- Step 5 of a daily tick (`sim-time-tick`) when unions ballot for strikes, clerical authorities endorse or condemn policy, student federations mobilize campuses, or public health and education services degrade under austerity or staffing shortages.
- Negotiating public-sector wage settlements, pension/labour-law reforms, church–state bargains, tuition/university autonomy bills, or cultural-institution governance.
- Evaluating when organized civic blocs amplify protests, split along moderate-vs-militant factions, or exhaust their strike funds and public sympathy.

**When not to use:** Aggregate demographic polling and unorganized public mood (`society-public-opinion`), legislative floor procedure (`domestic-politics`), street crowd control and arrests (`crime-justice-policing`), or macroeconomic wage-inflation modeling (`economy-finance`).

## State ownership

- **Reads:** `simulation/WORLD_STATE.json`, `simulation/countries/<id>.json` (`economy`, `society`, `regions[]`, `executive`), `simulation/organisations/*.json` (`labour_union`, `religious_institution`, `civil_society_ngo`, `government_department` for health/education), `simulation/political_parties/*.json`, `simulation/relationships/GRAPH.json`.
- **Writes:** `organisations/*.json` (union/church/student/cultural `resources.budget_index`, `influence_index`, `organizational_cohesion`, `active_initiatives`), `countries/<id>.json` (`society.unrest_level`, `society.polarization`, `society.institutional_trust`, `society.active_protests`, `economy.gdp_growth_pct` on major strikes, `economy.budget_expenditure_billions` on wage/service deals), `WORLD_STATE.json` (`countries[<id>]` synchronized stability/approval/macro, `scheduled_deadlines` for strike ballots, synods, and academic-term openings), `events/ACTIVE_CHAINS.json` (`civil_unrest`, `economic_shock`), `documents/` (collective bargaining agreements, pastoral letters, strike notices, campus charters).
- **Epistemic layer:** Strike ballots, pastoral statements, hospital wait-time reports, and university shutdowns enter Layer 2. Backchannel union-ministry offers, internal clerical faction disputes, and strike-fund solvency figures remain Layer 3 (`KNOWLEDGE_LAYERS.json`).

## Workflow

1. **Inspect institutional capacity and seasonality.** Read `organisations/*.json` (`labour_union`, `religious_institution`, `civil_society_ngo`) for membership reach, strike-fund runway (`resources.budget_index`), internal unity (`organizational_cohesion`), and calendar timing (academic terms for students, harvest/winter peaks for utilities/transport, religious festivals for faith mobilization).
2. **Evaluate material and normative triggers.** Connect concrete pressures to institutional action: `inflation_pct` outrunning public/private wages, pension or dismissal-law changes, clinic/school budget cuts, religious-education or family-law disputes, tuition hikes, or heavy-handed policing of peer activists (`crime-justice-policing`).
3. **Resolve mobilization, bargaining, or fracture.**
   - **Trade unions:** Progress cleanly from grievance → formal ballot → targeted/rolling sectoral strike → sympathy or general strike—or negotiated settlement / statutory back-to-work injunction (`law-institutions`). Deduct union strike-fund `budget_index` each strike week and track public sympathy decay.
   - **Religious hierarchies & faith blocs:** Weigh clerical leadership vs grassroots congregations; model weekly sermon mobilization, charity-network leverage, and voting-bloc shifts (`elections-campaigns`).
   - **Universities, health, education & cultural bodies:** Track campus occupations, doctor/teacher work-to-rule actions, brain drain, and cultural-institution boycotts (broadcasters, museums, sports federations).
4. **Propagate sectoral spillover.** Link port/rail/energy walkouts directly to `trade-development` and `energy-climate-resources`; link prolonged hospital/school strikes to `government_approval` and `society.institutional_trust`; link back-to-work decrees or campus raids to `law-institutions` and `crime-justice-policing`.
5. **Sync canonical metrics and chronicle.** Update `countries/<id>.json`, `WORLD_STATE.json`, `organisations/*.json`, and `timeline/CHRONICLE.md`.

## Patterns

### Strike leverage & endurance model

| Sector Type | Examples | Daily Economic Disruption | Initial Public Sympathy | Endurance Constraint |
|---|---|---|---|---|
| **Chokepoint Infrastructure** | Ports, rail, air traffic, power grids, fuel hauliers | Very High (`trade-development` & supply squeeze within 48h) | Low-Medium (commuters/shoppers anger fast) | High back-to-work decree risk; strong wage leverage |
| **Essential Public Services** | Nurses, doctors, teachers, firefighters, sanitation | Medium direct GDP; high household/political pain | Very High initially; decays sharply if emergency care lapses | Professional ethics constrain total walkouts; work-to-rule lasts longer |
| **Core Industry & Public Admin** | Auto/steel plants, mines, tax/customs clerks | High export or revenue drag over 1–4 weeks | Medium (regional solidarity in industrial `regions[]`) | Depletes union `budget_index` quickly; vulnerable to lockout/outsourcing |
| **General / Civic Strike** | Multi-confederation political walkout | Severe national standstill | High only around unifying constitutional/living-cost grievance | Hard to sustain past 1–5 days without triggering `constitutional_crisis` |

### Religious hierarchy & faith-bloc postures

- **State-Aligned / Concordat Clergy:** Exchanges institutional funding, tax exemptions, or curriculum influence for quiet political legitimacy; breaks with the government only over existential moral red lines or regime collapse.
- **Independent Moral Arbiter:** Commands high `institutional_trust` across class lines; a unified pastoral letter condemning corruption, austerity, or police brutality moves moderate swing voters and shields protesters morally.
- **Confessional / Sectarian Veto Bloc:** Anchors party/regional coalitions (`federal-regional-politics`, `domestic-politics`); mobilizing religious identity rapidly raises `society.polarization` and locks in loyal electoral floors while alienating secular or minority blocs.

### Public health & education delivery lag

Austerity cuts to clinics, hospitals, and schools do not explode on Day 1: they trigger a 30–180 day **service-degradation curve** (`budget cut` → `vacancies, overtime burnout & emigration of doctors/teachers` → `ER waitlists & crowded classrooms` → `professional-union strike + parent/voter approval collapse`). Conversely, new funding takes months to train and recruit staff before public satisfaction recovers.

### University, cultural & strike-endurance rules

- **Strike-fund burn rate:** Each full week of an all-out sectoral walkout drains `8–18` points of a union's `resources.budget_index` (rotating 48-hour strikes or overtime bans drain `3–6` points). Below `budget_index < 20`, union executives seek face-saving settlements—or face wildcat rank-and-file breakaways.
- **Academic-calendar seasonality:** Check `WORLD_STATE.json.current_date` before launching campus protests. University mobilization surges during active teaching semesters, tuition billing windows, and exam-policy clashes, and drops sharply during summer or holiday recesses.
- **Campus sanctuary multiplier:** Sending riot police onto university grounds (`crime-justice-policing`) without rector consent breaks customary academic autonomy and typically multiplies youth turnout by `2x–4x` across peer campuses within 48 hours.
- **Student–labour coalition bridge:** Student protests dominate headlines (`media-information`) quickly, yet rarely force structural policy reversals alone unless they link with transport, energy, or public-sector `labour_union` walkouts.
- **Cultural-institution flashpoints:** Purging public-broadcaster boards, rewriting school curricula, or cutting heritage/arts funding costs minimal treasury cash (`budget_expenditure_billions`) while sharply increasing `society.polarization`—useful for partisan base turnout (`elections-campaigns`) at the expense of cross-party `institutional_trust`.

### Civic-bloc settlement levers

| Actor | Face-Saving Off-Ramp | Escalation Trigger |
|---|---|---|
| **Trade Union** | Multi-year phased pay deal, one-off cost-of-living bonus, or pension-age carve-out | Unilateral back-to-work decree without independent arbitration |
| **Religious Hierarchy** | Protected charity/school funding, statutory conscience clause, or formal consultation | Taxing endowments, arresting clergy, or abrupt family-law imposition |
| **Universities / Students** | Deferred tuition cap, grant indexation, or rector-mediated inquiry | Riot-police campus raid or mass student expulsions |
| **Health / Education Staff** | Multi-year staffing floor, overtime cap, and clinic/school equipment tranche | Blaming frontline workers publicly while freezing wages below `inflation_pct` |

Consult [`references/civic-blocs-and-services.md`](references/civic-blocs-and-services.md) for strike-fund depletion formulas, union-government bargaining templates, campus calendar seasonality, and health/education crisis thresholds.

## Check it

1. Run `python3 skills/runtime/sim-consistency-qa/scripts/check_sim_state.py simulation --strict` after settling strikes, updating budgets, or logging civic-bloc initiatives.
2. Verify every active strike or campus occupation appears in `countries/<id>.json.society.active_protests` and in its owning `organisations/*.json.active_initiatives` with a `next_review_date`.
3. Verify negotiated public-sector wage awards or health/education rescue packages increment `economy.budget_expenditure_billions` and synchronize `WORLD_STATE.json.countries[<id>]`.
4. Verify any statutory strike ban, essential-services requisition, or church/university charter revocation passes legality review through `law-institutions`.

## Gotchas

- **Infinite costless strikes** → forgetting that striking workers lose pay and union strike funds (`budget_index`) drain every week; prolonged walkouts force either a compromise deal, rank-and-file drift back to work, or radical escalation.
- **Monolithic clergy or labour** → treating "the Church" or "the unions" as one hive mind; model leadership-vs-grassroots splits, rival confederations (moderate vs militant), and denominational or generational fault lines.
- **Campus revolts during summer break** → check `WORLD_STATE.json.current_date` against the academic calendar; student mobilization peaks sharply during active university terms and exam/tuition windows.
- **Zero-lag health and education recovery** → passing a hospital funding bill today does not conjure 5,000 trained nurses tomorrow; model hiring/training lag while acknowledging immediate morale relief.
- **Treating culture fights as pure social-media noise** → anchor cultural disputes in concrete institutional actors (public broadcasters, national academies, school boards, sports federations, clergy) with budgets, boards, and legal mandates.

## Resources

- Read [`references/civic-blocs-and-services.md`](references/civic-blocs-and-services.md) when resolving sectoral strike endurance, collective-bargaining concessions, faith-bloc politics, university mobilization seasonality, or health/education capacity strain.

## Related skills

- `society-public-opinion`: aggregate public sentiment, demographic cleavages, and unorganized protest metrics.
- `economy-finance`: inflation erosion of real wages, public-sector payroll budgets, and strike GDP impact.
- `domestic-politics`: union-linked or confessional party factions, labour legislation, and welfare bills.
- `crime-justice-policing`: picket-line policing, campus raids, and public-order arrests.
- `law-institutions`: right-to-strike statutes, back-to-work injunctions, religious freedom, and university autonomy charters.

## Version notes

Last verified 2026-12-19.

- Targets `schemas/country_state.schema.json`, `schemas/actor_state.schema.json`, and `schemas/event_chain.schema.json` (`v1`).
