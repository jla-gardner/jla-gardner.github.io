#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "pyyaml>=6.0",
#     "markdown>=3.6",
# ]
# ///
"""Build static index.html from YAML/Markdown files in content/.

Usage:
    uv run scripts/build.py            # Build index.html
    uv run scripts/build.py --serve    # Build and serve locally on :8000
"""

from __future__ import annotations

import argparse
import html
import http.server
import re
import socketserver
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

import markdown
import yaml

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
SRC = ROOT / "src"
OUT = ROOT / "index.html"

# Crisp 16x16 monochrome SVG icon symbols (inherit currentColor for light/dark mode)
SVG_SPRITE = """<svg xmlns="http://www.w3.org/2000/svg" style="display:none" aria-hidden="true">
  <symbol id="icon-github" viewBox="0 0 16 16" fill="currentColor">
    <path d="M8 0.3a7.8 7.8 0 0 0-2.46 15.2c.39.07.53-.17.53-.37v-1.3c-2.16.47-2.62-1.04-2.62-1.04-.35-.9-.86-1.14-.86-1.14-.7-.48.05-.47.05-.47.78.05 1.19.8 1.19.8.69 1.18 1.82.84 2.26.64.07-.5.27-.84.49-1.03-1.73-.2-3.54-.86-3.54-3.84 0-.85.3-1.54.8-2.09-.08-.2-.35-.99.08-2.06 0 0 .65-.21 2.14.8a7.4 7.4 0 0 1 3.9 0c1.49-1.01 2.14-.8 2.14-.8.43 1.07.16 1.86.08 2.06.5.55.8 1.24.8 2.09 0 2.99-1.82 3.64-3.55 3.83.28.24.53.72.53 1.45v2.15c0 .21.14.45.54.37A7.8 7.8 0 0 0 8 .3Z"/>
  </symbol>
  <symbol id="icon-scholar" viewBox="0 0 16 16" fill="currentColor">
    <path d="M8 1.5 1 5.2 8 8.9l5.6-3v4.4h1.2V5.2L8 1.5ZM3.5 7.9v3.2c0 1.4 2 2.6 4.5 2.6s4.5-1.2 4.5-2.6V7.9L8 10.3 3.5 7.9Z"/>
  </symbol>
  <symbol id="icon-linkedin" viewBox="0 0 16 16" fill="currentColor">
    <path d="M13.6 1H2.4C1.6 1 1 1.6 1 2.4v11.2c0 .8.6 1.4 1.4 1.4h11.2c.8 0 1.4-.6 1.4-1.4V2.4c0-.8-.6-1.4-1.4-1.4ZM5.2 12.8H3.1V6.3h2.1v6.5ZM4.1 5.4a1.2 1.2 0 1 1 0-2.4 1.2 1.2 0 0 1 0 2.4Zm8.7 7.4h-2.1V9.5c0-.8 0-1.8-1.1-1.8s-1.3.9-1.3 1.7v3.4H6.2V6.3h2v.9h.03c.28-.53.97-1.1 2-1.1 2.14 0 2.54 1.4 2.54 3.2v3.5Z"/>
  </symbol>
  <symbol id="icon-x" viewBox="0 0 16 16" fill="currentColor">
    <path d="M12.6 1.5h2.3l-5 5.7 5.9 7.8h-4.6l-3.6-4.7-4.1 4.7H1.2l5.4-6.1L.9 1.5h4.7l3.3 4.3 3.7-4.3Zm-.8 12.1h1.3L4.7 2.8H3.3l8.5 10.8Z"/>
  </symbol>
  <symbol id="icon-microsoft" viewBox="0 0 16 16" fill="currentColor">
    <path d="M1.5 1.5h6v6h-6v-6Zm7 0h6v6h-6v-6Zm-7 7h6v6h-6v-6Zm7 0h6v6h-6v-6Z"/>
  </symbol>
  <symbol id="icon-molecule" viewBox="0 0 16 16">
    <g stroke="currentColor" stroke-width="1.35" stroke-linecap="round">
      <line x1="8" y1="8.2" x2="7.2" y2="2.3"/>
      <line x1="8" y1="8.2" x2="2.6" y2="11.9"/>
      <line x1="8" y1="8.2" x2="13.4" y2="11.2"/>
    </g>
    <circle cx="8" cy="8.2" r="2.65" fill="currentColor"/>
    <circle cx="7.2" cy="2.3" r="1.9" fill="currentColor"/>
    <circle cx="2.6" cy="11.9" r="2.05" fill="currentColor"/>
    <circle cx="13.4" cy="11.2" r="2.15" fill="currentColor"/>
    <g fill="var(--bg)" opacity="0.62">
      <circle cx="7.1" cy="7.3" r="0.72"/>
      <circle cx="6.55" cy="1.7" r="0.5"/>
      <circle cx="1.95" cy="11.25" r="0.55"/>
      <circle cx="12.7" cy="10.5" r="0.58"/>
    </g>
  </symbol>
  <symbol id="icon-valence" viewBox="0 0 16 16" fill="currentColor">
    <circle cx="8" cy="1.8" r="1.05"/><circle cx="10.7" cy="3.35" r="1.05"/><circle cx="13.4" cy="4.9" r="1.05"/>
    <circle cx="13.4" cy="8" r="1.05"/><circle cx="13.4" cy="11.1" r="1.05"/><circle cx="10.7" cy="12.65" r="1.05"/>
    <circle cx="8" cy="14.2" r="1.05"/><circle cx="5.3" cy="12.65" r="1.05"/><circle cx="2.6" cy="11.1" r="1.05"/>
    <circle cx="2.6" cy="8" r="1.05"/><circle cx="2.6" cy="4.9" r="1.05"/><circle cx="5.3" cy="3.35" r="1.05"/>
    <circle cx="9.75" cy="5" r="0.72" opacity="0.72"/><circle cx="11.5" cy="8" r="0.72" opacity="0.72"/>
    <circle cx="9.75" cy="11" r="0.72" opacity="0.72"/><circle cx="6.25" cy="11" r="0.72" opacity="0.72"/>
    <circle cx="4.5" cy="8" r="0.72" opacity="0.72"/><circle cx="6.25" cy="5" r="0.72" opacity="0.72"/>
  </symbol>
  <symbol id="icon-earth" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.35" stroke-linecap="round" stroke-linejoin="round">
    <circle cx="8" cy="8" r="6.2"/>
    <ellipse cx="8" cy="8" rx="2.9" ry="6.2"/>
    <path d="M2.1 8h11.8M2.9 5.2h10.2M2.9 10.8h10.2"/>
  </symbol>
  <symbol id="icon-ocado" viewBox="-0.5 4.5 35.8 35" fill="currentColor">
    <path d="M34.3,20.5l-2.7-4.6-8.4,14.5h7.1l3.9-6.8c.5-.9.5-2.1,0-3Z"/>
    <path d="M27.5,21l3.5-6.1-3.9-6.8c-.5-.9-1.5-1.5-2.6-1.5h-5.4l8.4,14.5Z"/>
    <path d="M11.4,13.6h-7.1L.4,20.5c-.5.9-.5,2.1,0,3l2.7,4.6,8.4-14.5Z"/>
    <path d="M7.2,22.9l-3.5,6.1,3.9,6.8c.5.9,1.5,1.5,2.6,1.5h5.4l-8.4-14.5Z"/>
    <path d="M21.6,12.7l-3.5-6.1h-7.9c-1.1,0-2.1.6-2.6,1.5l-2.7,4.6h16.7Z"/>
    <path d="M13.1,31.3l3.5,6.1h7.9c1.1,0,2.1-.6,2.6-1.5l2.7-4.6H13.1Z"/>
  </symbol>
  <symbol id="icon-lesswrong" viewBox="0 0 18 16">
    <text x="9" y="12.6" text-anchor="middle" font-family="Spectral, Georgia, serif" font-size="11.5" font-weight="600" letter-spacing="-0.06em" fill="currentColor">LW</text>
  </symbol>
  <symbol id="icon-snitch" viewBox="0 0 18 14" fill="currentColor">
    <circle cx="9" cy="8.6" r="2.6"/>
    <path d="M6.6 7.8C5 5.4 2.7 3.6.7 3.2c.6 1.5 1.8 2.8 3.2 3.6-1-.1-2-.1-2.8.3.9.9 2.2 1.4 3.5 1.5-.7.4-1.4.8-2 1.3 1.4.2 2.9-.2 4-1.1Z"/>
    <path d="M11.4 7.8c1.6-2.4 3.9-4.2 5.9-4.6-.6 1.5-1.8 2.8-3.2 3.6 1-.1 2-.1 2.8.3-.9.9-2.2 1.4-3.5 1.5.7.4 1.4.8 2 1.3-1.4.2-2.9-.2-4-1.1Z"/>
  </symbol>
  <symbol id="icon-gwern" viewBox="216.94 66.3 394.583 464.467" fill="currentColor">
    <path d="m 602.7,284.5 c -7.3,-20.2 -19.5,-38 -38.1,-48.5 -21.2,-12 -48.5,-12.1 -69.8,-0.3 14.1,-14.8 24.4,-34.4 27.4,-54.7 3.3,-22.3 0.3,-48.6 11.9,-65.2 17.3,-24.8 57.5,-24.5 74.4,-49.5 -17.8,2.5 -38.2,2.7 -53.3,3.6 -21.7,1.3 -40.1,4.8 -50.1,19.8 -11.4,17.1 -9.1,39.4 -9.8,59.9 -1.4,40 -16,77.2 -45.4,104 5.1,7.1 10.2,14.1 15.3,21.2 14.9,-8.5 30.1,-17.2 46.9,-20.7 16.8,-3.5 35.7,-1.2 48.5,10.2 11.9,10.6 16.7,27.1 19,42.8 8,54.2 -9.2,114.2 -52.5,147.8 -23.9,18.5 -53.8,27.9 -83.8,31.2 -25.6,2.8 -52.5,1.2 -75.4,-10.5 -22.7,-11.5 -40,-32.1 -51.1,-55 -11.1,-22.9 -16.7,-48.1 -20.5,-73.3 -10.4,-69 -7.7,-142.5 24.5,-204.4 7.6,-14.6 20.2,-30.2 36.5,-28.6 12.8,1.2 21.6,12.1 29,22.7 -14.8,15.9 -33.7,30 -35.6,50.1 -1,10.2 2.3,20.2 5.4,30 12.6,39.6 25.3,79.1 37.9,118.7 6.1,19.1 12.3,39.5 7.5,59 -3.9,16.1 -15.6,30.2 -30.7,37 19.7,-2.6 39.6,-6.3 57.2,-15.4 17.7,-9.1 33,-24.3 38.2,-43.5 4,-14.8 1.8,-30.5 -1.6,-45.4 -8.7,-38.1 -24.9,-74 -37.9,-110.9 -8.6,-24.3 -15.7,-51.5 -5.8,-75.3 5,-12.1 14,-22.1 21.2,-33 7.2,-10.9 12.8,-24.2 9.8,-37 -15.3,15.3 -30.6,30.7 -45.9,46 -12.8,-18 -31.8,-32.7 -53.7,-35.9 -19.2,-2.8 -39,3.7 -55,14.8 -15.9,11.1 -28.3,26.7 -38.6,43.2 -44.7,71.9 -50.5,163 -31.6,245.6 7.9,34.7 20.6,69.7 45.2,95.5 29.6,31.1 73.3,45.2 116,49.1 40.2,3.6 81.9,-1 118.4,-18.4 36.9,-17.5 67.6,-48 85.5,-84.8 14.4,-29.7 20.5,-63.1 19.1,-96.1 -0.7,-15.4 -3.4,-31.2 -8.6,-45.8 z"/>
  </symbol>
  <symbol id="icon-tpp" viewBox="0 0 16 16" fill="currentColor">
    <path d="M1.8 2.5C5.5.7 9.2 1.4 11.3 3.7 9.5 5.4 8.3 7.3 7.6 9.3 7.3 6.6 5.2 3.9 1.8 2.5Z"/>
    <path d="M10.3 2.1c1.7-1.1 3.6-.9 4.9.4-1.4-.1-2.5.3-3.4 1-.4-.6-.9-1-1.5-1.4Z"/>
    <path d="M6.8 8.2c.3 1 .4 1.9.4 2.6-.7 1.4-1 2.9-1.1 4.7-.4-1.5-1.2-2.7-2.1-3.7 1-1.3 2-2.5 2.8-3.6Z"/>
  </symbol>
  <symbol id="icon-paper" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.35" stroke-linecap="round" stroke-linejoin="round">
    <path d="M3.5 1.8h6l3 3v9.4a.8.8 0 0 1-.8.8H3.5a.8.8 0 0 1-.8-.8V2.6a.8.8 0 0 1 .8-.8Z"/>
    <path d="M9.5 1.8v3h3M5.3 8h5.4M5.3 10.8h5.4"/>
  </symbol>
  <symbol id="icon-arxiv" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.45" stroke-linecap="round">
    <path d="M3.5 2.5 12.5 13.5M12.5 2.5 3.5 13.5"/>
  </symbol>
  <symbol id="icon-person" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round">
    <circle cx="8" cy="5.2" r="2.7"/>
    <path d="M2.8 13.8c.5-2.7 2.5-4.1 5.2-4.1s4.7 1.4 5.2 4.1"/>
  </symbol>
  <symbol id="icon-book" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.35" stroke-linecap="round" stroke-linejoin="round">
    <path d="M2.5 3.2c1.6-.6 3.7-.6 5.5.6 1.8-1.2 3.9-1.2 5.5-.6v9.6c-1.6-.6-3.7-.6-5.5.6-1.8-1.2-3.9-1.2-5.5-.6V3.2Z"/>
    <path d="M8 3.8v9.6"/>
  </symbol>
  <symbol id="icon-external" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round">
    <path d="M6.2 3.2H3.5a1 1 0 0 0-1 1v8.3a1 1 0 0 0 1 1h8.3a1 1 0 0 0 1-1V9.8"/>
    <path d="M9.5 2.5h4v4M7.2 8.8l6.3-6.3"/>
  </symbol>
</svg>"""


