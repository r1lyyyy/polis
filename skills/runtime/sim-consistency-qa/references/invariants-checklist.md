# 14-Point Authoritative Invariants Checklist

## Contents

- [Automated invariants (enforced by check_sim_state.py)](#automated-invariants-enforced-by-check_sim_statepy)
- [Semantic invariants (verified during Step 9 review)](#semantic-invariants-verified-during-step-9-review)
- [Remediation routing table](#remediation-routing-table)

## Automated invariants (enforced by `check_sim_state.py`)

1. **JSON & Schema Validity:** Every `.json` file parses cleanly and declares `schema_version <= 1`.
2. **Timeline Monotonicity:** `current_date >= start_date`, `tick_day == (current_date - start_date).days` (unless explicit time-cheat logged), and no realized event, story, appointment, conflict start, fact creation, or divergence entry has a date `> current_date`.
3. **Character Life Consistency:** `birth_date <= current_date`; no deceased character (`alive: false`) holds `head_of_state_id`, `head_of_government_id`, or any `cabinet[]` portfolio; all character IDs are globally unique.
4. **Summary-to-Detail Synchronization:** Every entry in `WORLD_STATE.json.countries` points to an existing `countries/<id>.json` whose `id`, `regime_type`, leaders, `gdp_usd_billions`, `inflation_pct`, `unemployment_pct`, and `debt_to_gdp_pct` agree within `0.05`.
5. **Parliamentary Seat Arithmetic:** When `legislature.total_seats > 0`, `sum(seats_by_party.values()) == total_seats`; ruling coalition parties exist in `seats_by_party` (or extra-parliamentary warning is justified).
6. **Cabinet Uniqueness:** No duplicate portfolio titles in a single country's `cabinet[]`.
7. **Macroeconomic Bounds:** `gdp_usd_billions >= 0`, `0 <= unemployment_pct <= 100`, `debt_to_gdp_pct >= 0`, and expenditure/revenue ratios above `3x` trigger an audit warning.
8. **Bilateral Relation Hygiene:** No self-edges (`country_a == country_b`) and no duplicate unordered country pairs.
9. **Conflict & Territory Integrity:** Every conflict has >= 2 distinct belligerents; numeric `territorial_control` percentages sum to `99–101%`.
10. **Causal Graph Hygiene:** Every `chain_id` and `event_id` is unique; no event lists itself as `caused_by_event_id`; unresolved parent references flag a warning.
11. **Epistemic Reference Integrity:** Every ID in `player_known_ids` and `actor_knowledge[actor]` resolves to a real `fact_id` in `KNOWLEDGE_LAYERS.json.facts`.
12. **Media Reference Integrity:** Every `story_id` is unique and references a registered `outlet_id` in `MEDIA_ECOSYSTEM.json`.
13. **Actor Uniqueness:** Globally unique `id` across `organisations/*.json` and `political_parties/*.json`.
14. **Player Anchor:** `player_character_id` resolves in `characters/` and `focus_country_id` resolves in `WORLD_STATE.json.countries`.

## Semantic invariants (verified during Step 9 review)

- **Physical Travel Feasibility:** Characters cannot attend in-person meetings on opposite continents within impossible transit windows (unless `teleport` cheat was logged).
- **Constitutional Legality Tagging:** Illegal decrees, rigged elections, or unlawful detentions are permitted to happen, **provided** `law-institutions` logs them as violations with realistic legal/political consequences.
- **Epistemic Non-Leakage:** Player-facing text only cites facts in `player_known_ids`, public media stories, or direct sensory observations.
- **Research Honesty:** Real-world pre-`start_date` baselines remain clearly separated from post-`start_date` simulated divergence in `CHRONICLE.md` and `divergence_log`.

## Remediation routing table

| Failed Check | Owning Skill to Fix |
|---|---|
| Desynced country metrics / broken seats / dead minister | `domestic-politics` or `elections-campaigns` |
| Future-dated event or bad tick math | `sim-time-tick` |
| Broken territory sum or conflict start date | `war-military` |
| Orphan `fact_id` or epistemic leak | `sim-autonomous-actors` / `intelligence-espionage` |
| Unknown `outlet_id` or duplicate story | `media-information` |
| Corrupt JSON / schema version error | `sim-state-persistence` |
