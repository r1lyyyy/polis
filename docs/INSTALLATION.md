# Installation & Quick Start

Polis follows the portable [Agent Skills](https://agentskills.io/specification) format. Every skill is a self-contained folder with a `SKILL.md` file (plus optional `references/`, `scripts/`, `assets/`, and `agents/openai.yaml`), so the same tree installs cleanly across Claude Code, OpenAI Codex, Cursor, Gemini CLI, GitHub Copilot, Antigravity, Kiro, Windsurf, Cline, and OpenCode.

## 1. Install in One Command (`npx`)

Run this in your project folder to auto-detect your coding agent(s) and install the `polis` master router plus all 29 skills:

```bash
npx skills add r1lyyyy/polis -y
```

Preview or target one skill or agent without `-y`:

```bash
npx skills add r1lyyyy/polis --list
npx skills add r1lyyyy/polis --skill media-information
npx skills add r1lyyyy/polis -a cursor
```

## 2. Manual Copy (No Node.js Required)

Because every skill name is globally unique (`polis` + 29 specialized skills), flattening them into a single skills folder is safe.

### Cross-Agent Shared Location (Codex, Gemini CLI, Antigravity, Cursor, Copilot)

```bash
mkdir -p .agents/skills
cp -R polis .agents/skills/
find skills -name SKILL.md -type f -exec dirname {} \; | while read -r d; do
  cp -R "$d" .agents/skills/
done
```

### Claude Code (Manual Copy or Plugin Bundle)

```bash
mkdir -p .claude/skills
cp -R polis .claude/skills/
find skills -name SKILL.md -type f -exec dirname {} \; | while read -r d; do
  cp -R "$d" .claude/skills/
done
```

Or use the included [Claude Code plugin manifest](../.claude-plugin/marketplace.json) to install either the full `polis-all` bundle or individual category bundles (`polis`, `runtime`, `engines`, `expansions`).

### Cursor / Windsurf / Cline / Kiro

Copy `polis/` and each skill folder into your editor's skills path (see [`COMPATIBILITY.md`](COMPATIBILITY.md#where-each-agent-looks-for-skills)):
- Cursor: `.cursor/skills/` (or `.agents/skills/`)
- Windsurf / Devin Desktop: `.devin/skills/` (or `.agents/skills/`)
- Cline: `.cline/skills/`
- Kiro: `.kiro/skills/`

## 2. Wire the Auto-Start Router Line

Add this single line to your project's agent instruction file (`AGENTS.md`, `CLAUDE.md`, or `GEMINI.md` — already included in this repository's [`AGENTS.md`](../AGENTS.md)):

```text
For any political or geopolitical roleplaying simulation task—including starting a new campaign, resuming a save, advancing days, running commands, querying world state, negotiating, campaigning, or using sandbox cheats—load the `polis` skill first and follow the skills it points to.
```

## 3. Start Playing Immediately

Open a chat in your campaign folder and say:

> Start a new Polis campaign. I want to play an investigative journalist in London in June 2025 covering a government transport procurement scandal. Grounded realistic mode, cheats disabled.

Or initialize a persistent `simulation/` folder from the command line first (Python 3.10+ stdlib only, zero external packages):

```bash
python3 scripts/sim_cli.py init ./simulation \
  --campaign-id uk-journalist-2025 \
  --name "Whitehall Procurement Inquiry" \
  --country UK \
  --start-date 2025-06-01 \
  --scenario-type contemporary
```

## 4. Verify Installation & Local Tooling

```bash
python3 scripts/validate-skills.py --strict
python3 scripts/run-trigger-evals.py --check
python3 -m unittest discover -s tests -v
```

## 5. Chat-Only Environments (No Terminal or Disk Access)

If you are playing in a web chat interface without filesystem tools:
1. Upload or paste `polis/SKILL.md` along with the few specialist skills needed for your chosen scenario (e.g., `sim-session-setup`, `sim-time-tick`, `domestic-politics`, `media-information`, `sim-anti-slop`).
2. When you type `save`, Polis outputs a compact copyable JSON snapshot (`WORLD_STATE`, `CHARACTER`, `SETTINGS`, `ACTIVE_CHAINS`) rather than claiming a file was written to disk.
3. Paste that JSON block at the start of a future conversation to resume cleanly.