def infer_icon(url: str, label: str = "") -> str | None:
    """Pick a subtle monochrome icon ID based on destination URL or link label."""
    host = urlparse(url).netloc.lower()
    lower_label = label.lower()
    if host == "github.com" or host.endswith(".github.com"):
        return "github"
    if "scholar.google" in host:
        return "scholar"
    if "linkedin.com" in host:
        return "linkedin"
    if host in {"x.com", "twitter.com"} or host.endswith(".x.com"):
        return "x"
    if "small-molecules" in url.lower():
        return "molecule"
    if "microsoft.com" in host:
        return "microsoft"
    if "valencelabs.com" in host:
        return "valence"
    if "syvl.earth" in host:
        return "earth"
    if "ocadogroup.com" in host:
        return "ocado"
    if "lesswrong.com" in host:
        return "lesswrong"
    if "hpmor.com" in host:
        return "snitch"
    if "gwern.net" in host:
        return "gwern"
    if "tpp-uk.com" in host:
        return "tpp"
    if "arxiv.org" in host:
        return "arxiv" if lower_label == "pre-print" else "paper"
    if "chem.ox.ac.uk/people" in url.lower() or "gncs.me" in host:
        return "person"
    if "goodreads.com" in host or "wikipedia.org" in host:
        return "book"
    if lower_label in {"paper", "thesis"} or any(
        d in host for d in ("doi.org", "nature.com", "rsc.org", "iopscience.iop.org", "ora.ox.ac.uk")
    ):
        return "paper"
    return None


