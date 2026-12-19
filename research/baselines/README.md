# Verified Country & Historical Baselines (`research/baselines/`)

Ready-to-load baseline country snapshots with explicit reference dates, authoritative sources, and confidence grades. Campaigns starting in other countries or eras follow `skills/runtime/sim-research-grounding/SKILL.md` to build an equivalent snapshot.

| File | Country / Scenario | Snapshot Date | Confidence | Primary Sources |
|---|---|---|---|---|
| [`uk-2026-baseline.json`](uk-2026-baseline.json) | United Kingdom (contemporary parliamentary democracy) | 2025-06-01 | `high` | UK Parliament 2024 GE returns, ONS (2025), IMF WEO (2025) |
| [`germany-1929-baseline.json`](germany-1929-baseline.json) | Weimar Republic / Germany (historical alternate-history anchor) | 1929-10-29 | `high` | May 1928 Reichstag official returns, Weimar constitutional record |
| [`montalvo-fictional-baseline.json`](montalvo-fictional-baseline.json) | Republic of Montalvo (grounded fictional semi-presidential republic) | 2026-01-15 | `fictional` | Original Polis benchmark republic (zero banned/slop names) |
