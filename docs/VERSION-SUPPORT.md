# Version support & baselines

Last verified: 2026-12-19.

## Runtime & Specification Targets

| Component | Baseline | Notes |
|---|---|---|
| Agent Skills specification | Portable core (`name`, `description`) | Compatible with Claude Code, Codex, Cursor, Gemini CLI, Copilot, Antigravity, Kiro, Windsurf, Cline, OpenCode |
| Simulation State Schema | `v1.0.0` (`schema_version: 1`) | Forward-migratable via `sim_store.py`; never silently drop older migrations |
| Python helper scripts | Python 3.10+ (standard library only) | Zero third-party pip dependencies; runs offline |
| JSON Schema dialect | Draft 2020-12 | Reference contracts in `schemas/` |

## Research & Baseline Snapshots

| Baseline File | Reference Date | Primary Sources | Confidence |
|---|---|---|---|
| `research/baselines/uk-2026-baseline.json` | 2025-06-01 (2024 UK GE + 2025 ONS/IMF macro) | UK Parliament, Electoral Reform Society, ONS, IMF | High for 2024 seats & 2025 macro estimates |
| `research/baselines/germany-1929-baseline.json` | 1929-10-29 | Reichstag 1928 official returns, Weimar constitutional archive | High (established historical record) |
| `research/baselines/montalvo-fictional-baseline.json` | 2026-01-15 | Original grounded fictional republic baseline | N/A (fictional benchmark state) |
| `skills/runtime/sim-anti-slop/assets/*.json` | 2026-12-19 | Kobak et al. (*Science Advances*), Liang et al. (Stanford), `Wikipedia:Signs of AI writing`, Sam Paech (`slop-forensics`) | High empirical grounding |
