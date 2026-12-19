# Chronicle Discipline, Classification & Divergence Reference

## Contents

- [Canonical chronicle format and JSON mirror](#canonical-chronicle-format-and-json-mirror)
- [Four-classification taxonomy rules](#four-classification-taxonomy-rules)
- [Anti-railroading and causal inheritance](#anti-railroading-and-causal-inheritance)
- [Divergence hygiene and eliminating phantom history](#divergence-hygiene-and-eliminating-phantom-history)
- [Handling cheats, rollbacks, and multi-day skips](#handling-cheats-rollbacks-and-multi-day-skips)

## Canonical chronicle format and JSON mirror

Every line appended under `## Entries` in `simulation/timeline/CHRONICLE.md` uses one consistent, grep-friendly pipe format:

```markdown
- `YYYY-MM-DD` | `[classification]` | `ref_id` (cause: `parent_id_or_baseline`) | Publicly observable one- to two-sentence historical record.
```

Examples:
```markdown
- `1974-02-28` | `[historical_baseline]` | `src_uk_1974_ge` (cause: `baseline`) | UK general election returns a hung parliament with Labour on 301 seats and Conservatives on 297.
- `1974-03-19` | `[divergent_sim]` | `ev_014` (cause: `ev_009`) | Minority government secures Liberal abstention pact on emergency energy bill after pledging electoral-reform commission.
- `2029-11-04` | `[future_projection]` | `src_proj_2029` (cause: `baseline`) | Projected baseline: European grid interconnect pact enters force prior to campaign start_date.
- `1974-04-02` | `[cheat_rewrite]` | `cheat_002` (supersedes: `ev_014`) | Sandbox rewrite: Liberal abstention pact annulled and snap election called for May.
```

Mirror major branch points (not minor routine announcements) into `WORLD_STATE.json.divergence_log`:

```json
{
  "date": "1974-03-19",
  "summary": "Minority government signs formal confidence-and-reform pact with Liberals, averting an autumn 1974 snap election.",
  "classification": "divergent_sim",
  "caused_by_event_id": "ev_014"
}
```

## Four-classification taxonomy rules

Never blur the boundary between reality, projection, simulation, and sandbox intervention:

| Classification | Valid Date Window | Source Authority | Epistemic Rule |
|---|---|---|---|
| `historical_baseline` | `date <= start_date` AND verified prior to host present | `research/SOURCES.json` (`sim-research-grounding`) | Real-world historical truth; never invent or embellish |
| `future_projection` | Between host present and `start_date` (future campaigns only) | `research/SOURCES.json` (`confidence: "projection"`) | Explicitly marked speculative pre-start backdrop |
| `divergent_sim` | `date > start_date` (or Day 0 player/actor moves on `start_date`) | `events/ACTIVE_CHAINS.json` & domain engines | Emergent simulation truth; never claimed as real history |
| `cheat_rewrite` | Any date targeted by an enabled sandbox command | `cheats/AUDIT_LOG.json` (`sim-cheats-sandbox`) | Always preserves audit trail and `cheat_id`; never disguised as organic causality |

## Anti-railroading and causal inheritance

When running a historical campaign (e.g., 1929 Germany, 1962 Cuba, 1979 UK, 1991 USSR), separate **structural inertia** from **scripted destiny**:

### What DOES carry forward past `start_date` (until altered)
- **Hard calendar commitments already enacted before `start_date`:** Statutory election windows, treaty expiration dates, scheduled bond redemptions, fixed parliamentary openings.
- **Physical & demographic momentum:** Existing harvests already planted, age cohorts already born, industrial capacity already built, seasonal weather cycles, geological baseline risk.
- **Pre-existing actor agendas already active on `start_date`:** A cabinet faction, foreign power, or union already preparing a move keeps pursuing it—*unless* new simulation facts change its incentives or remove its leaders.

### What does NOT carry forward automatically
- **Contingent human choices from our real history:** Assassinations, surprise invasions, failed putsches, sudden resignations, or narrow vote upsets must be earned by live actors, security conditions, and engine resolution.
- **Exact real-world dates of market crashes or rebellions:** Underlying fiscal or credit fragility exists on `start_date`, so a crisis remains probable—but *when*, *where*, and *how severely* it breaks depends on policy responses and shocks inside the simulation.
- **Post-`start_date` inventions or real-world celebrities/politicians rising on autopilot:** Characters advance only through simulated career paths (`character-personal-life`, `domestic-politics`).

## Divergence hygiene and eliminating phantom history

Once `divergence_log` accumulates Tier 2 or Tier 3 branch points, enforce three hygiene checks on every engine and narrator pass:

1. **No phantom OTL events:** Never refer in speeches, media stories, or diplomatic cables to a real-world post-`start_date` war, crash, scandal, or treaty that was averted or never triggered in `CHRONICLE.md`.
2. **Consistent counterfactual ripple:** If a major historical crisis did not occur, downstream real-world reactions to it (emergency legislation, successor coalitions, military buildups, refugee waves) also do not exist unless triggered by a different in-sim cause.
3. **Character & officeholder continuity:** Always read live officeholders from `countries/<id>.json` and `characters/*.json` rather than memory of who won the real-world election two years after `start_date`.

## Handling cheats, rollbacks, and multi-day skips

- **Sandbox `rewrite history`:**
  1. Confirm `SETTINGS.json.cheat_mode` allows cheats and `sim-cheats-sandbox` logged a `cheat_id` in `cheats/AUDIT_LOG.json`.
  2. Append a `[cheat_rewrite]` entry to `CHRONICLE.md` and `WORLD_STATE.json.divergence_log` specifying which prior event(s) or baseline facts were altered.
  3. Trigger `sim-consistency-qa` to reconcile any orphaned appointments, treaties, or alive/deceased states created by the rewrite.
- **Rollback (`undo cheat [id]`):** Append a second `[cheat_rewrite]` line documenting reversion of `cheat_id`—never silently wipe the audit trail.
- **Multi-day skips (`advance 7 days`, `skip 30`, `skip to [date]`):**
  - Never collapse 30 eventful days into vague filler like `"a quiet month passed"` if elections, bills, rate hikes, or skirmishes actually resolved.
  - Append one dated `CHRONICLE.md` line per major milestone on the exact ISO date it resolved during chunked ticks, preserving exact chronological order.
  - If a period truly had zero major public events (quiet summer recess), record nothing—silence in `CHRONICLE.md` is better than manufactured drama.
