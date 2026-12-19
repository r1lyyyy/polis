---
name: law-institutions
description: >
  Performs constitutional, statutory, administrative, and international-law legality validation,
  tracks judicial independence, courts, injunctions, emergency powers, and treaty compliance,
  and permits physically executable illegal actions while propagating concrete constitutional,
  political, media, and diplomatic consequences. Use during Stage 2 validation, court challenges,
  impeachments, or emergency decrees. Not for parliamentary whipping (domestic-politics), street
  policing and criminal trials (crime-justice-policing), or UN/ICC diplomacy (international-organisations).
---

# Law & Institutions Engine

Enforces the constitutional and statutory architecture of every tracked state without acting as a nanny guardrail. Physically impossible acts are rejected; physically executable **illegal** acts are allowed to proceed when subordinate actors comply, tagged with exact legal violations, and met with authentic judicial, civil-service, political, media, and international consequences grounded in the campaign's regime type and historical era.

## When to use

- Stage 2 (`Engine Validation`) for any decree, bill, emergency declaration, appointment, dismissal, surveillance order, war deployment, asset freeze, or treaty breach.
- Step 3 of every daily tick (`sim-time-tick`) to advance court filings, interim injunctions, constitutional challenges, statutory sunset clauses, and impeachment/removal proceedings.
- Assessing judicial independence, separation of powers, federal jurisdiction disputes, or domestic vs international law conflicts.
- Drafting or citing formal legal instruments (statutes, executive orders, Attorney General opinions, judicial injunctions, supreme-court rulings) in `documents/`.

**When not to use:** Legislative vote arithmetic, coalition politics, and cabinet reshuffles (`domestic-politics`), routine policing, criminal prosecution, and prisons (`crime-justice-policing`), UNSC/ICC/WTO multilateral procedures (`international-organisations`), or electoral district/seat math (`elections-campaigns`).

## State ownership

- **Reads:** `simulation/WORLD_STATE.json`, `simulation/countries/<id>.json` (`regime_type`, `constitution`, `executive`, `legislature`, `regions`, `society`), `simulation/organisations/*.json` (courts, attorney general, constitutional council, inspectorates), `simulation/documents/*`, `simulation/events/ACTIVE_CHAINS.json`.
- **Writes:** `countries/<id>.json` (`constitution.judicial_independence`, `constitution.emergency_powers_active`, `executive.legitimacy`, `society.institutional_trust`), `WORLD_STATE.json` (`scheduled_deadlines` for hearings, injunction expiries, emergency renewals; `countries[<id>].stability`), `events/ACTIVE_CHAINS.json` (category `constitutional_crisis`), `intelligence/KNOWLEDGE_LAYERS.json` (privileged legal counsel in Layer 3 vs public rulings in Layer 2), `documents/` (opinions, injunctions, judgments, enacted statutes), `timeline/CHRONICLE.md`.
- **Epistemic layer:** Internal Attorney General / Government Legal Service advice begins in Layer 3 (`classification: "cabinet"` or `"departmental"`); enacted laws, gazetted decrees, court filings, injunctions, and judgments enter Layer 2 (`publicly_known: true`).

## Workflow

1. **Ground the legal baseline in regime and era.** Read `countries/<id>.json.constitution` (`type`, `term_years`, `judicial_independence`, `emergency_powers_active`, `federal_structure`), `regime_type`, and `WORLD_STATE.json` (`scenario_type`, `current_date`). Never import modern US judicial review into parliamentary sovereignty systems or post-1945 treaty law into pre-1945 historical campaigns (see [`references/constitutional-review.md`](references/constitutional-review.md)).
2. **Run the four-tier legality audit.** Evaluate the proposed action across:
   - **Constitutional / Basic Law:** separation of powers, term limits, reserved rights, emergency thresholds, federal competence.
   - **Statutory & Procedural:** bicameral passage, assent/veto rules, secondary-legislation limits, budget supply authority, war-powers statutes.
   - **Administrative / Ultra Vires:** acting within delegated ministerial authority, proper notice/consultation, avoiding manifestly unlawful orders.
   - **International Law & Ratified Treaties:** UN Charter, IHL, human-rights conventions, trade/investment treaties, bilateral pacts currently in force.
   Assign one verdict: `lawful`, `contested`, `ultra_vires`, or `unlawful`.
