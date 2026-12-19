---
name: polis
description: >
  Master router for the Polis political and geopolitical roleplaying simulation ecosystem.
  Detects live simulation state, interprets natural-language actions and commands, selects
  the minimal set of runtime, core engine, and expansion skills needed for the current turn,
  and enforces authoritative state validation and anti-slop quality control. Use at the start
  of every political roleplay session, turn, time advance, information query, or sandbox command.
---

# Polis — Political Roleplaying Simulation Router

Direct every turn of a persistent, day-by-day political and geopolitical roleplaying simulation using the smallest set of specialist skills required. Never preload the entire catalog; open only the skills needed for the active step, resolve through shared canonical state, and preserve the core principle: **the user controls their character; the simulation controls the world.**

## 1. Detect simulation state first

Before routing any request, inspect the workspace for an existing `simulation/` folder:

| Evidence found | State | First move |
|---|---|---|
| No `simulation/WORLD_STATE.json` (or user asks for a new game / scenario) | Uninitialized | Load `sim-session-setup` (+ `sim-research-grounding` for real historical/contemporary countries). Begin character creation, country/date/role selection, and initialize persistent state immediately. |
| `simulation/WORLD_STATE.json` exists and this is the first turn of a new chat | Cold resume | Load `sim-state-persistence`. Reconstruct state from `WORLD_STATE.json`, `CHARACTER.md`, `SETTINGS.json`, and `memory/SESSION_RESUME.md` before answering. Never rely on chat memory. |
| Active session with loaded canonical state | Live turn | Classify the user's intent or command below and load only the required engine(s) + runtime gate(s). |
| Chat-only host with no filesystem access | Portable chat mode | Keep a compact canonical state block in-turn; never claim a file was saved to disk; offer copyable JSON on `save`. |

## 2. Translate user input & commands

Users may type structured commands (`next 7`, `economy`, `meet Chancellor`, `set approval 65`) or ordinary natural language ("What are the papers saying about the rail strike?", "Fly to Brussels quietly to talk trade"). Consult [`references/command-registry.md`](references/command-registry.md) when mapping command aliases, arguments, and permissions.

| Turn intent | Lead skill(s) | Add only if triggered |
|---|---|---|
| Start new game, create character, pick country/date/role, resume | `sim-session-setup` | `sim-research-grounding` (real country/date), `sim-state-persistence` |
| Advance time (`next`, `advance 7 days`, `skip to [date]`, `pause`, `resume`) | `sim-time-tick` + `sim-autonomous-actors` | Domain engines with scheduled deadlines or active chains + `sim-consistency-qa` + `sim-anti-slop` |
| Save, load, list slots, recover corrupted files, inspect schema | `sim-state-persistence` | `sim-consistency-qa` |
| Cheat / sandbox request (`cheats`, `set`, `give`, `trigger`, `spawn`, `god mode`, `rewrite history`, `force outcome`) | `sim-cheats-sandbox` | Target domain engine to recompute downstream impacts; never silently rewrite history |
| Inspect world, geopolitics, alliances, foreign countries (`world`, `country`) | `world-global-affairs` | `diplomacy-negotiations`, `international-organisations`, `trade-development` |
| Cabinet, parliament, bills, resignations, party factions (`government`, `politics`) | `domestic-politics` | `law-institutions`, `federal-regional-politics`, `corruption-lobbying-patronage` |
| Headlines, press conferences, leaks, social media, spin (`media`) | `media-information` | `sim-anti-slop` (mandatory for generated headlines/articles/posts) |
| Wars, fronts, coups, readiness, armistices, IHL (`military`) | `war-military` | `intelligence-espionage`, `diplomacy-negotiations`, `economy-finance` |
| GDP, inflation, budgets, central banks, debt, markets (`economy`) | `economy-finance` | `trade-development`, `energy-climate-resources` |
| Elections, polls, campaigns, debates, coalitions, recounts (`polls`) | `elections-campaigns` | `domestic-politics`, `media-information`, `society-public-opinion` |
| Demographics, public mood, protests, strikes, polarization | `society-public-opinion` | `religion-culture-labour`, `crime-justice-policing` |
| Agencies, covert ops, classified briefs, leaks, attribution (`intelligence`) | `intelligence-espionage` | `sim-autonomous-actors` (epistemic partition check) |
| Constitutional validity, statutes, courts, illegal decrees | `law-institutions` | `crime-justice-policing`, `domestic-politics` |
| Summits, treaties, bilateral talks, foreign leaders (`diplomacy`) | `diplomacy-negotiations` | `world-global-affairs`, `international-organisations` |
| Private meetings, family, finances, career, NPC memory (`profile`, `relationships`, `meet`, `call`) | `character-personal-life` | `sim-anti-slop` (dialogue & character voice check) |
| Disasters, pandemics, assassinations, scandals, event chains (`events`) | `crisis-events` | Affected domain engines + `media-information` |
| R&D, industrial base, grids, transport, telecoms, tech race | `tech-science-infrastructure` | `energy-climate-resources`, `economy-finance` |
| Tariffs, supply chains, embargoes, FDI, foreign aid | `trade-development` | `economy-finance`, `international-organisations` |
| Chronicle, historical divergence, alternate-history records (`timeline`, `history`) | `history-timeline` | `sim-research-grounding` |
| Lobbying, bribes, oligarchs, patronage, anti-graft drives | `corruption-lobbying-patronage` | `law-institutions`, `media-information` |
| Governors, states/provinces, devolution, regional separatism | `federal-regional-politics` | `domestic-politics`, `law-institutions` |
| Grids, oil/gas/renewables, drought, climate policy, minerals | `energy-climate-resources` | `economy-finance`, `trade-development` |
| Policing, prosecutors, organized crime, prisons, borders/immigration | `crime-justice-policing` | `law-institutions`, `society-public-opinion` |
| Unions, churches/faith bodies, universities, health/education | `religion-culture-labour` | `society-public-opinion`, `domestic-politics` |
| UN/UNSC, IMF/World Bank, EU/NATO/AU/ASEAN, ICC, WTO | `international-organisations` | `diplomacy-negotiations`, `trade-development` |

