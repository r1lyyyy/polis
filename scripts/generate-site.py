#!/usr/bin/env python3
"""Generate the static GitHub Pages showcase & documentation site for Polis.

Reads live data directly from `polis/SKILL.md`, `skills/*/*/SKILL.md`,
`scenarios/*/SCENARIO.md` + `simulation/*.json`, `skills/runtime/sim-anti-slop/assets/*.json`,
`ARCHITECTURE.md`, and `polis/references/command-registry.md`, so the site never
drifts from the repository.

Python 3.10+ standard library only. Output written to `_site/`.
"""

from __future__ import annotations

import argparse
import html
import importlib.util
import json
import re
import shutil
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
SITE_SRC = Path(__file__).resolve().parent / "site"
DEFAULT_OUT = REPO_ROOT / "_site"
DEFAULT_BASE_URL = "https://r1lyyyy.github.io/polis"
REPO_SLUG = "r1lyyyy/polis"
REPO_URL = f"https://github.com/{REPO_SLUG}"
GITHUB_BLOB = f"{REPO_URL}/blob/main"
OUTPUT_MARKER = ".polis-site"

_md_spec = importlib.util.spec_from_file_location("polis_site_markdown", SITE_SRC / "markdown.py")
assert _md_spec is not None and _md_spec.loader is not None
md = importlib.util.module_from_spec(_md_spec)
_md_spec.loader.exec_module(md)

CATEGORY_LABELS = {
    "router": "Master Router",
    "runtime": "Runtime",
    "engines": "Core Engine",
    "expansions": "Expansion",
}

PARTY_PALETTE = [
    "#a62639",
    "#1d4e89",
    "#c79a3b",
    "#1c5d4a",
    "#6d4c7d",
    "#2f6f8f",
    "#b85d38",
    "#53687e",
    "#3d7a5e",
    "#7b8a99",
]

PARTY_DISPLAY_NAMES = {
    "party_labour": "Labour Party",
    "party_conservative": "Conservative Party",
    "party_libdem": "Liberal Democrats",
    "party_snp": "Scottish National Party",
    "party_sinn_fein": "Sinn Fein",
    "party_reform_uk": "Reform UK",
    "party_dup": "DUP",
    "party_green": "Green Party",
    "party_plaid_cymru": "Plaid Cymru",
    "party_others_and_speaker": "Others & Speaker",
    "party_spd": "SPD (Social Democrats)",
    "party_dnvp": "DNVP (Nationalists)",
    "party_zentrum": "Zentrum (Centre)",
    "party_kpd": "KPD (Communists)",
    "party_dvp": "DVP (People's Party)",
    "party_ddp": "DDP (Democrats)",
    "party_wp": "Reich Party (WP)",
    "party_bvp": "BVP (Bavarian People's)",
    "party_nsdap": "NSDAP",
    "party_regional_others": "Regional & Minor Parties",
    "party_civic_democrats": "Civic Democratic Party",
    "party_coastal_agrarians": "Coastal Agrarians",
    "party_labour_federation": "Labour Federation",
    "party_republican_taxpayers": "Republican Taxpayers",
    "party_highland_autonomy": "Highland Autonomy",
}

TICK_STEPS = [
    ("Resolve scheduled deadlines", "Elections, budget votes, court rulings, summit openings, and treaty expirations fire on exact calendar dates."),
    ("Process autonomous actors", "Foreign ministries, rival parties, central banks, unions, and firms advance their independent initiatives using only their private knowledge."),
    ("Resolve domestic politics", "Cabinets, legislative whips, regional governors, patronage networks, and constitutional courts validate and absorb domestic moves."),
    ("Process international affairs", "Bilateral relations, trade corridors, sanctions regimes, and multilateral bodies (UNSC, IMF, EU, WTO) update globally."),
    ("Update military, economy & society", "Frontlines, fiscal balances, bond stress, energy grids, policing, strikes, and demographic sentiment shift causally."),
    ("Advance crises & intelligence", "Multi-stage disaster, pandemic, and scandal chains progress while intelligence agencies collect, grade, or leak Layer 3 secrets."),
    ("Generate competing media", "Outlets and platforms frame the same underlying event differently by ownership, slant, press freedom, and available leaks."),
    ("Update character & personal life", "Schedule commitments, private conversations, family obligations, reputation, and personal finances advance alongside politics."),
    ("Enforce QA & Anti-AI-Slop gates", "check_sim_state.py verifies cross-engine invariants while check_slop.py rejects clichés and AI-default names before commit."),
    ("Commit atomically & chronicle", "sim_store.py writes via .tmp and .bak snapshots, appends to timeline/CHRONICLE.md, and refreshes memory/SESSION_RESUME.md."),
]


def parse_frontmatter(text: str) -> dict[str, str]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    fields: dict[str, str] = {}
    i = 1
    while i < len(lines) and lines[i].strip() != "---":
        m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", lines[i])
        i += 1
        if not m:
            continue
        key, val = m.group(1), m.group(2).strip()
        if val in {">", "|", ">-", "|-", ">+", "|+"}:
            block: list[str] = []
            while i < len(lines) and lines[i].strip() != "---" and (not lines[i].strip() or lines[i][:1] in " \t"):
                if lines[i].strip():
                    block.append(lines[i].strip())
                i += 1
            val = " ".join(block)
        fields[key] = val.strip("\"'")
    return fields


def first_heading(text: str, fallback: str) -> str:
    for line in md.strip_frontmatter(text).splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return fallback


