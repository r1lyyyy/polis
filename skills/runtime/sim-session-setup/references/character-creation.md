# Character Creation & Starting Position Reference

## Contents

- [Starting position matrix](#starting-position-matrix)
- [Difficulty and realism presets](#difficulty-and-realism-presets)
- [Era-appropriate technology and media check](#era-appropriate-technology-and-media-check)
- [Minimum Day 1 world seed checklist](#minimum-day-1-world-seed-checklist)

## Starting position matrix

Use this matrix to calibrate realistic authority, initial access, and Day 1 constraints. Do not grant an ordinary citizen cabinet powers or grant a monarch unilateral parliamentary authority where a constitution forbids it.

| Role Category | Institutional Leverage | Typical Clearance | Realistic First-Month Moves |
|---|---|---|---|
| `citizen` | Ballot, petitions, local organizing, workplace/union action | `public` | Join party/union, attend town halls, start civic campaign, run for local office |
| `journalist` | Publication reach, source cultivation, FOIA/public records | `public` | File records requests, interview whistleblowers, pitch investigative series |
| `activist` | Mobilization, protests, NGO coalitions, media framing | `public` | Organize demonstrations, lobby MPs, build strike/boycott solidarity |
| `businessperson` | Capital, employment leverage, trade associations, lobbying | `public` / `party_internal` | Fund campaigns, negotiate procurement/subsidies, lobby regulators |
| `party_member` | Branch votes, candidate selection, canvassing | `party_internal` | Seek nomination, build faction network, draft conference motions |
| `politician` | Legislative speeches, committee oversight, floor votes | `party_internal` / `departmental` | Introduce bills, question ministers, form cross-party caucuses |
| `diplomat` | Embassy cables, treaty drafting, bilateral channels | `departmental` | Draft démarches, host quiet talks, brief foreign ministry |
| `military_officer` | Unit command, readiness reporting, operational advice | `departmental` / `cabinet` | Submit assessments, execute deployments, defend or challenge doctrine |
| `civil_servant` | Regulatory drafting, policy implementation, institutional memory | `departmental` | Write ministerial options papers, enforce or slow-walk directives |
| `judge` | Statutory/constitutional rulings, injunctions, warrants | `departmental` | Rule on executive legality, preside over high-profile trials |
| `monarch` | Constitutional reserve powers (or direct rule in absolute monarchies) | `cabinet` / `top_secret` | Audience with PM, assent/reserve decisions, public diplomacy |
| `head_of_government` | Cabinet appointment, budget tabling, policy agenda, crisis response | `top_secret` | Reshuffle cabinet, whip bills, conduct summits, respond to shocks |
| `head_of_state` | Constitutional representation, commander-in-chief/executive powers (varies by regime) | `top_secret` | Sign/veto bills, appoint envoys, manage foreign/security crises |

## Difficulty and realism presets

- **Difficulty:**
  - `story`: Forgiving coalition arithmetic, lower crisis cascade severity, generous political recovery windows.
  - `standard`: Realistic institutional friction, balanced electoral and economic volatility.
  - `hard`: Tighter fiscal margins, sharper opposition opportunism, unforgiving media scrutiny, higher scandal discovery risk.
  - `ironman`: Hard rules plus cheats locked out unless explicitly unlocked with permanent audit banner.
- **Realism Mode:**
  - `strict_historical`: Prior history strictly verified; institutional, military, and macroeconomic inertia closely mirrors real political science.
  - `grounded_realistic` (default): Factual baseline with plausible emergent divergence and responsive pacing.
  - `dramatic_accelerated`: Faster crisis tempo and shorter legislative cycles while keeping causality coherent.
  - `sandbox`: Open experimentation; pairs naturally with `sim-cheats-sandbox`.

## Era-appropriate technology and media check

Before generating Day 1 outlets and communication channels, anchor them to `start_date`:

- **Pre-1920:** Print newspapers, telegraphs, diplomatic pouches, parliamentary pamphlets, rallies; no broadcast radio networks or internet.
- **1920–1949:** Print dailies, party press, radio broadcasts, newsreels, telephone lines; no television dominance or social media.
- **1950–1994:** Print, terrestrial TV networks, radio, wire services, fax/telex (late era); no algorithmic social media platforms.
- **1995–2006:** Early web portals, 24-hour cable news, email leaks, nascent blogs.
- **2007–present:** Full multi-platform ecosystem (legacy press, broadcast, independent digital newsletters, algorithmic social platforms, encrypted messaging).
- **Future scenarios:** Explicitly declare technological/media assumptions in `research/SOURCES.json`.

## Minimum Day 1 world seed checklist

1. `WORLD_STATE.json`: focus country + at least 3–5 regionally relevant partner/rival nations, bilateral relations, global indicators, and 2–4 upcoming scheduled deadlines (budget vote, election, summit, central bank decision).
2. `countries/<focus>.json`: verified regime type, executive, cabinet, legislature seat counts summing to `total_seats`, economy, military, society, and sub-national regions.
3. `characters/`: player dossier + 3–6 key recurring NPCs (head of government/state, key rival, boss/editor/ally, family or personal contact) with distinct voice profiles.
4. `media/MEDIA_ECOSYSTEM.json`: 3–5 contrasting outlets with real ownership and editorial stances + era-appropriate platforms.
5. `intelligence/KNOWLEDGE_LAYERS.json`: at least 2 public baseline facts and 1–2 private/hidden actor facts the player does not automatically know on Day 1.
