# Compatibility & Host Adaptation

Every skill in Polis uses only the **portable core** of the [Agent Skills specification](https://agentskills.io/specification): YAML frontmatter containing strictly `name` and `description`, a Markdown operational playbook under 500 lines, and relative-path `references/`, `scripts/`, and `assets/`.

## Where Each Agent Looks for Skills

| Agent / Tool | Project Skills Path | Trigger Mechanism | Instruction File |
|---|---|---|---|
| **Claude Code** | `.claude/skills/` | Auto by description · `/skill-name` · plugin bundles | `CLAUDE.md` (or `AGENTS.md`) |
| **OpenAI Codex** | `.agents/skills/` | `$skill-name` · `/skills` · `agents/openai.yaml` metadata | `AGENTS.md` |
| **Cursor** | `.agents/skills/` or `.cursor/skills/` | Auto by description · `/skill-name` | `AGENTS.md` |
| **Gemini CLI** | `.agents/skills/` or `.gemini/skills/` | Activation prompt · `/skills` | `GEMINI.md` |
| **Antigravity** | `.agents/skills/` | Auto by description · `/skill-name` | `AGENTS.md` |
| **GitHub Copilot** | `.github/skills/`, `.claude/skills/`, or `.agents/skills/` | Auto by description | `AGENTS.md` |
| **Windsurf / Devin Desktop** | `.devin/skills/` or `.agents/skills/` | Auto by description · `/skill-name` | `AGENTS.md` |
| **Cline** | `.cline/skills/` | Auto by description · `/skill-name` | `AGENTS.md` |
| **Kiro** | `.kiro/skills/` | Auto by description · `/skill-name` | `AGENTS.md` |
| **OpenCode** | `.opencode/skills/` or `.agents/skills/` | Auto by description | `AGENTS.md` |

## Graceful Degradation Across Host Capabilities

Polis never assumes background daemons, external paid APIs, or privileged shell hooks. It adapts cleanly to whatever tools the host provides:

| Host Tier | Persistence | Validation & Math | Autonomy & Subagents | Research Grounding |
|---|---|---|---|---|
| **Chat-Only LLM** | In-turn canonical JSON snapshot + copyable `save` blocks | Manual checklists from `invariants-checklist.md` & anti-slop references | Single-agent role separation using explicit epistemic checklists | Bundled `research/baselines/` + honest offline `confidence` tags |
| **Filesystem Only** | Direct read/write to `simulation/` with `.bak` copies | Manual invariant & anti-slop audits logged to `logs/VALIDATION_LOG.md` | Persistent `organisations/` & `political_parties/` JSON agendas | Local baselines + transparent uncertainty notes |
| **Filesystem + Python 3.10+ CLI** | Atomic `.tmp` → `.bak` → rename via `sim_store.py` + named backup slots | Full automated `check_sim_state.py`, `check_slop.py`, `tick_planner.py`, `seat_allocator.py`, `fiscal_check.py`, `cheat_audit.py` | Deterministic deadline/initiative tracking across multi-year skips | Automated provenance validation in `research/SOURCES.json` |
| **Full Agent + Web Search + Subagents** | Full atomic persistence & recovery | Full automated CLI QA pipeline | Isolated subagent deliberation for high-stakes summits, wars, elections, and independent anti-slop/continuity audits | Live primary-source lookup (ONS, IMF, parliaments, wires) anchored to exact `start_date` |

## Context Budget Discipline

With 29 specialized skills plus `polis`, preloading every `SKILL.md` body would waste context window space. The Polis router enforces progressive disclosure:
1. Only `name` and `description` are listed up front.
2. Each turn opens **only** the 1–3 domain engines needed for the active action plus runtime QA gates on state commits.
3. Heavy lookup tables and databases live inside `references/` and `assets/` and are opened only when that branch triggers.
