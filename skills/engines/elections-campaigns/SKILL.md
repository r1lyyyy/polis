---
name: elections-campaigns
description: >
  Simulates elections and campaigns tailored to each country's electoral system: FPTP,
  D'Hondt and Sainte-Laguë proportional representation, MMP, IRV/RCV, and two-round runoffs,
  plus polling, constituencies, campaign finance, debates, endorsements, coalition talks,
  recounts, disputed results, and autonomous elections without player involvement. Use for
  "polls", elections, campaigns, debates, or seat math. Not for inter-election cabinet
  management (domestic-politics) or cheat-rigged outcomes (sim-cheats-sandbox).
---

# Elections & Political Campaign Engine

Turns underlying voter demographics, economic conditions, incumbency fatigue, media narratives, and campaign execution into mathematically consistent polls and election results—including elections that unfold automatically in countries where the player is not even running.

## When to use

- Running `polls`, inspecting upcoming election calendars, or projecting legislative seats.
- Running a campaign as a candidate, party leader, strategist, or head of government (constituency canvassing, fundraising, debates, endorsements, ad buys, manifesto pledges).
- Resolving election night, recounts, disputed votes, coalition negotiations, or transfers of power—both domestic and foreign.

**When not to use:** Day-to-day cabinet reshuffles and legislative whipping between elections (`domestic-politics`), demographic unrest modeling (`society-public-opinion`), or manually forcing election outcomes via cheats (`sim-cheats-sandbox`).

## State ownership

- **Reads:** `simulation/WORLD_STATE.json`, `simulation/countries/<id>.json` (`legislature`, `economy`, `society`), `simulation/political_parties/*.json`, `simulation/media/MEDIA_ECOSYSTEM.json`.
- **Writes:** `countries/<id>.json` (`legislature.seats_by_party`, `legislature.next_election_date`), `WORLD_STATE.json.scheduled_deadlines`, `political_parties/*.json` (manifesto promises, post-election leadership), `documents/` (certified returns, coalition agreements).
- **Epistemic layer:** Public polls carry sampling error (`±2.5%` to `±4%`) and herding bias; internal party constituency tracking belongs to Layer 3 (`KNOWLEDGE_LAYERS.json`); true underlying voter preferences remain Layer 1 until ballots are counted.

## Workflow

1. **Read the country's real electoral system.** Inspect `countries/<id>.json` → `legislature.electoral_system`, `total_seats`, `majority_threshold`, and `next_election_date`. Never compute a PR parliament using FPTP rules or ignore electoral thresholds (e.g., Germany's 5% hurdle).
2. **Maintain a consistent underlying voter model.** Derive party vote shares from:
   - Structural partisan baseline (regional, class, urban/rural, religious/cultural cleavages from `society-public-opinion`),
   - Economic incumbency swing (inflation, unemployment, real-wage trend from `economy-finance`),
   - Leadership credibility, scandals, and active media narratives (`media-information`),
   - Campaign finance, ground game, debates, and turnout differentials.
3. **Convert vote shares to exact seats deterministically.** Run (path relative to this skill folder):
   ```bash
   python3 scripts/seat_allocator.py --system pr_dhondt --seats 300 --threshold 5.0 \
     --votes '{"party_a": 34.2, "party_b": 28.1, "party_c": 14.5, "party_d": 9.8, "party_e": 4.4, "other": 9.0}' --json
   ```
   Supported systems: `pr_dhondt`, `pr_sainte_lague`, `fptp`, `mmp`, `irv_rcv`, `two_round`. The calculator guarantees `sum(seats) == total_seats` and reports exact majority status and viable coalition combinations!
4. **Resolve post-election transition realistically.**
   - **Clear majority:** Leader invited to form government (`domestic-politics`).
   - **Hung parliament:** Multi-day/multi-week coalition talks among ideologically compatible parties; caretaker government stays in office during talks.
   - **Disputed / unfree election:** In hybrid/authoritarian regimes (`press_freedom < 45` or rigged counts), track official tally vs independent exit/parallel tabulations, opposition court challenges (`law-institutions`), protest waves (`society-public-opinion`), and security-force loyalty (`war-military`).
5. **Log manifesto promises & schedule next election.** Record flagship campaign pledges in `political_parties/<id>.json` so future media/voters hold winners accountable, and register the new `next_election_date` in both `countries/<id>.json` and `WORLD_STATE.json.scheduled_deadlines`.

## Patterns

### Deterministic seat allocation CLI

```bash
# Proportional representation (D'Hondt) with 5% legal threshold
python3 scripts/seat_allocator.py --system pr_dhondt --seats 491 --threshold 0.0 \
  --votes '{"SPD": 29.8, "DNVP": 14.2, "Zentrum": 12.1, "KPD": 10.6, "DVP": 8.7, "DDP": 4.9, "NSDAP": 2.6, "Other": 17.1}'

# First-past-the-post national projection (calibrated cube-law / regional concentration)
python3 scripts/seat_allocator.py --system fptp --seats 650 \
  --votes '{"labour": 33.7, "conservative": 23.7, "libdem": 12.2, "reform": 14.3, "snp": 2.5, "green": 6.7, "other": 6.9}' \
  --regional '{"snp": 9, "other": 32}' --json
```

Consult [`references/electoral-systems.md`](references/electoral-systems.md) for constituency swing modeling, campaign finance rules, debate shock caps, and disputed-election escalations.

## Check it

1. Run `python3 scripts/seat_allocator.py ... --json` and verify `total_allocated == legislature.total_seats`.
2. Run `python3 skills/runtime/sim-consistency-qa/scripts/check_sim_state.py simulation --strict` after updating `countries/<id>.json` to confirm exact legislative seat conservation.

## Gotchas

- **Hand-waved seat totals that don't sum** → always run `seat_allocator.py` so `sum(seats_by_party.values()) == total_seats` holds on every election.
- **Debate miracle swings** → a single television debate rarely moves national polls by more than `1–3` points unless a candidate suffers a major viral collapse or unforced scandal.
- **Forgetting autonomous foreign elections** → neighbouring democracies and allies hold scheduled elections whether or not the player notices; resolve them via `seat_allocator.py` on `next_election_date` and propagate diplomatic shifts.
- **Confusing vote share with FPTP seats** → concentrated regional parties win far more FPTP seats per vote than geographically dispersed national challengers (use `--regional` overrides when needed).

## Resources

- Read [`references/electoral-systems.md`](references/electoral-systems.md) for electoral formula behavior, campaign fundraising/spending constraints, recount triggers, and post-election coalition math.
- Run `python3 scripts/seat_allocator.py --help` to inspect supported systems and flags.

## Related skills

- `domestic-politics`: post-election cabinet formation, coalition agreements, and confidence votes.
- `society-public-opinion`: underlying demographic blocs, turnout morale, and protest waves after disputed results.
- `media-information`: polling coverage, debates, endorsements, and October surprises.
- `corruption-lobbying-patronage`: dark money, donor capture, and clientelist vote buying.

## Version notes

Last verified 2026-12-19.

- `seat_allocator.py` uses Python 3.10+ stdlib only and supports `pr_dhondt`, `pr_sainte_lague`, `fptp`, `mmp`, `irv_rcv`, and `two_round`.
