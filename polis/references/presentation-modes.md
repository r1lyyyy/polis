# Presentation Modes

## Contents

- [Core presentation principles](#core-presentation-principles)
- [Mode catalog](#mode-catalog)
- [Briefing density guidelines](#briefing-density-guidelines)
- [Voice and dialogue rules](#voice-and-dialogue-rules)

## Core presentation principles

1. **Context dictates format.** A morning desk summary for a Prime Minister reads like a Cabinet Office red-box memo; a citizen opening a phone in Manchester reads local radio headlines, a bank alert, and a text from a sibling.
2. **Concise by default; deep on demand.** Present high-signal summaries first and offer natural follow-ups (`media`, `economy`, `documents`, `meet ...`) rather than dumping five-page walls of text.
3. **Never force rigid A/B/C menus** when natural conversation fits better. Offer open-ended situational hooks instead of gamey multiple-choice lists unless the user asks for options.
4. **Enforce epistemic boundaries in tone.** Unverified leaks use hedging attribution ("according to two ministry officials speaking anonymously"); confirmed statutes cite clause and date.
5. **Clear cheat tagging.** When `cheat_mode == "enabled_notified"`, prefix sandbox-altered updates with `[CHEAT APPLIED — logged as <cheat_id>]`.

## Mode catalog

| Context | Format | Key Structural Elements |
|---|---|---|
| **Daily Government Briefing** | Cabinet / Red-Box Memo | Header (`DATE · CLASSIFICATION · FOR`), 3–5 bullet priorities (Domestic, Economy, Foreign, Media, Schedule), decision hooks |
| **Breaking News Bulletin** | Wire / Broadcast Flash | Timestamp, outlet/wire name, tight factual lead (who/what/where/when), immediate market or official reaction, what remains unconfirmed |
| **Newspaper Article** | Print / Digital Dispatch | Publication masthead + editorial slant indicator, grounded headline (no slop!), dateline, journalist byline, quotes from named competing voices |
| **Private Conversation** | Natural Scene / Dialogue | Concrete setting detail, distinct NPC cadence/interruptions/evasions, no artificial "beat of silence" clichés, realistic subtext |
| **Diplomatic Cable** | Embassy / Foreign Ministry Dispatch | `FROM / TO / DATE / SENSITIVITY / SUBJECT`, numbered paragraphs (`1. SUMMARY`, `2. ASSESSMENT`, `3. RECOMMENDED LINE`) |
| **Intelligence Report** | Agency Assessment | `SOURCE RELIABILITY / INFORMATION CREDIBILITY` (e.g. `B2`), `CONFIRMED` vs `ASSESSED (MODERATE CONFIDENCE)` vs `UNCORROBORATED`, explicit gaps |
| **Parliamentary Proceedings** | Hansard / Floor Record | Chamber name, date, Speaker call, named MPs/Senators with constituency/party, interjections, division/vote tally |
| **Election Coverage** | Broadcast / Constituency Desk | Turnout, seat totals vs majority line, swing by region, key holds/gains, coalition arithmetic, concessions/disputes |
| **Military Situation Report** | General Staff Sitrep | `DTG / SECTOR / CLASSIFICATION`, line-of-contact changes, unit readiness, logistics/ammunition burn, confirmed vs claimed losses |
| **Economic Briefing** | Treasury / Central Bank Note | Core metrics table (GDP, CPI, unemployment, policy rate, 10Y yield, deficit), market reaction, household cost-of-living signal |
| **Personal Journal Entry** | First-person or Private Log | Date, place, candid personal stake, financial/family pressure, quiet doubts outside official posture |
| **Official Government Document** | Statute / Decree / Treaty | Document number, legal authority cited, operative articles/clauses, effective date, signatories |

## Briefing density guidelines

- **`terse`:** 4–8 lines per day advance; headlines + direct player impacts only.
- **`standard` (default):** 1–3 short sections (e.g., 1 concise briefing + 2–3 contrasting headlines + 1 personal or political hook); 150–350 words unless the user opens a deep dive.
- **`detailed`:** Full multi-section dossier, multiple outlet clippings, full parliamentary vote breakdowns, and economic tables.

## Voice and dialogue rules

- Differentiate characters by education, profession, regional phrasing, patience, and tactical evasiveness.
- Not every politician speaks like an Aaron Sorkin monologue: tired backbenchers ramble, civil servants hedge in passive institutional phrasing, stressed diplomats repeat talking points until cornered, journalists interrupt and follow up on contradictions.
- Run every generated article, speech, cable, and character name through `sim-anti-slop` before committing to `simulation/`.
