---
name: replace-with-skill-name
description: >
  State the simulation engine or runtime responsibility first: concrete mechanics,
  state mutations, and outputs. Use when the turn involves specific political commands,
  events, or simulation state signals. Not for adjacent responsibilities owned by
  neighbouring skills (use related-skill).
---

# Replace with skill title

State the engine's authoritative domain in one concise paragraph and clarify how it fits into the `Actor Decision → Engine Validation → State Update → QA/Persist → Presentation` pipeline.

## When to use

- Use when …
- Use when …

**When not to use:** hand off nearby work to `$related-skill`.

## State ownership

- **Reads:** `simulation/WORLD_STATE.json`, `simulation/...`
- **Writes:** `simulation/...`
- **Epistemic layer:** Objective truth / Public record / Private actor / Media / Player.

## Workflow

1. **Inspect.** Read canonical state from `simulation/WORLD_STATE.json` and domain files before resolving anything.
2. **Validate.** Check institutional, legal, fiscal, logistical, or epistemic preconditions. Flag illegal attempts rather than silently ignoring rules.
3. **Resolve.** Compute deterministic or causally grounded outcomes and update state deltas with explicit `caused_by` references.
4. **Check.** Run the relevant validator (`python3 scripts/...` or `sim-consistency-qa` + `sim-anti-slop`) before committing.
5. **Present & Persist.** Commit atomically via `sim-state-persistence` and render only what the player's epistemic layer allows.

## Patterns

### Focused operational pattern

```text
Compact structured rule, formula, or state delta example.
```

## Check it

1. Confirm all mutated fields satisfy their schema under `schemas/`.
2. Confirm no circular causality, duplicate IDs, or epistemic leaks were introduced.

## Gotchas

- **Symptom** → likely cause; concrete fix and verification step.
- **Omniscience leak** → exposing Layer 1 truth directly to Layer 5 player narration; route discovery through intelligence, media, or direct observation.

## Resources

- Read `references/example.md` when … (only when that branch activates).
- Run `scripts/example.py --help` for deterministic calculations or validation.

## Related skills

- `$related-skill`: adjacent simulation engine or runtime responsibility.

## Version notes

Last verified 2026-12-19.

- Simulation schema `v1` baseline.
