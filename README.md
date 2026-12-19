<!-- markdownlint-disable MD033 MD041 -->

<a href="https://r1lyyyy.github.io/polis/">
  <picture>
    <source media="(max-width: 600px)" srcset="docs/assets/polis-banner-mobile.jpg">
    <img src="docs/assets/polis-banner-desktop.jpg" width="100%" alt="Polis — Political and Geopolitical Roleplaying Simulation Skills. 30 modular Agent Skills, persistent living world.">
  </picture>
</a>

<p align="center">
  <a href="https://r1lyyyy.github.io/polis/"><img src="https://img.shields.io/badge/Live_Site-r1lyyyy.github.io%2Fpolis-1C5D4A?style=flat-square" alt="Live GitHub Pages Site"></a>
  <a href="https://github.com/r1lyyyy/polis/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/r1lyyyy/polis/ci.yml?branch=main&style=flat-square&label=CI&color=1C5D4A" alt="CI Status"></a>
  <a href="skills/README.md"><img src="https://img.shields.io/badge/Skills-29_%2B_Polis_Router-132238?style=flat-square" alt="29 specialized skills plus Polis master router"></a>
  <a href="scenarios/README.md"><img src="https://img.shields.io/badge/Scenarios-10_Runnable_Saves-C79A3B?style=flat-square" alt="10 Runnable Scenarios"></a>
  <a href="docs/SKILL-FORMAT.md"><img src="https://img.shields.io/badge/Format-Agent_Skills-132238?style=flat-square" alt="Agent Skills Open Standard"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-Apache--2.0-A62639?style=flat-square" alt="Apache-2.0 License"></a>
</p>

# Polis — Political & Geopolitical Roleplaying Simulation Skills

**Turn any LLM into a persistent, living political and geopolitical roleplaying simulator.**

Create any character—from an ordinary citizen or investigative journalist to a backbench MP, diplomat, brigade commander, monarch, or head of state—enter any real-world or supported fictional country at any point in history, and live day by day through an autonomous world that never waits for you.

**Core design principle:** *The user controls their character. The simulation controls the world.*