def icon_svg(icon_id: str | None) -> str:
    if not icon_id:
        return ""
    return f'<svg class="link-icon" aria-hidden="true"><use href="#icon-{icon_id}"/></svg>'


def attach_icon(inner_html: str, icon_id: str | None) -> str:
    """Append an inline SVG icon bound to the final word so it never wraps alone."""
    svg = icon_svg(icon_id)
    if not svg:
        return inner_html
    match = re.search(r"(\S+)$", inner_html)
    if match:
        start = match.start(1)
        return f'{inner_html[:start]}<span class="nowrap">{match.group(1)}{svg}</span>'
    return f"{inner_html}{svg}"


def enhance_links(rendered_html: str) -> str:
    """Add target/rel and subtle SVG icons to external links in rendered Markdown."""

    def repl(match: re.Match[str]) -> str:
        href = match.group(1)
        inner = match.group(2)
        if not href.startswith(("http://", "https://")):
            return match.group(0)
        icon_id = infer_icon(href, re.sub(r"<[^>]+>", "", inner))
        return (
            f'<a href="{href}" target="_blank" rel="noopener noreferrer" '
            f'class="ext-link">{attach_icon(inner, icon_id)}</a>'
        )

    return re.sub(r'<a href="([^"]+)">(.*?)</a>', repl, rendered_html, flags=re.DOTALL)