3. **Separate physical impossibility from illegality.**
   - **Physically impossible** (e.g., an opposition MP unilaterally signing a royal assent or disbursing Treasury funds without authority) → block at validation.
   - **Executable but unlawful / ultra vires** (e.g., executive bypassing parliament by decree, ignoring an injunction, ordering warrantless domestic wiretaps, breaking a ratified treaty) → **permit execution if implementing officials obey**, record the violation in Layer 1 (`KNOWLEDGE_LAYERS.json`), and trigger realistic institutional friction.
4. **Resolve institutional compliance, litigation, and court rulings.** Weigh `constitution.judicial_independence` (`0–100`) alongside civil-service norms and executive leverage:
   - Compute immediate internal resistance (Attorney General legal objection or resignation, permanent-secretary "ministerial direction" letter, refusal by independent central bank or election commission).
   - Schedule realistic court timelines in `WORLD_STATE.json.scheduled_deadlines` (emergency injunction `1–5` days; full constitutional merits hearing `14–90` days; appeals `30–180` days).
   - If the executive openly defies a binding court order, escalate immediately to a `constitutional_crisis` chain in `events/ACTIVE_CHAINS.json`.
5. **Propagate consequences, file instruments, and persist.** Update `legitimacy`, `institutional_trust`, `judicial_independence` (if courts are packed, purged, or ignored), and `stability`; hand off political impeachment/censure to `domestic-politics`, street backlash to `society-public-opinion`, bond/investor rule-of-law risk to `economy-finance`, and treaty retaliation to `diplomacy-negotiations` / `international-organisations`. Save the formal legal artifact in `documents/`.

## Patterns

### Legality verdict × Judicial independence matrix

| Verdict | High Independence (`75–100`) | Contested (`40–74`) | Captured (`0–39`) |
|---|---|---|---|
| `lawful` | Routine execution; judicial challenges dismissed on standing/merits | Normal execution; partisan procedural delays possible | Instant compliance |
| `contested` | Expedited judicial review; partial stay possible; AG cautions cabinet privately | Narrowly split bench; outcome tracks judicial faction & public pressure | Rubber-stamped; opposition cries foul externally |
| `ultra_vires` | High probability of interim injunction (`2–7` days) + quashing order; civil-service direction letter required | Selective enforcement or slow-walked appeal; political bargaining behind scenes | Upheld or dismissed on technicality; erodes foreign investor/treaty trust |
| `unlawful` | Prompt injunction, law-officer resignations, contempt citations; defiance triggers `constitutional_crisis` | Open institutional clash; executive may purge/pack bench (`judicial_independence -15` to `-30`) | Domestically unblocked, but triggers Layer 2/4 scandal, diaspora/sanctions backlash, and long-term elite fear |

### Defying a binding court order ("Constitutional Brink")

Courts possess moral and procedural authority, not armies. When an executive defies a supreme/constitutional court order:
1. Check whether implementing agencies (Treasury, police, military, civil service, regional governors) obey the court or the executive.
2. Drop `society.institutional_trust` (`-10` to `-25`) and `executive.legitimacy` (`-10` to `-20`); trigger sovereign bond spread widening (`economy-finance`) and formal bar/judicial protests.
3. Open or advance a `constitutional_crisis` chain (`severity >= 4`) in `ACTIVE_CHAINS.json` with `interrupt_skip: true`.

### Emergency powers sunset discipline

Setting `constitution.emergency_powers_active: true` MUST:
- Cite the specific constitutional/statutory trigger (war, disaster, insurrection, pandemic).
- Register a mandatory parliamentary/judicial review or sunset date (`14–90` days) in `WORLD_STATE.json.scheduled_deadlines`.
- Impose cumulative `legitimacy` and `press_freedom` / civil-liberties penalties if renewed after the acute threat subsides.

