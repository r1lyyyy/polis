# Skill authoring standard

This repository follows the open [Agent Skills specification](https://agentskills.io/specification)
and mirrors the disciplined portable subset established by `awesome-gamedev-agent-skills`.

## Directory contract

Each skill is one self-contained folder whose name matches its frontmatter `name`:

```text
skills/<category>/<skill-name>/
├── SKILL.md                 # required (< 500 lines)
├── agents/openai.yaml       # Codex / UI presentation metadata
├── references/              # optional depth loaded on demand
├── scripts/                 # optional deterministic Python 3.10+ stdlib helpers
└── assets/                  # optional JSON databases, schemas, templates
```

The master router skill follows the exact same contract at `polis/`. Keep every internal path relative to the skill folder so any single skill can be copied into `.agents/skills/` or `.claude/skills/` without broken references.

## Required frontmatter

Every committed `SKILL.md` contains **exact portable frontmatter**: only `name` and `description`.

```yaml
---
name: domestic-politics
description: >
  Simulates domestic political systems, cabinets, parliaments, parties, factions, approval,
  and political capital for any regime type. Use for legislation, cabinet reshuffles,
  no-confidence votes, coalition bargaining, or internal party revolts. Not for electoral
  campaigns and vote counting (elections-campaigns) or constitutional legality rulings
  (law-institutions).
---
```

Rules for `name`:
- 1–64 characters, lowercase ASCII letters, digits, and single hyphens only.
- Cannot start or end with a hyphen.
- Must equal the containing directory name and be unique across the repository.

Rules for `description`:
- Non-empty and at most 1,024 characters (target 260–650 characters).
- Third-person voice stating both **what the skill does** and **when to trigger it** with concrete commands, state signals, or user phrasing.
- Must not contain angle brackets (`<` or `>`).
- Every non-router skill must include a `Not for ...` clause naming the neighbouring skill(s) that own adjacent mechanics.

## Body design

Write each skill as a crisp operational playbook, never an encyclopedia:

1. One-paragraph scope and authoritative state ownership.
2. `## When to use` including explicit handoff boundaries (`**When not to use:**`).
3. `## State ownership` listing the exact `simulation/` paths and fields this skill reads and writes.
4. `## Workflow` — ordered operational steps following `Actor Decision → Engine Validation → State Update → QA/Persist → Presentation`.
5. `## Patterns` — concrete mechanics, formulas, or structured formats that move the LLM off generic defaults.
6. `## Check it` — verification step the agent can run itself (bundled Python script or concrete invariant check).
7. `## Gotchas` — exact heading (`## Gotchas`), symptom → cause → concrete remedy.
8. `## Resources` / `## Related skills` / `## Version notes` (dated).

Keep `SKILL.md` under 500 lines. Push detailed lookup tables, regional typologies, or databases into `references/` or `assets/`.

## Bundled resources

### `references/`
- Link every reference directly from `SKILL.md` and state **when** to open it.
- Any reference over 100 lines must include a contents list (`## Contents` or `Contents: ...`) within its first 30 lines.
- References must **never** link to other references; link both from `SKILL.md` instead.

### `scripts/`
- Python 3.10+ standard library only, no network calls, clear `--help`, non-zero exit on invalid input.
- Read-only checkers follow the shared shape: `script.py TARGET [--json] [--strict] [--max-issues N]`, returning exit `0` (clean), `1` (errors, or warnings with `--strict`), or `2` (missing/invalid target).

### `agents/openai.yaml`
```yaml
interface:
  display_name: "Domestic Politics Engine"
  short_description: "Model cabinets, parliaments, parties, factions and approval"
  default_prompt: "Use $domestic-politics to resolve domestic governance and party mechanics."
```
- `short_description` must be 25–64 characters.
- `default_prompt` must mention `$<skill-name>`.

## Router and distribution wiring

A new skill is complete only when wired everywhere:
1. Added to `polis/references/routing-table.md` and `polis/SKILL.md` (`## 4. All skills`).
2. Added to `.claude-plugin/marketplace.json` (both `polis-all` and its category bundle).
3. Listed in `README.md` and its category `skills/<category>/README.md` with accurate skill counts.
4. Given `agents/openai.yaml`.
5. Covered in `evals/triggers.json` with at least 3 `should` prompts and 1 `near-miss` prompt.
6. Passes strict validation:
   ```bash
   python3 scripts/validate-skills.py --strict
   python3 scripts/run-trigger-evals.py --check
   python3 -m unittest discover -s tests -v
   ```