def collect_skills() -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    skill_paths: list[tuple[str, Path]] = [("router", REPO_ROOT / "polis" / "SKILL.md")]
    for cat in ("runtime", "engines", "expansions"):
        for path in sorted((REPO_ROOT / "skills" / cat).glob("*/SKILL.md")):
            skill_paths.append((cat, path))

    for cat, path in skill_paths:
        raw = path.read_text(encoding="utf-8")
        fm = parse_frontmatter(raw)
        name = fm.get("name", path.parent.name)
        desc = fm.get("description", "")
        title = first_heading(raw, name)
        rel_dir = path.parent.relative_to(REPO_ROOT).as_posix()
        refs = sorted(p.name for p in (path.parent / "references").glob("*.md")) if (path.parent / "references").is_dir() else []
        scripts = sorted(p.name for p in (path.parent / "scripts").glob("*.py")) if (path.parent / "scripts").is_dir() else []
        assets = sorted(p.name for p in (path.parent / "assets").glob("*.json")) if (path.parent / "assets").is_dir() else []

        # Short summary before "Use when" / "Use for" / "Not for"
        short_desc = re.split(r"\s+(?:Use (?:when|for|at|during|before)|Not for)\b", desc, maxsplit=1)[0].strip()
        if len(short_desc) > 195:
            short_desc = short_desc[:192].rsplit(" ", 1)[0] + "..."

        records.append(
            {
                "name": name,
                "title": title,
                "category": cat,
                "category_label": CATEGORY_LABELS[cat],
                "description": desc,
                "short_desc": short_desc,
                "rel_path": path.relative_to(REPO_ROOT).as_posix(),
                "rel_dir": rel_dir,
                "references": refs,
                "scripts": scripts,
                "assets": assets,
                "raw": raw,
            }
        )
    return records


def collect_scenarios() -> list[dict[str, Any]]:
    items: list[dict[str, Any]] = []
    for sdir in sorted((REPO_ROOT / "scenarios").iterdir()):
        if not sdir.is_dir():
            continue
        sim = sdir / "simulation"
        world_p = sim / "WORLD_STATE.json"
        md_p = sdir / "SCENARIO.md"
        if not world_p.is_file() or not md_p.is_file():
            continue
        world = json.loads(world_p.read_text(encoding="utf-8"))
        focus_id = world["focus_country_id"]
        focus_country = json.loads((sim / "countries" / f"{focus_id}.json").read_text(encoding="utf-8"))
        player = json.loads((sim / "characters" / f"{world['player_character_id']}.json").read_text(encoding="utf-8"))
        media = json.loads((sim / "media" / "MEDIA_ECOSYSTEM.json").read_text(encoding="utf-8"))
        kl = json.loads((sim / "intelligence" / "KNOWLEDGE_LAYERS.json").read_text(encoding="utf-8"))
        items.append(
            {
                "slug": sdir.name,
                "title": world["campaign_name"],
                "scenario_type": world["scenario_type"],
                "start_date": world["start_date"],
                "current_date": world["current_date"],
                "tick_day": world["tick_day"],
                "country_name": focus_country["name"],
                "regime_type": focus_country["regime_type"].replace("_", " "),
                "player_name": player["name"],
                "player_title": player["role"]["title"],
                "clearance": player["role"]["clearance_level"],
                "world": world,
                "country": focus_country,
                "media": media,
                "knowledge": kl,
                "scenario_md": md_p.read_text(encoding="utf-8"),
            }
        )
    return items


def build_desk_payload(scenarios: list[dict[str, Any]]) -> list[dict[str, Any]]:
    by_slug = {s["slug"]: s for s in scenarios}
    picks = [
        ("01-citizen-democracy", "Contemporary democracy", "Labour holds a 411-seat majority (326 required), while your character is an ordinary rail union clerk in Manchester with public-only clearance."),
        ("08-historical-alternate-history", "Historical baseline", "Hermann Müller's Grand Coalition spans 5 parties (301 of 491 seats) on Black Tuesday, 29 October 1929 — pre-social-media print and radio era."),
        ("02-journalist-scandal", "Grounded fictional republic", "Civic Democrats (68) and Coastal Agrarians (27) hold a slim 95/180 Chamber majority in Puerto Salina as an investigative reporter chases a no-bid crane waiver."),
    ]
    out: list[dict[str, Any]] = []
    for slug, label, note in picks:
        sc = by_slug[slug]
        c = sc["country"]
        leg = c["legislature"]
        econ = c["economy"]
        seats_map = leg["seats_by_party"]
        parties = []
        for idx, (pid, count) in enumerate(sorted(seats_map.items(), key=lambda kv: -kv[1])):
            parties.append(
                {
                    "id": pid,
                    "name": PARTY_DISPLAY_NAMES.get(pid, pid.replace("party_", "").replace("_", " ").title()),
                    "seats": count,
                    "color": PARTY_PALETTE[idx % len(PARTY_PALETTE)],
                }
            )

        facts = sc["knowledge"]["facts"]
        public_facts = [f for f in facts if f.get("publicly_known")]
        secret_facts = [f for f in facts if not f.get("publicly_known")]
        player_ids = set(sc["knowledge"]["player_known_ids"])
        player_facts = [f for f in facts if f["fact_id"] in player_ids]
        stories = sc["media"]["active_stories"]
        outlet_map = {o["id"]: o for o in sc["media"]["outlets"]}

        layers = [
            {
                "title": "Layer 1: Objective simulation truth",
                "access_label": "Engine ground truth (hidden from actors until discovered)",
                "access_class": "access-restricted",
                "entries": [
                    {"heading": f"Confirmed fact ({f['classification']})", "body": f["layer_1_truth"]}
                    for f in facts
                ],
            },
            {
                "title": "Layer 2: Publicly available record",
                "access_label": "Visible to all citizens and institutions",
                "access_class": "access-open",
                "entries": [
                    {"heading": f"Official record ({f['created_date']})", "body": f["layer_1_truth"]}
                    for f in public_facts
                ],
            },
            {
                "title": "Layer 3: Private actor knowledge",
                "access_label": "Compartmentalized inside specific ministries or factions",
                "access_class": "access-restricted",
                "entries": [
                    {"heading": f"Restricted ({f['classification']})", "body": f["layer_1_truth"]}
                    for f in (secret_facts or public_facts)
                ],
            },
            {
                "title": "Layer 4: Competing media framing",
                "access_label": "Filtered through ownership, slant, and press freedom",
                "access_class": "access-media",
                "entries": [
                    {
                        "heading": f"{outlet_map.get(s['outlet_id'], {}).get('name', s['outlet_id'])} ({s['epistemic_accuracy'].replace('_', ' ')})",
                        "body": f"\"{s['headline']}\" — {s['framing']}",
                    }
                    for s in stories
                ],
            },
            {
                "title": f"Layer 5: What {sc['player_name']} actually knows",
                "access_label": f"Player view ({sc['player_title']}, clearance: {sc['clearance']})",
                "access_class": "access-open",
                "entries": [
                    {"heading": "Directly observed or verified", "body": f["layer_1_truth"]}
                    for f in player_facts
                ]
                + [
                    {
                        "heading": "Hidden from you on Day 1",
                        "body": f"{len(secret_facts)} classified/private fact(s) exist in the simulation that your character cannot see unless leaked, investigated, or briefed.",
                    }
                ],
            },
        ]

        out.append(
            {
                "slug": slug,
                "country_name": c["name"],
                "legislature_name": leg["name"],
                "date": sc["current_date"],
                "scenario_label": label,
                "total_seats": leg["total_seats"],
                "majority": leg["majority_threshold"],
                "electoral_system": leg["electoral_system"].upper().replace("_", " "),
                "coalition_note": note,
                "parties": parties,
                "macro": [
                    {"label": "GDP", "value": f"${econ['gdp_usd_billions']:,.1f}B"},
                    {"label": "Inflation", "value": f"{econ['inflation_pct']}%"},
                    {"label": "Unemployment", "value": f"{econ['unemployment_pct']}%"},
                    {"label": "Debt / GDP", "value": f"{econ['debt_to_gdp_pct']}%"},
                ],
                "epistemic_layers": layers,
            }
        )
    return out


