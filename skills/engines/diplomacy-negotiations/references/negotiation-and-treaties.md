# Negotiation Mechanics, Foreign Personas & Treaty Lifecycle Reference

## Contents

- [Two-Level Games, BATNA and ZOPA](#two-level-games-batna-and-zopa)
- [Foreign leader and delegation personas](#foreign-leader-and-delegation-personas)
- [Summit choreography and diplomatic signaling](#summit-choreography-and-diplomatic-signaling)
- [Confidential backchannels and deniability](#confidential-backchannels-and-deniability)
- [Treaty drafting, verification and ratification](#treaty-drafting-verification-and-ratification)
- [Trust, hostility and leverage calibration](#trust-hostility-and-leverage-calibration)

## Two-Level Games, BATNA and ZOPA

Every state-to-state negotiation runs simultaneously at **Level I** (across the international table) and **Level II** (inside each capital's domestic political arena):

1. **BATNA (Best Alternative to a Negotiated Agreement):** Compute what each side gets from walking away—alternative trade partners, IMF credit vs bilateral loans, continued military pressure, or riding out sanctions. No rational state signs a deal worse than its perceived BATNA.
2. **ZOPA (Zone of Possible Agreement):** The overlap between Side A's maximum concession and Side B's minimum acceptable outcome. When ZOPA is empty, talks must either fail, pause, shift the underlying BATNA (sanctions, battlefield gains, third-party pressure), or expand the agenda via **issue linkage**.
3. **Tying Hands:** A negotiator facing a tough parliament or hawkish military can credibly claim "my legislature will never ratify that" to extract better Level I terms—but overplaying tied hands risks collapsing the deal altogether if the other side walks away.
4. **Involuntary Defection:** A leader signs in good faith at Level I, only for their senate, coalition partner, or constitutional court to reject ratification at Level II—damaging bilateral `trust` (`-10` to `-20`) without necessarily being deliberate treachery.

## Foreign leader and delegation personas

Anchor every foreign negotiator's bargaining behavior in their dossier (`characters/*.json`) and domestic regime rather than generic polite diplomat prose:

| Persona Archetype | Bargaining Style | Red Lines & Triggers | What Moves Them |
|---|---|---|---|
| **Institutionalist Technocrat** | Process-heavy, legalistic, relies on working groups and rules-based texts | Violating treaty norms, abrupt unscripted ultimatums, ignoring multilateral allies | Solid verification language, phased implementation, multilateral endorsement |
| **Nationalist Populist** | Theatrical, zero-sum framing, sensitive to domestic media optics and prestige | Public humiliation, perceived sovereignty surrender, unilateral concessions without headline wins | Symbolic victories, bilateral deals framed as personal triumphs, visible reciprocity |
| **Transactional Strongman** | Direct, impatient with multilateral procedure, personalizes trust in leader-to-leader deals | Threats to personal/regime survival, internal-affairs lecturing, sanctions on inner circle | Concrete material payoffs (cash, arms, energy, recognition), credible escalation risk |
| **Cautious Consensus-Builder** | Slow, incremental, checks coalition/bureaucratic ministries before every step | Rushed deadlines, secret commitments bypassing coalition partners | Predictable multi-step roadmaps, side payments for domestic veto players |
| **Ideological Revisionist** | Treats tactical pauses as regrouping windows; prioritizes long-term strategic/territorial aims | Status-quo lock-in without recognition of core historical or ideological claims | Hard deterrence shifting BATNA, existential economic pressure, grand bargains |

## Summit choreography and diplomatic signaling

Use realistic diplomatic gradations rather than jumping straight from silence to shouting matches:

- **Protocol Escalation Ladder:** Quiet inquiry → Ambassador summoned for formal démarche → Public ministerial rebuke → Recall of ambassador "for consultations" → Expulsion of diplomats (PNG) → Downgrade to chargé d'affaires → Severed relations (`status: "severed"`).
- **Sherpa-to-Summit Pipeline:** Major accords require working-level technical drafting (`3–30` days), ministerial bracket-clearing (`1–5` days), and a leader summit to settle the final `2–3` political sticking points. Skipping prep produces vague "memoranda of understanding" with weak enforcement.
- **Communiqué Language Key (Layer 2 public signaling):**
  - *"Warm and constructive"* → substantive alignment; deliverables signed or imminent.
  - *"Productive and wide-ranging"* → progress on secondary issues; core dispute unresolved.
  - *"Frank and candid"* → sharp disagreement behind closed doors; talks strained.
  - *No joint communiqué / separate press conferences* → breakdown or walkout.

## Confidential backchannels and deniability

When public positions are too entrenched for formal talks, states use backchannels recorded in `diplomacy/<track_id>.json` and `KNOWLEDGE_LAYERS.json` (`classification: "clandestine"` or `"top_secret"`):

- **Channels:** Trusted neutral mediator (e.g., Oman, Switzerland, Qatar, Vatican), personal envoy outside the foreign ministry, or intelligence-chief liaison.
- **Advantages:** Lets leaders test taboo concessions (territorial swaps, hostage/prisoner releases, sanctions off-ramps) without immediate domestic backlash.
- **Risks:** Excluding the foreign ministry or coalition partners breeds fierce bureaucratic sabotage once they find out; if intercepted (`intelligence-espionage`) or leaked to hawkish press (`media-information`), both leaders face acute betrayal charges and may disavow the channel publicly to survive.

## Treaty drafting, verification and ratification

Track every formal agreement through explicit lifecycle stages:

1. `exploratory` — agenda setting, preconditions, venue/mediator selection.
2. `drafting` — bracketed text, legal scrub, technical annexes (tariffs, demarcation lines, verification).
3. `initialed` — negotiators agree text ad referendum pending cabinet review.
4. `signed` — formal signature ceremony; creates obligation not to defeat treaty's object and purpose, *not* automatic legal force.
5. `pending_ratification` — domestic legislative votes, constitutional court review (`law-institutions`), or exchange of instruments of ratification (`scheduled_deadlines`).
6. `in_force` — added to `WORLD_STATE.json.bilateral_relations[].treaties`; active compliance monitoring and review dates apply.
7. `suspended` / `breached` / `terminated` — formal withdrawal notice (typically `6–12` months unless material breach), snapback sanctions, or dispute arbitration.

**Verification & Snapback:** High-stakes arms, ceasefire, or sanctions-relief agreements require objective compliance benchmarks (inspectors, satellite telemetry, escrow releases) and automatic reversal clauses if breached.

## Trust, hostility and leverage calibration

Apply consistent directional deltas to `WORLD_STATE.json.bilateral_relations` and `relationships/GRAPH.json`:

| Diplomatic Action | `trust` Delta | `hostility` Delta | Spillover Note |
|---|---|---|---|
| Honored milestone / verified treaty compliance | `+3` to `+8` | `-2` to `-6` | Gradual credibility gain |
| Reciprocal trade / visa / cultural accord | `+4` to `+10` | `-4` to `-10` | Strengthens business/public ties |
| Public summit rebuke / ambassador recalled | `-5` to `-12` | `+8` to `+18` | Media amplification (`media-information`) |
| Coercive concession extracted via sanctions/threat | `-4` to `-10` | `+6` to `+15` | Works via `leverage`, leaves lingering resentment |
| Backchannel leaked deliberately for domestic spin | `-15` to `-30` | `+10` to `+20` | Kills confidential channel for `6–18` months |
| Material breach of signed/ratified treaty | `-20` to `-40` | `+15` to `+35` | Third-party allies also apply `-5` to `-15` `trust` |
| Surprise military strike or exposed assassination plot | `-35` to `-60` | `+30` to `+50` | Moves status to `crisis`, `war`, or `severed` |