def md_block(text: str) -> str:
    rendered = markdown.markdown(text.strip(), extensions=["smarty"])
    return enhance_links(rendered)


def md_inline(text: str) -> str:
    rendered = md_block(text)
    if rendered.startswith("<p>") and rendered.endswith("</p>") and rendered.count("<p>") == 1:
        return rendered[3:-4]
    return rendered


def ext_link(label: str, url: str, icon: str | None = None, css_class: str = "ext-link") -> str:
    chosen = icon if icon is not None else infer_icon(url, label)
    return (
        f'<a href="{html.escape(url, quote=True)}" target="_blank" '
        f'rel="noopener noreferrer" class="{css_class}">'
        f"{attach_icon(html.escape(label), chosen)}</a>"
    )


def format_authors(authors: str) -> str:
    escaped = html.escape(authors)
    return re.sub(r"\b(J\.\s*(?:L\.\s*A\.\s*)?Gardner)\b", r'<span class="me">\1</span>', escaped)


def verify_local_asset(src: str) -> None:
    path = ROOT / src
    if not path.is_file():
        raise FileNotFoundError(f"Referenced local asset does not exist: {src}")


def section_heading(section_id: str, title: str) -> str:
    return (
        f'<h2>{html.escape(title)}'
        f'<a class="section-anchor" href="#{section_id}" aria-label="Link to {html.escape(title)}">§</a>'
        f"</h2>"
    )


