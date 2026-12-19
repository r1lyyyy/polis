---
name: history-timeline
description: >
  Maintains the append-only chronological chronicle (timeline/CHRONICLE.md) and divergence
  ledger (WORLD_STATE.json.divergence_log), tracks the boundary between factual real-world
  history prior to start_date and emergent alternate-history divergence thereafter, enforces
  anti-railroading causality so future events arise from simulation state rather than real-world
  hindsight, and classifies historical_baseline, divergent_sim, future_projection, and
  cheat_rewrite records. Use for "timeline", "history", and Steps 1 and 10 of daily ticks.
  Not for pre-campaign baseline sourcing (sim-research-grounding), tick scheduling
  (sim-time-tick), active crisis progression (crisis-events), or cheat execution
  (sim-cheats-sandbox).
---

# History & Timeline Engine

Protects chronological integrity and causal honesty across the entire campaign. Records what actually happened in an append-only public chronicle, draws a hard boundary between verified pre-`start_date` history and emergent post-`start_date` alternate history, and prevents real-world hindsight from railroading the future.

## When to use

- Running `timeline` or `history` (including filtered queries like `history divergence`, `timeline 1930`, or `history [country]`).
- Step 1 of every daily tick (`sim-time-tick`): verifying historical context and ensuring scheduled events reflect live causal preconditions rather than blind real-world scripts.
- Step 10 of every daily tick (`sim-time-tick`): appending significant realized events to `simulation/timeline/CHRONICLE.md` and recording major branch points in `WORLD_STATE.json.divergence_log`.
- Auditing whether a proposed event in a historical or near-future campaign is causally earned versus illicitly imported from real-world post-`start_date` history.

**When not to use:** Gathering verified pre-`start_date` country baselines and citations (`sim-research-grounding`), planning daily or multi-day tick chunks (`sim-time-tick`), resolving active multi-day disaster/scandal stages (`crisis-events`), or executing and rolling back sandbox cheats (`sim-cheats-sandbox`).

## State ownership

- **Reads:** `simulation/WORLD_STATE.json` (`start_date`, `current_date`, `scenario_type`, `divergence_log`, `scheduled_deadlines`, `active_conflicts`), `simulation/events/ACTIVE_CHAINS.json`, `simulation/research/SOURCES.json`, `simulation/cheats/AUDIT_LOG.json`, `simulation/intelligence/KNOWLEDGE_LAYERS.json`, `simulation/documents/*`.
- **Writes:** `simulation/timeline/CHRONICLE.md` (append-only chronological record), `WORLD_STATE.json.divergence_log` (major branch points and classification entries).
- **Epistemic layer:** `timeline/CHRONICLE.md` records **Layer 2** publicly known history (never leaking Layer 1/3 covert operations to player-facing `timeline` queries until declassified, exposed, or officially confirmed). Internal `caused_by_event_id` links bridge quietly to Layer 1 records in `ACTIVE_CHAINS.json`.

## Workflow

1. **Enforce the `start_date` causal firewall (Step 1 check).** Whenever `current_date > start_date`, treat real-world history *after* `start_date` as non-canonical. Before letting any real-world historical event occur, verify that its concrete in-simulation preconditions still hold (see [`references/chronicle-and-divergence.md`](references/chronicle-and-divergence.md)).
2. **Classify every chronicle and divergence entry.** Tag every entry with **exactly one** schema-valid classification from `schemas/world_state.schema.json`:
   - `[historical_baseline]` — verified real-world fact on or before `start_date` (anchored in `research/SOURCES.json`).
   - `[divergent_sim]` — emergent event occurring after `start_date` through player actions, autonomous actors, or domain-engine causality.
   - `[future_projection]` — explicitly extrapolated backdrop between the host's real-world present and a future campaign `start_date`.
   - `[cheat_rewrite]` — explicit player sandbox intervention (`rewrite history`, `force outcome`, `set`, `trigger`) backed by a `cheat_id` in `cheats/AUDIT_LOG.json`.
3. **Append, never silently overwrite (Step 10 commit).** Add new entries strictly in chronological order at the end of `simulation/timeline/CHRONICLE.md`. Do not write noise on quiet days; log enacted laws, leadership changes, elections, treaties, wars, crises, major economic/tech/social turning points, and significant player milestones.
4. **Log structural branch points in `WORLD_STATE.json.divergence_log`.** Whenever simulated events materially depart from historical baselines or baseline projections (a failed treaty, survived cabinet, early war, averted crash, unexpected election winner), append a concise dated entry with `classification` and `caused_by_event_id`.
5. **Filter `timeline` and `history` presentation.** On player query, render entries through Layer 2 + Layer 5 (`player_known_ids`). Keep hidden Layer 3 covert causes unexposed unless already revealed; clearly mark `[cheat_rewrite]` and `[future_projection]` tags when displaying full campaign history unless the user explicitly requested pure in-character immersion.

## Patterns

### Anti-railroading test (three-question gate)

Before allowing any real-world post-`start_date` event to fire in a historical campaign, test all three questions:

1. **Were the physical or institutional forces already in motion on `start_date`?** (e.g., an already-signed treaty expiry, a scheduled statutory election, seasonal monsoon, demographic cohort, or sovereign debt maturity already on the books.)
2. **Have player or autonomous-actor actions altered those preconditions?** If a cabinet avoided the austerity bill, fired the general, or won the coalition vote, the real-world consequence tied to the old condition **does not happen**.
3. **Would an informed observer living strictly inside the current `WORLD_STATE.json` expect this to happen without knowing our real-world future?** If the answer is no, do **not** trigger it.

### Append-only correction & cheat-rewrite syntax

