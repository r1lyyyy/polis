# Patronage Networks, State Capture & Anti-Corruption Blowback Reference

## Contents

- [Patronage architectures by regime type](#patronage-architectures-by-regime-type)
- [Procurement rigging and regulatory capture mechanisms](#procurement-rigging-and-regulatory-capture-mechanisms)
- [Campaign finance and donor leverage calculus](#campaign-finance-and-donor-leverage-calculus)
- [Detection, audit and exposure trail mechanics](#detection-audit-and-exposure-trail-mechanics)
- [Anti-corruption sequencing and blowback playbook](#anti-corruption-sequencing-and-blowback-playbook)

## Patronage architectures by regime type

Different polities distribute rents through distinct institutional channels. Match every corruption or lobbying event to the country's real structural baseline:

| Architecture | Primary Rent Channels | Key Gatekeepers | Vulnerability Trigger |
|---|---|---|---|
| **Rule-of-Law Democracy** | Registered lobbying, PACs/party foundations, post-office advisory boards, regulatory comment periods | Parliamentary committees, independent regulators, investigative press | Conflict-of-interest scandal, undisclosed hospitality, regulatory accident after deregulation |
| **Clientelist / Machine Democracy** | Public-sector hiring quotas, regional pork-barrel grants, municipal zoning, party-linked contracting | Provincial party bosses, coalition junior ministers, municipal mayors | Fiscal austerity cutting discretionary transfers, rival-party leak, independent prosecutor raid |
| **Oligarchic Hybrid Regime** | Privatization windfalls, energy/telecom monopolies, state-bank cheap credit, captive television networks | Tycoon conglomerates, presidential secretariat, tax/customs chiefs | Commodity bust shrinking rent pool, sanctions freezing offshore assets, elite split before election |
| **Neo-Patrimonial / Party-State / Monarchy** | State-owned enterprise (SOE) boards, military commercial holdings, import licenses, sovereign-fund allocations | Palace inner circle, security-service heads, provincial governors, party discipline bodies | Succession uncertainty, uncontrolled inflation eroding patronage stipends, abrupt unsequenced purge |

## Procurement rigging and regulatory capture mechanisms

Never narrate generic "someone handed over a briefcase of cash" when institutional capture is far more realistic and harder to prosecute:

1. **Tailored technical specifications:** A ministry inserts an obscure certification, proprietary component, or 7-day bid window that only one politically connected consortium can meet. Leaves a paper trail visible to losing bidders and supreme audit offices.
2. **Emergency single-source waivers:** Invoking disaster, defense, or national-security exemptions to bypass open competitive bidding. Fast and formally legal on paper, creating 20–45% price markups and delayed audit blowback 3–12 months later.
3. **Change-order inflation:** A connected contractor bids artificially low to win cleanly, then executes repeated post-award scope variations approved by a compliant ministry director, doubling final expenditure in `economy.budget_expenditure_billions`.
4. **Captive regulatory forbearance:** Regulators never repeal a safety, environmental, banking, or antitrust rule publicly; they quietly understaff inspections, shelve fines, or extend compliance deadlines for favoured firms. Stable until an industrial accident, bank failure, or whistleblower memo triggers `crisis-events`.
5. **SOE off-budget siphoning:** Routing party campaign finance or elite stipends through state utility, port, or oil-company procurement subsidiaries—eroding service reliability (`energy-climate-resources`) and creating contingent sovereign debt liabilities (`economy-finance`).

## Campaign finance and donor leverage calculus

Major donors and sectoral lobbies rarely buy raw floor votes directly; they purchase **access, agenda-setting, amendment wording, and veto power over hostile bills**:

- **Concentration risk:** When a single donor bloc or sector funds `> 25%` of a party's operating or campaign budget, refusing its core demand triggers immediate funding freezes, primary/leadership-challenge backing for rival factions, and adverse coverage in allied media outlets.
- **Hedging behaviour:** Sophisticated corporations and oligarchs donate to *both* the governing coalition and the leading opposition party (often weighted 65/35), shifting ratios within days when polling drops (`elections-campaigns`).
- **Debt-leverage edges:** Record non-public donor quid-pro-quos as directed edges in `relationships/GRAPH.json` (e.g., `leverage_score`, `obligation_type`) so future policy conflicts trigger realistic reminders and defections rather than being forgotten.

## Detection, audit and exposure trail mechanics

Every covert transaction in Layer 1/3 stays hidden until a concrete institutional channel uncovers it:

| Exposure Channel | Precondition | Typical Lag | Credibility When Exposed |
|---|---|---|---|
| **Losing Bidder Challenge** | Rigged tender excluded a capable rival firm with legal standing | 10–45 days | Medium-High (documented spec anomalies) |
| **Supreme Audit / Inspector-General** | Statutory audit cycle reaches contract or waiver | 60–365 days | High (official public record entering Layer 2) |
| **Whistleblower / Civil Servant Leak** | Career officials ordered to sign off on blatant overrun or safety breach | 7–90 days | Medium until corroborated by primary documents |
| **Cross-Border AML / Offshore Leak** | Foreign bank compliance flags wire, or foreign prosecutor/journalist consortium publishes registry | 30–365+ days | Very High (cannot be suppressed by domestic censorship) |
| **Rival Faction Burn** | Cabinet reshuffle or coalition split motivates a former insider to dump compromising memos | 1–14 days | High political lethality; sparks internal party war |

When `society.press_freedom < 35`, domestic outlets may spike or bury an exposure; however, foreign press, encrypted social platforms, and rival elite whispers still propagate Layer 3/4 knowledge.

## Anti-corruption sequencing and blowback playbook

Anti-corruption campaigns fail most often from **bad sequencing**, not lack of moral intent:

1. **Unsequenced shock purge (high failure risk in `corruption_index > 55` states):** Freezing oligarch accounts, firing customs/police chiefs, and indicting sitting coalition ministers in the same month without securing replacement loyalty or macroeconomic buffers. Typical result: immediate coalition collapse, tax-collection slump, currency/bond sell-off, and coordinated elite counter-offensive.
2. **Institutional ring-fencing (durable reform path):**
   - *Phase 1 (Days 1–60):* Publish open e-procurement data, protect audit-office budgets, and reform customs/tax collection where revenue gains pay for civil-service wage increases.
   - *Phase 2 (Days 60–180):* Prosecute clear, well-documented flagship cases—including at least one ally to prove non-partisanship—while offering legal amnesty/compliance pathways for minor administrative irregularities to prevent every mid-level official from defecting together.
   - *Phase 3 (Days 180+):* Tackle grand monopolies and party-finance reform once `institutional_trust` and fiscal reserves can absorb oligarch retaliation.
3. **Selective weaponized purge (authoritarian consolidation path):** Target rival oligarchs and opposition mayors while leaving palace-loyal rents untouched. Yields short-term asset seizures and elite intimidation, but permanently depresses private investment (`trade-development`), lowers `judicial_independence`, and encourages surviving elites to hedge offshore.