def render_hero(site: dict) -> str:
    avatar = site["avatar"]
    verify_local_asset(avatar["src"])
    socials = "\n          ".join(
        f'<a href="{html.escape(s["url"], quote=True)}" target="_blank" rel="noopener noreferrer">'
        f'<svg aria-hidden="true"><use href="#icon-{html.escape(s["icon"])}"/></svg>'
        f'{html.escape(s["label"])}</a>'
        for s in site["socials"]
    )
    return f"""<header class="hero">
        <img class="avatar" src="{html.escape(avatar['src'], quote=True)}" alt="{html.escape(avatar['alt'], quote=True)}" width="{avatar['width']}" height="{avatar['height']}" fetchpriority="high" decoding="async">
        <div class="hero-text">
          <h1>{html.escape(site['name'])}</h1>
          <p class="hero-role">{html.escape(site['role'])}</p>
          <div class="social-links">
            {socials}
          </div>
        </div>
      </header>"""


def render_about(site: dict, about_md: str, next_section_id: str) -> str:
    return f"""<section id="about">
        {render_hero(site)}
        <div class="prose">{md_block(about_md)}</div>
        <a class="scroll-cue" href="#{html.escape(next_section_id, quote=True)}" aria-label="Scroll to {html.escape(next_section_id)}">
          <svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
            <path d="M6 9l6 6 6-6"/>
          </svg>
        </a>
      </section>"""