Never delete or silently edit past entries in `CHRONICLE.md`. When `sim-cheats-sandbox` executes `rewrite history` or rolls back a cheat, append a superseding line:

```markdown
- `1931-05-14` | `[divergent_sim]` | `ev_088` (cause: `ev_079`) | Austrian Creditanstalt recapitalization pact signed after emergency Paris–London credit line averts bank run.
- `1931-05-18` | `[cheat_rewrite]` | `cheat_004` (supersedes: `ev_088`) | Sandbox rewrite: emergency credit line revoked; bank insolvency reinstated per player command.
```

### Divergence magnitude tiers

Track drift explicitly in `divergence_log` so domain engines stay free of anachronisms (full hygiene rubric in [`references/chronicle-and-divergence.md`](references/chronicle-and-divergence.md)):
- **Tier 1 (Local/Tactical):** Different vote margins, minor ministers, or bill amendments; broader international baseline mostly intact.
- **Tier 2 (Policy/Institutional):** Major laws repealed/enacted, avoided crashes, altered alliances, or snap elections changing government leadership.
- **Tier 3 (Structural/Geopolitical):** Wars prevented or started early, regime collapses, borders redrawn, or superpowers realigned—real-world post-`start_date` trajectories are completely superseded.

### Epistemic filtering for `timeline` and `history` queries

| Underlying Record | Written to `CHRONICLE.md`? | Shown to Player on `timeline` / `history`? |
|---|---|---|
| Verified pre-`start_date` history | Yes (`[historical_baseline]`) | Yes |
| Public post-`start_date` event (law, war, treaty, election) | Yes (`[divergent_sim]`) | Yes |
| Covert op with observable public effect (e.g., unexplained leak or resignation) | Public symptom only (`[divergent_sim]`, cause unattributed) | Public symptom only; true cause hidden unless in `player_known_ids` |
| Purely secret Layer 3 plan or unexposed espionage | No (kept in `KNOWLEDGE_LAYERS.json` & `ACTIVE_CHAINS.json`) | Never until declassified, leaked, or briefed |
| Future-scenario extrapolated pre-start backdrop | Yes (`[future_projection]`) | Yes, clearly marked as projected backdrop |
| Sandbox intervention or rollback | Yes (`[cheat_rewrite]` + `cheat_id`) | Yes, clearly separated from organic causality |

## Check it

1. Run `python3 skills/runtime/sim-consistency-qa/scripts/check_sim_state.py simulation --strict` after every Step 10 commit to verify every `divergence_log` entry has `date <= current_date` and all `caused_by_event_id` references resolve cleanly.
2. Verify every entry in `timeline/CHRONICLE.md` carries one of the four valid bracketed tags (`[historical_baseline]`, `[divergent_sim]`, `[future_projection]`, `[cheat_rewrite]`) and maintains non-decreasing ISO dates (`YYYY-MM-DD`).
3. Confirm no `[historical_baseline]` tag is attached to an event dated strictly after `start_date`, and no `[cheat_rewrite]` entry exists without a matching `cheat_id` in `cheats/AUDIT_LOG.json`.
4. Confirm no unrevealed Layer 3 covert plot details leaked into Layer 2 `CHRONICLE.md` prose.

## Gotchas

- **Historical railroading** → forcing the 1929 crash, a 1962 crisis, or a real-world election upset on its exact real date even though prior simulation decisions eliminated its cause; always run the three-question anti-railroading gate.
- **Phantom OTL (our-timeline) references** → having NPCs or newspapers casually mention a treaty, war, or leader from real history that *never happened* after campaign divergence; always consult `CHRONICLE.md` and `divergence_log` before citing recent history.
- **Silently editing past chronicle lines** → destroys auditability and breaks `cheat_rewrite` transparency; always append a superseding record rather than erasing history.
- **Tag confusion on future campaigns** → marking speculative 2028–2032 backdrop in a 2032 scenario as `[historical_baseline]` instead of `[future_projection]` blurs verified fact and projection; reserve `[historical_baseline]` strictly for verified real history.
- **Spoiling covert operations in `CHRONICLE.md`** → writing `"MI6 secretly bribed Senator X"` into the public chronicle violates Layer 2/3 separation; record only the observable public event (`"Senator X abruptly reversed vote"`) while keeping the secret cause inside `KNOWLEDGE_LAYERS.json` and `ACTIVE_CHAINS.json`.

## Resources

- Read [`references/chronicle-and-divergence.md`](references/chronicle-and-divergence.md) for canonical chronicle line formats, the four-classification matrix, anti-railroading causal inheritance rules, divergence hygiene, and multi-day skip summarization.

## Related skills

- `sim-research-grounding`: populates pre-`start_date` `[historical_baseline]` facts and `research/SOURCES.json`.
- `sim-time-tick`: invokes `history-timeline` in Step 1 (context) and Step 10 (chronicle commit).
- `crisis-events`: supplies `ACTIVE_CHAINS.json` event IDs and causal links summarized in the chronicle.
- `sim-cheats-sandbox`: logs `cheat_id` mutations and `rewrite history` rollbacks mirrored as `[cheat_rewrite]`.
- `sim-state-persistence`: commits `WORLD_STATE.json` and `CHRONICLE.md` atomically and refreshes `SESSION_RESUME.md`.
- `sim-consistency-qa`: enforces chronological ordering and `divergence_log` date invariants.

## Version notes

Last verified 2026-12-19.

- Targets `schemas/world_state.schema.json` (`divergence_log`), `schemas/event_chain.schema.json`, and `templates/simulation/timeline/CHRONICLE.md` (`v1`).
