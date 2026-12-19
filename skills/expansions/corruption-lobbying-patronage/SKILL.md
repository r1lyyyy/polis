---
name: corruption-lobbying-patronage
description: >
  Models campaign donors, corporate and sectoral lobbying networks, oligarchic leverage,
  public-procurement rigging, kickbacks, regulatory capture, patronage-dependent regime
  stability, and anti-corruption agency blowback. Use during Step 3 of daily ticks, when
  resolving major donor pressure, rigged tenders, regulatory waivers, slush funds, or
  anti-graft purges. Not for formal cabinet and legislative procedure (domestic-politics),
  constitutional court rulings (law-institutions), or organized crime policing
  (crime-justice-policing).
---

# Corruption, Lobbying & Patronage Engine

Models how money, favours, regulatory access, and elite rents shape political survival across every regime type. Separates lawful influence from covert state capture, tracks the fiscal deadweight loss of graft, and enforces the **Patronage Stability Paradox**: in systems held together by elite rent-sharing, abruptly dismantling patronage can fracture the ruling coalition faster than public approval can protect it.

## When to use

- Step 3 of a daily tick (`sim-time-tick`) whenever donors, oligarchs, lobbyists, state-owned enterprises, or anti-corruption bodies act or respond to policy shifts.
- Resolving campaign financing, corporate lobbying campaigns, revolving-door appointments, procurement tenders, licensing waivers, or illicit kickbacks.
- Launching, shielding, starving, or weaponizing an anti-corruption commission, audit office, or special prosecutor—and calculating elite blowback.

**When not to use:** Routine parliamentary whipping and cabinet portfolios (`domestic-politics`), formal statutory legality and constitutional review (`law-institutions`), street-level cartel violence and criminal prosecution logistics (`crime-justice-policing`), or clandestine foreign espionage (`intelligence-espionage`).

## State ownership

- **Reads:** `simulation/WORLD_STATE.json`, `simulation/countries/<id>.json`, `simulation/organisations/*.json` (`corporation`, `government_department`, `civil_society_ngo`), `simulation/political_parties/*.json`, `simulation/characters/*.json`, `simulation/relationships/GRAPH.json`, `simulation/intelligence/KNOWLEDGE_LAYERS.json`.
- **Writes:** `countries/<id>.json` (`society.corruption_index`, `society.institutional_trust`, `executive.political_capital`, `economy.budget_expenditure_billions` on procurement overruns/leakage), `organisations/*.json` (donor/oligarch/watchdog `resources` and `active_initiatives`), `relationships/GRAPH.json` (financial leverage and obligation edges), `intelligence/KNOWLEDGE_LAYERS.json` (Layer 1/3 illicit deals vs Layer 2 disclosures), `events/ACTIVE_CHAINS.json` (`political_scandal`, `economic_shock`), `documents/` (audit reports, tender awards, indictments).
- **Epistemic layer:** Registered lobbying filings, disclosed campaign donations, and public audit reports enter Layer 2. Backroom kickbacks, rigged tender specifications, offshore beneficial ownership, and selective non-prosecution orders stay strictly in Layer 1/3 (`classification`: `party_internal`, `cabinet`, or `clandestine`) until leaked, audited, or indicted.

## Workflow

1. **Baseline the regime's patronage architecture.** Read `countries/<id>.json` (`regime_type`, `society.corruption_index`, `constitution.judicial_independence`, `society.press_freedom`) and key `organisations/*.json` to distinguish low-graft rule-of-law systems, machine/coalition democracies, and neo-patrimonial or kleptocratic states.
2. **Classify and validate the influence channel.** Place the proposed actor move on the four-tier influence-to-capture spectrum (Patterns below). If the action violates procurement law, campaign finance caps, conflict-of-interest statutes, or bribery codes, pass it through `law-institutions` to tag the statutory breach without auto-blocking physically possible conduct.
3. **Apply fiscal, administrative, and loyalty deltas.**
   - **Capture / patronage deal:** Raise beneficiary loyalty in `GRAPH.json` and party war chests, but deduct real administrative competence, inflate project costs in `economy.budget_expenditure_billions`, and increment `society.corruption_index` (or reduce perceived integrity).
   - **Anti-corruption crackdown:** Check the **Patronage Stability Paradox** before rewarding the reformer. Estimate which coalition partners, provincial bosses, security chiefs, or media owners lose rents—and trigger concrete retaliatory initiatives (`active_initiatives`) rather than passive compliance.
