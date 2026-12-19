# Fiscal Federalism, Devolution & Separatism Reference

## Contents

- [Constitutional tiering compared](#constitutional-tiering-compared)
- [Fiscal federalism and equalization mechanics](#fiscal-federalism-and-equalization-mechanics)
- [Administrative non-compliance and nullification tactics](#administrative-non-compliance-and-nullification-tactics)
- [Regional identity and separatism bargaining](#regional-identity-and-separatism-bargaining)
- [Metropolitan and municipal leverage](#metropolitan-and-municipal-leverage)

## Constitutional tiering compared

Always ground center–periphery conflict in the country's `constitution.federal_structure` and legal reality:

| Structure | Source of Regional Authority | Central Removal Power | Typical Flashpoints |
|---|---|---|---|
| **Unitary (Centralized)** | Delegated by national statute; prefects or local councils | High (parliament can amend powers or dissolve councils by statute) | Unfunded municipal mandates, capital-city mayor defiance, peripheral neglect |
| **Unitary (Devolved)** | Parliamentary devolution acts creating regional assemblies/executives | Legal sovereignty remains central, but revocation carries massive legitimacy cost | Asymmetric tax/welfare powers, reserved-vs-devolved competence disputes, independence referendums |
| **Symmetric Federal** | Entrenched constitution dividing sovereign powers; upper chamber often represents states | None for ordinary disputes; extreme federal intervention clause only on constitutional breakdown | Concurrent jurisdiction wars, supreme-court injunctions, equalization fights, state-level non-enforcement |
| **Asymmetric Federal** | Constitution grants special fiscal, linguistic, or legal regimes to specific regions | Heavily constrained; unilateral rollback triggers immediate constitutional rupture | Envy from standard provinces, bilateral fiscal-pact renewals, ethnic/linguistic boundary disputes |
| **Confederal / Weak Center** | Member units retain primary fiscal, legal, or security authority | Near zero without member consent | Free-riding on defense/debt, unilateral trade/border policies, exit threats |

## Fiscal federalism and equalization mechanics

Money is the quiet engine of most regional crises. Track four recurring fiscal dynamics:

1. **Vertical Fiscal Imbalance (VFI):** When the central treasury collects 70–90% of major taxes (income, VAT, corporate, customs) while regions deliver expensive services (hospitals, schools, roads, policing), intergovernmental grant formulas become an annual political battleground.
2. **Horizontal Equalization:** Formulas redistributing revenue from wealthier regions to poorer ones keep national living standards coherent—but whenever national growth stalls, net-contributor premiers frame equalization as "subsidizing capital waste" or "funding irresponsible neighbours."
3. **Natural-Resource Royalty Splits:** Oil, gas, mining, and hydropower concentrate geographically (`energy-climate-resources`). Producing regions demand `30–70%` local retention to cover environmental/infrastructure wear; non-producing regions insist subsoil wealth belongs to the entire nation. Sudden unilateral re-centralization of royalties sharply drops regional `loyalty_to_center`.
4. **Soft Budget Constraints & Bailouts:** If regional governments borrow heavily assuming the national treasury will rescue them to protect domestic banks, a downturn forces an ugly choice: bail out the region (angering fiscally prudent governors and raising national `debt_to_gdp_pct`) or impose federal financial supervision (inflaming local sovereignty grievances).

## Administrative non-compliance and nullification tactics

Sub-national actors rarely announce open rebellion on Day 1. They exploit procedural friction that looks legal while starving national policy of execution:

- **Permitting & environmental slow-walking:** Delaying national rail, pipeline, transmission-line, or defense-base approvals through endless local zoning and impact hearings (`energy-climate-resources`).
- **Data & registry blackouts:** Refusing to transmit local tax, policing, housing, or civil-registry data to national ministries without an explicit court order.
- **Sanctuary / non-cooperation directives:** Instructing regional police and civil servants to enforce only local statutes, leaving federal agencies understaffed to enforce national immigration, tax, or regulatory mandates on their own.
- **Matching-fund refusal:** Declining conditional federal co-financing grants to deny the national government visible policy wins in an opposition-held province before a national election.
- **Coordinated interstate litigation:** Multiple opposition governors filing simultaneous injunctions across favourable regional courts to freeze a flagship national law for months (`law-institutions`).

## Regional identity and separatism bargaining

Regional separatism strengthens when **distinct identity** (language, history, religion, geography) intersects with **material grievance** (perceived fiscal exploitation, cultural suppression, or political exclusion from the capital):

| Regional Loyalty Band | Dominant Political Posture | Viable De-Escalation Off-Ramps | Escalation / Radicalization Traps |
|---|---|---|---|
| **65–100 (Integrated)** | Routine partisan & budget bargaining | Transparent grant formula, infrastructure earmarks | Dismissing local leaders publicly; imposing surprise unfunded mandates |
| **40–64 (Assertive Autonomist)** | Regionalist parties gain seats; demands for language/tax devolution | Asymmetric cultural/fiscal statute, regional representation in cabinet | Heavy-handed centralization; branding moderate autonomists as traitors |
| **20–39 (Constitutional Crisis)** | Unilateral referendum threats, tax-remittance disputes, mass marches | Formal constitutional convention, negotiated autonomy charter with international or court guarantees | Arresting elected regional leaders without broad legal consensus; suspending assembly arbitrarily |
| **0–19 (Rupture / Secessionist)** | Parallel tax/police authorities, boycott of national elections, militant splinters | Credible power-sharing settlement or negotiated legal referendum framework | Indiscriminate security crackdown (`crime-justice-policing`) converting civic nationalists into armed insurgents (`war-military`) |

**External amplification rule:** Check `WORLD_STATE.json.bilateral_relations` whenever a region with `loyalty_to_center < 40` shares a border or kin diaspora with a hostile neighbour. Rival foreign states may fund regional media, grant cross-border passports, or amplify grievances via `intelligence-espionage` and `world-global-affairs`.

## Metropolitan and municipal leverage

Track at least the national capital and 1–2 major commercial/port cities when relevant to the campaign:
- Mayors control urban transit, zoning/housing supply, municipal waste/water, protest parade permits, and often local police forces.
- A national executive that punishes an opposition-held capital by slashing transit grants risks alienating suburban swing voters (`elections-campaigns`) and creating daily commuter chaos reported immediately by national media headquartered in that very city (`media-information`).
