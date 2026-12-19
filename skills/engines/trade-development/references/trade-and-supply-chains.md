# Trade Flows, Sanctions & Supply-Chain Dependencies Reference

## Contents

- [Dependency and substitutability matrix](#dependency-and-substitutability-matrix)
- [Tariffs, quotas, and trade-war retaliation](#tariffs-quotas-and-trade-war-retaliation)
- [Sanctions architecture and evasion ecology](#sanctions-architecture-and-evasion-ecology)
- [Strategic shipping corridors and chokepoints](#strategic-shipping-corridors-and-chokepoints)
- [FDI, capital flight, and development finance](#fdi-capital-flight-and-development-finance)
- [Cross-engine handoff signals](#cross-engine-handoff-signals)

## Dependency and substitutability matrix

Evaluate import vulnerability along two axes—**inventory buffer** and **re-sourcing timeline**—before applying economic or political damage:

| Sector / Commodity | Typical Stockpile Buffer | Alternative Sourcing Lag | Domestic Pain Vector |
|---|---|---|---|
| **Staple Grains & Cooking Oils** | 30–90 days | 1–3 months (harvest-seasonal) | Immediate food CPI spike; urban working-class unrest (`society-public-opinion`) |
| **Seaborne Crude Oil & Fuels** | 30–90 days (strategic reserves) | 2–8 weeks (if tankers/insurers available) | Transport/farming costs jump; refinery grade mismatch cuts fuel output |
| **Pipeline Natural Gas** | Storage covers 1–3 winter months | 1–4 years (LNG terminals/pipelines) | Power price surge, fertilizer/chemical shutdowns (`energy-climate-resources`) |
| **Fertilizers & Agro-Chemicals** | 1 seasonal cycle | 3–9 months | Next harvest yield drops `10–25%`; delayed food inflation shock |
| **Industrial Intermediates & Auto/Rail Parts** | 2–6 weeks (just-in-time) | 3–12 months | Factory furloughs, rolling-stock grounding, export contraction |
| **Semiconductors, Avionics & Tooling** | 3–9 months spares | 1–5+ years | Defense/tech production stalls (`tech-science-infrastructure`, `war-military`) |
| **Pharmaceutical APIs & Medical Consumables** | 30–120 days | 6–18 months (regulatory re-approval) | Hospital rationing, sharp public-trust and media backlash |

## Tariffs, quotas, and trade-war retaliation

Model trade barriers realistically across both sides of the border:

- **Incidence split:** For goods without idle domestic factories, `60–90%` of a tariff passes through into domestic importer and retail prices within `30–90 days`; exporters absorb the rest via thinner margins or currency depreciation.
- **Intermediate-goods trap:** Taxing steel, aluminum, chemicals, or chips protects upstream producers while raising costs for far larger downstream manufacturing employers.
- **Targeted retaliation:** Retaliating governments intentionally select tariffs that hit **politically pivotal regions** in the sender state (farm belts, auto-plant swing districts, luxury wine/spirits, aircraft orders) to maximize domestic political pressure (`domestic-politics`, `elections-campaigns`).
- **Rule-of-origin rerouting:** Unilateral bilateral tariffs incentivize third-country assembly/re-labeling within `3–9 months`, narrowing the bilateral deficit without reducing the sender's overall trade deficit.
- **Fiscal side effect:** Customs revenues rise initially (`economy-finance`), then flatten or fall as import volumes shrink or reroute.

## Sanctions architecture and evasion ecology

Classify every sanctions package by scope and coalition breadth:

| Instrument | Primary Mechanism | Typical Evasion / Workaround | Residual Impact Despite Evasion |
|---|---|---|---|
| **Targeted Asset Freezes & Travel Bans** | Cuts named elites/oligarchs off from Western/foreign accounts | Relatives' trusts, domestic state compensation, friendly jurisdictions | Symbolic & personal elite friction; rarely alters state policy alone |
| **Export Controls (Dual-Use / Tech)** | Restricts chips, machine tools, optics, aviation spares | Third-country shell distributors, misdeclared HS codes, grey-market brokers | Higher prices (`+30–150%`), counterfeit/defective parts, slower production |
| **Sectoral Trade & Commodity Embargoes** | Bans imports of target's oil, metals, timber, or exports of machinery | Shadow tanker fleets, ship-to-ship transfers, blending/re-originating | Steep price discounts (`10–35%`) slashing target fiscal revenues |
| **Financial & Clearing Sanctions** | Cuts banks from USD/EUR clearing, SWIFT, sovereign bond markets | Local-currency bilateral settlement, crypto/hawala, regional clearing banks | High transaction friction, FX rationing, choked trade credit and FDI |
| **Secondary Sanctions** | Penalizes third-country firms/banks trading with the target | Small disposable single-purpose banks, state-backed barter channels | Forces major neutral banks to over-comply; strains diplomatic ties |

Keep evasion networks in Layer 3 (`KNOWLEDGE_LAYERS.json`) until customs audits, whistleblowers, or `intelligence-espionage` uncover specific intermediaries and expose them to enforcement or `media-information` reporting.

## Strategic shipping corridors and chokepoints

Disruptions at narrow maritime or overland arteries ripple globally within days:

- **Maritime Straits & Canals** (Hormuz, Bab el-Mandeb/Suez, Malacca, Panama, Bosporus/Dardanelles, Danish Straits, Gibraltar): rerouting around the Cape of Good Hope or Cape Horn adds `10–18 days` per voyage, absorbing `15–25%` of global container/tanker fleet capacity and doubling or tripling spot freight and war-risk insurance premiums.
- **Overland Rail & Pipelines:** Break-of-gauge border yards, cross-border bridges, and compressor stations create single-point chokepoints vulnerable to transit-state fees, border closures, or sabotage.
- **Port Congestion:** Even a `5–10 day` strike or customs slowdown at a premier hub creates a `3–6 week` vessel-scheduling whiplash across regional feeder ports.

## FDI, capital flight, and development finance

Cross-border capital moves faster than ships and reacts immediately to institutional credibility:

- **FDI decision drivers:** Legal contract enforcement (`law-institutions`), predictable taxes/tariffs, grid/port reliability (`tech-science-infrastructure`), currency convertibility, and low conflict risk. Announcing sudden asset nationalizations or windfall confiscations halts greenfield inflows within days and raises sovereign borrowing spreads (`economy-finance`).
- **Tied vs. untied bilateral aid:** Tied grants and concessional export-credit loans require recipient states to hire sender-country contractors and buy sender equipment—boosting the donor's exporters while building long-term spares/maintenance dependency.
- **Sovereign creditor leverage:** Heavy bilateral infrastructure debt owed to a single foreign lender creates diplomatic vulnerability during refinancing crunches (port leases, mineral off-take collateral, UN/regional voting pressure), tracked jointly with `diplomacy-negotiations` and `international-organisations`.

## Cross-engine handoff signals

| Trade / Development Trigger | Target Engine | Downstream Update |
|---|---|---|
| Tariff wave, freight spike, or export-revenue drop | `economy-finance` | Adjust CPI inflation, GDP growth, fiscal tariff revenue, FX/debt pressure |
| Oil, LNG, coal, or critical-mineral embargo | `energy-climate-resources` | Shift import dependency, domestic power costs, reserve drawdowns |
| Dual-use component or machine-tool cutoff | `tech-science-infrastructure`, `war-military` | Delay TRL/factory schedules, reduce munitions/spares replenishment |
| Sanctions imposition or secondary-sanction clash | `world-global-affairs`, `diplomacy-negotiations` | Update `bilateral_relations`, trigger diplomatic demarches or counter-blocs |
| WTO dispute, IMF emergency loan, or UNSC embargo | `international-organisations` | Formal multilateral voting, compliance monitoring, conditional tranches |
| Evasion shell network exposed or intercepted | `intelligence-espionage`, `media-information` | Transfer Layer 3 fact to Layer 2/4, trigger scandal or secondary penalties |
