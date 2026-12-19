---
name: media-information
description: >
  Simulates a full, evolving media and information ecosystem: newspapers, TV networks, radio,
  digital outlets, independent journalists, social media platforms, influencers, editorial
  slant, ownership incentives, PR campaigns, press conferences, investigative leaks,
  scandals, disinformation, international coverage gaps, and the separation between reality,
  reporting, and public belief. Use for "media", "announce", headlines, press cycles, leaks,
  or information campaigns. Not for intelligence tradecraft (intelligence-espionage),
  anti-cliché QA rules (sim-anti-slop), or structural opinion polling (society-public-opinion).
---

# Media & Information Engine

Builds a living, contested information environment rather than generic news ticker headlines. Every outlet, broadcaster, journalist, and online platform operates with concrete ownership, commercial pressures, editorial bias, source networks, and credibility—and different countries frame the exact same event in incompatible ways.

## When to use

- Step 7 of daily ticks (`sim-time-tick`): turning today's visible developments, leaks, and narratives into competing coverage.
- Player runs `media`, `announce [statement]`, holds a press conference, plants a leak, launches a PR campaign, or plays as a journalist investigating a story.
- Tracking how misinformation, propaganda, investigative scoops, or international coverage diverges from Layer 1 objective truth.

**When not to use:** Clandestine collection, source protection tradecraft, and counterintelligence attribution (`intelligence-espionage`), demographic/class unrest modeling (`society-public-opinion`), or banning AI writing clichés (`sim-anti-slop`, though every generated headline/article MUST pass `sim-anti-slop` before commit).

## State ownership

- **Reads:** `simulation/WORLD_STATE.json`, `simulation/media/MEDIA_ECOSYSTEM.json`, `simulation/intelligence/KNOWLEDGE_LAYERS.json`, `simulation/events/ACTIVE_CHAINS.json`, `simulation/countries/*.json` (`society.press_freedom`).
- **Writes:** `media/MEDIA_ECOSYSTEM.json` (`outlets`, `platforms`, `active_stories`, `public_narratives`), `documents/` (saved newspaper dispatches, press releases, leaked transcripts), updates `society.unrest_level` / `government_approval` feedback signals.
- **Epistemic layer:** Owns **Layer 4 (Media Reporting & Public Belief)** and strictly maintains the four-way distinction:
  1. **What actually happened** (Layer 1 — `KNOWLEDGE_LAYERS.json.facts`).
  2. **What is known** (Layer 2 public record + Layer 3 actor leaks available to specific journalists).
  3. **What is reported** (Layer 4 `active_stories[]`, filtered through outlet bias, press freedom, commercial hunger, and deadlines).
  4. **What the public believes** (Layer 4 `public_narratives[]`, shaped by outlet `credibility`, `reach_pct`, social platform `polarization_amplifier`, and partisan identity).

## Workflow

1. **Audit available inputs and press freedom.** Read `MEDIA_ECOSYSTEM.json`, `KNOWLEDGE_LAYERS.json`, and the country's `society.press_freedom` (`0–100`). Do not let a journalist print a secret unless a source leaked it, a document was filed, or an investigation uncovered it.
2. **Select stories per outlet according to incentives.**
   - Financial dailies lead on bond yields, tariffs, and cabinet Treasury splits.
   - Populist tabloids lead on utility bills, border crossings, and ministerial hypocrisy.
   - Public broadcasters lead on institutional process and balanced reaction—unless state-captured (`press_freedom < 40`).
   - Foreign press covers the same event through *its* home audience's strategic interests (e.g., an energy subsidy seen domestically as cost-of-living relief may be covered abroad as protectionist dumping).
3. **Simulate social media and information warfare (era-appropriate).** When `current_date >= 2007-01-01`, model trending narratives, partisan influencers, short-form clips, and coordinated bot/disinformation campaigns (`epistemic_accuracy: "disinformation"` or `"unverified_rumor"`). In historical pre-internet eras, substitute party pamphlets, radio broadcasts, telegram wires, and word-of-mouth rumor mills.
4. **Update `public_narratives[]` and political/market impact.** High-impact scoops or viral falsehoods shift public belief (`belief_penetration_pct`), erode or boost approval, force emergency press conferences, and trigger defamation suits or parliamentary inquiries (`law-institutions`).
5. **Run the Anti-AI-Slop gate.** Every newly created outlet name, journalist name, headline, quote, and article MUST pass `sim-anti-slop` (`check_slop.py`). Reject clichés like *"raises questions"*, *"sparks outrage"*, *"The Daily Sentinel"*, or *"in a pivotal development"*.

## Patterns

### Contrasting multi-outlet framing of one event

Never write one omniscient summary headline. When a controversial tax-and-energy bill passes committee:
- **Center-right financial broadsheet:** *"Gilt traders mark down 10-year yields as Treasury rejects windfall cap amendment"*
- **Tabloid daily:** *"WINTER BILLS SHOCK: Ministers vote down household rebate"*
- **Public broadcaster:** *"Energy levy clears committee by four votes after three coalition abstentions"*
- **Foreign wire (neighbouring exporter):** *"Neighbouring parliament advances cross-border gas tariff despite industry warnings"*

Consult [`references/information-warfare-and-framing.md`](references/information-warfare-and-framing.md) for press-freedom tiers, investigative-story lifecycle stages, PR/spin mechanics, and disinformation attribution.

## Check it

1. Run `python3 skills/runtime/sim-anti-slop/scripts/check_slop.py --text "<generated headlines/articles>"` (or scan the saved document) and confirm zero prohibited hits.
2. Run `python3 skills/runtime/sim-consistency-qa/scripts/check_sim_state.py simulation --strict` to confirm every `active_stories[].outlet_id` exists in `outlets[]` and every `story.date <= current_date`.
3. Verify at least one active story explicitly records `epistemic_accuracy` and links to `underlying_event_id` (or `null` for pure rumor/disinformation).

## Gotchas

- **Omniscient newspapers** → journalists printing classified cabinet motives nobody leaked; always trace the source chain in `KNOWLEDGE_LAYERS.json`.
- **Single-voice press** → all outlets agreeing with neutral textbook phrasing; differentiate by owner, advertiser base, ideological slant, and journalist beat.
- **Instant public persuasion** → one government press release does not erase a 3-week scandal; credibility (`outlet.credibility` and `character.reputation.credibility`) governs whether voters believe denials.
- **Modern social media in 1929 or 1962** → match `platforms[]` strictly to the simulation era.
- **Headline slop** → banning *"sparks debate"*, *"raises questions"*, *"amidst uncertainty"*, and *"shocks the nation"* keeps coverage sharp and realistic.

## Resources

- Read [`references/information-warfare-and-framing.md`](references/information-warfare-and-framing.md) when resolving press-freedom censorship, multi-day investigative journalism chains, press conferences, or coordinated disinformation campaigns.

## Related skills

- `sim-anti-slop`: mandatory screen for all generated headlines, outlet names, journalists, and prose.
- `intelligence-espionage`: leaks, covert media placement, counter-disinformation attribution.
- `society-public-opinion`: how media narratives translate into polling shifts, polarization, and protests.
- `elections-campaigns`: campaign advertising, televised debates, endorsements, and October surprises.

## Version notes

Last verified 2026-12-19.

- Targets `schemas/media_ecosystem.schema.json` (`v1`).
