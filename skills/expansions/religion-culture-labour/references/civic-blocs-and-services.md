# Civic Blocs, Organized Labour & Public Services Reference

## Contents

- [Trade unions, sectoral chokepoints and strike-fund math](#trade-unions-sectoral-chokepoints-and-strike-fund-math)
- [Religious hierarchies, faith blocs and church-state bargains](#religious-hierarchies-faith-blocs-and-church-state-bargains)
- [Universities, student movements and academic seasonality](#universities-student-movements-and-academic-seasonality)
- [Public health and education delivery strain mechanics](#public-health-and-education-delivery-strain-mechanics)
- [Cultural institutions and polarization feedback](#cultural-institutions-and-polarization-feedback)

## Trade unions, sectoral chokepoints and strike-fund math

Model organized labour (`actor_type: "labour_union"`) through structural leverage rather than generic street numbers:

1. **Bargaining archetypes:**
   - *Corporatist / Tripartite:* Peak union federations, employer associations, and the labour ministry negotiate national wage frameworks; slow to strike, massive institutional weight when talks fail.
   - *Pluralist / Fragmented:* Competing craft, industrial, and public-sector unions outbid one another on wage demands to retain dues-paying members; rolling sectoral walkouts are common even during moderate growth.
   - *State-Controlled / Co-Opted:* Official labour federations suppress strikes on behalf of the regime; real unrest surfaces as sudden wildcat walkouts in ports, mines, or factories without warning.
2. **Strike-fund and sympathy decay:**
   - Each full week of an all-out sectoral strike consumes `8–18` points of a union's `resources.budget_index` (less for rotating 48-hour strikes or overtime bans).
   - Public sympathy drops steadily once household inconvenience (cancelled trains, closed schools, uncollected waste) exceeds `7–14` days unless the government appears blatantly inflexible or corrupt.
   - **Settlement mechanics:** Successful settlements rarely match initial public demands; track face-saving compromises (multi-year phased raises, one-off cost-of-living bonuses, pension-age exemptions for strenuous jobs, joint productivity committees).

## Religious hierarchies, faith blocs and church-state bargains

Religious institutions (`actor_type: "religious_institution"`) operate simultaneously as moral authorities, real-estate/charity networks, and electoral identity anchors:

- **Institutional assets:** Weekly congregations across every province, parochial schools and clinics supplementing state welfare, tax/property privileges, and transnational hierarchies (e.g., Vatican, cross-border clerical seminaries, diaspora endowments).
- **Internal fault lines:** Never collapse an entire faith into one voice. Distinguish senior hierarchy (often cautious, protecting institutional endowments and legal status), socially engaged clergy/charities (outspoken on poverty and refugees), and militant/revivalist lay networks (demanding hardline cultural or sectarian policies).
- **Political trigger thresholds:**
  - *Direct institutional encroachment* (taxing religious properties, seizing endowments, restricting clergy appointments, closing faith schools) unites moderate and conservative clergy immediately.
  - *Social-policy legislation* (family law, reproductive policy, curriculum mandates, blasphemy statutes) mobilizes targeted electoral blocs (`elections-campaigns`) and raises `society.polarization`.
  - *Moral witness during crises* (sanctuary for protesters, election-monitoring networks, mediation during civil unrest) lends crucial cross-party legitimacy when state `institutional_trust < 35`.

## Universities, student movements and academic seasonality

Universities (`civil_society_ngo` / public academic bodies) concentrate thousands of politically attentive young citizens in dense urban campuses near national media and ministries:

| Factor | Effect on Mobilization |
|---|---|
| **Academic Calendar** | Peak mobilization during active semesters (especially opening weeks and exam/tuition-announcement periods); sharply reduced campus density during summer and major holiday recesses. |
| **Material Triggers** | Tuition hikes, scholarship/stipend cuts, youth unemployment (`unemployment_pct` spike), military conscription changes (`war-military`), or campus housing shortages. |
| **Autonomy & Campus Sanctuary** | Many countries maintain legal or customary restrictions against police entering university grounds without rector consent; sending riot police onto a campus (`crime-justice-policing`) reliably escalates localized protests into national youth solidarity marches. |
| **Coalition Bridge** | Student movements spark momentum and dominate digital media (`media-information`), but rarely force regime or policy concessions alone unless linked to organized labour strikes or broader middle-class coalitions. |

## Public health and education delivery strain mechanics

Public health and education are the two state services citizens touch personally every week. Track them as slow-burning legitimacy reservoirs:

- **Chronic squeeze:** Holding health/education budgets flat while `inflation_pct > 5%` or population/migration grows produces real-terms cuts. First signs (Months 1–3): medicine stockouts, deferred maintenance, teacher/nurse overtime fatigue. Acute phase (Months 3–12): ER corridor crowding, elective surgery backlogs, rural clinic closures, emigration of trained clinicians/teachers abroad.
- **Shock amplification:** Heatwaves (`energy-climate-resources`), seasonal flu/pandemics (`crisis-events`), or sudden asylum/internal-migration inflows (`crime-justice-policing`) rapidly expose an already thin hospital and school system, causing sudden drops in `government_approval` even among partisan loyalists.
- **Reform friction:** Restructuring hospitals, closing under-enrolled rural schools, or introducing standardized teacher evaluations provokes fierce local defense uniting parents, mayors (`federal-regional-politics`), and professional unions.

## Cultural institutions and polarization feedback

Public broadcasters, national arts councils, museums, heritage trusts, film funds, literary academies, and national sports federations act as battlegrounds over national identity and patronage:

- **Board capture vs autonomy:** Replacing independent cultural or public-broadcaster boards with party loyalists shifts editorial/curatorial framing (`media-information`) at the cost of artist/journalist walkouts, international festival boycotts, and rising `society.polarization`.
- **Symbolic flashpoints:** Language laws, monument removals, curriculum revisions, national-holiday changes, and major sporting-event hosting bids cost little fiscal cash (`budget_expenditure_billions`) yet consume disproportionate media bandwidth—frequently used by skilled politicians to rally base turnout or distract from unfavourable economic numbers (`domestic-politics`, `elections-campaigns`).
