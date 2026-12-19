# Polis Architecture — Political & Geopolitical Roleplaying Simulation Ecosystem

Polis turns a general-purpose LLM into a persistent, day-by-day political and geopolitical simulation engine using modular [Agent Skills](https://agentskills.io/specification). Rather than cramming every mechanic into one monolithic prompt, the ecosystem loads only the skills required for the active turn while enforcing a single authoritative simulation state on disk.

**Core design principle:** The user controls their character. The simulation controls the world.

---

## 1. Layered Skill Topology

The ecosystem comprises **1 master router skill** (`polis/`) and **29 specialized skills** organized into three non-circular layers:

```text
Layer 0 — Entry & Routing
  polis/
    ├── SKILL.md
    └── references/ (routing-table.md, command-registry.md, presentation-modes.md)

Layer 1 — Simulation Runtime (skills/runtime/, 8 skills)
  sim-session-setup         New game creation, character builder, scenario init, session resume
  sim-time-tick             10-step daily tick orchestrator, multi-day skip chunking, calendar/deadlines
  sim-state-persistence     Canonical simulation/ tree, atomic writes, backups, migrations, recovery
  sim-autonomous-actors     Independent actor agendas, 5 epistemic layers, conditional subagent delegation
  sim-consistency-qa        Authoritative validation engine & cross-engine invariant checks
  sim-anti-slop             Mandatory prose/name/headline QA gate + researched banned databases
  sim-cheats-sandbox        Explicit sandbox/cheat controller, 3 modes, separate audit log, undo
  sim-research-grounding    Factual baseline research, historical snapshots, confidence & divergence tracking

Layer 2 — Core Simulation Engines (skills/engines/, 15 skills)
  world-global-affairs          [A] International system, countries, alliances, rivalries, global shocks
  domestic-politics             [B] Regimes, cabinets, legislatures, parties, factions, approval, capital
  media-information             [C] Outlets, journalists, social media, PR, leaks, truth vs reporting vs belief
  war-military                  [D] Forces, doctrine, fronts, logistics, wars, coups, IHL, armistices
  economy-finance               [E] Macro indicators, budgets, central banks, markets, debt, cost of living
  elections-campaigns           [F] Electoral rules, constituencies, polling, campaigns, coalitions, recounts
  society-public-opinion        [G] Demographics, social strata, regions, protests, strikes, polarization
  intelligence-espionage        [H] Agencies, covert ops, compartmentalized intel, attribution, exposure
  law-institutions              [I] Constitutions, statutes, courts, legality validation, violations
  diplomacy-negotiations        [J] Bilateral/multilateral talks, summits, treaties, leader personas
  character-personal-life       [K] Player/NPC relationships, family, career, finances, private scenes
  crisis-events                 [L] Causal & stochastic crises, disasters, pandemics, chains, anti-repetition
  tech-science-infrastructure   [M] R&D, industrial capacity, energy/transport/telecoms, strategic tech
  trade-development             [N] Trade flows, supply chains, embargoes, FDI, aid, resource dependencies
  history-timeline              [O] Chronological chronicle, real history vs alternate-history divergence

Layer 3 — Specialized Expansion Engines (skills/expansions/, 6 skills)
  corruption-lobbying-patronage Lobbying networks, oligarchs, kickbacks, patronage, anti-graft backlash
  federal-regional-politics     Sub-national governors, devolved parliaments, fiscal federalism, separatism
  energy-climate-resources      Power grids, fossil/renewable mix, droughts, carbon policy, resource curses
  crime-justice-policing        Police, prosecutors, organized crime, prisons, borders/immigration, rights
  religion-culture-labour       Unions, religious hierarchies, universities, health/education, cultural blocs
  international-organisations   UN/UNSC, IMF/World Bank, EU/NATO/AU/ASEAN, ICC, WTO, sanctions compliance
```

---

## 2. Authoritative Resolution Pipeline

No LLM-proposed action becomes canonical truth simply because it was narrated. Every state-mutating turn obeys a five-stage pipeline:

```text
┌───────────────────┐     ┌────────────────────┐     ┌───────────────────────┐
│ 1. Actor Decision │ ──▶ │ 2. Engine          │ ──▶ │ 3. Authoritative      │
│ (User or NPC)     │     │    Validation      │     │    State Update       │
└───────────────────┘     │ (Law, Capacity,    │     │ (WORLD_STATE.json +   │
                          │  Consistency QA)   │     │  satellite files)     │
                          └────────────────────┘     └───────────┬───────────┘
                                                                 │
┌───────────────────┐     ┌────────────────────┐                 │
│ 5. User           │ ◀── │ 4. Anti-Slop QA &  │ ◀───────────────┘
│    Presentation   │     │    Atomic Persist  │
│ (Context Format + │     │ (check_sim_state + │
│  Epistemic Filter)│     │  check_slop + bak) │
└───────────────────┘     └────────────────────┘
```

1. **Actor Decision:** Either the player issues a natural-language action/command or an autonomous actor selects an initiative based on its private knowledge, goals, and resources.
2. **Engine Validation:** Domain engines (`law-institutions`, `economy-finance`, `war-military`, `domestic-politics`, etc.) test legality, jurisdiction, fiscal/logistical feasibility, and institutional constraints.
   - *Illegal actions are not auto-blocked unless physically impossible.* Instead, `law-institutions` tags them as constitutional/statutory/treaty violations and propagates concrete legal, political, media, and diplomatic consequences.
3. **Authoritative State Update:** Only validated deltas mutate `simulation/WORLD_STATE.json` and satellite records.
4. **QA & Atomic Persistence:** `sim-consistency-qa` (`check_sim_state.py`) verifies cross-engine invariants, `sim-anti-slop` (`check_slop.py`) screens new names, headlines, dialogue, and prose before commit, and `sim-state-persistence` (`sim_store.py`) writes via `.tmp` → `.bak` → atomic rename.
5. **User Presentation:** The narrator filters output through the player's epistemic layer (`player_knowledge`) and renders in the context-appropriate format (daily briefing, news bulletin, diplomatic cable, Hansard transcript, private dialogue, sitrep, or personal journal).

---

## 3. Five Epistemic Layers (Information Asymmetry)

Never collapse truth into omniscience. Every event, fact, rumor, and intelligence item carries an explicit epistemic scope tracked in `simulation/intelligence/KNOWLEDGE_LAYERS.json` and `simulation/media/MEDIA_ECOSYSTEM.json`:

| Layer | File / Authority | Who Sees It | Purpose |
|---|---|---|---|
| **1. Objective Simulation Truth** | `WORLD_STATE.json`, `events/ACTIVE_CHAINS.json` | Simulation engine only (hidden from actors unless discovered) | Ground truth of what actually happened, exact figures, secret plots, true vote counts |
| **2. Publicly Available Record** | `timeline/CHRONICLE.md`, `documents/`, official gazettes | All literate actors with normal media access | Enacted laws, announced resignations, official statistics, public treaties |
| **3. Private Actor Knowledge** | `intelligence/KNOWLEDGE_LAYERS.json` (`actor_knowledge`) | Named actors/agencies with clearance or direct involvement | Cabinet memos, covert ops, backroom bribes, diplomatic backchannels |
| **4. Media Reporting & Framing** | `media/MEDIA_ECOSYSTEM.json` | Audiences of each outlet/platform | Competing headlines, spin, investigative leaks, misinformation, international angle differences |
| **5. User Character Knowledge** | `CHARACTER.md`, `intelligence/KNOWLEDGE_LAYERS.json` (`player_known_ids`) | The player in narrative output | Only what the player witnessed, was briefed on, read, investigated, or deduced |

**Strict separation rule:** An ordinary citizen in London does not receive MI6 classified cables; a Prime Minister does not automatically know a foreign cabinet's private fallback offer unless intelligence obtains it; a newspaper can publish a false leak that moves markets even though Layer 1 truth contradicts it.

---

## 4. Dependency Graph (Cycle-Free Cooperation)

Engines communicate **only through canonical state files and typed causal events**—never by calling each other in circular loops:

```text
sim-time-tick (orchestrator)
  ├── reads/writes via sim-state-persistence
  ├── invokes Step 1-2: history-timeline + crisis-events + sim-autonomous-actors
  ├── invokes Step 3: domestic-politics, elections-campaigns, law-institutions,
  │                   federal-regional-politics, corruption-lobbying-patronage
  ├── invokes Step 4: world-global-affairs, diplomacy-negotiations,
  │                   international-organisations, trade-development
  ├── invokes Step 5: war-military, economy-finance, tech-science-infrastructure,
  │                   energy-climate-resources, society-public-opinion,
  │                   crime-justice-policing, religion-culture-labour
  ├── invokes Step 6: crisis-events, intelligence-espionage
  ├── invokes Step 7: media-information
  ├── invokes Step 8: character-personal-life
  ├── invokes Step 9: sim-consistency-qa + sim-anti-slop
  └── invokes Step 10: sim-state-persistence + history-timeline (commit)
```

Because each engine reads prior-step state and emits structured state mutations + causal links (`caused_by_event_id`), cross-engine feedback (for example, a war shock → oil spike → inflation → strike → coalition collapse → snap election → media firestorm) resolves cleanly within the tick or across subsequent days without circular dependencies.

---

## 5. Daily Tick Execution Order

One in-game day is the atomic simulation unit. Every tick does **not** force every engine to invent noise; quiet days exist. Engines execute in strict order:

1. **Resolve Scheduled Events & Deadlines** (elections, budget votes, treaty expirations, court rulings, travel arrivals, diplomatic summits).
2. **Process Autonomous Actor Decisions** (leaders, parties, agencies, foreign states, firms, unions, civil society pursue their independent objectives).
3. **Resolve Domestic Developments** (legislation, appointments, party fractures, sub-national clashes, corruption/patronage shifts).
4. **Process International Developments** (foreign governments, bilateral disputes, multilateral bodies, trade/sanctions shifts).
5. **Update Military, Economic & Social Conditions** (fronts, logistics, markets, inflation, energy/climate shocks, policing, public sentiment, protests).
6. **Resolve Active Crises & Event Chains** (advance multi-day chains, evaluate escalation/de-escalation triggers, roll bounded stochastic checks).
7. **Generate Media Coverage** (outlets and platforms select stories according to editorial bias, ownership, commercial incentives, and available leaks).
8. **Update Character Circumstances & Relationships** (player schedule, personal finances, family/allies/rivals, reputation, career progress).
9. **Run Continuity, Consistency & Anti-Slop Checks** (`check_sim_state.py` + `check_slop.py`).
10. **Commit State & Chronicle** (atomic write of `WORLD_STATE.json`, satellite updates, `CHRONICLE.md` entry, `SESSION_RESUME.md` refresh).

**Multi-day skips** (`advance 7 days`, `skip 30 days`, `skip to 1 January 2027`) run deterministic tick chunking via `tick_planner.py`:
- `1–7 days`: daily resolution, stopping early on any player-facing interrupt or major crisis.
- `8–30 days`: daily deadline checks + weekly macro/actor resolution + immediate stop on scheduled elections, wars, scandals, or direct player messages.
- `>30 days`: monthly macro/political checkpoints with exact deadline stops, preventing fabricated retrospective summaries.

---

## 6. Persistent Directory Architecture

Every live campaign stores its authoritative state inside a dedicated `simulation/` folder (template in [`templates/simulation/`](templates/simulation/)):

- `WORLD_STATE.json`: Single canonical master state (schema version, current date, tick counter, scenario metadata, country summaries, active global flags, scheduled deadlines, cheat mode).
- `CHARACTER.md` + `characters/`: Player sheet and individual NPC dossiers with persistent voice, memory, traits, and knowledge boundaries.
- `SETTINGS.json`: Difficulty, realism, briefing verbosity, tick chunking, cheat permissions, host capability flags.
- `COMMANDS.md` & `SIMULATION_RULES.md`: Live player reference and campaign-specific constitutional/house rules.
- `countries/`, `political_parties/`, `organisations/`, `military/`, `economy/`, `diplomacy/`: Domain state files keyed by stable IDs.
- `media/MEDIA_ECOSYSTEM.json`: Outlets, journalists, ownership, bias, reach, active stories, public narratives.
- `intelligence/KNOWLEDGE_LAYERS.json`: Epistemic partition (objective truth vs public vs actor private vs player known).
- `events/ACTIVE_CHAINS.json` & `timeline/CHRONICLE.md`: Causal event chains and immutable day-by-day history (with explicit `historical_baseline` vs `divergent_sim` tags).
- `relationships/GRAPH.json`: Weighted directed trust/hostility/leverage edges between actors and characters.
- `documents/`: Laws, treaties, cables, speeches, leaked memos, court rulings.
- `memory/SESSION_RESUME.md`: Fast cold-start recovery brief reconstructed from disk at session start.
- `cheats/AUDIT_LOG.json`: Append-only cheat ledger with pre-mutation snapshots for inspection and rollback.
- `logs/VALIDATION_LOG.md`: Timestamped outputs of `check_sim_state.py` and `check_slop.py`.
- `research/SOURCES.json`: Baseline citations, retrieval dates, confidence grades, and known uncertainties.

---

## 7. Host Environment Adaptation

Polis works across ordinary chat LLMs as well as full coding-agent environments:

| Host Capability | Behavior |
|---|---|
| **Chat-only (no filesystem/shell)** | Maintain compact canonical YAML/JSON state blocks in-turn, emit a downloadable/copyable `WORLD_STATE.json` checkpoint on `save`, perform mental invariant & anti-slop checks using the loaded reference lists. Never claim a file was written to disk. |
| **Filesystem access (no shell)** | Read/write `simulation/` directly; maintain `.bak` copies before edits; apply manual invariant & anti-slop checklists before committing. |
| **Filesystem + Python 3.10+ CLI** | Full automated pipeline: `sim_store.py` atomic saves, `tick_planner.py` scheduling, `check_sim_state.py` invariant validation, `check_slop.py` database linting, `seat_allocator.py` and `fiscal_check.py` math. |
| **Subagent support available** | Delegate only genuinely independent, high-leverage work: (a) baseline factual research during setup, (b) isolated opposing-actor deliberation in major summits/wars/elections where strict private-information isolation matters, (c) independent Anti-AI-Slop & Continuity Audit passes on major outputs. Never spawn subagents for routine daily banter. |
