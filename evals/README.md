# Polis Evaluation & Regression Framework (`evals/`)

Two complementary layers prove the ecosystem works reliably:

1. **Skill Trigger Evals (`evals/triggers.json`):** Tests whether an agent picks the right skills from `name` + `description` alone—and leaves neighbouring skills alone on `near-miss` requests.
2. **10-Scenario Simulation Regression (`scenarios/` + `evals/scenario-rubric.md` + `tests/test_scenarios_regression.py`):** Tests full multi-engine cooperation, authoritative state invariants, Anti-AI-Slop enforcement, epistemic isolation, election/fiscal determinism, cheat audit/rollback, and multi-year stability across 10 diverse political roles and eras.

## Running Offline Eval Checks

```bash
# Validate eval schema and per-skill coverage (>=3 should + >=1 near-miss per skill)
python3 scripts/run-trigger-evals.py --check

# Preview eval cases for a single skill
python3 scripts/run-trigger-evals.py --list --skill media-information

# Run external LLM judge (optional, uses any CLI printing a JSON skill list)
python3 scripts/run-trigger-evals.py --judge-cmd "claude -p --model haiku" --jobs 4
```

## File Format (`evals/triggers.json`)

Every entry has `id`, `prompt`, `expected` (never `"polis"`), `kind` (`should` | `near-miss` | `combo` | `none`), and optional `notes`:
- `should`: id starts with `<skill>.s1`..`s3`; `expected` includes `<skill>`.
- `near-miss`: id starts with `<skill>.nm`; shares domain words with `<skill>` but belongs to a neighbour named in its `Not for` clause (`<skill>` must NOT be in `expected`).
- `combo`: tests 2–4 skills cooperating on a complex political simulation turn.
- `none`: non-simulation requests whose `expected` is `[]`.