4. **Evaluate detection and exposure trails.** Undiscovered illicit deals never auto-leak. Roll or evaluate exposure only when a concrete trail exists: losing tender bidders filing protests, independent supreme audit reviews, bank suspicious-activity reports, whistleblowers, investigative journalism (`media-information`), or hostile faction leaks (`sim-autonomous-actors`).
5. **Propagate scandal or counter-coup chains and persist.** Convert exposed capture into `ACTIVE_CHAINS.json` (`political_scandal`), update `WORLD_STATE.json.countries[<id>]` (`stability`, `government_approval`, synchronized fiscal metrics), record public indictments/reforms in `timeline/CHRONICLE.md`, and run QA checks.

## Patterns

### Spectrum of influence versus state capture

| Tier | Mechanism | Legality & Epistemic Layer | Typical Cost & Blowback |
|---|---|---|---|
| **1. Lawful Lobbying** | Trade-association briefs, disclosed PAC/party donations, public consultations | Legal; Layer 2 public record | Policy tilt toward incumbents; opposition framing via `media-information` |
| **2. Soft / Regulatory Capture** | Revolving-door regulators, narrow statutory exemptions, delayed enforcement | Legal or grey; Layer 2/3 split | Market distortion, consumer anger, eventual accident or audit scrutiny |
| **3. Crony Procurement & Patronage** | Single-bid contracts, bespoke tender specs, padded state-enterprise jobs, land grants | Often illegal; Layer 3 until audited | 15–40% project cost inflation, degraded public services, losing-bidder leaks |
| **4. Grand Kleptocracy & Slush Funds** | Offshore kickbacks, sovereign-fund siphoning, buying MPs/judges, illicit party treasuries | Criminal; Layer 1/3 `clandestine` | High sovereign risk premium, donor/IMF suspension, catastrophic regime scandal if exposed |

### Patronage Stability Paradox

Cracking down on corruption does not produce linear stability gains. Resolve anti-graft drives by regime patronage dependency:

| Baseline Regime Context | Short-Term Public Effect | Elite / Coalition Reaction | Stabilizing Sequenced Strategy |
|---|---|---|---|
| **Low-patronage democracy** (`corruption_index < 30`) | Moderate trust recovery (`+3` to `+8` `institutional_trust`) | Affected donors/MPs lobby hard or defect at margin; system absorbs shock | Independent prosecution + transparent procurement digitization |
| **Machine / coalition democracy** (`30–60`) | Sharp approval pop (`+5` to `+12`) if non-partisan | Coalition junior partners or regional party bosses threaten legislative paralysis | Pair narrow high-salience prosecutions with civil-service pay reform and replacement coalition |
| **Neo-patrimonial / hybrid / autocracy** (`> 60`) | Public cheers initially, then fears economic freeze | Oligarch capital flight, security-apparatus foot-dragging, cabinet sabotage, or palace/coup plot | Ring-fence revenue authorities first; build rival technocratic/external backing before purging core rent-holders |

### Anti-corruption agency independence vs weaponization

- **Independent bureau** (protected budget, tenure-shielded director, referral power to independent courts): investigates ruling-party allies and opposition alike. Raises `institutional_trust` and IMF/donor confidence, but creates genuine peril for the player's own coalition if past compromises exist.
- **Captured / weaponized bureau** (executive-appointed director, selective indictments): neutralizes rivals quickly and extracts oligarch compliance, but drives `polarization` upward, lowers `judicial_independence`, triggers international-organisation concern, and incentivizes targeted elites to unite defensively.

### Donor leverage & procurement leakage rules

- **Campaign-finance concentration:** When one donor bloc or industry funds `> 25%` of a party's operating or election budget, defying its flagship regulatory priority triggers an immediate funding freeze, hostile coverage in donor-aligned media (`media-information`), and leadership-challenge backing inside the party (`domestic-politics`).
- **Dual-hedging donors:** Large conglomerates routinely finance *both* governing and opposition parties (typically 65/35), reallocating within days of a polling drop (`elections-campaigns`).
- **Real procurement friction:** Rigged single-source waivers or change-order inflation add `15–40%` to project costs in `economy.budget_expenditure_billions`, extend delivery schedules by `3–12` months, and elevate infrastructure failure risk (`crisis-events`, `energy-climate-resources`).
- **Obligation ledger:** Record every covert quid pro quo as a weighted directed edge in `relationships/GRAPH.json` (`leverage`, `obligation_type`) and as a Layer 3 fact in `intelligence/KNOWLEDGE_LAYERS.json` (`publicly_known: false`) so future favors, betrayals, and leaks stay causally traceable.

