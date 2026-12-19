---
name: international-organisations
description: >
  Models formal multilateral governance institutions, voting rules, and enforcement
  gaps: UN General Assembly and UNSC veto dynamics, IMF and World Bank bailouts with
  structural conditionality, regional blocs (EU, NATO, AU, ASEAN, Mercosur), ICC
  indictments and arrest warrants, WTO trade dispute panels, and multilateral sanctions
  compliance and evasion. Use during Step 4 of daily ticks, for bailout talks, UN votes,
  bloc sanctions, ICC warrants, or trade rulings. Not for bilateral treaty talks
  (diplomacy-negotiations), general country tracking (world-global-affairs), or
  bilateral tariff math (trade-development).
---

# International Organisations Engine

Models multilateral bodies as real procedural arenas governed by charters, voting thresholds, vetoes, quota weights, and sovereign compliance gaps—never as an omnipotent world government and never as meaningless window dressing. Every UN resolution, IMF tranche, regional-bloc sanction, ICC warrant, or WTO panel ruling travels through explicit member-state incentives and domestic blowback.

## When to use

- Step 4 of a daily tick (`sim-time-tick`) when multilateral votes, IMF/World Bank quarterly tranche reviews, regional-bloc summits, ICC proceedings, WTO panel deadlines, or sanctions compliance checks fall due.
- Requesting an IMF/World Bank rescue package, lobbying UNSC permanent members, invoking NATO Article 4/5 or EU/AU/ASEAN mechanisms, facing an ICC warrant, or contesting tariffs/subsidies at the WTO.
- Tracking multilateral sanctions leakage, third-country transshipment, shadow fleets, or secondary-sanctions pressure.

**When not to use:** Direct bilateral leader summits and private treaty drafting (`diplomacy-negotiations`), macro country profiles and bilateral alignment tracking (`world-global-affairs`), bilateral trade balances and supply-chain economics (`trade-development`), or combat operations (`war-military`).

## State ownership

- **Reads:** `simulation/WORLD_STATE.json` (`countries`, `bilateral_relations`, `active_conflicts`, `scheduled_deadlines`, `global_indicators`), `simulation/countries/<id>.json`, `simulation/organisations/*.json` (`international_organisation`), `simulation/diplomacy/*.json`, `simulation/intelligence/KNOWLEDGE_LAYERS.json`, `simulation/events/ACTIVE_CHAINS.json`.
- **Writes:** `organisations/*.json` (`international_organisation` initiatives, agendas, program status), `diplomacy/*.json` (multilateral memberships, active IMF/World Bank programs, sanctions regimes, WTO dockets), `WORLD_STATE.json` (`bilateral_relations`, `scheduled_deadlines` for votes/reviews/summits), `countries/<id>.json` (`economy` bailout tranches/debt/sanctions impacts, `military.alliances`), `events/ACTIVE_CHAINS.json` (`diplomatic_crisis`, `economic_shock`), `documents/` (UNSC resolutions, IMF Letters of Intent, ICC warrants, WTO reports, bloc communiques).
- **Epistemic layer:** Published resolutions, IMF staff-level agreements, WTO panel reports, and public sanctions lists enter Layer 2. Private P5 veto red lines, confidential IMF debt-sustainability warnings, sealed ICC warrant applications, and covert sanctions-evasion routes remain Layer 3 (`KNOWLEDGE_LAYERS.json`).

## Workflow

1. **Check charter rules, membership, and jurisdiction.** Verify whether the target state is a member or treaty party (e.g., Rome Statute party for ICC, WTO member, EU/NATO/AU/ASEAN/Mercosur member) and confirm the exact voting threshold (UNSC P5 veto, unanimity, qualified majority, or quota-weighted Executive Board).
2. **Assemble member-state whip counts and conditionality.** Never treat an organisation as a black box. Derive votes and demands from key member capitals' domestic politics and `bilateral_relations`—including single-member holdouts (NATO accession, EU foreign-policy unanimity), P5 client protection, and IMF staff fiscal/FX benchmarks.
3. **Resolve formal decision, tranche, or ruling with realistic pacing.**
   - **UNSC / UNGA:** Distinguish legally binding Chapter VII resolutions (subject to P5 veto) from politically weighty but non-binding UNGA resolutions.
   - **IMF / World Bank:** Require Prior Actions before Board approval and release funds in staged quarterly/semi-annual tranches tied to verifiable primary-balance, subsidy, FX, or anti-corruption milestones.
   - **Regional blocs, ICC & WTO:** Enforce actual procedural lags (weeks for emergency bloc sanctions, months to years for ICC investigations or WTO panels/retaliation authorizations).