def render_shell(
    title: str,
    description: str,
    canonical_path: str,
    base_url: str,
    rel_root: str,
    body_html: str,
    active_nav: str = "",
    inline_json_script: str = "",
) -> str:
    canonical = base_url.rstrip("/") + ("/" if canonical_path == "" else f"/{canonical_path.strip('/')}/")
    og_image = f"{base_url.rstrip('/')}/assets/og-banner.jpg"

    def nav_attr(key: str) -> str:
        return ' aria-current="page"' if active_nav == key else ""

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(description)}">
  <link rel="canonical" href="{html.escape(canonical)}">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{html.escape(title)}">
  <meta property="og:description" content="{html.escape(description)}">
  <meta property="og:url" content="{html.escape(canonical)}">
  <meta property="og:image" content="{html.escape(og_image)}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{html.escape(title)}">
  <meta name="twitter:description" content="{html.escape(description)}">
  <meta name="twitter:image" content="{html.escape(og_image)}">
  <link rel="icon" type="image/svg+xml" href="{rel_root}assets/favicon.svg">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,400;0,9..40,500;0,9..40,600;0,9..40,700;1,9..40,400&family=Fraunces:opsz,wght@9..144,400;9..144,500;9..144,600&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{rel_root}assets/styles.css">
</head>
<body>
  <a class="skip-link" href="#main">Skip to content</a>
  <header class="site-header">
    <div class="wrap header-inner">
      <a class="brand" href="{rel_root}">
        <img src="{rel_root}assets/favicon.svg" alt="" width="30" height="30">
        <span class="brand-name">Polis</span>
      </a>
      <nav class="site-nav" aria-label="Primary">
        <a href="{rel_root}#live-desk"{nav_attr("desk")}>Live desk</a>
        <a href="{rel_root}#skills"{nav_attr("skills")}>30 skills</a>
        <a href="{rel_root}#scenarios"{nav_attr("scenarios")}>Scenarios</a>
        <a href="{rel_root}architecture/"{nav_attr("architecture")}>Architecture</a>
        <a href="{rel_root}commands/"{nav_attr("commands")}>Commands</a>
        <a class="nav-github" href="{REPO_URL}" target="_blank" rel="noopener noreferrer">GitHub</a>
      </nav>
    </div>
  </header>

  <main id="main">
{body_html}
  </main>

  <footer class="site-footer">
    <div class="wrap footer-inner">
      <div>Polis political and geopolitical roleplaying simulation skills. Apache-2.0 License.</div>
      <div class="footer-links">
        <a href="{rel_root}skills/polis/">Polis router</a>
        <a href="{rel_root}architecture/">Architecture</a>
        <a href="{rel_root}commands/">Command registry</a>
        <a href="{REPO_URL}" target="_blank" rel="noopener noreferrer">Source repository</a>
      </div>
    </div>
  </footer>
{inline_json_script}
  <script src="{rel_root}assets/app.js" defer></script>
