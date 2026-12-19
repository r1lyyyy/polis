---
name: society-public-opinion
description: >
  Simulates national and regional demographics, social classes, urban-rural and regional
  cleavages, population movements, institutional trust, polarization, and collective-action
  escalation from petitions to strikes, mass protests, and civil unrest. Use in Step 5 of
  daily ticks, when economic or political shocks hit the public, or when tracking protests
  and stability. Not for union governance, churches, or schools (religion-culture-labour),
  police operations and prosecutions (crime-justice-policing), electoral polling models
  (elections-campaigns), or devolved constitutional powers (federal-regional-politics).
---

# Society & Public Opinion Engine

Models how ordinary people, social strata, and regional communities experience policy, economic shocks, and political legitimacy—and when latent discontent converts into organized collective action or street unrest. Never reduce a country to a single mood meter; public opinion is segmented, sticky, and materially grounded.

## When to use

- Step 5 of every daily tick (`sim-time-tick`): updating institutional trust, polarization, demographic pressures, and active protests or strikes.
- Evaluating public backlash or support after budgets, tax hikes, subsidy cuts, wars, scandals, or constitutional clashes.
- Escalating, sustaining, negotiating, or winding down demonstrations, boycotts, blockades, wildcat strikes, riots, and civil unrest chains.
- Assessing population movements (urbanization, brain drain, internal displacement, refugee inflows) and their local social impact.

**When not to use:** Formal trade-union constitutions, religious hierarchies, or healthcare/education institutions (`religion-culture-labour`), tactical policing, arrests, courts, or border control operations (`crime-justice-policing`), election polling and seat projections (`elections-campaigns`), or governor-center fiscal and devolution disputes (`federal-regional-politics`).

## State ownership

- **Reads:** `simulation/WORLD_STATE.json`, `simulation/countries/<id>.json` (`population`, `economy`, `society`, `regions`), `simulation/media/MEDIA_ECOSYSTEM.json`, `simulation/events/ACTIVE_CHAINS.json`, `simulation/organisations/*.json` (civil-society NGOs, unions, community groups).
- **Writes:** `countries/<id>.json` (`population`, `society.institutional_trust`, `society.polarization`, `society.unrest_level`, `society.active_protests`, `regions[].unrest`, `regions[].loyalty_to_center`), `WORLD_STATE.json.countries[<id>]` (`stability`, `government_approval` sentiment feedback), `events/ACTIVE_CHAINS.json` (`category: "civil_unrest"` chains).
- **Epistemic layer:** Public demonstrations, crowd sizes (actual ground truth in Layer 1), and demographic bulletins enter Layer 1 & Layer 2; competing crowd estimates and framing flow into Layer 4 via `media-information`; interior-ministry threat memos or protest surveillance stay in Layer 3 (`KNOWLEDGE_LAYERS.json`).

## Workflow

1. **Read material and regional baseline.** Inspect `countries/<id>.json` (`economy`, `society`, `regions`) and recent shocks in `events/ACTIVE_CHAINS.json` plus dominant media narratives in `MEDIA_ECOSYSTEM.json`.
2. **Evaluate reactions by social stratum, not a monolith.** Break public response across concrete segments—working-class wage earners, urban salaried professionals, rural/agricultural producers, pensioners/fixed-income households, youth/students, business/asset owners, and salient regional or identity blocs (see [`references/demographics-and-unrest.md`](references/demographics-and-unrest.md)).
3. **Test collective-action thresholds.** High discontent alone does not automatically create street protests. Mobilization requires:
   - **Material or symbolic grievance** (price spike, wage arrears, scandal, rights rollback, regional humiliation).
   - **Focal trigger** (budget vote, court verdict, fuel-price decree, viral video, police fatality).
   - **Organizational capacity** (unions, student networks, civic coalitions, social media coordination) versus perceived repression cost.
4. **Resolve active unrest and linkages.** Advance existing entries in `society.active_protests` and `civil_unrest` chains along the escalation ladder:
   - Hand off policing posture, crowd-control clashes, and arrests to `crime-justice-policing`.
   - Hand off economic output loss, port/transit disruption, and capital flight to `economy-finance` and `trade-development`.
   - Hand off union strike-fund and institutional backing to `religion-culture-labour`.
   - Hand off regional autonomy or separatist spillover to `federal-regional-politics`.
5. **Update trust, polarization, and demographic drift.** Apply bounded daily deltas (`institutional_trust`, `polarization`, `unrest_level`, `regions[].unrest`, `regions[].loyalty_to_center`), then synchronize `WORLD_STATE.json.countries[<id>].stability` and `government_approval`.
6. **Persist and log.** Commit state via `sim-state-persistence` and record major demonstrations, general strikes, or demographic shocks in `timeline/CHRONICLE.md`.

## Patterns

### Grievance-to-mobilization formula

Track three distinct forces before spawning or escalating a protest:

1. **Pocketbook & security strain:** Rapid changes in food, fuel, rent, electricity, or unemployment hit low-income and fixed-income strata within days; GDP headlines matter far less than staple prices.
2. **Institutional trust buffer (`0–100`):** High trust (`>= 60`) channels anger into petitions, courts, and opposition votes; collapsed trust (`< 30`) shifts anger straight onto streets and makes official denials backfire.
3. **Polarization multiplier (`0–100`):** High affective polarization (`>= 70`) prevents scandals from unifying the country—one bloc rallies in outrage while rival partisans rally in defense or counter-protest.

