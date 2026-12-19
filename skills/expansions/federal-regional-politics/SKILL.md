---
name: federal-regional-politics
description: >
  Models sub-national power and center-periphery conflict: state governors, provincial
  premiers, devolved parliaments, municipal mayors, fiscal federalism and equalization
  fights, legal nullification or administrative non-compliance, regional identity, and
  autonomy or separatism bargaining. Use during Step 3 of daily ticks, when sub-national
  leaders resist national mandates, or in devolution and secession crises. Not for central
  cabinet procedure (domestic-politics), constitutional court adjudication
  (law-institutions), or national demographic polling (society-public-opinion).
---

# Federal & Regional Politics Engine

Breaks the unitary-state illusion. Even strong national executives rarely govern provinces, states, devolved nations, or major cities by simple command: sub-national leaders hold independent electoral mandates, local tax bases, administrative bureaucracies, policing/service levers, and regional identities that turn center–periphery disputes into high-stakes domestic geopolitics.

## When to use

- Step 3 of a daily tick (`sim-time-tick`) when provincial premiers, state governors, devolved legislatures, or metropolitan mayors pursue autonomous agendas or react to national legislation.
- Negotiating fiscal transfers, revenue-sharing formulas, natural-resource royalties, equalization grants, or sub-national debt bailouts.
- Resolving regional administrative foot-dragging, sanctuary/non-enforcement decrees, statutory nullification, language/cultural autonomy demands, or independence referendum crises.

**When not to use:** Central executive/parliamentary confidence and national party whips (`domestic-politics`), formal supreme-court constitutional rulings (`law-institutions`), national electoral seat math (`elections-campaigns`), or active armed counter-insurgency (`war-military`).

## State ownership

- **Reads:** `simulation/WORLD_STATE.json`, `simulation/countries/<id>.json` (`constitution.federal_structure`, `regions[]`, `economy`, `executive`, `society`), `simulation/organisations/*.json` (`regional_government`), `simulation/political_parties/*.json`, `simulation/characters/*.json`, `simulation/relationships/GRAPH.json`.
- **Writes:** `countries/<id>.json` (`regions[].governor_id`, `regions[].autonomy_level`, `regions[].loyalty_to_center`, `regions[].unrest`, `society.unrest_level`, `economy.budget_expenditure_billions`, `economy.budget_revenue_billions`), `organisations/*.json` (`regional_government` initiatives and resources), `WORLD_STATE.json` (`countries[<id>]` synchronized stability/approval/macro, `scheduled_deadlines` for regional elections/referendums/fiscal compacts), `events/ACTIVE_CHAINS.json` (`constitutional_crisis`, `civil_unrest`), `documents/` (fiscal compacts, devolution statutes, governor orders).
- **Epistemic layer:** Regional legislative votes, intergovernmental communiques, and fiscal-transfer formulas enter Layer 2. Backchannel autonomy offers, secret separatist contingency planning, and central-government coercion contingencies remain Layer 3 (`KNOWLEDGE_LAYERS.json`).

## Workflow

1. **Check constitutional tiering and enumerated powers.** Inspect `countries/<id>.json.constitution.federal_structure` (`unitary`, `devolved`, `federal`, `confederal`) and each affected entry in `regions[]`. Identify whether the disputed policy sits inside national competence, shared/concurrent jurisdiction, or exclusive sub-national authority.
2. **Audit fiscal flows and unfunded mandates.** Determine whether each region is a net fiscal contributor (export/financial/resource hub) or net transfer recipient, and whether the national initiative dumps implementation costs onto regional or municipal budgets without compensating grants.
3. **Evaluate sub-national compliance versus resistance.** Score each governor, premier, or mayor's response using `loyalty_to_center`, party alignment with the national coalition, upcoming regional elections, and local grievance intensity. Place resistance on the five-rung **Sub-National Resistance Ladder** (Patterns below).
4. **Validate legal clashes and coercive escalations.** Whenever a regional government invokes nullification, calls an unauthorized referendum, or withholds taxes—or the central executive suspends regional autonomy or withholds statutory transfers—route the legality check through `law-institutions` before committing institutional fallout.
5. **Propagate regional deltas into national stability and persist.** Update `regions[]` metrics, aggregate weighted unrest into `society.unrest_level` and `WORLD_STATE.json.countries[<id>].stability`, reconcile any fiscal deal with `economy`, schedule follow-on deadlines, and log major compacts or ruptures in `timeline/CHRONICLE.md`.

## Patterns

### Fiscal federalism bargaining matrix

| Friction Type | Typical Actors | Political Trigger | Concrete Resolution Tradeoff |
|---|---|---|---|
| **Net-Contributor Revolt** | Wealthy industrial, financial, or resource-rich provinces | Central government raises equalization transfers or nationalizes resource royalties | Conceding tax retention starves poorer regions; refusing drops contributor `loyalty_to_center` and fuels regionalist parties |
| **Transfer-Shock Crisis** | Rural, post-industrial, or peripheral regions | National austerity slashes block grants or infrastructure funds | Immediate clinic/school/transit cuts (`religion-culture-labour`), spike in regional `unrest`, populist mobilization |
| **Unfunded Mandate Trap** | State/provincial cabinets and big-city mayors | National capital passes immigration, policing, climate, or welfare mandates without funding | Administrative slow-walking, court injunctions, municipal bankruptcy risk |
| **Sub-National Bailout Moral Hazard** | Indebted provinces or megacities | Regional bond default or payroll freeze threatens national banking contagion | Unconditional bailout angers fiscally disciplined regions; conditional federal receivership triggers sovereignty backlash |

### Sub-national resistance ladder

Do not jump straight from policy disagreement to armed separatism. Escalate or de-escalate step by step:

1. **Rhetoric & Coordinated Litigation:** Governors issue joint communiques and file constitutional injunctions (`law-institutions`), delaying rollout by 30–180 days.
2. **Administrative Foot-Dragging:** Regional ministries slow-walk permits, data sharing, or matching funds while staying formally compliant.
3. **Selective Non-Enforcement / Sanctuary Policy:** Regional or municipal leaders instruct local agencies not to assist federal enforcement (e.g., immigration, carbon levies, police directives), creating a visible enforcement patchwork.
4. **Fiscal or Legal Nullification:** Regional parliament passes blocking statutes, withholds shared tax remittances, or schedules an unapproved sovereignty/autonomy plebiscite (`constitutional_crisis` chain).
5. **Parallel Institutions & Rupture:** Regional authorities claim sole police/tax command or declare unilateral independence—triggering emergency central intervention (`law-institutions`, `crime-justice-policing`, or `war-military`).

### Metropolitan mayors as rival power centers

Even in `unitary` regimes, mayors of capital cities and economic megacities command high visibility, transit/housing/local-police levers, and concentrated media access (`media-information`). An opposition mayor in the capital frequently acts as the de facto national opposition leader and prime challenger in the next national election (`elections-campaigns`).

### Regional loyalty bands & bargaining off-ramps

Track each region's `loyalty_to_center` (`0–100`) and `autonomy_level` (`0–100`) in `countries/<id>.json.regions[]` to determine realistic political posture:

| `loyalty_to_center` | Dominant Regional Posture | Viable De-Escalation Off-Ramp | Escalation Trap |
|---|---|---|---|
| **65–100** | Partisan & annual grant bargaining | Transparent formula, targeted rail/hospital grants | Surprise unfunded mandates or public humiliation of governor |
| **40–64** | Assertive autonomist bloc; regional parties win seats | Asymmetric language/tax devolution, cabinet inclusion | Branding moderate autonomists traitors; centralizing royalties |
| **20–39** | Constitutional confrontation; tax/referendum threats | Constitutional convention or court-backed autonomy charter | Suspending regional assembly or arresting elected premier without legal consensus |
| **0–19** | Parallel institutions, election boycott, militant splinters | Power-sharing compact or legal referendum framework | Indiscriminate force (`crime-justice-policing`) sparking insurgency (`war-military`) |

### Intergovernmental bargaining rules

- **Same-party governors still defect:** A provincial premier from the national ruling party facing a tough regional election within `180` days will publicly break with the capital over unpopular fuel taxes (`energy-climate-resources`), migrant quotas (`crime-justice-policing`), or hospital cuts (`religion-culture-labour`).
- **Asymmetric envy spillover:** Granting one restive province special tax retention (`autonomy_level +10`) lowers `loyalty_to_center` by `3–8` points in wealthy peer provinces demanding equal treatment.
- **External kin-state amplification:** Whenever a border region drops below `loyalty_to_center < 40`, check `WORLD_STATE.json.bilateral_relations`; rival neighbours may amplify grievances via diaspora media or covert funding (`world-global-affairs`, `intelligence-espionage`).

Consult [`references/fiscal-federalism-and-separatism.md`](references/fiscal-federalism-and-separatism.md) for constitutional typology rules, resource-royalty split formulas, autonomy off-ramps, and separatist radicalization thresholds.

## Check it

1. Run `python3 skills/runtime/sim-consistency-qa/scripts/check_sim_state.py simulation --strict` after regional leadership or budget edits to verify synchronized country summaries and living officeholders.
2. Verify every populated `regions[].governor_id` points to a living character in `characters/` and every `autonomy_level`, `loyalty_to_center`, and `unrest` value sits within `0–100`.
3. Verify any fiscal transfer concession, royalty split, or regional bailout reconciles with `countries/<id>.json.economy` (`budget_revenue_billions` / `budget_expenditure_billions`) and `WORLD_STATE.json`.
4. Confirm any constitutional suspension, direct-rule takeover, or regional nullification law has a corresponding legality record in `law-institutions` and an active chain in `events/ACTIVE_CHAINS.json`.

## Gotchas

- **Command-economy federalism** → treating a federal president or prime minister as able to fire elected governors or rewrite provincial budgets by memo; check `constitution.federal_structure` first.
- **Zero-sum transfer amnesia** → granting a rich province special fiscal autonomy without modeling the fury of poorer provinces losing equalization funds (or vice versa).
- **Skipping straight to civil war** → real separatism passes through language/cultural grievances, fiscal demands, regionalist electoral victories, legal challenges, and autonomy bargaining before any violent rupture.
- **Unitary blind spot** → assuming unitary countries have zero regional politics; devolved assemblies, prefects, overseas territories, and capital-city mayors still generate fierce center–periphery clashes.
- **Orphaned regional unrest** → raising `regions[].unrest` to 85 while leaving national `society.unrest_level`, `stability`, and `active_protests` untouched.

## Resources

- Read [`references/fiscal-federalism-and-separatism.md`](references/fiscal-federalism-and-separatism.md) when resolving federal vs devolved competencies, equalization formulas, sub-national debt bailouts, or separatism escalation and de-escalation bargains.

## Related skills

- `domestic-politics`: central cabinet, national parliament, and ruling-party cohesion.
- `law-institutions`: constitutional division of powers, injunctions, and direct-rule legality.
- `economy-finance`: national fiscal accounts, debt contagion, and regional transfer budgets.
- `society-public-opinion`: regional demographic cleavages, identity sentiment, and protest pressure.
- `crime-justice-policing`: local vs federal policing jurisdiction and emergency-powers enforcement.

## Version notes

Last verified 2026-12-19.

- Targets `schemas/country_state.schema.json`, `schemas/actor_state.schema.json`, and `schemas/event_chain.schema.json` (`v1`).