### Legal validation audit block (`documents/` & Layer 3)

Whenever an action triggers a `contested`, `ultra_vires`, or `unlawful` ruling, persist a structured audit record in `documents/<id>.md` (privileged Layer 3 for cabinet legal opinions; Layer 2 once filed in court or gazetted):

```yaml
action_ref: "exec_order_asset_freeze_2027_05"
constitutional_model: "parliamentary_sovereignty"
verdict: "ultra_vires"
breached_authorities: ["Central Bank Independence Act s.14", "Bilateral Investment Treaty Art. 6"]
implementing_friction: "permanent_secretary_direction_required"
injunction_deadline: "2027-05-19"
consequences: ["ag_resignation_risk", "bond_yield_spread_widening", "arbitration_notice"]
```

Present domestic legal friction in-world through formal legal instruments—an Attorney General minute, a Permanent Secretary accounting-officer letter, or an apex court interim-injunction order—rather than out-of-character rule lectures.

## Check it

1. Run `python3 skills/runtime/sim-consistency-qa/scripts/check_sim_state.py simulation --strict` to verify country schema integrity, valid `scheduled_deadlines`, and clean `ACTIVE_CHAINS.json` links.
2. Verify no physically executable illegal action was silently blocked as "not allowed" *and* no unlawful action passed without logging concrete legal, institutional, or diplomatic fallout.
3. Confirm every active `emergency_powers_active: true` state has a corresponding review/expiry entry in `WORLD_STATE.json.scheduled_deadlines`.
4. Confirm every court ruling, injunction, or formal statute created on this tick exists in `documents/` and is reflected in `timeline/CHRONICLE.md` (Layer 2), while private legal advice stays in Layer 3 unless leaked or published.

## Gotchas

- **Acting as a moral nanny blocker** → telling a player "you cannot break the constitution"; if the player controls the levers to issue an illegal decree, let them attempt it and unleash the Attorney General, injunctions, civil-service friction, impeachment, and market panic.
- **Universal US Supreme Court assumption** → assuming every country lets judges strike down primary legislation; UK-style parliamentary sovereignty, French ex-ante Constitutional Councils, federal apex courts, and authoritarian façade courts operate on distinct rules.
- **Instant courtroom verdicts** → striking down a complex statute six hours after passage; enforce standing, filing, interim-injunction vs full-merits hearings via `scheduled_deadlines`.
- **Legal anachronisms** → citing 1948 human-rights charters, WTO panels, or ICC jurisdiction during an 1890 or 1936 historical campaign; check `WORLD_STATE.json.current_date` first.
- **Leaking privileged legal advice automatically** → cabinet legal opinions from the Attorney General are privileged Layer 3 documents; journalists and opposition MPs cannot quote them unless formally published or leaked (`intelligence-espionage` / `media-information`).

## Resources

- Read [`references/constitutional-review.md`](references/constitutional-review.md) for constitutional typologies, statutory passage checks, judicial-independence tiers, full illegal-action consequence cascades, monist vs dualist international law, and historical legal era guardrails.

## Related skills

- `domestic-politics`: legislative voting, impeachment/no-confidence motions, and cabinet resignations.
- `crime-justice-policing`: criminal investigations, prosecutions, police enforcement, and prisons.
- `international-organisations`: UNSC resolutions, ICC jurisdiction, ICJ disputes, EU/ECHR and WTO rulings.
- `federal-regional-politics`: center-vs-region jurisdictional lawsuits and constitutional devolution clashes.
- `diplomacy-negotiations`: treaty drafting, ratification requirements, and bilateral treaty breaches.
- `crisis-events`: multi-stage `constitutional_crisis` chains and escalation pacing.

## Version notes

Last verified 2026-12-19.

- Targets `schemas/country_state.schema.json` and `schemas/event_chain.schema.json` (`v1`).
