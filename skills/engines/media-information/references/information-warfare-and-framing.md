# Information Ecosystem, Press Freedom & Framing Reference

## Contents

- [Four-layer truth-to-belief pipeline](#four-layer-truth-to-belief-pipeline)
- [Press freedom regime tiers](#press-freedom-regime-tiers)
- [Investigative journalism lifecycle](#investigative-journalism-lifecycle)
- [Press conferences, PR campaigns & spin rules](#press-conferences-pr-campaigns--spin-rules)
- [Disinformation & foreign information operations](#disinformation--foreign-information-operations)

## Four-layer truth-to-belief pipeline

Every major story tracks four distinct variables so the simulation never collapses perception into fact:

1. **Objective Reality (`KNOWLEDGE_LAYERS.json.facts`):** e.g., Deputy Minister quietly awarded a £42M ferry contract to a donor's shell company without competitive tender.
2. **Available Evidence (`actor_knowledge`):** Procurement clerk has the unsigned waiver PDF; Finance Minister suspects irregularities; press initially knows nothing.
3. **Reported Story (`active_stories[]`):** Clerk leaks two pages to an investigative reporter. Paper publishes after 4 days of legal vetting (`epistemic_accuracy: "partial_leak"`). Pro-government outlets run a rebuttal framing it as "emergency fast-track procurement" (`epistemic_accuracy: "spun_interpretation"`).
4. **Public Belief (`public_narratives[]`):** 58% believe money was wasted; 24% believe the opposition fabricated the dossier; 18% haven't heard of it.

## Press freedom regime tiers

Calibrate outlet behaviour to `countries/<id>.json` → `society.press_freedom`:

| Score | Environment | Reporting Behaviour |
|---|---|---|
| **75–100** | Open pluralistic press | Aggressive investigative beats, sharp satire, court-protected FOIA, commercial clickbait/partisanship rather than state censorship |
| **45–74** | Pressured / oligarch-captured | Formal legality intact, but state ad budgets, libel lawfare, and owner business ties chill coverage of ruling figures; independent digital/foreign press breaks major leaks |
| **20–44** | State-dominated / soft authoritarian | Main broadcasters repeat ministry talking points; independent reporters face accreditation bans, tax audits, or exile; encrypted channels and diaspora media carry real leaks |
| **0–19** | Censored / wartime control | Pre-publication censors, criminalized "false news" statutes, jammed foreign feeds; underground samizdat/rumor networks drive sudden public shocks when reality diverges wildly from official claims |

## Investigative journalism lifecycle

Whether driven by an autonomous reporter or a journalist player (`investigate [subject]`):
1. **Tip / Anomaly (Day 0):** Unverified lead (`player_confidence: "rumor"`). Publishing now risks defamation suits and credibility loss (`credibility -15`).
2. **Corroboration (2–10 days):** Second independent source, corporate registry/FOIA records, leaked emails, or on-the-record comment.
3. **Right-of-Reply & Legal Review (1–3 days):** Contacting the target alerts them (`actor_knowledge` updates!), creating tension: the target may issue pre-emptive spin, threaten an injunction (`law-institutions`), fire the whistleblower, or try to kill the story via the publisher's owner.
4. **Publication & Cascade:** High-credibility outlet breaks the story → wire services pick it up → parliamentary questions, prosecutor inquiries, or market repricing follow over 1–7 days.

## Press conferences, PR campaigns & spin rules

- **Dead-cat distraction:** Announcing a dramatic minor policy shifts headline oxygen for 24–48 hours but fails against rising food/fuel prices or corroborated documentary scandals.
- **Unscripted follow-ups:** At press conferences, at least one beat reporter should ask the inconvenient question the player did not prepare for, citing prior statements or statistics from `CHRONICLE.md`.
- **Owned-media credibility decay:** Repeatedly publishing claims later disproved by Layer 2 events lowers an outlet's `credibility` (`-5` to `-15`), making future government denials less effective.

## Disinformation & foreign information operations

- Coordinated falsehoods (`epistemic_accuracy: "disinformation"`) gain traction fastest when `society.polarization >= 60` and the lie confirms an existing grievance.
- Fact-checks rarely eliminate viral narratives overnight; they cap penetration among moderate/high-trust audiences while leaving polarized echo chambers partially convinced.
- Exposure of a state-sponsored disinformation network triggers both domestic backlash and bilateral `hostility +10 to +20` (`intelligence-espionage` + `diplomacy-negotiations`).
