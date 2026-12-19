# Polis Development Roadmap

## Phase 1 — Core Persistent Ecosystem (Current Release · v1.0)
- [x] Master simulation router, exhaustive routing table, natural-language command registry, and 12 context presentation modes.
- [x] 8 core runtime skills (`sim-session-setup`, `sim-time-tick`, `sim-state-persistence`, `sim-autonomous-actors`, `sim-consistency-qa`, `sim-anti-slop`, `sim-cheats-sandbox`, `sim-research-grounding`).
- [x] All 15 core simulation engines (`world-global-affairs` through `history-timeline`).
- [x] 6 researched expansion engines closing major genre gaps (`corruption-lobbying-patronage`, `federal-regional-politics`, `energy-climate-resources`, `crime-justice-policing`, `religion-culture-labour`, `international-organisations`).
- [x] Deterministic Python 3.10+ stdlib helpers (`sim_store.py`, `tick_planner.py`, `check_sim_state.py`, `check_slop.py`, `cheat_audit.py`, `seat_allocator.py`, `fiscal_check.py`, `sim_cli.py`).
- [x] Research-backed editable Anti-AI-Slop databases (`banned-names.json`, `banned-phrases.json`) with empirical sources and historical exceptions.
- [x] 10 runnable regression scenarios, strict skill validator, offline trigger-eval suite, and unittest test suite.

## Phase 2 — Deeper Quantitative Simulation & Regional Baseline Packs (v1.1)
- Expand `research/baselines/` to 25+ verified contemporary and historical starting packs (US, France, Japan, Brazil, India, Poland, Nigeria, Australia, Cold War 1962, Post-Soviet 1992, 1848 Revolutions).
- Add a deterministic `scripts/trade_gravity.py` bilateral trade/sanctions shock estimator inside `trade-development`.
- Add a deterministic `scripts/force_correlation.py` logistics, attrition, and air-defense readiness calculator inside `war-military`.
- Add multilingual Anti-AI-Slop packs (Spanish, French, German, Arabic, Japanese, Chinese naming and journalism cliché lists) to keep non-Anglophone campaigns equally natural.

## Phase 3 — Live Multi-Agent & Interactive Companion Interfaces (v1.2)
- Optional local web dashboard reading `simulation/WORLD_STATE.json`, `media/MEDIA_ECOSYSTEM.json`, and `timeline/CHRONICLE.md` (strictly read-only viewer respecting Layer 5 player knowledge).
- Multi-player hotseat / asynchronous campaign mode where two human players hold distinct offices (e.g., President and Investigative Journalist, or rival Foreign Ministers) sharing one Layer 1 state with separate Layer 5 views.
- Expanded external-judge trigger-eval benchmark scores published under `evals/RESULTS.md`.

## Phase 4 — Long-Horizon Era Transitions & Modding API (v2.0)
- Decade-scale demographic cohort aging and structural economic transformation helpers for 10+ year campaigns (`sim-time-tick` + `society-public-opinion`).
- Community scenario pack validator so third-party creators can publish verified historical or fictional starting worlds compatible with `check_sim_state.py`.