4. **Model compliance, partial enforcement, and evasion.** Member states routinely hedge: third-country transshipment hubs, shadow tankers, alternative payment rails, and diplomatic non-execution of ICC warrants during foreign visits. Apply realistic `60–180` day evasion adaptation unless backed by secondary financial sanctions.
5. **Propagate domestic and diplomatic fallout and persist.** Feed IMF austerity into `economy-finance` and `religion-culture-labour` strikes; feed ICC warrants into `character-personal-life` travel limits; feed bloc fund freezes or sanctions into `trade-development` and `WORLD_STATE.json`.

## Patterns

### Multilateral voting & enforcement matrix

| Institution | Decision Rule | Primary Veto / Holdout Risk | Real Enforcement Lever |
|---|---|---|---|
| **UN Security Council** | 9/15 votes + zero P5 vetoes (US, UK, France, Russia, China) | Any single P5 member | Binding Chapter VII sanctions, arms embargoes, peacekeeping mandates |
| **UN General Assembly** | Simple majority (2/3 on key questions); no veto | None, but resolutions are non-binding | Diplomatic isolation, legitimacy framing, Uniting for Peace referrals |
| **IMF / World Bank** | Quota-weighted Executive Board (US holds effective 15%+ supermajority veto on charter changes) | Major shareholders & debt-sustainability staff rules | Staged FX liquidity tranches, catalytic unlock of private/Paris Club debt relief |
| **EU** | QMV (trade, single market, rule-of-law funds) vs Unanimity (CFSP sanctions, enlargement, tax) | Single member on sanctions/accession | Single-market fines, cohesion/recovery fund freezes, coordinated customs sanctions |
| **NATO** | Strict consensus (unanimity) across all allies | Single ally blocking accession or joint ops | Article 4 consultations, Article 5 collective defense commitment, integrated command |
| **AU / ASEAN / Mercosur** | Consensus / regional peace councils (AU suspends coups automatically; ASEAN non-interference norm) | Sub-regional allies or consensus paralysis | Membership suspension, regional transit/tariff access, mediation legitimacy |
| **ICC** | Independent prosecutor + Pre-Trial Chamber judges | Non-party states; UNSC referral veto | Arrest warrants binding Rome Statute parties; severe travel/diplomatic stigma |
| **WTO** | Dispute panel reports (Appellate Body appeal-into-the-void deadlock for non-MPIA states) | Appeal into legal limbo without bilateral arbitration | Authorized retaliatory tariffs up to adjudicated trade-damage value |

### IMF structural conditionality loop

`FX/sovereign crisis` → `Staff-Level Agreement (SLA)` → `Prior Actions (fuel-subsidy cut, FX float, or primary-surplus budget)` → `Domestic approval drop & union/street backlash (religion-culture-labour)` → `Board Approval & Tranche 1` → `Quarterly Review (compliance vs waiver bargaining)` → `Macro stabilization OR program derailment & sovereign default`.

### Multilateral sanctions compliance & evasion curve

- **Days 1–30 (Shock Phase):** Asset freezes, SWIFT/correspondent-bank cutoffs, and insurance bans hit trade volume and currency immediately (`trade-development`, `economy-finance`).
- **Days 31–180 (Rerouting Phase):** Target builds shell importers, third-country transshipment via neutral neighbours, shadow-fleet shipping, and local-currency settlement—recovering `30–65%` of blocked trade at a `10–35%` import/export price penalty.
- **Escalation Lever:** Closing leakage requires **secondary sanctions** threatening third-country banks—which damages `bilateral_relations.trust` with neutral trading partners.

### Regional-bloc, UNSC & ICC operational rules

