# Grounded Naming, Voice Continuity & Anti-Repetition Style Guide

## Contents

- [Grounded naming methodology](#grounded-naming-methodology)
- [Character voice differentiation](#character-voice-differentiation)
- [Authentic political journalism syntax](#authentic-political-journalism-syntax)
- [Breaking repetitive event-generation loops](#breaking-repetitive-event-generation-loops)

## Grounded naming methodology

Never invent names by reaching for "cool" or "dramatic" sounds. Anchor every invented name to place, era, class, and institution:

1. **People (birth-cohort + regional census method):**
   - Pick an ordinary first name common in that country during the character's birth decade (e.g., a 54-year-old British MP in 2026: *Graham*, *Claire*, *Sanjay*, *Tessa*, *Martin*, *Fiona*; a 1929 Weimar civil servant: *Walter*, *Hedwig*, *Heinrich*, *Gertrud*, *Otto*).
   - Pick a mundane, regionally authentic surname (*O'Sullivan*, *Patel*, *Bauer*, *Kowalski*, *Delgado*, *Takahashi*, *Brenner*, *Haddad*, *Okafor*)—never hard-edged thriller defaults (*Vance*, *Thorne*, *Voss*, *Mercer*, *Sterling*).
2. **Political parties (grievance + constituency method):**
   - Real parties reference concrete blocs, ideologies, geography, or historical lineages (*Agrarian Centre*, *Social Christian Union*, *Northern Industrial League*, *Civic Radical Party*, *Free Taxpayers' Bloc*)—never empty future abstractions (*New Dawn*, *Ascendant Future*).
3. **Media outlets (city + institutional lineage method):**
   - Real papers name their city, region, or founding beat (*The Bristol Post*, *Norddeutsche Allgemeine*, *Montalvo Commercial Register*, *Channel 4 Evening News*, *Port Ledger*)—never *The Daily Sentinel* or *The Truth Seeker*.
4. **Corporations & lobbies (founder surname + sector noun):**
   - Real firms sound ordinary (*Rhein-Ruhr Steelworks*, *Balfour Maritime Logistics*, *Alvarez Agricultural Credit*, *Midlands Grid Holdings*)—never *OmniCorp*, *Apex Consortium*, or *Meridian Group*.

## Character voice differentiation

Record three concrete markers in every NPC's `characters/<id>.json` → `voice_profile`:
- **`register`:** Bureaucratic Whitehall passive, blunt shop-floor union, legalistic prosecutorial, clipped military briefing, evasive cable-news talking points, warm colloquial family speech.
- **`cadence`:** Short clipped clauses, long parenthetical qualifications, frequent self-interruptions, dry understatement, or impatient topic-switching.
- **`verbal_habits`:** Specific mundane tells (checks watch before answering, cites exact budget line numbers, pivots questions back to constituency jobs, answers with "that's Treasury's problem").

**Anti-eloquence rule:** Real people stumble, hedge, give boring practical reasons ("We don't have the lorries until Thursday"), and miss dramatic metaphors. Reserve polished rhetoric strictly for prepared parliamentary speeches—and even then let opponents mock it if it sounds rehearsed.

## Authentic political journalism syntax

Write headlines and leads like an actual desk editor under deadline:
- Lead with **specific actors, numbers, and concrete actions**: *"Treasury trims rail capital budget by £1.4bn ahead of autumn statement"* rather than *"Budget move raises questions amidst growing debate."*
- Quote specific officials on and off the record with mundane friction (*"One junior minister called the timetable 'unworkable before conference recess'"*).
- Vary lead length and avoid wrapping articles with sweeping moralizing takeaways.

## Breaking repetitive event-generation loops

Rotate away from default LLM crisis scripts ("midnight whistleblower delivers USB stick exposing shadowy conspiracy"):
- Use **institutional friction:** Missed statutory filing deadlines, contradictory regional court injunctions, port crane maintenance backlogs, coalition junior ministers resigning over a single local hospital closure, unexpected bumper harvests collapsing farm prices.
- Let unresolved issues **simmer quietly** for weeks before resurfacing at a budget hearing or by-election.
- Audit `events/ACTIVE_CHAINS.json` every 30 in-game days: if two consecutive chains share the same `category` or resolution shape, shift to a different structural pressure domain.
