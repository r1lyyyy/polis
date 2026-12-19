#!/usr/bin/env python3
"""Verify the generated Polis static site in _site/ for broken links, assets, and coverage.

Python 3.10+ standard library only.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
HREF_SRC_RE = re.compile(r'\b(?:href|src)="([^"]+)"')


def check_site(site_dir: Path, base_url: str | None = None) -> list[str]:
    errors: list[str] = []
    if not site_dir.is_dir() or not (site_dir / "index.html").is_file():
        return [f"Missing generated site or index.html in {site_dir}"]

    # Verify all 30 skills and 10 scenarios generated
    expected_skills = ["polis"] + sorted(p.parent.name for p in (REPO_ROOT / "skills").rglob("SKILL.md"))
    for name in expected_skills:
        if not (site_dir / "skills" / name / "index.html").is_file():
            errors.append(f"Missing generated skill page: skills/{name}/index.html")

    expected_scenarios = sorted(d.name for d in (REPO_ROOT / "scenarios").iterdir() if d.is_dir())
    for slug in expected_scenarios:
        if not (site_dir / "scenarios" / slug / "index.html").is_file():
            errors.append(f"Missing generated scenario page: scenarios/{slug}/index.html")

    for req in (
        "architecture/index.html",
        "commands/index.html",
        "assets/styles.css",
        "assets/app.js",
        "assets/favicon.svg",
        "assets/chamber-hero.jpg",
        "assets/og-banner.jpg",
        "assets/living-world-showcase.jpg",
        "assets/epistemic-layers-showcase.jpg",
        "assets/architecture-diagram.svg",
        "sitemap.xml",
        "robots.txt",
        ".nojekyll",
    ):
        if not (site_dir / req).is_file():
            errors.append(f"Missing required site file: {req}")

    # Check every internal href/src across all HTML files
    html_files = sorted(site_dir.rglob("*.html"))
    for hpath in html_files:
        text = hpath.read_text(encoding="utf-8")
        rel = hpath.relative_to(site_dir).as_posix()
        if "<title>" not in text or 'rel="canonical"' not in text:
            errors.append(f"{rel}: missing <title> or canonical link")
        if re.search(r"(?:\x00TOK\d+\x00|>TOK\d+<)", text):
            errors.append(f"{rel}: unresolved Markdown placeholder token found in rendered HTML")
        if base_url and base_url.rstrip("/") not in text:
            errors.append(f"{rel}: canonical URL does not reference {base_url}")
        for target in HREF_SRC_RE.findall(text):
            if target.startswith(("http://", "https://", "mailto:", "#", "data:")):
                continue
            clean = target.split("#", 1)[0].split("?", 1)[0]
            if not clean:
                continue
            resolved = (hpath.parent / clean).resolve()
            if resolved.is_dir():
                resolved = resolved / "index.html"
            if not resolved.is_file():
                errors.append(f"{rel}: broken local link/asset {target!r}")
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify generated Polis static site.")
    parser.add_argument("site_dir", type=Path, nargs="?", default=REPO_ROOT / "_site")
    parser.add_argument("--base-url", help="Optional expected base URL in canonical links.")
    args = parser.parse_args(argv)

    errors = check_site(args.site_dir.resolve(), args.base_url)
    if errors:
        print(f"FAILED — {len(errors)} site check error(s):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1
    count = len(list(args.site_dir.resolve().rglob("*.html")))
    print(f"Site check passed: {count} HTML pages verified with 0 broken local links.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
