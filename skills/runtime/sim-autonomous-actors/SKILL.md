---
name: sim-autonomous-actors
description: >
  Simulates independent political, institutional, corporate, foreign, military, media, and
  civil-society actors pursuing their own goals regardless of the player, enforces the five
  epistemic knowledge layers, and manages conditional subagent delegation for isolated actor
  deliberation. Use during Step 2 of daily ticks, when resolving rival initiatives, or when
  auditing information asymmetry. Not for personal player dialogue scenes (character-personal-life)
  or covert espionage tradecraft (intelligence-espionage).
---

# Autonomous World Actors & Epistemic Layers

The player is not the centre of the universe. Country leaders, political parties, ministries, foreign governments, militaries, intelligence agencies, media houses, corporations, unions, and civil-society groups act continuously on their own objectives, resources, private knowledge, and institutional memory.

## When to use

- Step 2 of every daily tick (`sim-time-tick`): deciding what independent actors do today.
- Evaluating how an opposition party, foreign cabinet, central bank, union, or oligarch responds to events—or initiates moves while the player is focused elsewhere.
- Enforcing strict separation across the 5 epistemic layers (`KNOWLEDGE_LAYERS.json`).
- Deciding when to invoke an isolated subagent for high-stakes adversarial deliberation.

**When not to use:** One-on-one personal scenes and family life (`character-personal-life`), clandestine tradecraft/counterintelligence (`intelligence-espionage`), or media headline generation (`media-information`).

## State ownership

- **Reads:** `simulation/WORLD_STATE.json`, `simulation/organisations/*.json`, `simulation/political_parties/*.json`, `simulation/relationships/GRAPH.json`, `simulation/intelligence/KNOWLEDGE_LAYERS.json`.
- **Writes:** `organisations/*.json` & `political_parties/*.json` (`active_initiatives`, `resources`), `intelligence/KNOWLEDGE_LAYERS.json` (`facts`, `actor_knowledge`), `events/ACTIVE_CHAINS.json` (actor-originated events).
- **Epistemic layer:** Owns Layer 3 (`actor_knowledge`) isolation and updates Layer 1 (`facts`) when autonomous decisions create real state changes.

## Workflow

1. **Select active actors for this tick.** Do not simulate every minor bureau every day. Activate actors that have:
   - An initiative whose `next_review_date <= current_date`.
   - Direct exposure to a recent event, crisis, market shock, or player move.
   - An approaching constitutional/electoral/treaty deadline.
2. **Enforce private-information scope.** Before reasoning as an actor, read **only**:
   - Layer 2 public facts (`publicly_known == true`),
   - Layer 4 media stories that actor actually consumes, and
   - Layer 3 `actor_knowledge[actor_id]`.
   Never let an actor react to a secret it has not learned.
3. **Evaluate objectives, constraints, and miscalculations.** Real actors make mistakes, misread opponents, protect turf, and disagree internally. Pick one concrete action: `advance_initiative`, `negotiate`, `escalate`, `defect_or_leak`, `hedge_and_wait`, or `reverse_course`.
4. **Validate through domain engines.** Pass every actor initiative through the relevant domain engine (`domestic-politics`, `law-institutions`, `economy-finance`, `war-military`, `diplomacy-negotiations`) before committing state deltas.
5. **Conditional subagent delegation.** If the host supports subagents and `SETTINGS.json.subagent_delegation == "auto_when_available"`, delegate **only** high-leverage isolated roles (e.g., an opposing foreign negotiator during a treaty summit, a coup-plotting general, or a rival campaign war room) by giving the subagent *only* that actor's Layer 2 + Layer 3 facts. Never spawn subagents for routine daily updates.

## Patterns

### Five-layer epistemic gate

| Layer | Stored In | Exposed to Player? |
|---|---|---|
| 1. Objective Simulation Truth | `WORLD_STATE.json`, `KNOWLEDGE_LAYERS.json.facts` | Never directly; only via discovery |
| 2. Public Record | `CHRONICLE.md`, `facts` where `publicly_known: true` | Yes |
| 3. Private Actor Knowledge | `KNOWLEDGE_LAYERS.json.actor_knowledge[actor_id]` | Only if player is that actor or acquires a leak/brief |
| 4. Media Framing & Rumor | `MEDIA_ECOSYSTEM.json` (`active_stories`, `public_narratives`) | Yes, with outlet slant & accuracy caveat |
| 5. Player Knowledge | `KNOWLEDGE_LAYERS.json.player_known_ids` & `player_beliefs` | Yes — strict ceiling for narration |

Consult [`references/epistemic-layers.md`](references/epistemic-layers.md) for actor decision heuristics, internal faction splits, and subagent isolation briefs.

## Check it

1. Verify every newly created `fact_id` in `KNOWLEDGE_LAYERS.json` has `created_date <= current_date` and accurate `publicly_known` / `classification`.
2. Verify no actor reacted to a `fact_id` absent from both `publicly_known` facts and `actor_knowledge[actor_id]`.
3. Verify at least one autonomous actor progressed or evaluated its own agenda unrelated to the player across multi-day spans.

## Gotchas

- **Hive-mind omniscience** → a foreign ministry instantly retaliating against a secret cabinet discussion before any leak occurred; always check `actor_knowledge` before permitting a reaction.
- **Passive waiting room** → NPCs freezing until the player speaks to them; always advance `active_initiatives` on `next_review_date` during `sim-time-tick`.
- **Over-spawning subagents** → launching 10 subagents on a quiet Tuesday wastes latency and tokens; keep persistent actors in canonical JSON and reserve subagents for major isolated summits, wars, or audits.
- **Flawless hyper-rational actors** → real leaders suffer confirmation bias, coalition pressure, and bad intelligence; let actors miscalculate when their Layer 3 intel is incomplete or wrong.

## Resources

- Read [`references/epistemic-layers.md`](references/epistemic-layers.md) for the epistemic transition matrix, actor archetypes, and subagent isolation prompt contract.

## Related skills

- `sim-time-tick`: invokes autonomous actors in Step 2 of every daily tick.
- `intelligence-espionage`: governs clandestine transfers of Layer 3 secrets and disinformation.
- `media-information`: transforms Layer 1/2/3 developments into competing Layer 4 coverage.
- `character-personal-life`: tracks individual NPC relationships and direct conversations.

## Version notes

Last verified 2026-12-19.

- Targets `schemas/actor_state.schema.json` and `schemas/knowledge_layers.schema.json` (`v1`).
