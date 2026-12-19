# Cheat Catalog, Modes & Rollback Reference

## Contents

- [Cheat configuration modes](#cheat-configuration-modes)
- [Fourteen supported cheat categories](#fourteen-supported-cheat-categories)
- [Safe history rewrite protocol](#safe-history-rewrite-protocol)

## Cheat configuration modes

Stored in `simulation/SETTINGS.json` → `cheat_mode`:

| Mode | Cheat Execution | Output Tagging | Audit Log |
|---|---|---|---|
| `disabled` | Blocked (only `cheats`, `enable cheats`, `disable cheats` allowed) | Standard simulation | Preserves any historical entries read-only |
| `enabled_notified` | Allowed (requires `allow_history_rewrite: true` for timeline retcons) | Every cheat turn tagged `[CHEAT APPLIED — <cheat_id>]` | Every mutation logged with rollback snapshot |
| `unrestricted` | All cheats + `god_mode` + `rewrite history` allowed freely | Tagged `[SANDBOX]` on major overrides | Every mutation logged with rollback snapshot |

## Fourteen supported cheat categories

| # | Category | Example Command | Target State & Reconciliation |
|---|---|---|---|
| 1 | Money & resources | `give funds 500000` / `give budget 50B` | `characters/char_player.json` (`finances`) or `countries/<id>.json` (`economy`) |
| 2 | Political approval | `set approval 78` | `WORLD_STATE.json.countries[<id>].government_approval` + `countries/<id>.json` |
| 3 | Election outcomes | `force outcome election labour 420` | Reconcile `legislature.seats_by_party` so sum still equals `total_seats` |
| 4 | Relationship editing | `set relation char_pm trust 90` | `relationships/GRAPH.json` directed edge |
| 5 | Character spawn / delete | `spawn character ...` / `delete character ...` | Create/archive `characters/<id>.json`; never leave deleted ID in a cabinet post |
| 6 | Event triggering | `trigger oil shock` | Inject into `events/ACTIVE_CHAINS.json` with `origin: "cheat"` |
| 7 | Country & government edit | `set UK regime_type presidential_republic` | Sync both `countries/<id>.json` and `WORLD_STATE.json.countries[<id>]` |
| 8 | Military strength | `set UK military.active_personnel 250000` | `countries/<id>.json` (`military`) + `military/<id>.json` |
| 9 | Diplomatic relations | `set diplomacy UK FRA trust 85` | `WORLD_STATE.json.bilateral_relations` |
| 10 | Time manipulation | `set date 2028-06-01` / rewind | Update `current_date` & `tick_day` + log warning reason in `AUDIT_LOG.json` |
| 11 | Historical timeline edit | `rewrite history 1929-10-29 ...` | Append `[cheat_rewrite]` to `CHRONICLE.md` and `divergence_log` (never delete prior entries) |
| 12 | Forced appointments/resignations | `force outcome appoint <char> finance` | Update `executive.cabinet[]`, verify no duplicate portfolio |
| 13 | Custom event injection | `trigger custom "..."` | Create full event chain with `origin: "cheat"` and realistic downstream spillover |
| 14 | God mode / unrestricted sandbox | `god mode on` | Sets `SETTINGS.json.god_mode = true`; grants action immunity while keeping state valid |

## Safe history rewrite protocol

1. Run `sim_store.py backup simulation --slot before-rewrite-<date>` first so the entire timeline is recoverable in one command.
2. Append a clearly marked `[cheat_rewrite]` block to `timeline/CHRONICLE.md` and `WORLD_STATE.json.divergence_log`.
3. Update affected state files via `cheat_audit.py apply-set` so each mutated field is recorded in `cheats/AUDIT_LOG.json`.
4. Run `check_sim_state.py simulation` to verify zero orphaned references or dead ministers.
