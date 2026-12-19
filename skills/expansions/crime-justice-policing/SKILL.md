---
name: crime-justice-policing
description: >
  Models internal security, criminal justice, and border enforcement: police forces,
  public prosecutors, criminal courts and backlogs, organized crime and cartels, prison
  systems and gangs, domestic surveillance, border and immigration control, protest
  policing versus civil liberties, and emergency or martial-law policing. Use during
  Step 5 of daily ticks, on riots, cartel violence, prison breaks, surveillance bills,
  or border surges. Not for constitutional court review (law-institutions), interstate
  warfighting or coups (war-military), or foreign espionage (intelligence-espionage).
---

# Crime, Justice & Policing Engine

Models the operational realities of domestic law enforcement, prosecution, incarceration, border control, and organized crime. Captures the hard institutional bottlenecks between making arrests and achieving order—and the persistent tension between security crackdowns, police morale or corruption, cartel adaptation, and civil liberties.

## When to use

- Step 5 of a daily tick (`sim-time-tick`) when street protests require policing, organized crime syndicates expand or fight turf wars, prison overcrowding escalates, or border/asylum inflows surge.
- Managing police funding, leadership, rules of engagement, prosecutorial priorities, criminal-court backlogs, domestic surveillance authorities, or immigration enforcement.
- Invoking curfews, emergency policing powers, or domestic martial-law deployments during severe internal unrest.

**When not to use:** Constitutional validity rulings, supreme-court injunctions, and legislative treaty compliance (`law-institutions`), external warfighting, frontlines, and military coups (`war-military`), foreign intelligence/counterespionage tradecraft (`intelligence-espionage`), or white-collar lobbying and procurement capture (`corruption-lobbying-patronage`).

## State ownership

- **Reads:** `simulation/WORLD_STATE.json`, `simulation/countries/<id>.json` (`constitution.judicial_independence`, `constitution.emergency_powers_active`, `society`, `regions[]`, `economy`), `simulation/organisations/*.json` (`government_department` for police/prosecution/border/prisons, `criminal_syndicate`, `civil_society_ngo`), `simulation/intelligence/KNOWLEDGE_LAYERS.json`, `simulation/events/ACTIVE_CHAINS.json`.
- **Writes:** `countries/<id>.json` (`society.unrest_level`, `society.institutional_trust`, `society.press_freedom`, `constitution.emergency_powers_active`, `regions[].unrest`, `economy.budget_expenditure_billions` on security/prison outlays), `organisations/*.json` (syndicate strength/cohesion, police/border agency capacity and initiatives), `WORLD_STATE.json` (`countries[<id>]` synchronized stability/approval, `scheduled_deadlines` for emergency-power sunsets and major trials), `events/ACTIVE_CHAINS.json` (`civil_unrest`, `assassination`, `political_scandal`, `constitutional_crisis`), `documents/` (indictments, emergency decrees, border directives, oversight reports).
- **Epistemic layer:** Public crime statistics, court verdicts, official emergency curfews, and border-crossing announcements enter Layer 2. Active undercover policing, covert domestic surveillance warrants, informant networks, and cartel bribery rosters remain Layer 3 (`KNOWLEDGE_LAYERS.json`).

## Workflow

1. **Assess institutional independence and bottleneck capacity.** Check `constitution.judicial_independence`, police morale/staffing, local police capture risk (`society.corruption_index`), criminal court docket load, prison occupancy, and border reception capacity before resolving any directive.
2. **Validate statutory authority and rights boundaries.** Route emergency curfews, mass-surveillance authorizations, protest bans, warrantless searches, or military-aid-to-civil-power orders through `law-institutions`. Unlawful orders are not auto-blocked if police obey, but they generate formal court injunctions, civil-liberties backlash, and international scrutiny.
3. **Resolve organized crime and policing operations.** Never treat cartels or gangs as static targets wiped out by one raid. Model operational adaptation: kingpin decapitation triggers splinter turf wars; aggressive crackdowns in one province push trafficking into adjacent `regions[]` (balloon effect); overcrowded prisons turn into cartel command centers.
4. **Resolve protest policing, surveillance, and emergency tradeoffs.** Select or evaluate policing posture along the **Protest Policing Escalation Curve** (Patterns below). Track short-term street clearance against martyr effects, bystander footage leaking to `media-information`, police-union resistance, and eroding `institutional_trust`.
5. **Process border & immigration load and sync state.** Model asylum adjudication backlogs, smuggling-network economics, border-region municipal strain (`federal-regional-politics`), and bilateral readmission diplomacy (`diplomacy-negotiations`). Sync `countries/<id>.json`, `WORLD_STATE.json`, and `ACTIVE_CHAINS.json`.

## Patterns

### Protest policing escalation curve

| Posture | Street Clearance (Days 1–3) | Unrest & Legitimacy Feedback (Days 4–30) | Institutional Risk |
|---|---|---|---|
| **1. Negotiated Marshaling** | Slow; tolerates marches & traffic disruption | Prevents escalation; preserves `institutional_trust` | Criticized by hardliners as weak if vandalism spreads |
| **2. Containment & Targeted Arrests** | Moderate; isolates violent fringes | Stable if proportional and camera-documented | High police overtime burn; morale dips on prolonged standoffs |
| **3. Tear Gas, Water Cannon & Mass Arrests** | Fast dispersion of plazas | High risk of viral brutality clips (`media-information`); swells sympathy protests | Court challenges, clogged pretrial jails, union/campus solidarity (`religion-culture-labour`) |
| **4. Live Fire, Curfews & Martial-Law Policing** | Immediate street paralysis | Severe martyr effect; radicalizes moderates; collapses `institutional_trust` | Police/army refusal risk (`war-military`), ICC/bloc sanctions (`international-organisations`) |

