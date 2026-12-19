# Contributing to Polis (`political-roleplay-agent-skills`)

Every new skill, reference, database entry, scenario, or script must keep the ecosystem portable, modular, and strictly validated. Read [`docs/SKILL-FORMAT.md`](docs/SKILL-FORMAT.md) before authoring.

## Adding a Skill

1. Pick the right category (`skills/runtime/`, `skills/engines/`, or `skills/expansions/`). Do not create an engine folder unless it owns distinct persistent state and clear cross-engine interactions.
2. Copy [`templates/SKILL.template.md`](templates/SKILL.template.md) into `skills/<category>/<skill-name>/SKILL.md`.
3. Add `agents/openai.yaml` with `display_name`, `short_description` (25–64 chars), and `default_prompt` mentioning `$<skill-name>`.
4. Keep `SKILL.md` under 500 lines and include `Not for ...` in the YAML `description` plus a `## Gotchas` section.
5. Wire the skill in all four places:
   - `polis/references/routing-table.md` and `polis/SKILL.md` (`## 4. All skills`)
   - `.claude-plugin/marketplace.json` (`polis-all` and its category bundle)
   - `README.md` and `skills/<category>/README.md` (with updated counts)
   - `evals/triggers.json` (at least 3 `should` prompts and 1 `near-miss` prompt)

## PR Checklist (the Rubric)

- [ ] `python3 scripts/validate-skills.py --strict` exits 0 with zero errors and zero warnings.
- [ ] `python3 scripts/run-trigger-evals.py --check` exits 0.
- [ ] `python3 -m unittest discover -s tests -v` exits 0.
- [ ] Any new state field is documented in `schemas/` and validated by `check_sim_state.py`.
- [ ] Any new Anti-AI-Slop database entry cites its research basis, severity, policy, and legitimate exceptions.
- [ ] No real historical fact is silently mixed with invented simulation output without an explicit baseline/divergence tag.