### Exposure channels & lag windows

| Exposure Channel | Trigger Condition | Typical Lag |
|---|---|---|
| **Losing Bidder Protest** | Tailored tender specs exclude a capable domestic/foreign competitor | 10–45 days |
| **Supreme Audit / Inspector-General** | Routine statutory audit reaches contract or emergency waiver | 60–365 days |
| **Civil-Service Whistleblower** | Career officials ordered to falsify safety, tax, or cost sign-offs | 7–90 days |
| **Cross-Border AML / Offshore Leak** | Foreign bank compliance flags wire or investigative consortium publishes registry | 30–365+ days |
| **Rival Faction Burn** | Sacked minister or spurned coalition partner dumps compromising cabinet memos | 1–14 days |

Consult [`references/patronage-and-capture.md`](references/patronage-and-capture.md) for procurement-rigging blueprints, donor leverage tiers, audit-trail exposure odds, and sequenced anti-graft playbooks.

## Check it

1. Run `python3 skills/runtime/sim-consistency-qa/scripts/check_sim_state.py simulation --strict` after committing changes to verify synchronized fiscal figures, valid `KNOWLEDGE_LAYERS.json` fact IDs, and non-circular `ACTIVE_CHAINS.json` links.
2. Confirm every undiscovered kickback, rigged tender, or slush fund has `publicly_known: false` in `intelligence/KNOWLEDGE_LAYERS.json` and is absent from `player_known_ids` unless the player participated or received a leak/briefing.
3. Confirm `countries/<id>.json.society.corruption_index` and `institutional_trust` remain within `0–100`, and any procurement overpayment or subsidy carve-out reconciles with `economy.budget_expenditure_billions`.
4. Confirm any major oligarch, donor, or anti-graft bureau retaliatory move is logged in `organisations/*.json.active_initiatives` and `relationships/GRAPH.json`.

## Gotchas

- **Instant virtuous cleanup** → narrating an overnight anti-corruption decree that erases graft and boosts stability by +20 in a patronage-heavy state; always evaluate the Patronage Stability Paradox and trigger concrete elite counter-moves.
- **Omniscient corruption scandals** → letting journalists publish secret Swiss-account details without a whistleblower, losing bidder, audit inquiry, or intelligence leak; enforce Layer 3 → Layer 4 transmission rules.
- **Costless kickbacks** → treating bribes as a minor morality penalty while infrastructure still completes on time and on budget; rigged tenders always carry fiscal leakage, schedule delays, or safety failures (`crisis-events`).
- **Conflating legal lobbying with felony bribery** → check actual national campaign-finance and lobbying statutes before declaring a disclosed trade-group donation illegal.
- **Passive oligarchs** → billionaire patrons and state-enterprise chiefs do not wait politely to be indicted; model capital flight, media-outlet attacks (`media-information`), party-funding cutoffs, and cross-border lobbying.

## Resources

- Read [`references/patronage-and-capture.md`](references/patronage-and-capture.md) when resolving rigged procurement mechanics, donor-network leverage, audit exposure trails, or anti-corruption sequencing across different regime types.

## Related skills

- `domestic-politics`: legislative whipping, cabinet appointments, and ruling-coalition survival.
- `law-institutions`: procurement law, anti-bribery statutes, judicial independence, and constitutional review.
- `media-information`: investigative journalism, whistleblower leaks, and oligarch-owned media retaliation.
- `economy-finance`: sovereign risk spreads, budget leakage, capital flight, and tax administration.
- `crime-justice-policing`: criminal prosecution bottlenecks, financial policing, and organized-crime nexus.

## Version notes

Last verified 2026-12-19.

- Targets `schemas/country_state.schema.json`, `schemas/actor_state.schema.json`, and `schemas/knowledge_layers.schema.json` (`v1`).