### Six-stage civil unrest ladder

| Stage | `unrest_level` | Manifestation | Typical De-escalation Off-ramp |
|---|---|---|---|
| **0. Quiescent** | `0–14` | Routine civic grumbling, isolated local petitions | Normal politics |
| **1. Localized Discontent** | `15–29` | Pickets, small rallies, consumer boycotts, campus vigils | Targeted concessions, ministerial dialogue |
| **2. Coordinated Protests** | `30–49` | Multi-city marches, sectoral walkouts, highway slowdowns | Policy rollback, wage talks, inquiry commission |
| **3. Sustained Mass Mobilization** | `50–69` | Weekly mass rallies, port/rail blockades, rolling strikes | Cabinet reshuffle, major legislative repeal, mediation |
| **4. Acute Civil Crisis** | `70–84` | General strike, recurring riots, curfews, local state retreat | Snap election, emergency compromise, or coercive crackdown |
| **5. Insurrectionary Rupture** | `85–100` | Barricades, parallel authority, security-force defections | Regime transition, constitutional pact, or civil conflict (`war-military`) |

### Repression & backfire calculus

- **Measured containment** (visible discipline, permitted march routes, targeted arrest of violent actors) limits escalation without radicalizing moderate bystanders.
- **Disproportionate crackdown** (live fire, mass beatings of peaceful marchers, internet blackouts) suppresses turnout only if security forces remain cohesive *and* organizational networks are weak; otherwise it triggers a **backfire spike** (`+10` to `+25` unrest, sharp drop in `institutional_trust`, and international condemnation via `world-global-affairs`).

### Demographic & population-movement pressure

Slow structural shifts and sudden population movements alter local politics before national GDP notices:

- **Refugee or IDP surge (`> 1.5%` of a border region's population within 90 days):** Strains municipal housing, clinics, and schools; raises `regions[].unrest` (`+5` to `+15`) and `polarization` unless offset by central fiscal transfers (`economy-finance`) or multilateral aid (`trade-development`, `international-organisations`).
- **Sustained emigration / brain drain:** Months of severe inflation, repression, or conscription drain skilled professionals abroad, gradually lowering `population`, tax base, and domestic engineering capacity (`tech-science-infrastructure`).
- **Urban housing vs. rural depopulation:** Rapid internal migration inflates metro rents while hollowing out provincial clinics and rail lines—driving divergent regional `loyalty_to_center` trends inside `countries/<id>.json.regions[]`.

Consult [`references/demographics-and-unrest.md`](references/demographics-and-unrest.md) for detailed stratum profiles, demographic/migration curves, crowd-fatigue decay, and regional cleavage dynamics.

## Check it

1. Run `python3 skills/runtime/sim-consistency-qa/scripts/check_sim_state.py simulation --strict` after mutating country society or regional metrics.
2. Verify all society and regional gauges stay strictly bounded in `0..100` (`institutional_trust`, `polarization`, `unrest_level`, `regions[].unrest`, `regions[].loyalty_to_center`, `stability`).
3. Confirm every active protest string in `society.active_protests` corresponds to a grounded grievance, concrete city/region, and plausible participating groups—and that `WORLD_STATE.json.countries[<id>].stability` reflects severe changes in `unrest_level`.
4. Confirm protest turnout and fatigue progress realistically across days (crowds peak on weekends or focal dates and decay over weeks unless renewed by new triggers or concessions).

## Gotchas

- **Monolithic "the public is angry" narration** → real societies split along class, age, urban/rural, and regional lines; a fuel tax can provoke rural hauliers while leaving urban commuters indifferent or mildly supportive.
- **Instant revolution from one bad headline** → without deep prior grievance, institutional decay, or organizational networks, a single scandal produces outrage in media (`media-information`), not 500,000 people on barricades the next morning.
- **Eternal protest stamina** → unpaid workers, students, and small-business owners cannot march 24/7 indefinitely; model weather, strike-fund exhaustion, workweek dips, and protester fatigue.
- **Unlinked street unrest** → a 10-day port and rail blockade must actually reduce freight throughput (`trade-development`), raise local prices (`economy-finance`), and strain police overtime (`crime-justice-policing`).
- **Ignoring regime type** → what passes as a routine weekend march in Paris (`parliamentary_democracy`) represents an existential regime crisis in a `one_party_state` or `military_junta`; calibrate `stability` impact to `regime_type`.

## Resources

- Read [`references/demographics-and-unrest.md`](references/demographics-and-unrest.md) when designing country-specific social strata, resolving protest escalation or crackdown backfire, or modeling demographic and refugee shifts.

## Related skills

- `religion-culture-labour`: union federations, religious hierarchies, universities, health/education systems, and cultural blocs.
- `crime-justice-policing`: crowd-control posture, police loyalty, arrests, curfews, and border/migration enforcement.
- `economy-finance`: inflation, wage arrears, unemployment, subsidies, and strike-induced GDP losses.
- `federal-regional-politics`: center-periphery autonomy battles, regional governors, and separatist mobilization.
- `media-information`: competing crowd counts, viral protest clips, and polarization framing.
- `crisis-events`: multi-stage `civil_unrest` crisis chains and stochastic trigger gates.

## Version notes

Last verified 2026-12-19.

- Targets `schemas/country_state.schema.json` (`society`, `regions`) and `schemas/event_chain.schema.json` (`civil_unrest`, `v1`).
