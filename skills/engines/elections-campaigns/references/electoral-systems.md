# Electoral Systems, Polling & Campaign Mechanics Reference

## Contents

- [Electoral system characteristics](#electoral-system-characteristics)
- [Polling accuracy & herding noise](#polling-accuracy--herding-noise)
- [Campaign levers & realistic impact bounds](#campaign-levers--realistic-impact-bounds)
- [Recounts, disputes & transfers of power](#recounts-disputes--transfers-of-power)

## Electoral system characteristics

| System (`electoral_system`) | Mechanics | Strategic Consequence |
|---|---|---|
| `fptp` | Single-member plurality districts | Rewards geographic concentration and top-two finishers; produces disproportionate seat bonuses and frequent single-party majorities |
| `pr_dhondt` | Party-list proportional with divisors `1, 2, 3, ...` | Mild bonus to larger parties; encourages multi-party coalitions and legal entry thresholds (`3%–5%`) |
| `pr_sainte_lague` | Party-list proportional with divisors `1, 3, 5, ...` | More favorable to medium/small parties; harder to win single-party majorities |
| `mmp` | Constituency FPTP seats topped up by proportional list seats | Local representation plus overall proportionality (e.g., Germany, New Zealand) |
| `irv_rcv` | Ranked-choice / preferential voting (Australia House) | Eliminates spoiler effect via preference flows; coalition/preference deals decide tight races |
| `two_round` | Top-two runoff if no candidate crosses 50% in Round 1 | Forces cross-camp tactical alliances ("republican front" / broad runoff bargains) between rounds |

## Polling accuracy & herding noise

Never present Layer 1 exact voter intent as a public poll:
- Standard national telephone/online poll (`n = 1,000–2,000`): `±2.5%` to `±3.0%` sampling error, plus systematic shy-voter or turnout-model error (`±1%` to `±2.5%`).
- Low-press-freedom or polarized environments suffer larger social-desirability bias (`±5%+`).
- Show at least 2 competing pollsters with slightly different methodology and house effects.

## Campaign levers & realistic impact bounds

| Campaign Event | Typical National Swing | Conditions |
|---|---|---|
| Major policy manifesto launch | `±0.5` to `±2.0` pts | Larger if fiscal credibility collapses (unfunded pledge questioned by markets/press) |
| Televised leadership debate | `±0.5` to `±2.5` pts | Decays within 7–14 days unless reinforced by news cycle |
| High-profile union / newspaper / regional endorsement | `±0.5` to `±1.5` pts | Concentrated in the endorser's constituency or demographic |
| Corroborated financial/personal scandal | `-2.0` to `-8.0` pts | Depends on `media-information` reach and whether rival parties stay clean |
| Superior ground game & GOTV financing | `+1.0` to `+2.5` pts turnout edge | Decisive in marginal FPTP/constituency seats |

## Recounts, disputes & transfers of power

- **Automatic recount trigger:** Constituency margin `< 0.5%` or national runoff margin `< 0.25%`. Adds 3–14 days of legal/media uncertainty.
- **Disputed results:** In systems with weak judicial independence (`constitution.judicial_independence < 50`), losing or incumbent camps may reject tallies. Resolve via electoral court rulings (`law-institutions`), street mobilization (`society-public-opinion`), foreign observer reports (`international-organisations`), and security-force loyalty (`war-military`).
- **Promise tracking:** Every winning party carries 3–5 concrete manifesto promises into `political_parties/<id>.json`; breaking a flagship pledge within 18 months triggers a credibility penalty (`-5` to `-12` approval).
