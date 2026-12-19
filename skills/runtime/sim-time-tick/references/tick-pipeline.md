# 10-Step Daily Tick Pipeline Reference

## Contents

- [Step-by-step execution contract](#step-by-step-execution-contract)
- [Quiet days vs eventful days](#quiet-days-vs-eventful-days)
- [Interrupt conditions during skips](#interrupt-conditions-during-skips)
- [Multi-day archive compaction](#multi-day-archive-compaction)

## Step-by-step execution contract

Every tick (or chunk during a multi-day skip) runs in strict topological order to prevent circular dependencies:

| Step | Stage | Skills Consulted (On Demand) | State Mutated |
|---|---|---|---|
| **1** | Scheduled events & deadlines | `sim-time-tick`, `history-timeline` | `WORLD_STATE.json.scheduled_deadlines`, domain files for due elections/votes/summits |
| **2** | Autonomous actor decisions | `sim-autonomous-actors` | `organisations/*.json`, `political_parties/*.json`, `events/ACTIVE_CHAINS.json` |
| **3** | Domestic developments | `domestic-politics`, `law-institutions`, `elections-campaigns`, `federal-regional-politics`, `corruption-lobbying-patronage` | `countries/*.json` (executive, legislature, regions), `documents/` |
| **4** | International developments | `world-global-affairs`, `diplomacy-negotiations`, `international-organisations`, `trade-development` | `WORLD_STATE.json.bilateral_relations`, `diplomacy/` |
| **5** | Military, economic & social updates | `war-military`, `economy-finance`, `society-public-opinion`, `tech-science-infrastructure`, `energy-climate-resources`, `crime-justice-policing`, `religion-culture-labour` | `countries/*.json` (economy, military, society), `WORLD_STATE.json.active_conflicts`, `military/`, `economy/` |
| **6** | Active crises & event chains | `crisis-events`, `intelligence-espionage` | `events/ACTIVE_CHAINS.json`, `intelligence/KNOWLEDGE_LAYERS.json` |
| **7** | Media coverage | `media-information` | `media/MEDIA_ECOSYSTEM.json` (`active_stories`, `public_narratives`) |
| **8** | Character life & relationships | `character-personal-life` | `characters/char_player.json`, `CHARACTER.md`, `relationships/GRAPH.json` |
| **9** | Continuity & Anti-Slop QA | `sim-consistency-qa`, `sim-anti-slop` | `logs/VALIDATION_LOG.md` (blocks commit on errors) |
| **10** | Atomic commit & chronicle | `sim-state-persistence`, `history-timeline` | `WORLD_STATE.json`, `.bak` snapshots, `timeline/CHRONICLE.md`, `memory/SESSION_RESUME.md` |

## Quiet days vs eventful days

Real politics has slow Tuesdays. Do **not** manufacture a crisis, coup, scandal, or diplomatic rupture every day:
- On a routine day with no due deadline, no escalating chain, and no major player action, update incremental drift (polling noise, parliamentary committee progress, routine press cycle, personal schedule) and deliver a brisk 4–8 line daily digest.
- Reserve major stochastic crises (`crisis-events`) for causally justified vulnerability windows or genuinely low-frequency tail events.

## Interrupt conditions during skips

When running `advance N days`, `skip N`, or `skip to [date]`, pause the skip on the exact date any of these occurs:
1. Any `scheduled_deadlines[]` item with `interrupt_skip: true` (election day, key vote, court judgment, summit start).
2. Any active crisis chain escalating to `severity >= 3` affecting the player's country or portfolio.
3. Direct player summons (cabinet emergency, arrest warrant, assassination attempt, urgent personal/family crisis, whistleblower leak arriving at a journalist's desk).
4. War declaration, coup attempt, or sovereign default affecting the focus country or an ally.

## Multi-day archive compaction

When advancing more than 7 days in one turn:
- Never create 30 separate daily markdown files in `timeline/`.
- Append one structured date-range block (e.g., `### 2026-02-01 to 2026-02-28`) to `timeline/CHRONICLE.md` listing only material events with their exact dates, `[divergent_sim]` tags, and `event_id` references.
- Preserve full granularity in JSON state files (`ACTIVE_CHAINS.json`, `MEDIA_ECOSYSTEM.json`, `countries/*.json`).