For detailed edge-case matching, file signals, and conflict resolution, read [`references/routing-table.md`](references/routing-table.md).

## 3. Authoritative Turn Pipeline

Every state-mutating turn must follow this exact sequence without skipping validation:

1. **Actor Decision** — parse user action/command or autonomous actor initiative.
2. **Engine Validation** — load owning domain engine(s) (+ `law-institutions` for legal/constitutional actions) to check feasibility, jurisdiction, and legality. Illegal actions are flagged and incur realistic consequences rather than silently succeeding or vanishing.
3. **State Update** — apply validated deltas to `simulation/WORLD_STATE.json` and satellite files with causal links (`caused_by_event_id`).
4. **QA Gates & Atomic Persist** — run `sim-consistency-qa` (invariant verification) and `sim-anti-slop` (name/phrase/headline/voice audit) before committing via `sim-state-persistence`.
5. **Epistemic Presentation** — filter output strictly through Layer 5 (`player_knowledge` in `KNOWLEDGE_LAYERS.json`) and render using the appropriate format from [`references/presentation-modes.md`](references/presentation-modes.md).

Tell the user in one crisp line which engines are active only when helpful or debugging; in normal roleplay, keep narration immersive and grounded in-world.

## 4. All skills

Names only, for hosts that truncate skill descriptions. Open the required skill by folder name:

- **Runtime (8):** `sim-session-setup`, `sim-time-tick`, `sim-state-persistence`, `sim-autonomous-actors`, `sim-consistency-qa`, `sim-anti-slop`, `sim-cheats-sandbox`, `sim-research-grounding`
- **Core Engines (15):** `world-global-affairs`, `domestic-politics`, `media-information`, `war-military`, `economy-finance`, `elections-campaigns`, `society-public-opinion`, `intelligence-espionage`, `law-institutions`, `diplomacy-negotiations`, `character-personal-life`, `crisis-events`, `tech-science-infrastructure`, `trade-development`, `history-timeline`
- **Expansions (6):** `corruption-lobbying-patronage`, `federal-regional-politics`, `energy-climate-resources`, `crime-justice-policing`, `religion-culture-labour`, `international-organisations`

## Gotchas

- **Loading everything at once** → bloats context and degrades narrative precision; load only 1–3 primary engines per turn plus runtime QA gates when state mutates.
- **Treating player narration as ground truth** → if the player says "I pass the budget unanimously," route through `domestic-politics` and `law-institutions` to validate votes, whips, and constitutional procedure first.
- **Leaking objective truth to the player** → an ordinary citizen or opposition backbencher cannot view classified intelligence briefings or foreign cabinet minutes; filter every report through `KNOWLEDGE_LAYERS.json`.
- **Silent history rewrites via cheats** → route every sandbox/cheat override through `sim-cheats-sandbox` so `cheats/AUDIT_LOG.json` records pre-mutation values and `CHRONICLE.md` flags `[cheat_rewrite]` explicitly.
- **Untested generated names and prose** → never commit a newly invented character, party, newspaper, or speech without screening through `sim-anti-slop`.
- **Fabricated disk persistence** → in chat-only environments without file tools, never claim a file was written; emit a portable JSON save block instead.

## Resources

- Read [`references/routing-table.md`](references/routing-table.md) when a user request spans multiple systems or looks ambiguous.
- Read [`references/command-registry.md`](references/command-registry.md) when parsing explicit commands, aliases, arguments, or permission tiers.
- Read [`references/presentation-modes.md`](references/presentation-modes.md) when formatting daily briefings, newspaper articles, diplomatic cables, intelligence briefs, parliamentary Hansard, or sitreps.

## Version notes

Last verified 2026-12-19.

- Routes 29 specialized skills across `runtime`, `engines`, and `expansions` against simulation schema `v1`.
