# Relationships, Personal Circumstances & Voice Continuity Reference

## Contents

- [Directed relationship graph schema and deltas](#directed-relationship-graph-schema-and-deltas)
- [Communication channels and leak risk](#communication-channels-and-leak-risk)
- [Personal finances, obligations, and stress bands](#personal-finances-obligations-and-stress-bands)
- [Career mobility and institutional access gates](#career-mobility-and-institutional-access-gates)
- [Persistent NPC memory and voice authoring](#persistent-npc-memory-and-voice-authoring)

## Directed relationship graph schema and deltas

Every consequential tie in `simulation/relationships/GRAPH.json` lives in `edges[]`. Maintain separate directed edges (`A → B` and `B → A`) whenever feelings, loyalty, or leverage diverge.

| Field | Range / Format | Meaning |
|---|---|---|
| `from_id`, `to_id` | Character or org IDs | Holder of the attitude → target |
| `relation_type` | `family`, `spouse`, `friend`, `mentor`, `protege`, `ally`, `colleague`, `rival`, `enemy`, `donor`, `journalist_source`, `aide` | Primary social/political bond |
| `trust` | `-100` to `+100` | Willingness to share unvarnished candor or rely on promises |
| `respect` | `-100` to `+100` | Assessment of competence, spine, and judgment (independent of liking) |
| `hostility` | `0` to `100` | Active willingness to undermine, leak against, or block the target |
| `leverage_held` | Array of short IDs/notes | Concrete favors owed, embarrassing facts, career sponsorship, or financial hooks |
| `last_interaction_date` | `YYYY-MM-DD` | Used to model natural cooling when close ties are neglected |

### Calibration deltas

| Action / Event | `trust` Delta | `respect` Delta | `hostility` Delta |
|---|---|---|---|
| Routine professional meeting, kept word | `+1` to `+3` | `+0` to `+2` | `0` |
| Defending the person at real personal/political cost | `+8` to `+15` | `+5` to `+10` | `-5` to `-10` |
| Sharing a verifiable, useful private tip | `+5` to `+10` | `+2` to `+5` | `-2` to `-5` |
| Missing an important family or personal commitment | `-5` to `-12` | `-2` to `-5` | `+3` to `+8` |
| Publicly undercutting or blaming an ally to save face | `-15` to `-30` | `-5` to `-15` | `+15` to `+30` |
| Breaking a direct private pledge or leaking a confidence | `-25` to `-45` | `-10` to `-20` | `+20` to `+40` |
| Neglected close tie (`> 45 days` without contact during quiet period) | `-2` to `-4` | `0` | `0` |

## Communication channels and leak risk

Match scene mechanics to how the characters actually communicate:

| Channel | Co-location Required? | Security / Leak Risk | Interaction Nuance |
|---|---|---|---|
| **Private face-to-face** (office, home, quiet walk) | Yes | Low (unless staff, security detail, or `intelligence-espionage` surveillance is active) | Full subtext, body language, unrecorded candor |
| **Public / social event** (`attend` gala, parliamentary lobby, funeral) | Yes | High (overheard by journalists, photographers, rival staffers) | Short exchanges, coded phrasing, visible optics matter |
| **Official phone / departmental line** | No | Moderate (call logs exist; civil-service note-takers may listen) | Crisp, time-boxed, cautious about sensitive topics |
| **Personal mobile / encrypted chat** (`message`) | No | Low in transit, High if screenshot/forwarded or subpoenaed later | Terse, asynchronous, leaves permanent written artifact |
| **Formal letter / handwritten note** | No (postal/courier delay) | Moderate (physical artifact can be archived or leaked) | Deliberate, ceremonial, high weight in diplomatic/personal ruptures |

## Personal finances, obligations, and stress bands

Keep `characters/<id>.json.finances` and `personal_circumstances` concrete and era-accurate:

- **Income & burn rate:** Track real salary (public office salaries are often modest compared to corporate/legal peers), business/asset dividends, campaign or legal retainer costs, dual-residence expenses, and debt servicing.
- **Financial vulnerability:** When `debts > annual_income * 1.5` or `liquid_assets` approaches zero, personal financial pressure creates tangible consequences: inability to self-fund travel or legal defense, temptation toward ethically gray loans/donors (`corruption-lobbying-patronage`), and asset-disclosure scrutiny (`media-information`, `law-institutions`).
- **Obligations:** Populate `personal_circumstances.obligations` with dated or recurring human commitments (e.g., `"daughter's university move-in (2026-09-12)"`, `"weekly constituency surgery"`, `"aging parent care"`, `"libel suit deposition"`). Letting obligations slip repeatedly damages family trust and feeds `stress_load`.
- **Recovery actions:** Taking a genuine day off, delegating routine work to trusted staff, resolving a financial/legal overhang, or sharing an honest private evening with family/friends lowers `stress_load` by `5–15` points.

## Career mobility and institutional access gates

Respect realistic career ladders; never skip prerequisite rungs unless an extraordinary crisis (`revolution`, `war`, `cheat_rewrite`) removes normal gatekeepers:

| Starting Role | Plausible Next Rungs | Gatekeepers to Win Over |
|---|---|---|
| `citizen` / `activist` | Local party officer, union rep, NGO director, municipal councillor, independent candidate | Local voters, party branch chair, local press, civic coalitions |
| `journalist` | Bureau chief, columnist, editor, press secretary, candidate | Managing editor, beat sources, public credibility (`reputation.credibility`) |
| `party_member` / `civil_servant` | Special adviser, parliamentary candidate, senior ministry director, ambassador | Party selection committee, permanent secretary, minister patronage |
| `politician` (backbencher / legislator) | Committee chair, junior minister, shadow minister, whip, regional governor | Party leader, parliamentary caucus, factional bosses, constituency voters |
| `cabinet` / `diplomat` / `military_officer` | Senior portfolio (Finance/Foreign/Interior/Defense), party leader, head of government | Coalition partners, cabinet rivals, parliamentary confidence, public approval |
| Former `head_of_government` / `head_of_state` | Elder statesperson, opposition leader, international envoy, foundation chair, indicted ex-official | Party base, successor's goodwill, courts (`law-institutions`), media legacy |

## Persistent NPC memory and voice authoring

### Writing high-signal `memory_log` entries

Log **how the NPC interpreted the moment**, not a dry system log:
- Weak: `"Met player on 2026-03-10."`
- Strong: `"2026-03-10 | ev_041 | Player promised Treasury cover on the rail amendment, then left me twisting in front of the press; will not back their next memo without written sign-off."`

Trim or summarize entries only after 25+ records by preserving pivotal betrayals, life-changing favors, and defining turning points.

### Differentiating `voice_profile`

Assign every recurring NPC three concrete axes in `characters/<id>.json.voice_profile`:
1. **`register`:** e.g., `dry civil-service understatement`, `blunt industrial-union vernacular`, `clipped military briefing`, `warm provincial politician`, `wary diplomatic hedging`, `sharp tabloid banter`.
2. **`cadence`:** e.g., `short declarative bursts, cuts off digressions`, `long meandering anecdotes before landing the point`, `questions answered with questions`, `measured pauses, precise numbers`.
3. **`verbal_habits`:** 2–3 subtle, realistic habits (e.g., citing specific dates/clauses, referring to colleagues by constituency or ministry rather than first name, deflecting personal praise, tapping a notebook when impatient)—never cartoonish catchphrases or banned clichés from `sim-anti-slop`.
