"""Minimal, dependency-free Markdown-to-HTML renderer for Polis documentation pages."""

from __future__ import annotations

import html
import re
from typing import Callable

HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")
UL_RE = re.compile(r"^\s*[-*+]\s+(.*)$")
OL_RE = re.compile(r"^\s*\d+\.\s+(.*)$")
TABLE_SEP_RE = re.compile(r"^\s*\|?(?:\s*:?-+:?\s*\|)+\s*:?-+:?\s*\|?\s*$")


def slugify(text: str) -> str:
    clean = re.sub(r"`([^`]+)`", r"\1", text)
    clean = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", clean)
    clean = re.sub(r"[^a-zA-Z0-9\s-]", "", clean).strip().lower()
    return re.sub(r"[-\s]+", "-", clean) or "section"


def strip_frontmatter(text: str) -> str:
    lines = text.splitlines()
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                return "\n".join(lines[i + 1 :]).lstrip("\n")
    return text


def render_inline(text: str, link_rewriter: Callable[[str], str] | None = None) -> str:
    tokens: list[str] = []

    def _stash(rendered: str) -> str:
        idx = len(tokens)
        tokens.append(rendered)
        return f"\x00TOK{idx}\x00"

    # Inline code first so brackets/asterisks inside code stay literal
    def _code_sub(m: re.Match[str]) -> str:
        return _stash(f"<code>{html.escape(m.group(1))}</code>")

    work = re.sub(r"`([^`]+)`", _code_sub, text)
    work = html.escape(work)

    # Markdown links [label](href)
    def _link_sub(m: re.Match[str]) -> str:
        label = m.group(1)
        href = html.unescape(m.group(2)).strip()
        if link_rewriter is not None:
            href = link_rewriter(href)
        safe_href = html.escape(href, quote=True)
        attrs = ' target="_blank" rel="noopener noreferrer"' if href.startswith(("http://", "https://")) else ""
        return _stash(f'<a href="{safe_href}"{attrs}>{label}</a>')

    work = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", _link_sub, work)
    work = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", work)
    work = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", work)

    for idx in range(len(tokens) - 1, -1, -1):
        work = work.replace(f"\x00TOK{idx}\x00", tokens[idx])
    return work


def _split_table_row(line: str) -> list[str]:
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|"):
        stripped = stripped[:-1]
    return [cell.strip() for cell in stripped.split("|")]


def markdown_to_html(text: str, link_rewriter: Callable[[str], str] | None = None, drop_h1: bool = False) -> str:
    body = strip_frontmatter(text)
    lines = body.splitlines()
    out: list[str] = []
    i = 0
    n = len(lines)
    seen_slugs: dict[str, int] = {}

    def _unique_slug(raw: str) -> str:
        base = slugify(raw)
        count = seen_slugs.get(base, 0)
        seen_slugs[base] = count + 1
        return base if count == 0 else f"{base}-{count}"

    while i < n:
        line = lines[i]
        stripped = line.strip()
        if not stripped:
            i += 1
            continue

        # Fenced code block
        if stripped.startswith("```"):
            lang = stripped[3:].strip()
            code_lines: list[str] = []
            i += 1
            while i < n and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i])
                i += 1
            if i < n:
                i += 1
            lang_cls = f' class="lang-{html.escape(lang)}"' if lang else ""
            out.append(f"<pre><code{lang_cls}>{html.escape(chr(10).join(code_lines))}</code></pre>")
            continue

        # Horizontal rule
        if stripped in {"---", "***", "___"}:
            out.append("<hr>")
            i += 1
            continue

        # Headings
        hm = HEADING_RE.match(stripped)
        if hm:
            level = len(hm.group(1))
            raw_title = hm.group(2).strip()
            i += 1
            if drop_h1 and level == 1:
                continue
            sid = _unique_slug(raw_title)
            out.append(f'<h{level} id="{sid}">{render_inline(raw_title, link_rewriter)}</h{level}>')
            continue

        # Blockquote
        if stripped.startswith(">"):
            quote_lines: list[str] = []
            while i < n and lines[i].strip().startswith(">"):
                quote_lines.append(lines[i].strip().lstrip(">").strip())
                i += 1
            out.append(f"<blockquote><p>{render_inline(' '.join(quote_lines), link_rewriter)}</p></blockquote>")
            continue

        # Table
        if "|" in stripped and i + 1 < n and TABLE_SEP_RE.match(lines[i + 1].strip()):
            headers = _split_table_row(lines[i])
            i += 2
            rows: list[list[str]] = []
            while i < n and lines[i].strip() and "|" in lines[i]:
                rows.append(_split_table_row(lines[i]))
                i += 1
            thead = "".join(f"<th>{render_inline(h, link_rewriter)}</th>" for h in headers)
            tbody_rows = []
            for row in rows:
                padded = row + [""] * max(0, len(headers) - len(row))
                tds = "".join(f"<td>{render_inline(c, link_rewriter)}</td>" for c in padded[: len(headers)])
                tbody_rows.append(f"<tr>{tds}</tr>")
            out.append(
                f'<div class="table-wrap"><table><thead><tr>{thead}</tr></thead>'
                f'<tbody>{"".join(tbody_rows)}</tbody></table></div>'
            )
            continue

        # Unordered list
        if UL_RE.match(line):
            items: list[str] = []
            while i < n:
                m = UL_RE.match(lines[i])
                if m:
                    items.append(m.group(1).strip())
                    i += 1
                elif lines[i].startswith(("  ", "\t")) and items:
                    items[-1] += " " + lines[i].strip()
                    i += 1
                else:
                    break
            lis = "".join(f"<li>{render_inline(it, link_rewriter)}</li>" for it in items)
            out.append(f"<ul>{lis}</ul>")
            continue

        # Ordered list
        if OL_RE.match(line):
            items = []
            while i < n:
                m = OL_RE.match(lines[i])
                if m:
                    items.append(m.group(1).strip())
                    i += 1
                elif lines[i].startswith(("  ", "\t")) and items:
                    items[-1] += " " + lines[i].strip()
                    i += 1
                else:
                    break
            lis = "".join(f"<li>{render_inline(it, link_rewriter)}</li>" for it in items)
            out.append(f"<ol>{lis}</ol>")
            continue

        # Paragraph
        para: list[str] = [stripped]
        i += 1
        while i < n:
            nxt = lines[i].strip()
            if (
                not nxt
                or nxt.startswith(("```", ">", "#"))
                or nxt in {"---", "***", "___"}
                or UL_RE.match(lines[i])
                or OL_RE.match(lines[i])
                or ("|" in nxt and i + 1 < n and TABLE_SEP_RE.match(lines[i + 1].strip()))
            ):
                break
            para.append(nxt)
            i += 1
        out.append(f"<p>{render_inline(' '.join(para), link_rewriter)}</p>")

    return "\n".join(out)