def render_code(code: dict) -> str:
    items = []
    for pkg in code["packages"]:
        docs_html = ""
        if pkg.get("docs"):
            docs_html = f'<span class="package-docs">({ext_link("docs", pkg["docs"], icon="")})</span>'
        items.append(
            f"""<li class="package-item">
            <div class="package-header">
              <span class="package-name">{ext_link(pkg["name"], pkg["url"], icon="github")}</span>
              {docs_html}
            </div>
            <p class="package-desc prose">{md_inline(pkg["description"])}</p>
          </li>"""
        )
    return f"""<section id="code">
        {section_heading("code", "Code")}
        <div class="prose">{md_block(code["intro"])}</div>
        <ul class="package-list">
          {"".join(items)}
        </ul>
      </section>"""


def render_publications(pubs: dict) -> str:
    themes_html = []
    for theme in pubs["themes"]:
        papers_html = []
        for paper in theme["papers"]:
            links = " ".join(ext_link(lk["label"], lk["url"]) for lk in paper.get("links", []))
            papers_html.append(
                f"""<li class="pub-item">
              <div class="pub-title">{html.escape(paper["title"])}</div>
              <div class="pub-authors">{format_authors(paper["authors"])}</div>
              <div class="pub-meta">
                <span class="pub-venue"><em>{html.escape(paper["venue"])}</em>, {html.escape(str(paper["year"]))}</span>
                <span class="pub-links">{links}</span>
              </div>
            </li>"""
            )
        desc_html = (
            f'<p class="pub-theme-desc prose">{md_inline(theme["description"])}</p>'
            if theme.get("description")
            else ""
        )
        themes_html.append(
            f"""<div class="pub-theme">
          <h3>{html.escape(theme["title"])}</h3>
          {desc_html}
          <ul class="pub-list">
            {"".join(papers_html)}
          </ul>
        </div>"""
        )
    intro_html = (
        f'<div class="prose">{md_block(pubs["intro"])}</div>' if pubs.get("intro") else ""
    )
    return f"""<section id="publications">
        {section_heading("publications", "Publications")}
        {intro_html}
        {"".join(themes_html)}
      </section>"""


def render_experience(exp: dict) -> str:
    items = []
    for role in exp["roles"]:
        org_html = (
            ext_link(role["organisation"], role["url"])
            if role.get("url")
            else html.escape(role["organisation"])
        )
        desc_html = (
            f'<p class="entry-desc prose">{md_inline(role["description"])}</p>'
            if role.get("description")
            else ""
        )
        items.append(
            f"""<li class="entry">
            <div class="entry-period">{html.escape(str(role["period"]))}</div>
            <div class="entry-body">
              <div class="entry-header">
                <span class="entry-org">{org_html}</span>
                <span class="entry-role"> — {html.escape(role["title"])}</span>
              </div>
              {desc_html}
            </div>
          </li>"""
        )
    return f"""<section id="experience">
        {section_heading("experience", "Experience")}
        <ul class="entry-list">
          {"".join(items)}
        </ul>
      </section>"""


def render_education(edu: dict) -> str:
    degrees_html = []
    for deg in edu["degrees"]:
        thesis_html = ""
        if deg.get("thesis"):
            t = deg["thesis"]
            thesis_html = (
                f'<p class="entry-thesis prose">Thesis: '
                f'{ext_link(t["title"], t["url"], icon="paper")}</p>'
            )
        details_html = (
            f'<p class="entry-desc prose">{md_inline(deg["details"])}</p>'
            if deg.get("details")
            else ""
        )
        degrees_html.append(
            f"""<li class="entry">
            <div class="entry-period">{html.escape(str(deg["period"]))}</div>
            <div class="entry-body">
              <div class="entry-header">
                <span class="entry-org">{html.escape(deg["degree"])}</span>
                <span class="entry-role"> · {html.escape(deg["institution"])}</span>
              </div>
              {details_html}
              {thesis_html}
            </div>
          </li>"""
        )
    prizes_html = "\n          ".join(f"<li>{html.escape(p)}</li>" for p in edu["prizes"])
    return f"""<section id="education">
        {section_heading("education", "Education")}
        <ul class="entry-list">
          {"".join(degrees_html)}
        </ul>
        <h3 class="prizes-heading">Prizes &amp; scholarships</h3>
        <ul class="prize-list">
          {prizes_html}
        </ul>
      </section>"""