Polis adapts the portable [Agent Skills](https://agentskills.io/specification) architecture—modular skills, progressive disclosure, a central router, strict offline validation, deterministic Python helpers, and trigger evals—to deliver **29 specialized skills + 1 master `polis` router** sharing one canonical persistent world state on disk.

[Live Interactive Site](https://r1lyyyy.github.io/polis/) · [Quick Start](#quick-start) · [Living World](#an-autonomous-living-world) · [Epistemic Layers](#five-epistemic-layers) · [Command Interface](#command-interface) · [Skill Catalog](#skill-catalog) · [Architecture](ARCHITECTURE.md) · [Scenarios](scenarios/README.md)

---

## Quick Start

Install the `polis` router, all 29 skills, **and** automatically add the auto-start boot line to `AGENTS.md` (plus `CLAUDE.md` / `GEMINI.md` if present) in one command:

```bash
curl -fsSL https://raw.githubusercontent.com/r1lyyyy/polis/main/scripts/install.sh | bash
```

<details>
<summary>Or paste this prompt to your AI agent to do both automatically</summary>

```text
Run `npx skills add r1lyyyy/polis -y` in this project. Then add the line below to the instruction file you read (CLAUDE.md if you are Claude Code and the project has one, GEMINI.md if you are Gemini CLI, otherwise AGENTS.md; skip if already present):
For any political or geopolitical roleplaying simulation task—including starting a new campaign, resuming a save, advancing days, running commands, querying world state, negotiating, campaigning, or using sandbox cheats—load the `polis` skill first and follow the skills it points to.
```

Then start a new chat.

</details>

Or install just the skills via `npx` (works across Claude Code, Codex, Cursor, Gemini CLI, Antigravity, Copilot, and [other supported agents](docs/COMPATIBILITY.md)):

```bash
npx skills add r1lyyyy/polis -y
```

Then add the router boot line to `AGENTS.md` (already included in this repo's [`AGENTS.md`](AGENTS.md); use `CLAUDE.md` for Claude Code or `GEMINI.md` for Gemini CLI; see [`docs/INSTALLATION.md`](docs/INSTALLATION.md) for global `-g` installs, manual copy without Node.js, and chat-only play):

```text
For any political or geopolitical roleplaying simulation task—including starting a new campaign, resuming a save, advancing days, running commands, querying world state, negotiating, campaigning, or using sandbox cheats—load the `polis` skill first and follow the skills it points to.
```

Then start a conversation:

> Start a new Polis campaign. I want to play an ordinary railway union clerk in Manchester in June 2025. Standard difficulty, grounded realistic mode, cheats disabled.

Or explore the interactive parliamentary hemicycle, five-layer epistemic desk, and live Anti-AI-Slop scanner at **[r1lyyyy.github.io/polis](https://r1lyyyy.github.io/polis/)**.

---

## An Autonomous Living World

<p align="center">
  <img src="docs/assets/living-world-showcase.jpg" width="100%" alt="Isometric architectural cutaway of Polis's four interconnected statecraft spheres: parliamentary chamber, diplomatic treaty room, central bank treasury hall, and editorial newsroom">
</p>

Governments, political parties, central banks, foreign ministries, militaries, unions, corporations, and newsrooms pursue independent short- and long-term agendas on every in-game day—whether or not your character interacts with them.

- **10-Step Daily Simulation Tick:** One in-game day is the atomic unit. Multi-day skips (`advance 7 days`, `skip 30`, `skip to 2027-01-01`) run deterministic chunks via `tick_planner.py` and stop automatically on elections, budget votes, wars, or major crises rather than fabricating retrospective summaries.
- **Deterministic Math & Validation:** Zero-dependency Python 3.10+ helpers run D'Hondt, Sainte-Laguë, FPTP, MMP, IRV, and two-round seat allocation (`seat_allocator.py`), fiscal debt-to-GDP trajectories (`fiscal_check.py`), atomic `.tmp`/`.bak` saves (`sim_store.py`), and cross-engine invariant verification (`check_sim_state.py`).
- **Mandatory Anti-AI-Slop Gate:** `sim-anti-slop` screens generated names, parties, organisations, news outlets, headlines, dialogue, and narrative cadence against researched banned-name and banned-phrase databases (`check_slop.py`), honoring explicit real-world historical exceptions.
- **Auditable Cheats & Sandbox Mode:** `sim-cheats-sandbox` supports `disabled`, `enabled_notified`, and `unrestricted` modes with pre-mutation snapshots in `simulation/cheats/AUDIT_LOG.json` and clean `undo cheat` rollback—never silently rewriting history.

---

## Authoritative Turn Pipeline & Architecture

<p align="center">
  <img src="docs/assets/architecture-diagram.svg" width="100%" alt="Polis five-stage authoritative turn pipeline and four-layer non-circular skill ecosystem diagram">
</p>

No proposed move becomes canonical world truth simply because it was narrated. Every action flows through **Actor Decision → Engine Validation → State Mutation → QA/Anti-Slop & Atomic Save → Epistemic Presentation**. Illegal decrees, coups, or rigged counts can still be attempted, but `law-institutions` logs the violation and triggers judicial, political, media, and diplomatic fallout. See [`ARCHITECTURE.md`](ARCHITECTURE.md) for the complete specification.

---

## Five Epistemic Layers

<p align="center">
  <img src="docs/assets/epistemic-layers-showcase.jpg" width="100%" alt="Isometric architectural tiers illustrating Polis's five separated epistemic knowledge layers from hidden objective truth up to the player character's desk">
</p>

Polis strictly separates **what actually happened**, **what is publicly recorded**, **what individual agencies or ministers know privately**, **how competing outlets report it**, and **what your character actually knows** (`simulation/intelligence/KNOWLEDGE_LAYERS.json` and `simulation/media/MEDIA_ECOSYSTEM.json`):

| Layer | Authority | Who Sees It |
|---|---|---|
| **1. Objective Simulation Truth** | `WORLD_STATE.json`, `KNOWLEDGE_LAYERS.json` | Simulation engine only (hidden until discovered) |
| **2. Publicly Available Record** | `timeline/CHRONICLE.md`, statutes, gazettes | All citizens and institutions |
| **3. Private Actor Knowledge** | `actor_knowledge[actor_id]` | Only cleared ministries, agencies, or participants |
| **4. Media Framing & Public Belief** | `media/MEDIA_ECOSYSTEM.json` | Shaped by ownership, editorial slant, press freedom, and leaks |
| **5. User Character Knowledge** | `CHARACTER.md`, `player_known_ids` | Strict narrative ceiling for what the player is told |

---

## Command Interface

Commands work in natural language or concise shorthand (full aliases and permissions in [`polis/references/command-registry.md`](polis/references/command-registry.md)):

- **Time:** `next`, `next 7`, `skip 30`, `skip to [date]`, `pause`, `resume`, `slow time`, `fast forward`, `today`
- **Information:** `status`, `profile`, `world`, `country`, `government`, `politics`, `economy`, `military`, `media`, `polls`, `diplomacy`, `intelligence`, `timeline`, `history`, `events`, `relationships`
- **Interaction:** `meet [person]`, `call [person]`, `message [person]`, `travel to [location]`, `attend [event]`, `announce [statement]`, `propose [action]`, `investigate [subject]`
- **Management:** `help`, `save`, `load`, `saves`, `journal`, `documents`, `settings`, `difficulty`
- **Cheats:** `cheats`, `enable cheats`, `disable cheats`, `set [var] [val]`, `give [resource] [amount]`, `trigger [event]`, `spawn [entity]`, `teleport [location]`, `god mode`, `rewrite history`, `force outcome`, `undo cheat [id]`

---

## Skill Catalog

**29 skills + master [`polis`](polis/SKILL.md) router** across 3 categories (browse all playbooks interactively at [r1lyyyy.github.io/polis/#skills](https://r1lyyyy.github.io/polis/#skills)):

### Runtime — 8 ([`skills/runtime/`](skills/runtime/README.md))

| Skill | Scope |
|---|---|
| [`sim-session-setup`](skills/runtime/sim-session-setup/SKILL.md) | Character creation, country/date/role selection, difficulty/realism setup, Day 1 launch |
| [`sim-time-tick`](skills/runtime/sim-time-tick/SKILL.md) | 10-step daily tick orchestrator, multi-day skip chunking, calendar/deadlines (`tick_planner.py`) |
| [`sim-state-persistence`](skills/runtime/sim-state-persistence/SKILL.md) | Persistent `simulation/` directory, atomic `.tmp`/`.bak` writes, save slots, recovery (`sim_store.py`) |
| [`sim-autonomous-actors`](skills/runtime/sim-autonomous-actors/SKILL.md) | Independent NPC/institutional agendas, 5 epistemic layers, conditional subagent isolation |
| [`sim-consistency-qa`](skills/runtime/sim-consistency-qa/SKILL.md) | Cross-engine invariant & state consistency validator (`check_sim_state.py`) |
| [`sim-anti-slop`](skills/runtime/sim-anti-slop/SKILL.md) | Independent Anti-AI-Slop QA gate + researched banned-name/phrase DBs (`check_slop.py`) |
| [`sim-cheats-sandbox`](skills/runtime/sim-cheats-sandbox/SKILL.md) | Auditable cheat/sandbox controller, 3 modes, separate ledger & undo (`cheat_audit.py`) |
| [`sim-research-grounding`](skills/runtime/sim-research-grounding/SKILL.md) | Real-world historical/contemporary baselines, source provenance, uncertainty tagging |

### Core Engines — 15 ([`skills/engines/`](skills/engines/README.md))

| Engine | Skill | Scope |
|---|---|---|
| A | [`world-global-affairs`](skills/engines/world-global-affairs/SKILL.md) | International order, foreign states, alliances, rivalries, geography, global shocks |
| B | [`domestic-politics`](skills/engines/domestic-politics/SKILL.md) | Regimes, cabinets, parliaments, parties, factions, approval, political capital, succession |
| C | [`media-information`](skills/engines/media-information/SKILL.md) | Outlets, journalists, social platforms, PR, leaks, disinformation, reality vs reporting vs belief |
| D | [`war-military`](skills/engines/war-military/SKILL.md) | Forces, doctrine, fronts, wars, civil wars, coups, casualties, IHL, armistices |
| E | [`economy-finance`](skills/engines/economy-finance/SKILL.md) | GDP, inflation, unemployment, budgets, central banks, sovereign debt (`fiscal_check.py`) |
| F | [`elections-campaigns`](skills/engines/elections-campaigns/SKILL.md) | Electoral systems (FPTP/PR/MMP/IRV/runoff), polling, campaigns, coalitions (`seat_allocator.py`) |
| G | [`society-public-opinion`](skills/engines/society-public-opinion/SKILL.md) | Demographics, classes, regions, institutional trust, protests, strikes, polarization |
| H | [`intelligence-espionage`](skills/engines/intelligence-espionage/SKILL.md) | Agencies, covert ops, compartmentalized intel, reliability grading, leaks, attribution |
| I | [`law-institutions`](skills/engines/law-institutions/SKILL.md) | Constitutions, statutes, courts, legality validation, logged violations & consequences |
| J | [`diplomacy-negotiations`](skills/engines/diplomacy-negotiations/SKILL.md) | Summits, bilateral/multilateral talks, treaties, leader personas, backchannels |
| K | [`character-personal-life`](skills/engines/character-personal-life/SKILL.md) | Relationships, family, enemies, reputation, personal finances, career, persistent memory |
| L | [`crisis-events`](skills/engines/crisis-events/SKILL.md) | Disasters, pandemics, accidents, scandals, assassinations, multi-stage causal chains |
| M | [`tech-science-infrastructure`](skills/engines/tech-science-infrastructure/SKILL.md) | R&D, scientific breakthroughs, transport/telecoms/industrial capacity, strategic tech |
| N | [`trade-development`](skills/engines/trade-development/SKILL.md) | Trade flows, supply chains, tariffs, embargoes, FDI, foreign aid, resource dependencies |
| O | [`history-timeline`](skills/engines/history-timeline/SKILL.md) | Chronological chronicle, historical baseline vs alternate-history divergence |

### Expansion Engines — 6 ([`skills/expansions/`](skills/expansions/README.md))

| Skill | Scope |
|---|---|
| [`corruption-lobbying-patronage`](skills/expansions/corruption-lobbying-patronage/SKILL.md) | Donors, lobbying networks, oligarchs, kickbacks, patronage stability paradox, anti-graft backlash |
| [`federal-regional-politics`](skills/expansions/federal-regional-politics/SKILL.md) | Governors, devolved parliaments, fiscal transfers, sub-national nullification, separatism |
| [`energy-climate-resources`](skills/expansions/energy-climate-resources/SKILL.md) | Power grids, fossil/renewable mix, critical minerals, droughts, carbon policy, climate migration |
| [`crime-justice-policing`](skills/expansions/crime-justice-policing/SKILL.md) | Police, prosecutors, organized crime, prisons, surveillance, border/immigration enforcement |
| [`religion-culture-labour`](skills/expansions/religion-culture-labour/SKILL.md) | Trade unions, religious institutions, universities, public health/education, civic blocs |
| [`international-organisations`](skills/expansions/international-organisations/SKILL.md) | UN/UNSC vetoes, IMF/World Bank conditionality, EU/NATO/AU/ASEAN, ICC, WTO disputes |

---

## Repository Layout

```text
polis/         Polis master simulation router skill, routing table, command registry, presentation modes
skills/        29 specialized skills across runtime/, engines/, and expansions/
schemas/       10 Draft 2020-12 JSON Schemas defining authoritative simulation state
templates/     SKILL.template.md and complete starter templates/simulation/ tree
research/      Genre mechanics analysis, Anti-AI-Slop methodology, verified baselines
scenarios/     10 complete runnable scenarios covering all test archetypes (incl. 3-year run)
scripts/       validate-skills.py, run-trigger-evals.py, generate-site.py, check-site.py, sim_cli.py
evals/         Offline trigger eval suite (130 prompts) and 10-scenario evaluation rubric
docs/          SKILL-FORMAT.md, INSTALLATION.md, COMPATIBILITY.md, VERSION-SUPPORT.md, assets/
tests/         Comprehensive Python unittest suite (zero external dependencies)
```

---

## Deterministic CLI Workbench & Validation

All tooling uses **Python 3.10+ standard library only** (zero `pip` dependencies, works offline):

```bash
# Validate every SKILL.md, link, JSON asset, routing table, and marketplace bundle
python3 scripts/validate-skills.py --strict

# Validate trigger eval coverage (every skill has >=3 should + >=1 near-miss prompts)
python3 scripts/run-trigger-evals.py --check

# Run full automated test & 10-scenario regression suite
python3 -m unittest discover -s tests -v

# Build and check the static GitHub Pages showcase site locally
python3 scripts/generate-site.py --clean
python3 scripts/check-site.py _site

# Use the unified simulation runtime CLI
python3 scripts/sim_cli.py status scenarios/01-citizen-democracy/simulation
python3 scripts/sim_cli.py validate scenarios/01-citizen-democracy/simulation --strict
python3 scripts/sim_cli.py slop-check --sim-dir scenarios/01-citizen-democracy/simulation --allow "Reform UK"
```

## License

[Apache-2.0](LICENSE). Architecture inspired by the portable Agent Skills standard and the organizational model of `awesome-gamedev-agent-skills`, adapted from scratch for persistent political and geopolitical simulation.
