# Intelligence Tradecraft, Confidence Grading & Blowback Reference

## Contents

- [Agency archetypes and interagency rivalry](#agency-archetypes-and-interagency-rivalry)
- [Collection disciplines and blind spots](#collection-disciplines-and-blind-spots)
- [NATO Admiralty grading system (A1–F6)](#nato-admiralty-grading-system-a1f6)
- [Compartmentalization, leaks and whistleblowers](#compartmentalization-leaks-and-whistleblowers)
- [Covert action, attribution and blowback](#covert-action-attribution-and-blowback)
- [Deception and analytical failure modes](#deception-and-analytical-failure-modes)

## Agency archetypes and interagency rivalry

Real intelligence communities are rarely unified monoliths; model distinct institutional personalities in `organisations/*.json` (`actor_type: "intelligence_agency"`):

1. **Foreign HUMINT Service** (e.g., CIA, MI6, DGSE, SVR): Values source protection above all; skeptical of sharing raw agent identities with diplomats or military staffs; prone to turf clashes over covert action authority.
2. **Domestic Security & Counterintelligence** (e.g., MI5, FBI, BfV, FSB): Operates near criminal-justice and civil-liberties boundaries; balances disruption of plots against evidentiary standards and constitutional oversight.
3. **SIGINT & Cyber Directorate** (e.g., NSA, GCHQ, Unit 8200): Produces high-volume intercepts and network access; fiercely guards cryptanalytic capabilities ("sources and methods") even when sharing could win a public-relations argument.
4. **Defense / Military Intelligence** (e.g., DIA, GRU, DI): Focused on order of battle, logistics, and tactical warning; often clashes with civilian analysts over adversary intent vs capability.
5. **All-Source Assessment / Fusion Body** (e.g., JIC, NIC): Synthesizes competing streams into national estimates; vulnerable to consensus dilution or political pressure from cabinet chiefs of staff.

## Collection disciplines and blind spots

| Discipline | Primary Strength | Typical Lead Time | Core Blind Spot / Failure Vector |
|---|---|---|---|
| **HUMINT** (human agents, liaison) | Reveals private *intentions*, cabinet splits, secret fallback offers | Weeks to months to recruit/place; days to task existing asset | Fabrication for cash, double agents ("dangles"), access exaggeration |
| **SIGINT** (comms, cyber, ELINT) | High-fidelity confirmation of orders, movements, technical specs | Hours to days (if access exists); weeks to penetrate hardened target | Encryption/air-gaps, deliberate radio deception, metadata without intent |
| **OSINT** (open press, AIS, social, registries) | Fast, cheap, shareable publicly without burning sources | Hours | Deliberate astroturfing, state censorship, missing closed-door motives |
| **IMINT / GEOINT** (satellites, recon) | Objective physical verification of troop massing, sites, damage | Hours to 3 days (cloud/revisit lag) | Camouflage, decoys, underground facilities; shows *what*, not *why* |
| **FININT** (banking, shell networks, SWIFT) | Traces corruption, sanctions evasion, covert political funding | Days to weeks (depends on treaty/bank cooperation) | Cash couriers, hawala, non-cooperative offshore jurisdictions |

## NATO Admiralty grading system (A1–F6)

Every intelligence item delivered to Layer 3 or Layer 5 carries a two-character code separating *who gave it* from *how plausible/corroborated it is*:

**Source Reliability (`A`–`F`):**
- `A` — **Completely reliable:** Tried and tested source with verified track record of accuracy.
- `B` — **Usually reliable:** Minor past inaccuracies; generally credible access.
- `C` — **Fairly reliable:** Mixed accuracy; requires corroboration before major action.
- `D` — **Not usually reliable:** History of exaggeration, partisan bias, or compromised access.
- `E` — **Unreliable:** Known fabricator, hostile channel, or demonstrably false prior claims.
- `F` — **Reliability cannot be judged:** Brand-new walk-in, anonymous drop, or untested cut-out.

**Information Credibility (`1`–`6`):**
- `1` — **Confirmed by other independent sources** (true independence—not circularly citing the same root report).
- `2` — **Probably true:** Logically consistent with other verified facts and physical evidence.
- `3` — **Possibly true:** Plausible but uncorroborated; fits some known indicators.
- `4` — **Doubtful:** Contradicts established baseline or lacks physical feasibility.
- `5` — **Improbable:** Strongly contradicted by multi-discipline reporting or basic constraints.
- `6` — **Truth cannot be judged:** Insufficient context to evaluate veracity.

**Mapping rule:** Always keep `KNOWLEDGE_LAYERS.json.facts[].truth_status` (`confirmed_truth` / `false_claim` / `disputed_assessment`) independent of the NATO grade shown in the briefing. A skilled adversary running a double agent can produce a `B2` assessment that is in fact a Layer 1 `false_claim`.

## Compartmentalization, leaks and whistleblowers

Secrets decay as the circle of cleared recipients widens (`Compartment_Size` rule):
- **Small compartment (`<= 8` principals):** Low accidental-leak probability; compromise usually comes from hostile SIGINT, a turned insider, or operational capture in the field.
- **Cabinet / Interagency (`15–60` recipients):** High probability of strategic political leaking (`media-information`) whenever a policy splits factions or threatens ministerial turf.
- **Whistleblower triggers:** Ordering agencies to spy on domestic political opponents, fabricate intelligence to justify war, cover up IHL violations, or bypass statutory oversight dramatically increases leak likelihood inside high-press-freedom states (`press_freedom >= 60`).
- **Mole hunts & counterintelligence paranoia:** Launching aggressive internal polygraph/purges slows leak rates temporarily but damages `organizational_cohesion` (`-10` to `-20`) and degrades analytic candor.

## Covert action, attribution and blowback

When a covert operation is detected, attribution unfolds in distinct evidentiary tiers:

1. **Private Intelligence Attribution (Layer 3):** Target and allied agencies identify the perpetrator via SIGINT/tradecraft fingerprints (`confidence 0.70–0.90`) but cannot publish proof without burning sources. Result: quiet diplomatic warnings, reciprocal covert retaliation, or liaison sharing restrictions.
2. **Forensic / Public Attribution (Layer 2 / Layer 4):** Independent researchers, captured operatives, leaked payment chains, or declassified dossiers establish public attribution. Result: ambassadorial recalls, PNG expulsions of station officers, targeted sanctions, parliamentary inquiries, and sharp bilateral `trust` drops (`-20` to `-45`).
3. **Contested Attribution / False Flag:** Perpetrator denies involvement or plants rival signatures. Public opinion fragments along partisan/geopolitical lines (`media-information`), while Layer 1 truth remains unambiguously recorded in `KNOWLEDGE_LAYERS.json`.

**Liaison & Intelligence-Sharing Fallout:** Reckless declassification, unapproved domestic leaks of allied intercepts, or spying on treaty allies triggers suspension of bilateral/multilateral intelligence-sharing feeds (`trust -15` to `-30`), blinding the offending state's SIGINT/threat warning for months.

## Deception and analytical failure modes

Model realistic intelligence mistakes instead of scripted perfection:
- **Politicization / Stovepiping:** When leaders punish inconvenient briefings, agency leadership cherry-picks `C4`–`D5` raw reports that confirm executive preferences while burying dissenting assessments.
- **Mirror-Imaging:** Analysts assume a foreign autocrat, insurgent commander, or rival cabinet calculates costs the same way their own bureaucracy does—missing ideological, prestige, or regime-survival motives.
- **Warning Fatigue ("Cry Wolf"):** Repeated false alarms desensitize decision-makers so genuine pre-attack or crisis warnings (`crisis-events`) are discounted until onset.
- **Circular Reporting:** A planted rumor leaks to a friendly outlet, is picked up by a foreign embassy cable, gets intercepted by SIGINT, and returns to the leader's desk falsely upgraded to `B1` confirmation.