</body>
</html>
"""


def build_home_body(
    skills: list[dict[str, Any]],
    scenarios: list[dict[str, Any]],
    names_count: int,
    phrases_count: int,
) -> str:
    install_shell = (
        f"git clone {REPO_URL}.git && cd polis\n"
        "mkdir -p .agents/skills && cp -R polis .agents/skills/\n"
        "find skills -name SKILL.md -exec dirname {} \\; | xargs -I{} cp -R {} .agents/skills/"
    )
    install_claude = (
        f"git clone {REPO_URL}.git && cd polis\n"
        "mkdir -p .claude/skills && cp -R polis .claude/skills/\n"
        "find skills -name SKILL.md -exec dirname {} \\; | xargs -I{} cp -R {} .claude/skills/"
    )
    install_agents_md = (
        "For any political or geopolitical roleplaying simulation task, "
        "load the `polis` skill first and follow the skills it points to."
    )
    install_cli = (
        "python3 scripts/sim_cli.py init ./simulation \\\n"
        "  --campaign-id uk-2025 --name \"Whitehall Inquiry\" --country UK --start-date 2025-06-01"
    )

    tick_html = "\n".join(
        f"""        <li class="tick-step">
          <span class="tick-num" aria-hidden="true">{idx}</span>
          <div>
            <h3>{html.escape(head)}</h3>
            <p>{html.escape(desc)}</p>
          </div>
        </li>"""
        for idx, (head, desc) in enumerate(TICK_STEPS, 1)
    )

    skill_rows_html = []
    for sk in skills:
        search_blob = f"{sk['name']} {sk['title']} {sk['category_label']} {sk['description']}".lower()
        extras = []
        if sk["scripts"]:
            extras.append(f"Script: {', '.join(sk['scripts'])}")
        if sk["assets"]:
            extras.append(f"Data: {', '.join(sk['assets'])}")
        extra_span = f'<span class="skill-script-tag">{html.escape(" | ".join(extras))}</span>' if extras else "<span></span>"
        skill_rows_html.append(
            f"""        <article class="skill-row" data-category="{sk['category']}" data-search="{html.escape(search_blob)}">
          <div>
            <div class="skill-row-top">
              <h3><a href="skills/{sk['name']}/">{html.escape(sk['name'])}</a></h3>
              <span class="skill-cat">{html.escape(sk['category_label'])}</span>
            </div>
            <p class="skill-desc">{html.escape(sk['short_desc'])}</p>
          </div>
          <div class="skill-foot">
            {extra_span}
            <a href="skills/{sk['name']}/">Open playbook</a>
          </div>
        </article>"""
        )

    scenario_rows_html = []
    for sc in scenarios:
        scenario_rows_html.append(
            f"""          <tr>
            <td><a href="scenarios/{sc['slug']}/"><strong>{html.escape(sc['title'])}</strong></a></td>
            <td>{html.escape(sc['player_name'])} ({html.escape(sc['player_title'])})</td>
            <td>{html.escape(sc['country_name'])}</td>
            <td>{html.escape(sc['current_date'])}</td>
            <td>{html.escape(sc['scenario_type'].capitalize())}</td>
          </tr>"""
        )

    sample_slop = (
        "Elias Thorne from the New Dawn Party met Elara Vance of Apex Consortium at The Daily Sentinel. "
        "The budget leak sparks outrage across the shifting landscape, marking a pivotal moment for Valoria. "
        "It wasn't just a committee vote — it was a reckoning. Her knuckles turned white in a beat of silence."
    )
    sample_clean = (
        "Three northern backbenchers abstained during the rail committee vote, cutting the government's margin "
        "to four seats. Hannah Kowalski tapped the Treasury costings sheet with her pen and asked why the freight "
        "unions had not seen the diesel surcharge clause."
    )
    sample_hist = (
        "Secretary of State Cyrus Vance met British officials in London in June 1978 to review NATO "
        "air-defense budgets, while Reform UK contested the 2024 Westminster general election."
    )

    return f"""    <section class="hero">
      <div class="wrap hero-grid">
        <div class="hero-copy">
          <h1 class="hero-title">The user controls their character. The simulation controls the world.</h1>
          <p class="hero-lead">
            Polis is a modular Agent Skills ecosystem of 30 portable playbooks, deterministic Python tools,
            and persistent JSON state that turns any LLM into a day-by-day political and geopolitical simulator.
          </p>

          <div class="install-box">
            <div class="install-tabs" role="tablist" aria-label="Installation targets">
              <button type="button" class="install-tab active" role="tab" aria-selected="true" data-cmd="{html.escape(install_shell)}">Antigravity, Codex &amp; Cursor</button>
              <button type="button" class="install-tab" role="tab" aria-selected="false" data-cmd="{html.escape(install_claude)}">Claude Code</button>
              <button type="button" class="install-tab" role="tab" aria-selected="false" data-cmd="{html.escape(install_agents_md)}">AGENTS.md line</button>
              <button type="button" class="install-tab" role="tab" aria-selected="false" data-cmd="{html.escape(install_cli)}">Initialize save</button>
            </div>
            <div class="install-cmd-row">
              <pre class="install-cmd" id="install-cmd">{html.escape(install_shell)}</pre>
              <button type="button" class="copy-btn" id="copy-install-btn">Copy command</button>
            </div>
          </div>

          <div class="hero-actions">
            <a class="btn-primary" href="#skills">Explore all 30 skills</a>
            <a class="btn-quiet" href="architecture/">Read architecture</a>
            <a class="btn-quiet" href="{REPO_URL}" target="_blank" rel="noopener noreferrer">View repository</a>
          </div>
        </div>

        <figure class="hero-figure">
          <div class="hero-figure-frame">
            <img src="assets/chamber-hero.jpg" alt="Modernist circular parliamentary chamber and diplomatic world map table beneath a glass dome">
            <figcaption class="hero-caption">
              <span>Polis master router + 29 domain engines</span>
              <span>Python 3.10+ stdlib only</span>
            </figcaption>
          </div>
        </figure>
      </div>
    </section>

    <section class="section section-stone" id="live-desk">
      <div class="wrap">
        <div class="section-head">
          <h2>Inside a living simulation state</h2>
          <p>
            Every campaign runs on canonical disk files rather than chat memory. Switch scenarios below to inspect
            real parliamentary seat geometry alongside Polis's five separated epistemic layers.
          </p>
        </div>

        <div class="scenario-switcher" role="group" aria-label="Choose a live scenario state">
          <button type="button" class="scenario-pill active" aria-pressed="true">United Kingdom, 2025</button>
          <button type="button" class="scenario-pill" aria-pressed="false">Weimar Republic, Oct 1929</button>
          <button type="button" class="scenario-pill" aria-pressed="false">Republic of Montalvo, 2026</button>
        </div>

        <div class="desk-grid">
          <div class="chamber-panel">
            <div class="panel-header">
              <h3 id="hemicycle-title">Parliamentary Chamber</h3>
              <span class="panel-sub" id="hemicycle-sub"></span>
            </div>
            <div class="hemicycle-wrap">
              <svg id="hemicycle-svg" class="hemicycle-svg" viewBox="0 0 500 278" role="img" aria-label="Interactive parliamentary hemicycle"></svg>
            </div>
            <div class="hemicycle-readout" id="hemicycle-readout" aria-live="polite"></div>
            <ul class="party-legend" id="party-legend"></ul>
            <dl class="macro-strip" id="macro-strip"></dl>
          </div>

          <div class="epistemic-panel">
            <div class="panel-header">
              <h3>Five epistemic layers</h3>
              <span class="panel-sub">No actor is omniscient</span>
            </div>
            <div class="layer-tabs" role="tablist" aria-label="Epistemic knowledge layers">
              <button type="button" class="layer-tab active" role="tab" aria-selected="true">Layer 1 Truth</button>
              <button type="button" class="layer-tab" role="tab" aria-selected="false">Layer 2 Public</button>
              <button type="button" class="layer-tab" role="tab" aria-selected="false">Layer 3 Private</button>
              <button type="button" class="layer-tab" role="tab" aria-selected="false">Layer 4 Media</button>
              <button type="button" class="layer-tab" role="tab" aria-selected="false">Layer 5 Player</button>
            </div>
            <div class="epistemic-body">
              <h4 id="epistemic-title"></h4>
              <span class="epistemic-access" id="epistemic-access"></span>
              <ul class="epistemic-items" id="epistemic-items"></ul>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="section section-paper" id="tick-loop">
      <div class="wrap">
        <div class="section-head">
          <h2>How one in-game day resolves</h2>
          <p>
            Actions pass through Engine Validation before mutating state. Illegal decrees or coups are allowed
            when physically possible, but they log statutory violations and trigger judicial, media, and diplomatic fallout.
          </p>
        </div>

        <div class="editorial-gallery">
          <figure class="editorial-plate">
            <img src="assets/living-world-showcase.jpg" alt="Architectural cutaway of parliament, treaty chamber, central bank treasury, and editorial newsroom">
            <figcaption>Four autonomous institutional spheres—parliament, diplomacy, treasury, and press—advance every day regardless of player involvement.</figcaption>
          </figure>
          <figure class="editorial-plate editorial-plate-dark">
            <img src="assets/epistemic-layers-showcase.jpg" alt="Five stacked architectural tiers illustrating Polis's separated epistemic layers from ground truth up to player vantage">
            <figcaption>Five separated epistemic tiers ensure objective truth, private intelligence, media spin, and player awareness never collapse into omniscience.</figcaption>
          </figure>
        </div>

        <ol class="tick-grid">
{tick_html}
        </ol>
      </div>
    </section>

    <section class="section section-stone" id="skills">
      <div class="wrap">
        <div class="section-head">
          <h2>All 30 skills, loaded on demand</h2>
          <p>
            The <a href="skills/polis/">polis</a> router reads the active turn and opens only the 1 to 3 specialist
            engines needed. Every page below is generated directly from its committed SKILL.md playbook.
          </p>
        </div>

        <div class="catalog-controls">
          <div class="filter-tabs" role="group" aria-label="Filter skills by layer">
            <button type="button" class="filter-btn active" data-filter="all" aria-pressed="true">All 30</button>
            <button type="button" class="filter-btn" data-filter="router" aria-pressed="false">Master Router (1)</button>
            <button type="button" class="filter-btn" data-filter="runtime" aria-pressed="false">Runtime (8)</button>
            <button type="button" class="filter-btn" data-filter="engines" aria-pressed="false">Core Engines (15)</button>
            <button type="button" class="filter-btn" data-filter="expansions" aria-pressed="false">Expansions (6)</button>
          </div>
          <label>
            <span class="skip-link">Search skills</span>
            <input id="skill-search" class="search-input" type="search" placeholder="Search skills, commands, or mechanics">
          </label>
        </div>
        <p id="skill-count-status" style="margin:0 0 0.9rem;font-size:0.9rem;color:var(--ink-muted);">Showing {len(skills)} of {len(skills)} skills</p>

        <div class="skill-list">
{chr(10).join(skill_rows_html)}
        </div>
        <div id="skill-empty" class="empty-state" hidden>No skills match that filter. Clear the search box or switch back to All 30.</div>
      </div>
    </section>

    <section class="section section-chamber" id="anti-slop">
      <div class="wrap">
        <div class="section-head">
          <h2>Test the Anti-AI-Slop gate live</h2>
          <p>
            Before new characters, parties, headlines, or speeches commit to disk, sim-anti-slop audits them against
            {names_count} researched banned names, {phrases_count} cliché patterns (Kobak et al., Liang et al., WP:AISIGNS,
            and Sam Paech's slop-forensics), and structural cadence detectors while honoring historical exceptions.
          </p>
        </div>

        <div class="slop-grid">
          <div class="slop-panel">
            <div class="slop-presets">
              <button type="button" class="preset-btn" data-sample="{html.escape(sample_slop)}" data-allow="">Load AI slop sample</button>
              <button type="button" class="preset-btn" data-sample="{html.escape(sample_clean)}" data-allow="">Load grounded prose</button>
              <button type="button" class="preset-btn" data-sample="{html.escape(sample_hist)}" data-allow="Cyrus Vance, Reform UK">Load historical exception</button>
            </div>
            <label for="slop-input" style="display:block;margin-bottom:0.4rem;font-size:0.88rem;color:var(--chamber-muted);">Draft character name, headline, or political narrative</label>
            <textarea id="slop-input" class="slop-textarea">{html.escape(sample_slop)}</textarea>
            <div class="slop-controls">
              <label for="slop-allow" style="font-size:0.86rem;color:var(--chamber-muted);">Historical exceptions (comma separated)</label>
              <input id="slop-allow" class="slop-allow-input" type="text" placeholder="e.g. Cyrus Vance, Reform UK">
            </div>
          </div>

          <div class="slop-panel">
            <div id="slop-summary" class="slop-summary slop-fail" aria-live="polite"></div>
            <ul id="slop-results" class="slop-results"></ul>
          </div>
        </div>
      </div>
    </section>

    <section class="section section-paper" id="scenarios">
      <div class="wrap">
        <div class="section-head">
          <h2>Ten runnable regression scenarios</h2>
          <p>
            Every scenario ships as an initialized, schema-validated campaign directory covering ordinary citizens,
            investigative journalists, candidates, heads of government, civil wars, treaty envoys, Weimar 1929,
            2034 projections, and a 1,095-tick three-year stability fixture.
          </p>
        </div>
        <div class="table-wrap">
          <table>
            <thead>
              <tr>
                <th>Scenario</th>
                <th>Starting Character</th>
                <th>Country</th>
                <th>Date</th>
                <th>Mode</th>
              </tr>
            </thead>
            <tbody>
{chr(10).join(scenario_rows_html)}
            </tbody>
          </table>
        </div>
      </div>
    </section>

    <section class="section section-stone" id="compatibility">
      <div class="wrap">
        <div class="section-head">
          <h2>Portable across agents and chat environments</h2>
          <p>
            Every SKILL.md uses only the portable core of the open Agent Skills format. Where Python 3.10+ is available,
            deterministic stdlib helpers handle atomic .tmp/.bak saves, calendar ticks, D'Hondt and FPTP seat allocation,
            fiscal debt trajectories, invariant validation, and auditable cheat rollback.
          </p>
        </div>
        <div class="table-wrap">
          <table>
            <thead>
              <tr>
                <th>Agent / Host</th>
                <th>Skills Location</th>
                <th>Boot Instruction File</th>
                <th>Notes</th>
              </tr>
            </thead>
            <tbody>
              <tr><td><strong>Antigravity, Codex, Cursor, Gemini CLI</strong></td><td><code>.agents/skills/</code></td><td><code>AGENTS.md</code> or <code>GEMINI.md</code></td><td>Shared flat folder; copy <code>polis/</code> plus all 29 skill folders.</td></tr>
              <tr><td><strong>Claude Code</strong></td><td><code>.claude/skills/</code> or plugin</td><td><code>CLAUDE.md</code></td><td>Includes <code>.claude-plugin/marketplace.json</code> category bundles.</td></tr>
              <tr><td><strong>GitHub Copilot, Windsurf, Cline, Kiro</strong></td><td>Native project skills directory</td><td><code>AGENTS.md</code></td><td>Auto-activates from portable YAML frontmatter descriptions.</td></tr>
              <tr><td><strong>Chat-only web LLMs</strong></td><td>Upload or paste needed skills</td><td>Prompt preface</td><td>Uses in-turn JSON snapshots and never fabricates disk writes.</td></tr>
            </tbody>
          </table>
        </div>
      </div>
    </section>
"""


def build_skill_page(sk: dict[str, Any], base_url: str) -> str:
    rel_root = "../../"
    github_dir = f"{GITHUB_BLOB}/{sk['rel_dir']}"
    github_file = f"{GITHUB_BLOB}/{sk['rel_path']}"

    def rewrite_link(href: str) -> str:
        if href.startswith(("http://", "https://", "#", "mailto:")):
            return href
        return f"{github_dir}/{href.lstrip('./')}"

    rendered = md.markdown_to_html(sk["raw"], link_rewriter=rewrite_link, drop_h1=True)

    refs_html = (
        "".join(f'<li><a href="{github_dir}/references/{r}" target="_blank" rel="noopener noreferrer">{html.escape(r)}</a></li>' for r in sk["references"])
        if sk["references"]
        else "<li>None</li>"
    )
    scripts_html = (
        "".join(f'<li><a href="{github_dir}/scripts/{s}" target="_blank" rel="noopener noreferrer"><code>{html.escape(s)}</code></a></li>' for s in sk["scripts"])
        if sk["scripts"]
        else "<li>None</li>"
    )
    assets_html = (
        "".join(f'<li><a href="{github_dir}/assets/{a}" target="_blank" rel="noopener noreferrer"><code>{html.escape(a)}</code></a></li>' for a in sk["assets"])
        if sk["assets"]
        else "<li>None</li>"
    )

    body = f"""    <section class="doc-hero">
      <div class="wrap">
        <div class="breadcrumb"><a href="{rel_root}">Polis</a> / <a href="{rel_root}#skills">Skills</a> / {html.escape(sk['name'])}</div>
        <h1>{html.escape(sk['title'])}</h1>
        <p>{html.escape(sk['description'])}</p>
      </div>
    </section>

    <div class="wrap doc-layout">
      <article class="prose">
{rendered}
      </article>
      <aside class="doc-aside">
        <h2>Skill contract</h2>
        <ul class="aside-meta">
          <li><span>Identifier</span><code>{html.escape(sk['name'])}</code></li>
          <li><span>Layer</span><strong>{html.escape(sk['category_label'])}</strong></li>
          <li><span>Source</span><a href="{github_file}" target="_blank" rel="noopener noreferrer">SKILL.md</a></li>
        </ul>
        <h2>Bundled scripts</h2>
        <ul class="aside-meta">{scripts_html}</ul>
        <h2>References</h2>
        <ul class="aside-meta">{refs_html}</ul>
        <h2>Data assets</h2>
        <ul class="aside-meta">{assets_html}</ul>
      </aside>
    </div>
"""
    return render_shell(
        title=f"{sk['title']} ({sk['name']}) | Polis",
        description=sk["description"][:155],
        canonical_path=f"skills/{sk['name']}",
        base_url=base_url,
        rel_root=rel_root,
        body_html=body,
        active_nav="skills",
    )


def build_scenario_page(sc: dict[str, Any], base_url: str) -> str:
    rel_root = "../../"
    rendered = md.markdown_to_html(sc["scenario_md"], drop_h1=True)
    econ = sc["country"]["economy"]
    github_dir = f"{REPO_URL}/tree/main/scenarios/{sc['slug']}"

    body = f"""    <section class="doc-hero">
      <div class="wrap">
        <div class="breadcrumb"><a href="{rel_root}">Polis</a> / <a href="{rel_root}#scenarios">Scenarios</a> / {html.escape(sc['slug'])}</div>
        <h1>{html.escape(sc['title'])}</h1>
        <p>{html.escape(sc['player_name'])} ({html.escape(sc['player_title'])}) in {html.escape(sc['country_name'])} on {html.escape(sc['current_date'])}.</p>
      </div>
    </section>

    <div class="wrap doc-layout">
      <article class="prose">
{rendered}
      </article>
      <aside class="doc-aside">
        <h2>Campaign snapshot</h2>
        <ul class="aside-meta">
          <li><span>Scenario mode</span><strong>{html.escape(sc['scenario_type'])}</strong></li>
          <li><span>Tick day</span><strong>{sc['tick_day']}</strong></li>
          <li><span>Regime</span><strong>{html.escape(sc['regime_type'])}</strong></li>
          <li><span>Clearance</span><code>{html.escape(sc['clearance'])}</code></li>
          <li><span>GDP</span><strong>${econ['gdp_usd_billions']:,.1f}B</strong></li>
          <li><span>Inflation</span><strong>{econ['inflation_pct']}%</strong></li>
          <li><span>Debt / GDP</span><strong>{econ['debt_to_gdp_pct']}%</strong></li>
        </ul>
        <a class="btn-primary" style="width:100%;text-align:center;" href="{github_dir}" target="_blank" rel="noopener noreferrer">Browse scenario files</a>
      </aside>
    </div>
"""
    return render_shell(
        title=f"{sc['title']} | Polis Scenarios",
        description=f"Runnable Polis political simulation scenario: {sc['title']} in {sc['country_name']}.",
        canonical_path=f"scenarios/{sc['slug']}",
        base_url=base_url,
        rel_root=rel_root,
        body_html=body,
        active_nav="scenarios",
    )


def build_doc_page(slug: str, nav_key: str, title: str, lead: str, src_path: Path, base_url: str) -> str:
    rel_root = "../"
    github_file = f"{GITHUB_BLOB}/{src_path.relative_to(REPO_ROOT).as_posix()}"

    def rewrite_link(href: str) -> str:
        if href.startswith(("http://", "https://", "#", "mailto:")):
            return href
        return f"{REPO_URL}/blob/main/{href.lstrip('./')}"

    rendered = md.markdown_to_html(src_path.read_text(encoding="utf-8"), link_rewriter=rewrite_link, drop_h1=True)
    diagram_block = (
        '<figure class="arch-diagram-plate">'
        f'<img src="{rel_root}assets/architecture-diagram.svg" alt="Polis five-stage authoritative turn pipeline and four-layer skill architecture">'
        "</figure>\n"
        if slug == "architecture"
        else ""
    )
    body = f"""    <section class="doc-hero">
      <div class="wrap">
        <div class="breadcrumb"><a href="{rel_root}">Polis</a> / {html.escape(title)}</div>
        <h1>{html.escape(title)}</h1>
        <p>{html.escape(lead)}</p>
      </div>
    </section>
    <div class="wrap doc-layout">
      <article class="prose">
{diagram_block}{rendered}
      </article>
      <aside class="doc-aside">
        <h2>Document source</h2>
        <ul class="aside-meta">
          <li><span>Repository file</span><a href="{github_file}" target="_blank" rel="noopener noreferrer">{html.escape(src_path.name)}</a></li>
          <li><span>Schema target</span><code>v1.0.0</code></li>
        </ul>
        <a class="btn-primary" style="width:100%;text-align:center;" href="{rel_root}#skills">Browse 30 skills</a>
      </aside>
    </div>
"""
    return render_shell(
        title=f"{title} | Polis",
        description=lead[:155],
        canonical_path=slug,
        base_url=base_url,
        rel_root=rel_root,
        body_html=body,
        active_nav=nav_key,
    )


def generate_site(out_dir: Path, base_url: str, clean: bool) -> dict[str, Any]:
    out_dir = out_dir.resolve()
    if out_dir.exists() and any(out_dir.iterdir()):
        if not clean:
            raise FileExistsError(f"Output directory is non-empty (pass --clean): {out_dir}")
        if not (out_dir / OUTPUT_MARKER).is_file():
            raise ValueError(f"Refusing to clean {out_dir}: missing {OUTPUT_MARKER} ownership marker")
        shutil.rmtree(out_dir)

    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / OUTPUT_MARKER).write_text("polis static site output v1\n", encoding="utf-8")
    (out_dir / ".nojekyll").write_text("", encoding="utf-8")

    # Copy static assets
    assets_out = out_dir / "assets"
    assets_out.mkdir(parents=True, exist_ok=True)
    shutil.copy2(SITE_SRC / "styles.css", assets_out / "styles.css")
    shutil.copy2(SITE_SRC / "app.js", assets_out / "app.js")
    shutil.copy2(SITE_SRC / "favicon.svg", assets_out / "favicon.svg")
    shutil.copy2(SITE_SRC / "art" / "chamber-hero.jpg", assets_out / "chamber-hero.jpg")
    shutil.copy2(SITE_SRC / "art" / "og-banner.jpg", assets_out / "og-banner.jpg")
    shutil.copy2(SITE_SRC / "art" / "living-world-showcase.jpg", assets_out / "living-world-showcase.jpg")
    shutil.copy2(SITE_SRC / "art" / "epistemic-layers-showcase.jpg", assets_out / "epistemic-layers-showcase.jpg")
    shutil.copy2(SITE_SRC / "art" / "architecture-diagram.svg", assets_out / "architecture-diagram.svg")

    skills = collect_skills()
    scenarios = collect_scenarios()
    names_db = json.loads((REPO_ROOT / "skills" / "runtime" / "sim-anti-slop" / "assets" / "banned-names.json").read_text(encoding="utf-8"))["entries"]
    phrases_db = json.loads((REPO_ROOT / "skills" / "runtime" / "sim-anti-slop" / "assets" / "banned-phrases.json").read_text(encoding="utf-8"))["entries"]

    embedded_data = {
        "desk_scenarios": build_desk_payload(scenarios),
        "slop": {
            "names": [{"entry": e["entry"], "category": e["category"], "policy": e["policy"], "reason": e["reason"], "source": e["source"]} for e in names_db],
            "phrases": [{"entry": e["entry"], "regex": e.get("regex", ""), "category": e["category"], "policy": e["policy"], "reason": e["reason"], "source": e["source"]} for e in phrases_db],
        },
    }
    safe_json = json.dumps(embedded_data, ensure_ascii=False).replace("</", "<\\/")
    inline_script = f'  <script id="polis-site-data" type="application/json">{safe_json}</script>'

    # Index page
    home_html = render_shell(
        title="Polis — Political & Geopolitical Roleplaying Simulation Skills",
        description="Modular Agent Skills ecosystem of 30 portable playbooks turning any LLM into a persistent, day-by-day political and geopolitical simulator.",
        canonical_path="",
        base_url=base_url,
        rel_root="",
        body_html=build_home_body(skills, scenarios, len(names_db), len(phrases_db)),
        active_nav="desk",
        inline_json_script=inline_script,
    )
    (out_dir / "index.html").write_text(home_html, encoding="utf-8")

    urls = [f"{base_url.rstrip('/')}/"]

    # Skill pages
    for sk in skills:
        dest = out_dir / "skills" / sk["name"]
        dest.mkdir(parents=True, exist_ok=True)
        (dest / "index.html").write_text(build_skill_page(sk, base_url), encoding="utf-8")
        urls.append(f"{base_url.rstrip('/')}/skills/{sk['name']}/")

    # Scenario pages
    for sc in scenarios:
        dest = out_dir / "scenarios" / sc["slug"]
        dest.mkdir(parents=True, exist_ok=True)
        (dest / "index.html").write_text(build_scenario_page(sc, base_url), encoding="utf-8")
        urls.append(f"{base_url.rstrip('/')}/scenarios/{sc['slug']}/")

    # Architecture & Commands pages
    arch_dir = out_dir / "architecture"
    arch_dir.mkdir(parents=True, exist_ok=True)
    (arch_dir / "index.html").write_text(
        build_doc_page(
            "architecture",
            "architecture",
            "Simulation Architecture",
            "Layered skill topology, five epistemic knowledge layers, authoritative validation pipeline, and persistent disk state contracts.",
            REPO_ROOT / "ARCHITECTURE.md",
            base_url,
        ),
        encoding="utf-8",
    )
    urls.append(f"{base_url.rstrip('/')}/architecture/")

    cmd_dir = out_dir / "commands"
    cmd_dir.mkdir(parents=True, exist_ok=True)
    (cmd_dir / "index.html").write_text(
        build_doc_page(
            "commands",
            "commands",
            "Command Registry",
            "Natural-language and shorthand commands across time control, information dossiers, interactions, save management, and auditable sandbox cheats.",
            REPO_ROOT / "polis" / "references" / "command-registry.md",
            base_url,
        ),
        encoding="utf-8",
    )
    urls.append(f"{base_url.rstrip('/')}/commands/")

    # sitemap.xml & robots.txt
    sitemap_entries = "\n".join(f"  <url><loc>{html.escape(u)}</loc></url>" for u in urls)
    (out_dir / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{sitemap_entries}\n"
        "</urlset>\n",
        encoding="utf-8",
    )
    (out_dir / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\nSitemap: {base_url.rstrip('/')}/sitemap.xml\n",
        encoding="utf-8",
    )

    return {
        "out_dir": str(out_dir),
        "pages_generated": len(urls),
        "skills": len(skills),
        "scenarios": len(scenarios),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build the Polis static GitHub Pages documentation site.")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT, help="Output directory (default: _site).")
    parser.add_argument("--base-url", default=DEFAULT_BASE_URL, help="Canonical site base URL.")
    parser.add_argument("--clean", action="store_true", help="Clean existing Polis output directory before writing.")
    args = parser.parse_args(argv)
    try:
        summary = generate_site(args.out, args.base_url, clean=args.clean)
    except (FileExistsError, FileNotFoundError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    print(
        f"Generated {summary['pages_generated']} HTML pages "
        f"({summary['skills']} skills, {summary['scenarios']} scenarios) into {summary['out_dir']}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
