# Industrial Capacity, R&D Pipelines & Infrastructure Reference

## Contents

- [Technology Readiness Levels and sector timelines](#technology-readiness-levels-and-sector-timelines)
- [Critical infrastructure sectors and failure cascades](#critical-infrastructure-sectors-and-failure-cascades)
- [Industrial base archetypes and conversion lags](#industrial-base-archetypes-and-conversion-lags)
- [Dual-use strategic tech chokepoints](#dual-use-strategic-tech-chokepoints)
- [Megaproject political economy and overrun profile](#megaproject-political-economy-and-overrun-profile)
- [Cross-engine handoff matrix](#cross-engine-handoff-matrix)

## Technology Readiness Levels and sector timelines

Use era-appropriate baselines (1920s steel/radio, 1960s aerospace/nuclear, 2020s semiconductors/AI/biotech) and enforce realistic development lead times:

| Technology Domain | Prototype (TRL 4–6) | Fielded / Commercial (TRL 9) | Key Non-Monetary Bottleneck |
|---|---|---|---|
| **Software / Digital Governance / Cyber Tools** | 2–6 months | 6–18 months | Skilled engineers, legacy data integration, security vetting |
| **Tactical Drones / Modular Electronics** | 3–9 months | 6–18 months | Optics, batteries, chips, RF components, field iteration |
| **Pharmaceuticals & Vaccines** | 6–18 months | 1–5 years (accelerated: 9–15m) | Clinical trials, sterile fill-finish capacity, chemical precursors |
| **Grid-Scale Storage / Renewables Manufacturing** | 1–2 years | 2–5 years | Cathode/polysilicon refining, grid interconnection queues |
| **Conventional Rail, Bridges & Port Terminals** | 6–18m design/permitting | 2–6 years build | Land acquisition, environmental review, heavy cranes, concrete/steel |
| **High-Speed Rail / Major Nuclear Power Plant** | 1–3 years design/siting | 6–12 years build | Regulatory licensing, specialized pressure vessels, regional lawsuits |
| **Leading-Edge Semiconductor Fab / Aerospace Engine** | 2–4 years | 4–8+ years | EUV/DUV lithography, ultra-pure chemicals, single-crystal metallurgy, yield learning |

## Critical infrastructure sectors and failure cascades

Track infrastructure health (`0–100`) and spare capacity (`low` | `moderate` | `high`) in `simulation/economy/<id>.json.infrastructure`:

| Sector | Warning Signs (`health 30–49`) | Acute Failure Cascade (`health < 30` or Shock) |
|---|---|---|
| **Rail & Freight Corridors** | Speed restrictions, signaling faults, rolling-stock delays | Derailment, bridge closure → coal/grain/factory-input pileup within 48–96 hours |
| **Ports & Waterways** | Berth wait queues > 4 days, aging cranes, dredging arrears | Crane collapse or channel blockage → import shortage + export revenue slump (`trade-development`) |
| **Grid Transmission & Transformers** | Regional voltage sags, curtailed renewables, peak-hour brownouts | Substations fail in heatwave/cold snap → rolling blackouts (`energy-climate-resources`), hospital/factory halt |
| **Telecoms, Subsea Cables & Compute** | Rural dead zones, congested peering, single-cable dependency | Cable cut or core-router failure → payment/banking disruption, market freeze, security panic |
| **Water, Dams & Urban Sanitation** | High pipe leakage (> 30%), reservoir drawdown, pump outages | Boil-water crisis, urban rationing, agricultural yield drop → sharp `society-public-opinion` anger |

### Maintenance-debt rule of thumb

- Adequate annual maintenance holds sector health flat (`±0` per year).
- Cutting capital maintenance by `25–50%` under austerity saves immediate cash in `economy-finance` while draining `3–6` health points per year (accelerated under extreme weather or heavy wartime freight).
- Restoring degraded infrastructure costs `1.5x–2.5x` the deferred savings and takes `1–3 years` of disrupted service while repairs run.

## Industrial base archetypes and conversion lags

Classify each tracked country's real manufacturing capacity before resolving procurement or wartime surge:

1. **Deep Integrated Industrial Power** (broad metallurgy, chemicals, machine tools, electronics, heavy engineering): can expand munitions, grid hardware, or ships in `6–18 months`, constrained mainly by skilled labor and raw inputs.
2. **Specialized High-Tech Node** (elite chips, precision optics, pharma, or software, but thin heavy bulk manufacturing): massive export leverage (`trade-development`), yet vulnerable to energy/raw-material disruption and slow on bulk steel/munitions ramp-up.
3. **Assembly & Export Workshop** (high factory employment, dependent on imported subcomponents and foreign IP): fast consumer/drone assembly if supply lines stay open; halts quickly under component export controls.
4. **Service / Finance-Heavy Economy** (high GDP per capita, hollowed-out heavy industry): strong capital markets to *buy* foreign hardware, but `18–36+ months` to rebuild domestic forging, shipyards, or chemical plants from scratch.
5. **Resource-Extractive / Agrarian Economy** (raw commodities dominant, thin tooling base): heavily reliant on foreign contractors, imported spares, and EPC loans for rail, ports, refineries, and telecoms.

## Dual-use strategic tech chokepoints

Strategic competition turns on narrow, hard-to-duplicate upstream nodes rather than broad headlines:

- **Semiconductors & Compute:** Lithography equipment, photomasks, electronic design automation (EDA) software, specialty photoresists/gases, advanced packaging, high-bandwidth memory, AI accelerator clusters.
- **Aerospace & Precision Defense:** Turbofan hot-section metallurgy, radiation-hardened avionics, optical-grade glass, inertial guidance gyroscopes, solid rocket propellant precursors, nitroglycerin/nitrocellulose feedstocks.
- **Telecoms & Space:** Launch vehicles, low-Earth orbit satcom constellations, base-station RF semiconductors, subsea cable-laying vessels and repair ships.
- **Biotech & Chemicals:** Active pharmaceutical ingredient (API) intermediates, industrial fermentation bioreactors, precision lab instrumentation.
- **Industrial Electrification:** Large high-voltage power transformers (lead times often 18–36 months globally), grain-oriented electrical steel, refined rare-earth magnets, battery-grade lithium/graphite processing.

When an adversary or supplier imposes export controls (`trade-development`), check **stockpile runway** (typically `3–9 months` of spares), **grey-market smuggling/transshipment leakage** (expensive, low volume), and **domestic substitution timeline** (usually years, at lower initial yield/performance).

## Megaproject political economy and overrun profile

Large public works obey recurring real-world patterns:
- **Optimism bias:** Initial ministerial estimates routinely understate final cost by `20–60%` and schedule by `25–50%` unless independent engineering audits are mandated.
- **Land & federalism friction:** Compulsory land purchase, indigenous/local heritage sites, and regional cost-sharing trigger lawsuits (`law-institutions`) and governor standoffs (`federal-regional-politics`).
- **Graft vulnerability:** Single-source emergency tenders and weak procurement oversight invite inflated subcontracts and shoddy materials (`corruption-lobbying-patronage`), storing up future `industrial_accident` scandals.
- **Political timing:** Breaking ground wins modest regional headlines (`elections-campaigns`); years of traffic disruption and cost-overrun audits drain approval long before the ribbon-cutting pays off.

## Cross-engine handoff matrix

| Tech / Infrastructure Development | Target Engine | Downstream Consequence |
|---|---|---|
| Major R&D subsidy or infrastructure bill | `economy-finance` | Multi-year capital expenditure schedule, borrowing impact, long-run productivity lift |
| Port, rail, or broadband commissioning | `trade-development`, `economy-finance` | Lower freight/logistics cost, higher export throughput, regional FDI attraction |
| Grid transmission upgrade or substation failure | `energy-climate-resources`, `crisis-events` | Enables renewable integration or triggers cascading blackout chain |
| Defense-factory expansion or munitions shortage | `war-military` | Adjusts monthly replacement rates, readiness ceilings, and operational tempo |
| Foreign tech-transfer deal or export control | `trade-development`, `diplomacy-negotiations` | Shifts bilateral leverage, compliance disputes, or retaliation lists |
| Covert IP theft or sabotage of critical assets | `intelligence-espionage` | Accelerates rival TRL by 6–18 months or triggers covert `infrastructure_failure` |