def render_hobbies(hobbies_md: str, gallery: list[dict]) -> str:
    photos = []
    for img in gallery:
        verify_local_asset(img["src"])
        photos.append(
            f'<img src="{html.escape(img["src"], quote=True)}" '
            f'alt="{html.escape(img["alt"], quote=True)}" '
            f'width="{img["width"]}" height="{img["height"]}" '
            f'loading="lazy" decoding="async">'
        )
    return f"""<section id="hobbies">
        {section_heading("hobbies", "Hobbies")}
        <div class="prose">{md_block(hobbies_md)}</div>
        <div class="photo-grid">
          {"".join(photos)}
        </div>
      </section>"""


def build() -> None:
    site = yaml.safe_load((CONTENT / "site.yaml").read_text(encoding="utf-8"))
    code = yaml.safe_load((CONTENT / "code.yaml").read_text(encoding="utf-8"))
    pubs = yaml.safe_load((CONTENT / "publications.yaml").read_text(encoding="utf-8"))
    exp = yaml.safe_load((CONTENT / "experience.yaml").read_text(encoding="utf-8"))
    edu = yaml.safe_load((CONTENT / "education.yaml").read_text(encoding="utf-8"))
    about_md = (CONTENT / "about.md").read_text(encoding="utf-8")
    hobbies_md = (CONTENT / "hobbies.md").read_text(encoding="utf-8")

    sections = [
        ("about", "about", render_about(site, about_md, "experience")),
        ("experience", "experience", render_experience(exp)),
        ("publications", "publications", render_publications(pubs)),
        ("education", "education", render_education(edu)),
        ("code", "code", render_code(code)),
        ("hobbies", "hobbies", render_hobbies(hobbies_md, site["hobbies_gallery"])),
    ]

    nav_links = "\n        ".join(
        f'<a href="#{sid}">{html.escape(label)}</a>' for sid, label, _ in sections
    )

    template = (SRC / "template.html").read_text(encoding="utf-8")
    css = (SRC / "styles.css").read_text(encoding="utf-8").strip()
    js = (SRC / "main.js").read_text(encoding="utf-8").strip()

    replacements = {
        "{{ site_name }}": html.escape(site["name"]),
        "{{ site_description }}": html.escape(site["description"]),
        "{{ site_url }}": html.escape(site["url"], quote=True),
        "{{ inline_css }}": css,
        "{{ inline_js }}": js,
        "{{ svg_sprite }}": SVG_SPRITE,
        "{{ nav_links }}": nav_links,
        "{{ sections_html }}": "\n      ".join(chunk for _, _, chunk in sections),
        "{{ updated_date }}": date.today().strftime("%B %Y"),
    }

    output = template
    for placeholder, value in replacements.items():
        output = output.replace(placeholder, value)

    OUT.write_text(output, encoding="utf-8")
    print(f"Built {OUT.relative_to(ROOT)} ({OUT.stat().st_size / 1024:.1f} KB)")


def serve(port: int) -> None:
    build()

    class QuietHandler(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory=str(ROOT), **kwargs)

    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("127.0.0.1", port), QuietHandler) as httpd:
        print(f"Serving at http://127.0.0.1:{port} (Ctrl+C to stop)")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass


def main() -> None:
    parser = argparse.ArgumentParser(description="Build jla-gardner.github.io")
    parser.add_argument("--serve", action="store_true", help="Serve locally after building")
    parser.add_argument("--port", type=int, default=8000, help="Port for --serve (default: 8000)")
    args = parser.parse_args()
    if args.serve:
        serve(args.port)
    else:
        build()


if __name__ == "__main__":
    main()