### Criminal justice pipeline bottleneck

Order depends on the weakest link across four sequential stages—surging Stage 1 without Stages 2–4 breaks the system:
1. **Policing & Arrests** → constrained by patrol staffing, forensic capacity, and local corruption capture.
2. **Public Prosecution** → constrained by evidentiary standards, witness protection, and independence from executive interference.
3. **Criminal Courts** → constrained by judge/courtroom count; overloading causes multi-year pretrial delays and mandatory bail releases.
4. **Prisons & Corrections** → above `115–120%` capacity, guards lose internal control, riots erupt, and prison gangs recruit petty offenders into syndicate networks.

### Organized crime adaptation heuristics

- **Kingpin Decapitation Spike:** Capturing or killing a cartel boss without dismantling financial laundering (`corruption-lobbying-patronage`) and street demand causes a 30–180 day homicide spike as lieutenants fight for succession.
- **Local Capture Threshold:** When `society.corruption_index > 55` and police pay lags inflation, local units leak raid dates in Layer 3 (`KNOWLEDGE_LAYERS.json`), forcing national leaders to rely on vetted special task forces—which risk becoming rival power centers themselves.
- **Balloon Effect:** Heavy saturation policing in one metropolitan district or province displaces trafficking routes and homicide spikes into adjacent under-policed `regions[]` within 14–45 days unless coordinated nationally.

### Domestic surveillance, borders & civil-liberties tradeoffs

| Security Lever | Operational Gain | Second-Order Backlash & Constraint |
|---|---|---|
| **Targeted Judicial Warrants** | Admissible evidence; preserves `institutional_trust` | Slower execution; requires independent magistrate review (`law-institutions`) |
| **Bulk Metadata / Domestic Spyware** | Early Layer 3 warning on protest organizers or plots | Every expanded contractor/analyst widens leak risk; exposure triggers major `political_scandal` and `press_freedom` drop |
| **Border Interdiction Surge** | Visible reduction at hardened crossing points | Shifts migrants to riskier routes and raises smuggler fees (enriching `criminal_syndicate` budgets) |
| **Asylum Court Expansion** | Cuts multi-year backlogs; enables lawful removals & integration | High upfront `budget_expenditure_billions` cost; takes 6–18 months to clear dockets |
| **Readmission / Transit Deals** | Enables third-country returns or offshore processing | Hands diplomatic blackmail leverage to transit neighbours (`diplomacy-negotiations`) |

### Fear-of-crime vs fear-of-abuse swing

Track public tolerance dynamically (`society-public-opinion`): during acute crime waves or rioting, voters initially tolerate tougher sentencing and higher police budgets. Once street violence drops—or once overbroad emergency decrees sweep up journalists, peaceful marchers, or opposition figures—public anger pivots sharply toward civil-liberties defense, court injunctions (`law-institutions`), and external scrutiny (`international-organisations`).

Consult [`references/policing-borders-and-justice.md`](references/policing-borders-and-justice.md) for prosecutorial independence archetypes, cartel-state equilibrium models, domestic surveillance leakage, and border-enforcement economics.

## Check it

1. Run `python3 skills/runtime/sim-consistency-qa/scripts/check_sim_state.py simulation --strict` after major security crackdowns, emergency declarations, or indictments.
2. Verify any active curfew or martial-law policing sets `countries/<id>.json.constitution.emergency_powers_active = true` and adds a mandatory renewal/sunset date in `WORLD_STATE.json.scheduled_deadlines`.
3. Verify covert domestic surveillance programs or informant operations remain `publicly_known: false` in `KNOWLEDGE_LAYERS.json` until exposed by a court filing, whistleblower, or press investigation.
4. Confirm regional riot, cartel, or border-surge unrest updates both `countries/<id>.json.regions[].unrest` and national `society.unrest_level` / `WORLD_STATE.json.countries[<id>].stability`.

## Gotchas

- **Decapitation solves crime** → arresting one cartel boss and immediately dropping crime to zero; always evaluate splinter violence, successor lieutenants, and territorial balloon effects.
- **Infinite prison and courtroom capacity** → ordering 10,000 emergency arrests overnight without creating pretrial detention crises, forced case dismissals, or prison riots.
- **Executive-obedient prosecutors in independent systems** → when `constitution.judicial_independence >= 65`, a head of government ordering prosecutors to indict a rival or drop an ally's case triggers immediate resignation, judicial pushback, and a `political_scandal` chain.
- **Blurring internal policing with foreign intelligence or war** → route foreign spies to `intelligence-espionage` and regular armed-forces combat or military coups to `war-military`.
- **Unilateral border walls without diplomacy** → sealing borders without readmission treaties (`diplomacy-negotiations`) or processing capacity shifts migrants to smugglers, strains border towns (`federal-regional-politics`), and creates humanitarian flashpoints.

## Resources

- Read [`references/policing-borders-and-justice.md`](references/policing-borders-and-justice.md) when resolving prosecutorial independence clashes, cartel-state violence patterns, prison-gang governance, domestic surveillance leaks, or border/asylum surge management.

## Related skills

- `law-institutions`: constitutional rights, judicial review, emergency-powers legality, and statutory warrants.
- `corruption-lobbying-patronage`: police/prosecutor bribery, money laundering, and elite protection rackets.
- `war-military`: military aid to civil power, militarized counter-insurgency, and security-force loyalty/coups.
- `federal-regional-politics`: federal vs state/municipal policing jurisdiction and border-region fiscal burden.
- `society-public-opinion`: crime salience, fear of disorder, and civil-liberties polarization.

## Version notes

Last verified 2026-12-19.

- Targets `schemas/country_state.schema.json`, `schemas/actor_state.schema.json`, and `schemas/knowledge_layers.schema.json` (`v1`).
