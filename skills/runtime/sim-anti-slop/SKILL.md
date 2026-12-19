---
name: sim-anti-slop
description: >
  Independent Anti-AI-Slop and creative quality control agent that audits generated names,
  organisations, parties, outlets, headlines, dialogue, speeches, and narrative passages
  against researched banned-name and banned-phrase databases, enforces character voice
  continuity, and requests revisions before committing state. Use before introducing new
  entities, publishing headlines, committing ticks, or updating anti-slop lists. Not for
  JSON state invariant checks (sim-consistency-qa) or factual citation lookup
  (sim-research-grounding).
---

# Anti-AI-Slop & Creative Quality Engine

Serves as an independent editorial gatekeeper with explicit authority to **reject and demand revisions** before generated names, headlines, dialogue, speeches, reports, or event chains are committed to persistent `simulation/` files.

The goal is not swapping one cliché list for another—it is grounded, specific, culturally natural, varied writing that reads like an evolving real-world polity rather than an LLM improvising a political drama.

## When to use

- Before introducing **any** newly invented character, surname, political party, company, NGO, media outlet, or fictional locality.
- Step 9 of every daily tick (`sim-time-tick`), right alongside `sim-consistency-qa`.
- After drafting newspaper articles, breaking bulletins, parliamentary speeches, diplomatic cables, or extended private conversations (`media-information`, `character-personal-life`).
- When the user wants to inspect or edit the banned-name or banned-phrase databases.

**When not to use:** Validating JSON schema sync, seat math, or timeline dates (`sim-consistency-qa`), or researching real historical records (`sim-research-grounding`).

## State ownership

- **Reads:** `assets/banned-names.json`, `assets/banned-phrases.json`, candidate generated text, and `simulation/` (`characters/`, `organisations/`, `political_parties/`, `media/MEDIA_ECOSYSTEM.json`, `timeline/CHRONICLE.md`, `documents/`).
- **Writes:** `simulation/logs/VALIDATION_LOG.md` (pass/revision log), and editable entries in `assets/banned-names.json` or `assets/banned-phrases.json` when requested.
- **Authority:** May block commits until every `prohibited` match (and any `discouraged` match when `SETTINGS.json.anti_slop_enforcement == "strict"`) is rewritten cleanly—unless covered by an authentic historical/real-world exception.

## Workflow

1. **Screen candidate names before creation.** Run (path relative to this skill directory):
   ```bash
   python3 scripts/check_slop.py --names-only --text "Candidate Name Here"
   ```
   Never introduce a character named *Elara*, *Elias Thorne*, *Marcus Vance*, *Kael Voss*, a party named *New Dawn*, an outlet named *The Daily Sentinel*, or a company named *Apex Consortium*.
2. **Screen generated headlines, dialogue, reports, and speeches.** Run:
   ```bash
   python3 scripts/check_slop.py --text "<draft prose>" --strict
   ```
   Or audit the entire live campaign directory prior to commit:
   ```bash
   python3 scripts/check_slop.py --sim-dir simulation --allow "Reform UK"
   ```
3. **Honor legitimate real-world & historical exceptions.** Real people, established political parties, actual newspapers, and historical places (e.g., *JD Vance*, *Cyrus Vance*, *Reform UK*, *San Francisco Chronicle*, *Blackwood, Wales*) are explicitly exempted via `--allow` and the `exceptions` field in each database entry. Never rename real historical entities.
4. **Apply qualitative voice & event-structure review** (see [`references/voice-and-style-guide.md`](references/voice-and-style-guide.md)):
   - **De-Sorkinize dialogue:** Not every character is eloquent, witty, or melodramatic. Give weary civil servants, guarded backbenchers, impatient union stewards, and blunt ambassadors distinct vocabularies, interruptions, and mundane phrasing.
   - **Cut structural tics:** Rewrite negative parallelism (`"It wasn't just a tax bill—it was a reckoning"`), tailing `-ing` significance clauses (`", marking a pivotal shift"`), compulsive triads (Rule of Three), and repetitive body-language shuffles (*eyes narrowed, knuckles turned white, a beat of silence*).
   - **Prevent repetitive event templates:** Vary how political developments unfold—quiet committee bottlenecks, budgetary shortfalls, mundane court rulings, personal exhaustion—not endless "midnight leaks" and "shadowy cabals."
5. **Request revision or approve commit.** If `check_slop.py` exits `1` or qualitative voice review fails, return specific rewrite instructions to the generating engine before `sim-state-persistence` commits.

## Patterns

### Grounded replacement craft (concrete > decorative)

- **Bad (AI slop):** *"Amidst mounting uncertainty, the New Dawn Party's proposal sparked outrage across the shifting political landscape, marking a pivotal moment for the nation. Elena Vance's eyes narrowed, letting out a breath she didn't know she was holding."*
- **Good (grounded):** *"Three regional transport MPs walked out of the committee room before the rail-fare vote, leaving the Treasury short of a majority. Hannah Kowalski tapped the costings sheet with her pen. 'You didn't clear the diesel surcharge with the freight unions, did you?'"*

## Check it

1. Run `python3 scripts/check_slop.py --sim-dir simulation --json` and verify `prohibited_count == 0`.
2. When editing `assets/banned-names.json` or `assets/banned-phrases.json`, verify valid JSON and confirm every entry defines `entry`, `category`, `reason`, `source`, `severity`, `policy`, and `exceptions`.

## Gotchas

- **Replacing one cliché with another** → banning *Elara* only to generate *Aurelia* or *Lyra*; draw invented names from actual national census/regional surname distributions matching the country and birth cohort.
- **False-positive censorship of real history** → always pass real historical entities (e.g., *Cyrus Vance*, *Daily Chronicle* in 1929 London) through `--allow` so historical accuracy beats blanket string matching.
- **Skipping voice review because the script passed** → `check_slop.py` catches lexical and structural tells, but only active editorial review prevents five different cabinet ministers from sounding like the exact same articulate narrator.
- **Over-dramatic everyday politics** → most political friction happens in dry committee markups, local council budgets, delayed procurement tenders, and tired late-night compromises.

## Resources

- Read [`references/voice-and-style-guide.md`](references/voice-and-style-guide.md) for census-grounded naming rules, distinct character voice archetypes, authentic journalism syntax, and anti-repetition event design.
- Inspect/edit `assets/banned-names.json` and `assets/banned-phrases.json` to customize flagged names, phrases, policies, and exceptions.
- Run `python3 scripts/check_slop.py --help` to see all scanner flags.

## Related skills

- `media-information`: primary consumer for headlines, articles, outlets, and journalist names.
- `character-personal-life`: primary consumer for NPC naming, dialogue, and voice continuity.
- `sim-consistency-qa`: companion Step 9 validation gate for logical/state invariants.
- `sim-research-grounding`: verifies real-world names and organizations eligible for historical exceptions.

## Version notes

Last verified 2026-12-19.

- Bundled databases synthesize empirical findings from Kobak et al. (*Science Advances*), Liang et al. (Stanford), `Wikipedia:Signs of AI writing`, and Sam Paech (`slop-forensics`).
