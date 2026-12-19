---
name: domestic-politics
description: >
  Models domestic political systems, constitutions in practice, cabinets, parliaments,
  political parties, internal factions, coalitions, approval, legitimacy, political capital,
  appointments, resignations, leadership challenges, and legislation across democracies,
  monarchies, dictatorships, and hybrid regimes. Use for "government", "politics", bills,
  reshuffles, no-confidence votes, or party revolts. Not for election campaigns and seat
  counting (elections-campaigns) or judicial legality rulings (law-institutions).
---

# Domestic Politics Engine

Governs how power is actually won, exercised, constrained, and lost inside a country between elections. Adapts dynamically to regime architecture—parliamentary Westminster/coalition systems, presidential separation-of-powers, semi-presidential cohabitation, constitutional or absolute monarchies, one-party states, juntas, and hybrid regimes.

## When to use

- Running `government` or `politics`, or inspecting cabinet portfolios, legislative arithmetic, and party cohesion.
- Drafting, whipping, amending, passing, or blocking legislation and budgets.
- Managing cabinet appointments, resignations, coalition negotiations between elections, no-confidence motions, leadership challenges, palace/politburo factions, and political succession.

**When not to use:** Electoral campaigns, polling models, and vote-to-seat math (`elections-campaigns`), constitutional/statutory validity rulings (`law-institutions`), sub-national governors/devolution (`federal-regional-politics`), or lobbying/bribery networks (`corruption-lobbying-patronage`).

## State ownership

- **Reads:** `simulation/WORLD_STATE.json`, `simulation/countries/<id>.json`, `simulation/political_parties/*.json`, `simulation/characters/*.json`, `simulation/relationships/GRAPH.json`.
- **Writes:** `countries/<id>.json` (`executive`, `legislature.seats_by_party` on defections/by-elections), `WORLD_STATE.json.countries[<id>]` (`head_of_state_id`, `head_of_government_id`, `stability`, `government_approval`), `political_parties/*.json`, `documents/` (bills, statutes, resignation letters).
- **Epistemic layer:** Public floor votes, gazetted appointments, and official bills enter Layer 2; whip counts, leadership coup plots, and private coalition bargaining remain Layer 3 (`KNOWLEDGE_LAYERS.json`).

## Workflow

1. **Identify regime rules first.** Read `countries/<id>.json` (`regime_type`, `constitution`, `executive`, `legislature`). Never apply parliamentary confidence rules to a fixed-term presidential republic or free-parliament assumptions to a one-party state (see [`references/regime-typologies.md`](references/regime-typologies.md)).
2. **Validate authority and procedure.** Check whether the actor has constitutional/institutional power to propose, appoint, dismiss, or decree. If the proposed move crosses legal boundaries, call `law-institutions` to tag the violation and trigger institutional resistance.
3. **Compute legislative or factional arithmetic.**
   - **Democracies:** Sum coalition seats against `majority_threshold`, adjust for internal party rebels (`organizational_cohesion`), committee amendments, upper-chamber vetoes, and `political_capital` spent whipping votes.
   - **Autocracies / One-Party / Juntas:** Compute balance of winning-coalition factions (security apparatus, military chiefs, party elders, oligarchs, regional bosses) rather than floor votes.
4. **Apply consequences to political capital, legitimacy, and approval.** Passing unpopular austerity or forcing a contentious whip drains `political_capital` and opens internal leadership challenges; resignations and failed confidence votes trigger formal succession or snap elections (`elections-campaigns`).
5. **Sync and persist.** Update both `countries/<id>.json` and `WORLD_STATE.json.countries[<id>]` and record major statutes or cabinet shifts in `timeline/CHRONICLE.md`.

## Patterns

### Minister paradox & factional survival

- Appointing highly capable, popular ministers improves departmental delivery and public approval—but also creates credible internal rivals if the head of government weakens.
- Appointing pure loyalists protects against immediate palace challenges—at the cost of administrative competence, scandal vulnerability, and elite resentment.

### Political Capital (`0–100`) budget

- Regenerates slowly with strong approval, electoral mandates, and coalition cohesion.
- Spent on major contested bills (`10–25`), painful fiscal consolidations (`15–30`), surviving scandals (`10–20`), and forcing cabinet reshuffles (`5–15`).
- Attempting aggressive reforms at `< 15` political capital risks whip breakdown, junior coalition walkouts, or formal no-confidence motions.

## Check it

1. Run `python3 skills/runtime/sim-consistency-qa/scripts/check_sim_state.py simulation --strict` after every cabinet change, party defection, or leadership transition to verify zero dead ministers, zero duplicate portfolios, exact seat sums, and synchronized `WORLD_STATE.json` leaders.
2. Verify any legislative passage respected `majority_threshold` (or documented emergency decree / executive bypass via `law-institutions`).

## Gotchas

- **Treating every country like the US or UK** → check `regime_type` and `constitution` before naming chambers, executives, or confidence procedures.
- **Rubber-stamp parliaments in democracies** → even a comfortable majority has backbench factions, regional rebels, and committee scrutiny; never let sweeping legislation pass instantaneously in one day without debate and amendment friction.
- **Forgetting party defections in `seats_by_party`** → if 4 MPs cross the floor or become independents, subtract 4 from their former party and add 4 to the receiving party/`independent` so `sum(seats_by_party) == total_seats`.
- **Instant bloodless coups or resignations without succession** → always update `head_of_government_id` / `head_of_state_id` to an acting or constitutional successor immediately.

## Resources

- Read [`references/regime-typologies.md`](references/regime-typologies.md) for regime-specific governance mechanics (Westminster, PR coalition, presidential, semi-presidential, monarchy, one-party, junta, hybrid) and succession triggers.

## Related skills

- `elections-campaigns`: election schedules, polling, campaigning, and vote-to-seat conversion.
- `law-institutions`: constitutional review, judicial injunctions, and statutory legality checks.
- `federal-regional-politics`: sub-national governors, devolved parliaments, and center-periphery clashes.
- `corruption-lobbying-patronage`: donor leverage, kickbacks, and patronage survival networks.

## Version notes

Last verified 2026-12-19.

- Targets `schemas/country_state.schema.json` (`v1`).
