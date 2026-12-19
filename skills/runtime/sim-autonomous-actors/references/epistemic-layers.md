# Autonomous Actor Archetypes & Epistemic Transition Rules

## Contents

- [Core persistent actor roster](#core-persistent-actor-roster)
- [How facts cross epistemic layers](#how-facts-cross-epistemic-layers)
- [Actor decision rubric](#actor-decision-rubric)
- [Subagent isolation brief template](#subagent-isolation-brief-template)

## Core persistent actor roster

Every campaign should maintain persistent JSON dossiers (`organisations/` and `political_parties/`) for at least the key autonomous categories active in the focus country and its neighbourhood:

1. **Country leadership & core ministries** (Treasury/Finance, Foreign Affairs, Interior/Home, Defense) — each protects budget share, statutory turf, and institutional credibility.
2. **Political parties & internal factions** — governing coalition partners, main opposition, insurgent/populist parties, and backbench caucuses seeking leverage or leadership challenges.
3. **Foreign governments** — neighbours, regional powers, treaty allies, and rivals acting on border security, trade balances, and domestic politics of their own.
4. **Military & intelligence leadership** — concerned with readiness, procurement, rules of engagement, operational secrecy, and civil-military boundaries.
5. **Media organisations & platforms** — competing for circulation, ratings, scoops, ad revenue, and owner/ideological agendas.
6. **Major businesses, unions & civil society** — lobbying on tax, wages, regulation, energy costs, and civic rights; willing to invest, divest, strike, or sue.

## How facts cross epistemic layers

A secret (`publicly_known: false`) never magically appears in Layer 2 or Layer 5. It moves only via an explicit transmission event:

| Transition | Valid Mechanism | Owning Engine |
|---|---|---|
| Layer 1 → Layer 3 (actor learns truth) | Direct participation, formal departmental briefing, or intelligence collection | `intelligence-espionage` / domain engine |
| Layer 3 → Layer 4 (press reports secret) | Whistleblower leak, investigative FOIA/document trail, strategic spin drop | `media-information` + `intelligence-espionage` |
| Layer 4 → Layer 2 (becomes public record) | Official confirmation, parliamentary inquiry, court filing, leaked primary document verified | `law-institutions` / `domestic-politics` |
| Layer 2/3/4 → Layer 5 (player learns it) | Player reads press, attends meeting, receives cleared brief, or completes `investigate` | `character-personal-life` / `intelligence-espionage` |

Notice that a **false claim** (`truth_status: "false_claim"`) can travel from Layer 3 (plant/rumor) → Layer 4 (viral headline) → Layer 5 (player believes it) while Layer 1 truth remains the exact opposite!

## Actor decision rubric

When evaluating an active actor on a tick:
1. Check `short_term_objectives` vs current pressure (approval, cash, unrest, rival moves).
2. Weight **institutional character** (e.g., risk-averse central bank vs headline-hungry tabloid vs impatient coalition junior partner).
3. Account for **bounded rationality**: base decisions solely on `actor_knowledge[actor_id]` + public/media narratives, allowing miscalculation when intel is stale or biased.
4. Emit a concrete action proposal with `next_review_date` rather than vague intentions ("Minister X considers options").

## Subagent isolation brief template

Use only when host supports subagents and strict information isolation materially improves realism (e.g., opposing summit delegation, wartime adversary command, rival party war room):

```text
Role: <Actor Name & Office>
Date: <YYYY-MM-DD>
Your Objectives: <short_term_objectives + long_term_strategy>
Your Constraints & Resources: <resources + authority_scope>
What You Know (Public + Private): <ONLY Layer 2 + Layer 3 facts for this actor>
What You Do NOT Know: Do not assume access to any other actor's private deliberations.
Return: One concrete decision/offer/directive, red lines, and private assessment (max 150 words).
```
