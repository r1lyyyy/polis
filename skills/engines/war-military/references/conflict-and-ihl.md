# Military Doctrine, Conflict Mechanics, Coups & IHL Reference

## Contents

- [Military doctrine archetypes](#military-doctrine-archetypes)
- [Fronts, terrain and logistics math](#fronts-terrain-and-logistics-math)
- [Mobilization and war-to-economy/politics spillover](#mobilization-and-war-to-economypolitics-spillover)
- [Coups, mutinies and civil wars](#coups-mutinies-and-civil-wars)
- [Escalation ladder and nuclear signaling](#escalation-ladder-and-nuclear-signaling)
- [International humanitarian law (IHL) compliance](#international-humanitarian-law-ihl-compliance)
- [Ceasefires, armistices and conflict termination](#ceasefires-armistices-and-conflict-termination)

## Military doctrine archetypes

Match operational performance to the state's actual force design (`countries/<id>.json.military.doctrine`) rather than assuming uniform armies:

| Doctrine | Core Strengths | Key Vulnerabilities |
|---|---|---|
| **Combined-Arms Maneuver** | Rapid breakthroughs, joint air-land coordination, high operational tempo | Expensive logistics tail, vulnerable to dense minefields/air denial, high precision-munitions burn |
| **Attritional / Firepower-Centric** | Massed artillery, deep defensive belts, high tolerance for static casualty ratios | Slow operational adaptation, immense shell/barrel logistics, vulnerable to deep depot interdiction |
| **Asymmetric / Insurgency & COIN** | Terrain familiarity, low fiscal cost, political endurance, dispersed cells | Cannot hold open ground against heavy armor; depends on civilian sanctuary and external supply |
| **Expeditionary / Power Projection** | Amphibious/airlift reach, maritime choke control, coalition C4ISR integration | Acute domestic casualty sensitivity, stretched sea/air lines of communication, host-nation basing politics |
| **Territorial Defense ("Porcupine")** | Fortified chokepoints, large mobilized reserve, decentralized militia/anti-access | Weak offensive projection beyond borders; rapid civilian economic disruption during call-up |

## Fronts, terrain and logistics math

Evaluate front movement weekly (or daily during major breakthroughs) across four linked variables:

1. **Effective Force Ratio:** Raw headcount means little without `readiness`, doctrine fit, fires superiority, and supply state. Weight combat power roughly as `Committed_Troops × (Readiness / 100) × Supply_Multiplier × Air_Domain_Factor`.
2. **Terrain & Fortification Modifiers:**
   - Open plains / desert: favors armored maneuver and airpower (`1.5:1`–`2:1` local superiority can breach).
   - Mountains, rivers, marshes, dense forests: channels movement into predictable corridors (`3:1`–`4:1` needed to force crossings).
   - Dense urban centres: extreme defender advantage (`4:1`–`6:1`), severe collateral damage, heavy infantry attrition, rapid `displaced_total` spikes.
   - Seasonal mud/winter/monsoon: halves armored off-road mobility and increases non-combat attrition if winter kit is underfunded.
3. **Logistics Culmination:** Every `150–250 km` of advance beyond railheads or functioning ports degrades `Supply_Multiplier` unless engineering units restore bridges/rail and suppress rear-area partisan/drone/missile strikes. Offensives without secured logistics culminate and become vulnerable to counterattack.
4. **Territorial Control Accounting:** Keep `WORLD_STATE.json.active_conflicts[].territorial_control` partitioned cleanly across belligerents (plus `contested` if used) so numeric shares always sum to `100.0%`.

## Mobilization and war-to-economy/politics spillover

Sustained conflict drains national capacity across predictable lags:

| War Intensity | Defense Spend (`% GDP`) | Economic Spillover | Political & Social Spillover |
|---|---|---|---|
| **Border Skirmish / Limited Strike** | `+0.2` to `+0.8` pts | Modest risk premium; local border trade disruption | Short rally-around-the-flag (`+3` to `+8` approval for 2–4 weeks) |
| **Expeditionary / Limited Intervention** | `+0.5` to `+2.0` pts | Defense procurement deficit; energy/shipping risk if near chokepoint | Polarizing parliamentary debate; casualty sensitivity rises after 90 days |
| **High-Intensity Interstate War** | `6%` to `25%+` GDP | Severe deficit/inflation, capital controls, conscription labor crunch, infrastructure damage | Emergency powers, media restrictions, escalating war fatigue, refugee displacement |
| **Protracted Civil War / Insurgency** | `4%` to `15%` GDP | Collapsing tax base, regional trade fragmentation, hyperinflation/black markets | Disputed sovereignty, warlordism, regional autonomy erosion, diaspora funding |

- **Manpower ceiling rule:** Calling up more than `3–5%` of total population visibly contracts civilian GDP (`-2%` to `-8%`) and triggers strikes, draft evasion, or emigration spikes (`society-public-opinion`).

## Coups, mutinies and civil wars

Coups are coordination problems under uncertainty, never automatic outcomes:

1. **Structural Prerequisites:** Sustained legitimacy collapse, threats to military corporate autonomy/budgets or officer purges, severe unpaid arrears, or an unlawful executive command to fire on mass domestic protests.
2. **Anatomy of Execution:**
   - **Phase 1 (Conspiracy — Layer 3):** Senior or mid-level officers recruit garrison commanders in the capital and check whether internal security forces (presidential guard, gendarmerie, intelligence) will defend the regime or stay neutral.
   - **Phase 2 (Seizure Window — 6–48 hours):** Control of capital military bases, communications/broadcast hubs, airports, and detention of senior civilian leadership.
   - **Phase 3 (Consolidation or Split):** If regional commands rally behind the junta and foreign powers hedge, update `regime_type` to `military_junta` and `head_of_state_id`; if regional brigades or presidential guards resist, transition immediately to `type: "civil_war"` with explicit `territorial_control` splits.
3. **Coup-Proofing Tradeoff:** Regimes that fragment command chains, create rival palace guards, and promote on loyalty rather than competence cut coup probability—but suffer `-15` to `-30` `readiness` in external wars due to poor joint coordination.

## Escalation ladder and nuclear signaling

Track `escalation_rung` (`1`–`6`) per conflict; climbing rungs shrinks diplomatic off-ramps and raises miscalculation risk:

1. **Rung 1 — Grey-Zone & Posturing:** Snap exercises, maritime shadowing, cyber probing, air-defense identification zone (ADIZ) incursions.
2. **Rung 2 — Localized Kinetic Clashes:** Border skirmishes, proxy artillery exchanges, maritime seizures with tight geographic containment.
3. **Rung 3 — Conventional Theatre War:** Full combined-arms fighting inside contested theatre; strikes largely limited to military targets and immediate supply lines.
4. **Rung 4 — Strategic Depth & Infrastructure Strikes:** Long-range missile/drone campaigns against power grids, ports, refineries, and command centres; third-party arms pipelines targeted or threatened.
5. **Rung 5 — Alliance Trigger / WMD Readiness Alert:** Formal collective-defense invocation, forward nuclear-capable deployment, dispersed bomber/SSBN patrols, explicit red-line ultimatums.
6. **Rung 6 — Non-Conventional Employment:** Battlefield chemical/biological or tactical/strategic nuclear use; triggers catastrophic global shock (`global_tension_index -> 100`, collapse of global trade, extreme alliance/domestic rupture).

- **Nuclear taboo & deterrence:** Nuclear-capable states (`nuclear_capable: true`) almost never jump straight from Rung 3 to Rung 6 unless facing imminent regime decapitation, homeland existential collapse, or catastrophic command miscalculation. Use Rung 5 signaling and backchannel warnings (`diplomacy-negotiations`) before any crossing.

## International humanitarian law (IHL) compliance

Evaluate military orders against core customary and treaty IHL principles (adapted appropriately for historical eras prior to 1949 Geneva Conventions):

- **Distinction:** Targeting exclusively military objectives vs deliberate attacks on civilians, hospitals, schools, or undefended towns.
- **Proportionality & Precaution:** Expected civilian harm relative to concrete, direct military advantage; choice of munitions, timing, and evacuation warnings.
- **Protected Persons:** Humane treatment of POWs, wounded combatants, detainees, medical personnel, and humanitarian convoys; prohibition of hostage-taking, torture, and collective punishment.
- **Command Responsibility:** Senior political and military leaders incur legal/diplomatic liability when they order violations or knowingly fail to prevent/punish subordinate atrocities.

**Simulation propagation of IHL breaches:** Do not auto-block unlawful military orders; log the incident in `military/<conflict_id>.json`, create a Layer 1 fact in `KNOWLEDGE_LAYERS.json`, and trigger downstream consequences: allied weapons embargoes (`trade-development`), `international-organisations` UNSC/ICC inquiries, domestic whistleblower leaks (`intelligence-espionage`, `media-information`), officer resignations, and long-term loss of `legitimacy` and bilateral `trust`.

## Ceasefires, armistices and conflict termination

| Instrument | Scope | Stability Drivers | Primary Failure Modes |
|---|---|---|---|
| **Humanitarian Pause** | Localized, `24–96` hours (evacuation/aid) | Third-party mediator, clear corridor maps | Tactical repositioning, rogue unit firing |
| **Operational Ceasefire** | Front-wide halt, `7–90` days | Joint hotline, observer mission, mutual exhaustion | One side rearming/rotating reserves, spoiler militias |
| **Armistice** | Indefinite military suspension + DMZ/demarcation | Buffer zone, heavy-weapon pullback, guarantor deterrence | Freezes into unresolved `frozen` conflict; periodic border flare-ups |
| **Peace Treaty** | Final political, territorial & reparations settlement | Domestic ratification (`diplomacy-negotiations`, `law-institutions`), security guarantees, reconstruction | Domestic backlash against "humiliating concessions", unaddressed minority grievances |