- **UNSC strategic abstentions:** A P5 abstention does **not** veto a resolution. Diplomatic drafting frequently trades away Chapter VII enforcement or narrows sanctions lists specifically to turn a threatened P5 veto into an abstention (`diplomacy-negotiations`).
- **IMF debt-sustainability gate:** When a borrower's sovereign debt is unsustainable (`debt_to_gdp_pct` unserviceable), IMF staff will withhold Executive Board disbursement until bilateral official creditors (Paris Club and major non-Paris Club lenders) and private bondholders commit to verifiable debt reprofiling—often adding 3–18 months of FX bleed.
- **Regional-bloc holdout leverage:** Inside EU unanimity votes (sanctions, enlargement) and NATO accession ratifications, a single holdout member routinely extracts unrelated concessions (unfrozen cohesion funds, arms-export waivers, or bilateral security assurances) before lifting its block.
- **AU, ASEAN & Mercosur clauses:** The AU automatically suspends member governments after military coups (though sub-regional splits blunt armed enforcement); ASEAN enforces strict non-interference and consensus; Mercosur pairs customs-union bargaining with its Ushuaia democracy suspension clause.
- **ICC complementarity & travel radius:** The ICC cannot act if credible domestic courts (`law-institutions`) genuinely prosecute the conduct. Once an arrest warrant issues, it rarely topples a sitting leader directly, but immediately shrinks diplomatic travel across Rome Statute states (`character-personal-life`), forces awkward host-state compliance crises, and deepens international isolation.
- **WTO dispute timelines & appellate deadlock:** Formal consultations take 60 days and panel rulings take 9–18+ months; unless both disputants belong to an interim appeal mechanism (such as MPIA), a losing state can appeal "into the void" of the vacant Appellate Body—forcing complainants to choose between unilateral retaliation (`trade-development`) or negotiated settlement.

Consult [`references/multilateral-governance.md`](references/multilateral-governance.md) for UNSC Chapter VII wording, IMF facility types, regional-bloc rulebooks, ICC complementarity rules, and sanctions-evasion typologies.

## Check it

1. Run `python3 skills/runtime/sim-consistency-qa/scripts/check_sim_state.py simulation --strict` after committing multilateral votes, bailouts, or sanctions updates.
2. Verify every pending UNSC vote, IMF tranche review, bloc summit, or WTO panel ruling has an entry in `WORLD_STATE.json.scheduled_deadlines` with accurate `date` and `engine`.
3. Verify IMF/World Bank disbursement tranches reconcile with `countries/<id>.json.economy` (`debt_to_gdp_pct`, `budget_revenue_billions`, `budget_expenditure_billions`) and `WORLD_STATE.json`.
4. Confirm any covert sanctions-evasion network or sealed ICC/IMF negotiation memo remains `publicly_known: false` in `intelligence/KNOWLEDGE_LAYERS.json` until leaked or publicly announced.

## Gotchas

- **Omnipotent UN / ICC fallacy** → treating an ICC arrest warrant or UNGA condemnation as instantly removing a sitting head of state; neither body possesses a standing police force and both depend entirely on state-party compliance.
- **Forgetting P5 or consensus vetoes** → passing binding UNSC sanctions against a P5 ally or expanding NATO/EU sanctions while ignoring a holdout member state with documented bilateral ties.
- **Unconditional instant IMF rescues** → wiring $20 billion overnight with zero prior actions, zero domestic austerity friction, and no staged quarterly reviews.
- **Hermetic 100% sanctions seals** → assuming sanctions permanently freeze all trade; always model neutral-country transshipment, shadow-fleet premiums, and secondary-sanctions diplomatic friction.
- **Overnight WTO rulings** → WTO panels take months to years to adjudicate and authorize retaliation, and non-MPIA states can delay enforcement by appealing into the Appellate Body vacancy.

## Resources

- Read [`references/multilateral-governance.md`](references/multilateral-governance.md) when resolving UNSC veto negotiations, selecting IMF/World Bank lending facilities, applying EU/NATO/AU/ASEAN/Mercosur charter clauses, or modeling ICC jurisdiction and sanctions evasion.

## Related skills

- `world-global-affairs`: global alliances, rivalries, foreign governments, and macro shocks.
- `diplomacy-negotiations`: bilateral side-deals, vote-buying, and summit bargaining behind multilateral arenas.
- `trade-development`: tariffs, embargoes, customs flows, FDI, and supply-chain rerouting.
- `economy-finance`: sovereign debt restructuring, FX reserves, currency crises, and austerity budgets.
- `law-institutions`: treaty ratification, domestic incorporation of international rulings, and legal compliance.

## Version notes

Last verified 2026-12-19.

- Targets `schemas/world_state.schema.json`, `schemas/actor_state.schema.json`, and `schemas/event_chain.schema.json` (`v1`).
