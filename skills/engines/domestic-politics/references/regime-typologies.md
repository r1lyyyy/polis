# Regime Typologies & Governance Mechanics Reference

## Contents

- [Regime mechanics matrix](#regime-mechanics-matrix)
- [Legislative lifecycle pacing](#legislative-lifecycle-pacing)
- [Leadership challenge & succession triggers](#leadership-challenge--succession-triggers)

## Regime mechanics matrix

| Regime Type | Executive Authority | Primary Survival Constraint | Key Failure Mode |
|---|---|---|---|
| **Parliamentary Democracy** | PM & Cabinet drawn from / accountable to legislature | Maintaining parliamentary confidence (`>= majority_threshold` or supply-and-confidence) | Backbench revolt, coalition partner exit, vote of no confidence |
| **Presidential Republic** | Directly elected President; separate cabinet & legislature | Fixed term, legislative gridlock, budget appropriations, veto overrides, impeachment | Divided government paralysis, shutdown, impeachment or constitutional clash |
| **Semi-Presidential Republic** | Elected President + PM accountable to parliament | Cohabitation split between foreign/defense presidency and domestic parliamentary cabinet | Dual-executive deadlock, snap dissolution risk |
| **Constitutional Monarchy** | Parliamentary government + ceremonial/reserve-power monarch | Same as parliamentary + constitutional neutrality conventions of the Crown | Constitutional crisis if monarch intervenes beyond convention |
| **Absolute Monarchy** | Sovereign decrees & royal court ministers | Royal family consensus, tribal/clerical/merchant bargains, oil/fiscal patronage | Palace succession dispute, fiscal austerity unrest |
| **One-Party State** | Party General Secretary / Politburo & state council | Party faction balance (ideologues, technocrats, security chiefs, provincial secretaries) | Elite split, economic legitimacy collapse, regional party defiance |
| **Military Junta** | Ruling military council / commander | Junior/senior officer corps loyalty, defense pay, internal security cohesion | Counter-coup, international sanctions isolation, mass strike paralysis |
| **Hybrid / Competitive Authoritarian** | Dominant executive with formal elections & tilted playing field | Elite defection, opposition unity, electoral-fraud legitimacy threshold | Color-revolution protest wave after disputed vote, security-force refusal |

## Legislative lifecycle pacing

Ordinary democratic legislation does not teleport from speech to law in 24 hours:
1. **Drafting & Cabinet clearance (3–14 days):** Treasury scoring, departmental turf battles, leaks to press.
2. **First Reading & Committee scrutiny (7–30 days):** Lobbying, opposition amendments, public hearings, expert testimony.
3. **Floor debate & Final Division (1–7 days):** Whipping wavering MPs, concessions to regional/factional caucuses.
4. **Upper chamber / Executive assent / Judicial challenge:** Potential veto, constitutional court referral (`law-institutions`), or enactment.

Emergency legislation can compress steps 1–3 into 1–3 days only during declared crises—at higher `political_capital` and civil-liberties cost.

## Leadership challenge & succession triggers

- **Internal party revolt:** Triggered when `government_approval < 32` for >30 days, a flagship budget/bill fails, or a severe scandal implicates the leader. Check rival ministers' ambition and faction strength.
- **Incapacitation or death:** Immediately activate constitutional succession (`deputy_pm`, `vice_president`, `speaker`, `regency_council`, or `politburo_acting_chair`) and set a scheduled deadline for formal leadership selection or election.
- **Care-taker convention:** Once parliament is dissolved or a PM resigns pending coalition talks, restrict executive moves to routine administration unless an explicit emergency occurs.
