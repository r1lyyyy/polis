# Constitutional Review, Judicial Independence & Illegal-Action Reference

## Contents

- [Constitutional architecture typologies](#constitutional-architecture-typologies)
- [Statutory and procedural checkpoints](#statutory-and-procedural-checkpoints)
- [Judicial independence tiers and court timelines](#judicial-independence-tiers-and-court-timelines)
- [Permitting illegal actions: full consequence cascade](#permitting-illegal-actions-full-consequence-cascade)
- [Domestic law versus international law](#domestic-law-versus-international-law)
- [Historical legal context guardrails](#historical-legal-context-guardrails)

## Constitutional architecture typologies

Match every legality check to the country's actual constitutional model in `countries/<id>.json.constitution`:

| Architecture | Who Reviews Legality? | Key Structural Friction |
|---|---|---|
| **Codified Constitution + Strong Judicial Review** (e.g., US, Germany, India, Brazil) | Supreme or Constitutional Court can strike down primary statutes and executive acts | Standing rules, injunctions, supermajority amendment bar, federal jurisdiction splits |
| **Uncodified / Parliamentary Sovereignty** (e.g., UK, New Zealand) | Courts police executive *ultra vires* and statutory compatibility, but cannot invalidate sovereign primary statutes | Constitutional conventions, royal/head-of-state prerogative limits, devolved assembly consent |
| **Ex-Ante Constitutional Council / Semi-Presidential** (e.g., France) | Constitutional Council reviews bills *before* promulgation plus administrative courts (`Conseil d'État`) over decrees | Executive decree powers vs parliamentary domain, cohabitation friction |
| **Federal / Confederal Division of Powers** (e.g., Canada, Switzerland, Australia) | Apex court arbitrates national vs state/provincial competence and fiscal powers | Sub-national governments (`federal-regional-politics`) sue to block federal preemption |
| **Authoritarian / Hybrid "Rule by Law"** (one-party, junta, personalist) | Courts enforce regime statutes strictly against rivals while deferring to core leadership | Informal elite pacts, military/party charter red lines, severe external investor/treaty skepticism |

## Statutory and procedural checkpoints

Before marking an act `lawful`, verify the procedural chain required by the regime:

1. **Primary Legislation:** Proper chamber introduction → committee scrutiny → floor passage meeting `majority_threshold` (or supermajority for constitutional amendments) → upper-chamber review/reconciliation → head-of-state assent or veto override → official gazette promulgation.
2. **Executive Decrees & Secondary Legislation:** Must rest on an explicit statutory delegation or constitutional prerogative; cannot silently levy new taxes, appropriate unvoted funds, or suspend habeas corpus without enabling law.
3. **Appointments & Removals:** Independent officers (central-bank governors, chief justices, election commissioners, prosecutors) generally enjoy statutory tenure protections ("for cause" removal only); firing them at will triggers immediate `ultra_vires` / `unlawful` flags.
4. **War & Emergency Powers:** Distinguish defensive emergency response (executive immediate action) from sustained deployment, conscription, or martial law (legislative ratification window).

## Judicial independence tiers and court timelines

Calibrate bench behavior to `constitution.judicial_independence` (`0–100`):

- **High (`75–100`):** Judges hold secure tenure, random or seniority-based case assignment, and strong professional bar backing. Executive pressure backfires publicly and accelerates injunctions.
- **Contested (`40–74`):** Apex court contains ideological or patronage blocs; lower courts may issue bold injunctions that appellate benches stay; court-packing, budget cuts, or disciplinary tribunals are live political weapons.
- **Captured (`0–39`):** Judiciary aligns with ruling faction; legal challenges serve mainly to create a public Layer 2 record, stall international enforcement, or rally civil society and foreign critics.

**Realistic Litigation Clocks (register in `WORLD_STATE.json.scheduled_deadlines`):**
- Ex-parte Temporary Restraining Order / Emergency Stay: `1–3` days.
- Contested Preliminary Injunction Hearing: `5–14` days.
- Full Constitutional / Judicial Review Merits Ruling: `21–90` days (faster `7–21` days for acute election or dissolution crises).
- Appellate / Final Apex Judgment: `30–180` days.

## Permitting illegal actions: full consequence cascade

When an actor pushes through a physically executable `ultra_vires` or `unlawful` act, trace up to six concrete channels of blowback rather than displaying a generic error:

1. **Civil-Service & Law-Officer Friction:** Senior civil servants demand a written "Ministerial Direction" shifting personal legal/audit liability; the Attorney General or Solicitor General may resign rather than certify legality.
2. **Judicial Intervention:** Opposition parties, affected regions, unions, or civil-rights NGOs file suit; courts issue stays, injunctions, or declarations of unlawfulness.
3. **Legislative Accountability:** Triggers emergency debates, select-committee subpoenas, contempt citations, censure motions, or formal impeachment (`domestic-politics`).
4. **Media & Public Legitimacy:** If leaked or gazetted, drives `media-information` constitutional-crisis framing, eroding `executive.legitimacy` (`-5` to `-20`) and `society.institutional_trust` (`-5` to `-25`).
5. **Economic & Market Rule-of-Law Premium:** Arbitrary property seizures, central-bank interference, or court defiance raises sovereign borrowing yields, deters FDI, and triggers capital flight (`economy-finance`, `trade-development`).
6. **International & Treaty Retaliation:** Violating ratified trade, human-rights, or diplomatic treaties triggers retaliatory tariffs, suspended aid/EU/IMF tranches, ICJ/WTO/arbitration filings, or ICC scrutiny (`diplomacy-negotiations`, `international-organisations`).

## Domestic law versus international law

Never assume international law automatically overrides domestic statutes inside a sovereign state:
- **Monist systems** (e.g., Netherlands, parts of French/civil-law tradition): Ratified treaties directly enter domestic law and can be invoked by domestic courts above ordinary statutes.
- **Dualist systems** (e.g., UK, Australia, Canada, India): Ratified treaties bind the state *internationally* immediately, but domestic courts cannot enforce them until parliament passes incorporating legislation.
- **Sovereign Immunity & Enforcement Gap:** Breaking international law rarely results in international police arresting a sitting leader; enforcement operates via reciprocal treaty suspension, sanctions, frozen sovereign assets abroad, travel-warrant isolation (ICC), and collapsed bilateral `trust`.

## Historical legal context guardrails

Check `WORLD_STATE.json.current_date` and `scenario_type` before citing legal doctrines:
- **Pre-1919 (Classical Westphalian / Imperial Era):** No UN Charter ban on conquest, no Universal Declaration of Human Rights, limited suffrage/colonial legal dualism; Hague Conventions (`1899`/`1907`) and bilateral treaties govern interstate norms.
- **1919–1945 (Interwar / League Era):** League of Nations Covenant, Permanent Court of International Justice, Kellogg-Briand Pact, 1929 Geneva POW Convention—weak enforcement mechanisms.
- **1945–1991 (UN & Cold War Era):** UN Charter Article 2(4) & 51, 1949 Geneva Conventions, GATT (pre-WTO), Bretton Woods, regional courts emerging (ECHR 1953, ECJ); no ICC (`2002`).
- **Post-1991 (Contemporary / Future):** WTO dispute settlement, Rome Statute/ICC (`2002`), dense BIT investor-state arbitration, data-privacy/cyber statutes, expansive constitutional courts.
