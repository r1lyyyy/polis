# Command Registry

## Contents

- [Parsing rules](#parsing-rules)
- [Time commands](#time-commands)
- [Information commands](#information-commands)
- [Interaction commands](#interaction-commands)
- [Management commands](#management-commands)
- [Cheat and sandbox commands](#cheat-and-sandbox-commands)
- [Extending the registry](#extending-the-registry)

## Parsing rules

1. **Natural-language compatible:** Exact syntax is never required. "Skip ahead two weeks" maps to `advance 14 days`; "What's the central bank doing?" maps to `economy`.
2. **Permission & epistemic gating:** Every information command filters output through `KNOWLEDGE_LAYERS.json` (`player_known_ids` and `role.clearance_level`). A citizen running `intelligence` receives public security news and rumors, not classified cables.
3. **Cheat separation:** Any command in the Cheat category requires `SETTINGS.json.cheat_mode` to be `enabled_notified` or `unrestricted` (except `cheats`, `enable cheats`, `disable cheats`).

## Time commands

| Command | Aliases | Arguments | Permission | Owning Skill | Expected Effect |
|---|---|---|---|---|---|
| `next` | `next day`, `tick`, `advance` | `[N]` (default `1`) | All | `sim-time-tick` | Advance simulation by `N` days through the 10-step tick pipeline, stopping early on interrupts. |
| `advance` | `advance N days`, `next N` | `<days>` (int >= 1) | All | `sim-time-tick` | Process `days` intervening simulation days with deterministic chunking. |
| `skip` | `skip N`, `skip N days`, `fast forward` | `<days>` (int >= 1) | All | `sim-time-tick` | Fast-process multi-day period via `tick_planner.py`, stopping on scheduled deadlines or crises. |
| `skip to` | `jump to`, `advance to` | `<YYYY-MM-DD or natural date>` | All | `sim-time-tick` | Advance chronologically to target future date (refuses past dates unless cheat `rewrite history` is active). |
| `pause` | `stop clock` | none | All | `sim-time-tick` | Set `WORLD_STATE.json.paused = true`; allows infinite in-scene dialogue and queries without advancing days. |
| `resume` | `unpause` | none | All | `sim-time-tick` | Set `WORLD_STATE.json.paused = false` and report current date and pending deadlines. |
| `slow time` | `scene mode` | none | All | `sim-time-tick` | Switch `time_speed` to `scene` (fine-grained intraday resolution). |
| `fast forward` | `weekly mode`, `monthly mode` | `[daily\|weekly\|monthly]` | All | `sim-time-tick` | Adjust default `time_speed` cadence for multi-day progression. |
| `today` | `date`, `briefing` | none | All | `sim-time-tick` | Display current date, tick counter, weather/calendar context, and today's scheduled obligations. |

## Information commands

| Command | Aliases | Arguments | Permission | Owning Skill | Expected Effect |
|---|---|---|---|---|---|
| `status` | `overview`, `dashboard` | none | All | `polis` + `sim-state-persistence` | Concise summary: date, player role/location, focus country headline metrics, active crises, next deadline. |
| `profile` | `me`, `character`, `bio` | `[character_name]` | All | `character-personal-life` | Show player sheet (`CHARACTER.md`) or publicly/personally known dossier of an NPC. |
| `world` | `global`, `geopolitics` | `[region]` | All | `world-global-affairs` | Global geopolitical snapshot, active conflicts, macro indicators, major diplomatic shifts. |
| `country` | `nation` | `[country_name_or_id]` | All | `world-global-affairs` | Country dossier: regime, leaders, stability, economy, military, relations. |
| `government` | `cabinet`, `exec` | `[country]` | All | `domestic-politics` | Head of state/government, cabinet portfolios, coalition seats, legitimacy, political capital. |
| `politics` | `parties`, `parliament` | `[country]` | All | `domestic-politics` | Parliamentary arithmetic, party factions, active legislation, approval trends. |
| `economy` | `budget`, `markets`, `finance` | `[country]` | All | `economy-finance` | GDP, growth, inflation, unemployment, interest rate, deficit, debt-to-GDP, cost-of-living pressures. |
| `military` | `forces`, `defense`, `war` | `[country\|conflict]` | Clearance-filtered | `war-military` | Force posture, readiness, defense budget, active fronts; detailed OOB requires relevant clearance or open-source estimates. |
| `media` | `news`, `headlines`, `press` | `[outlet\|topic]` | All | `media-information` | Today's competing headlines across outlets, social media narratives, and international coverage angles. |
| `polls` | `polling`, `elections` | `[country]` | All | `elections-campaigns` | Latest polling aggregates, seat projections, upcoming election calendar, campaign dynamics. |
| `diplomacy` | `foreign`, `treaties` | `[country]` | All | `diplomacy-negotiations` | Bilateral trust/hostility matrix, active negotiations, treaties, sanctions, upcoming summits. |
| `intelligence` | `intel`, `brief` | `[subject]` | Clearance-filtered | `intelligence-espionage` | Classified assessments, active investigations, source confidence (filtered strictly by player clearance). |
| `timeline` | `chronicle` | `[year\|range]` | All | `history-timeline` | Chronological feed from `timeline/CHRONICLE.md` with baseline vs divergence tags. |
| `history` | `divergence`, `archive` | `[topic]` | All | `history-timeline` | Historical background, divergence summary since `start_date`, and research source citations. |
| `events` | `crises`, `chains` | `[active\|resolved]` | Epistemic-filtered | `crisis-events` | Active domestic/international crises and developments visible to the player. |
| `relationships` | `contacts`, `allies`, `enemies` | `[character]` | All | `character-personal-life` | Player's directed relationship graph: trust, warmth, leverage, obligations, recent memory. |

## Interaction commands

| Command | Aliases | Arguments | Permission | Owning Skill | Expected Effect |
|---|---|---|---|---|---|
| `meet` | `talk to`, `see` | `<person> [topic]` | Location/access check | `character-personal-life` | Request or begin an in-person meeting; checks geography, schedule, and willingness. |
| `call` | `phone`, `ring` | `<person> [topic]` | Access check | `character-personal-life` | Initiate a phone or secure-line call with persistent NPC voice and memory. |
| `message` | `email`, `text`, `cable`, `write` | `<person> <content>` | Access check | `character-personal-life` / `diplomacy-negotiations` | Send an asynchronous message, memo, or diplomatic cable; queued for autonomous response. |
| `travel to` | `fly to`, `go to` | `<location>` | Logistics/visa check | `character-personal-life` | Schedule travel with realistic transit time, security/passport checks, and press notice if public figure. |
| `attend` | `join`, `go to event` | `<event>` | Invitation/access check | `character-personal-life` | Attend a summit, rally, debate, parliamentary sitting, hearing, or social event. |
| `announce` | `statement`, `press release`, `tweet` | `<statement>` | All | `media-information` + `domestic-politics` | Issue a public statement; outlets and public react based on player prominence and credibility. |
| `propose` | `bill`, `order`, `policy`, `negotiate` | `<action>` | Institutional validation | Owning domain engine + `law-institutions` | Submit a policy, bill, decree, treaty, or initiative through full validation and resolution. |
| `investigate` | `dig into`, `research`, `audit` | `<subject>` | Role/resource check | `intelligence-espionage` / `media-information` | Launch journalistic, parliamentary, legal, or intelligence inquiry with time lag and discovery risk. |

## Management commands

| Command | Aliases | Arguments | Permission | Owning Skill | Expected Effect |
|---|---|---|---|---|---|
| `help` | `commands`, `?` | `[category]` | All | `polis` | Print discoverable command summary relevant to player's current role. |
| `save` | `checkpoint` | `[slot_name]` | All | `sim-state-persistence` | Create an atomic named snapshot backup under `simulation/backups/` (or emit JSON block in chat-only mode). |
| `load` | `restore` | `<slot_name>` | All | `sim-state-persistence` | Restore a validated save slot and refresh `memory/SESSION_RESUME.md`. |
| `saves` | `slots`, `backups` | none | All | `sim-state-persistence` | List available save slots with dates, tick days, and character summaries. |
| `journal` | `diary`, `notes` | `[add <text>]` | All | `character-personal-life` | View or append to the player's private in-character journal. |
| `documents` | `files`, `archive` | `[filter\|open <doc>]` | Epistemic-filtered | `sim-state-persistence` | List or read in-world documents accessible to the player in `simulation/documents/`. |
| `settings` | `config`, `options` | `[key value]` | All | `sim-state-persistence` | View or update `SETTINGS.json` (verbosity, anti-slop, auto-backup, cheat mode). |
| `difficulty` | `realism` | `[story\|standard\|hard\|ironman]` | All | `sim-state-persistence` | Inspect or adjust campaign difficulty and realism parameters. |

## Cheat and sandbox commands

| Command | Aliases | Arguments | Permission | Owning Skill | Expected Effect |
|---|---|---|---|---|---|
| `cheats` | `cheat status`, `cheat log` | `[log\|help]` | All | `sim-cheats-sandbox` | Show current `cheat_mode`, available cheats, and audit log summary. |
| `enable cheats` | `cheats on` | `[notified\|unrestricted]` | All (blocked in `ironman` unless confirmed) | `sim-cheats-sandbox` | Enable cheat mode in `SETTINGS.json` and log activation. |
| `disable cheats` | `cheats off` | none | All | `sim-cheats-sandbox` | Set `cheat_mode = "disabled"` without erasing prior audit entries. |
| `set` | `edit var` | `<target_path> <value>` | Cheats enabled | `sim-cheats-sandbox` | Override a state variable with pre-value snapshot in `cheats/AUDIT_LOG.json`. |
| `give` | `add resource` | `<resource> <amount>` | Cheats enabled | `sim-cheats-sandbox` | Adjust money, political capital, budget reserves, or military equipment. |
| `trigger` | `fire event` | `<event_type_or_desc>` | Cheats enabled | `sim-cheats-sandbox` + `crisis-events` | Inject or immediately activate a custom or catalog crisis/event. |
| `spawn` | `create entity` | `<character\|org\|party> <spec>` | Cheats enabled | `sim-cheats-sandbox` + `sim-anti-slop` | Create a new character, party, or organisation on demand. |
| `teleport` | `move instantly` | `<location>` | Cheats enabled | `sim-cheats-sandbox` | Relocate player or NPC instantly, bypassing travel time and borders. |
| `god mode` | `sandbox god` | `[on\|off]` | Cheats enabled | `sim-cheats-sandbox` | Grant unrestricted approval/budget/action immunity while clearly tagging outputs `[SANDBOX]`. |
| `rewrite history` | `retcon` | `<date> <change>` | Cheats enabled + `allow_history_rewrite` | `sim-cheats-sandbox` + `history-timeline` | Append an explicit `[cheat_rewrite]` divergence entry and recalculate affected state without deleting original log lines. |
| `force outcome` | `rig` | `<vote\|election\|battle\|talk> <result>` | Cheats enabled | `sim-cheats-sandbox` | Override a contested resolution outcome and record full diff in `AUDIT_LOG.json`. |
| `undo cheat` | `revert cheat` | `<cheat_id\|last>` | Cheats enabled | `sim-cheats-sandbox` | Restore `previous_value` from `cheats/AUDIT_LOG.json` and mark the entry `reverted: true`. |

## Extending the registry

To add a command: register its canonical name, aliases, arguments, permission tier, owning skill, and expected state effect in this table, add a matching entry in `templates/simulation/COMMANDS.md`, and verify the owning skill documents its validation and error paths.
