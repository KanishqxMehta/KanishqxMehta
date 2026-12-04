#!/usr/bin/env python3
"""Fetch latest public repos for KanishqxMehta and generate matched 410x348 dark/light Recent Activity SVG cards."""

from __future__ import annotations

import datetime as dt
import json
import os
import textwrap
import urllib.request
import xml.etree.ElementTree as ET
from html import escape
from pathlib import Path

USER = "KanishqxMehta"
ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"
MAX_ITEMS = 5

FONT_SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Roboto, Helvetica, Arial, sans-serif"
FONT_MONO = "'SFMono-Regular', ui-monospace, Menlo, Monaco, Consolas, 'Liberation Mono', monospace"

# Hide coursework, scratch repos, and take-home assignment slugs from hiring profile
SKIP_PREFIXES = (
    "SIT",
    "9.2HD",
    "calculator",
    "reactualtor",
    "Mini_CSS",
    "my-app",
    "Counter",
    "Full_Stack",
    "VedaAI-Assignment",
    "Final_project",
    "BlinkName",
    "Sunlight-Detector",
    "ToDo-App",
    "Nike",
    "EmployeeRoster",
    "swift-projects",
)

CURATED_META: dict[str, tuple[str, str]] = {
    "Portfolio.OS": ("Portfolio.OS", "AI SaaS turning resumes into live portfolios"),
    "Voxyn": ("Voxyn · iOS", "AI public-speaking coach on Apple App Store"),
    "restraunt_system": ("Restaurant POS", "Full-stack ordering & kitchen workflow system"),
    "Invoice-System": ("Invoice System", "Automated billing & invoice workflow platform"),
    "ai-resume-analyzer": ("AI Resume Analyzer", "LLM resume scoring & structured feedback tool"),
    "FMS": ("FMS · Fleet Sync", "Sub-second iOS fleet platform (Infosys Lead)"),
    "TouchTherapy": ("Touch Therapy", "On-device Apple Vision stroke rehab iOS app"),
    "robot-controller-api": ("Robot Controller API", "RESTful navigation backend in C# / .NET"),
}

LANG_COLORS = {
    "TypeScript": "#3178c6",
    "JavaScript": "#f1e05a",
    "Swift": "#f05138",
    "Python": "#3572A5",
    "C#": "#178600",
    "C++": "#f34b7d",
    "Java": "#b07219",
}

THEMES = {
    "dark": {
        "bg": "#0d1117",
        "bg2": "#161b22",
        "header": "#161b22",
        "border": "#30363d",
        "fg": "#e6edf3",
        "muted": "#8b949e",
        "cyan": "#00c2c6",
        "green": "#3fb950",
    },
    "light": {
        "bg": "#ffffff",
        "bg2": "#f6f8fa",
        "header": "#eaeef2",
        "border": "#d0d7de",
        "fg": "#1f2328",
        "muted": "#57606a",
        "cyan": "#008b8f",
        "green": "#1a7f37",
    },
}


def fetch_repos() -> list[dict]:
    url = f"https://api.github.com/users/{USER}/repos?sort=pushed&per_page=40&type=owner"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": f"{USER}-profile-updater",
    }
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def format_month(iso_str: str) -> str:
    if not iso_str:
        return ""
    try:
        d = dt.date.fromisoformat(iso_str[:10])
        return d.strftime("%b %Y")
    except ValueError:
        return iso_str[:7]


def build_activity_svg(mode: str, items: list[dict]) -> str:
    t = THEMES[mode]
    row_nodes = []

    for idx, item in enumerate(items):
        cy = 68 + idx * 49
        is_first = idx == 0
        dot_color = t["green"] if is_first else t["cyan"]
        halo = (
            f'<circle class="ping" cx="26" cy="{cy}" r="6" fill="none" stroke="{t["green"]}" stroke-width="1.6"/>'
            if is_first
            else ""
        )
        lang = item["lang"]
        lang_color = LANG_COLORS.get(lang, t["cyan"])
        lang_pill = ""
        if lang:
            title_approx_w = len(item["title"]) * 7.6
            lx = min(44 + title_approx_w + 10, 245)
            lw = int(len(lang) * 6.2 + 20)
            lang_pill = (
                f'<g transform="translate({lx:.1f}, {cy - 11})">'
                f'<rect width="{lw}" height="17" rx="8.5" fill="{t["bg"]}" stroke="{t["border"]}"/>'
                f'<circle cx="9" cy="8.5" r="3.2" fill="{lang_color}"/>'
                f'<text x="16" y="12" font-family="{FONT_MONO}" font-size="9.5" font-weight="600" fill="{t["muted"]}">{escape(lang)}</text>'
                f"</g>"
            )

        row_nodes.append(
            f"{halo}"
            f'<circle cx="26" cy="{cy}" r="4.2" fill="{dot_color}"/>'
            f'<text x="44" y="{cy + 3.5}" font-family="{FONT_SANS}" font-size="13" font-weight="700" fill="{t["fg"]}">{escape(item["title"])}</text>'
            f"{lang_pill}"
            f'<text x="390" y="{cy + 3}" text-anchor="end" font-family="{FONT_MONO}" font-size="10" font-weight="600" fill="{t["muted"]}">{escape(item["date"])}</text>'
            f'<text x="44" y="{cy + 21}" font-family="{FONT_SANS}" font-size="11.2" fill="{t["muted"]}">{escape(item["desc"])}</text>'
        )

    last_cy = 68 + max(len(items) - 1, 0) * 49

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 410 348" width="410" height="348" role="img" aria-label="Recent engineering activity across Kanishq Mehta's public repositories">
  <style>
    .live {{ animation: blink 2s ease-in-out infinite; }}
    .ping {{
      transform-box: fill-box;
      transform-origin: center;
      animation: ripple 2.2s ease-out infinite;
    }}
    @keyframes blink {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.3; }}
    }}
    @keyframes ripple {{
      0% {{ transform: scale(0.8); opacity: 0.9; }}
      100% {{ transform: scale(2.2); opacity: 0; }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      .live, .ping {{ animation: none; }}
    }}
  </style>

  <rect x="1.5" y="1.5" width="407" height="345" rx="14" fill="{t['bg2']}" stroke="{t['border']}" stroke-width="1.5"/>
  <path d="M2 15 Q2 2 15 2 H395 Q408 2 408 15 V38 H2 Z" fill="{t['header']}"/>
  <line x1="2" y1="38" x2="408" y2="38" stroke="{t['border']}"/>

  <!-- Header -->
  <circle class="live" cx="22" cy="20" r="4.5" fill="{t['green']}"/>
  <text x="34" y="24" font-family="{FONT_MONO}" font-size="11" font-weight="700" fill="{t['fg']}" letter-spacing="0.4">RECENT REPOSITORY ACTIVITY</text>
  <text x="390" y="23.5" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" font-weight="600" fill="{t['cyan']}">git log -n 5</text>

  <!-- Vertical Git Commit Timeline Rail -->
  <line x1="26" y1="68" x2="26" y2="{last_cy}" stroke="{t['border']}" stroke-width="1.8" stroke-dasharray="3 3"/>

  <!-- Repo Commit Rows -->
  {"".join(row_nodes)}

  <!-- Footer -->
  <line x1="20" y1="302" x2="390" y2="302" stroke="{t['border']}" stroke-opacity="0.7"/>
  <circle cx="26" cy="324" r="3.5" fill="{t['cyan']}"/>
  <text x="36" y="327.5" font-family="{FONT_MONO}" font-size="10.2" fill="{t['muted']}">Auto-synced daily via GitHub Actions</text>
  <text x="390" y="327.5" text-anchor="end" font-family="{FONT_MONO}" font-size="10.2" font-weight="600" fill="{t['cyan']}">36 public repos ↗</text>
</svg>"""


def main() -> None:
    repos = fetch_repos()
    public_count = sum(1 for r in repos if not r.get("private"))

    selected: list[dict] = []
    for r in repos:
        name = r.get("name", "")
        if (
            name.lower() == USER.lower()
            or r.get("fork")
            or r.get("private")
            or r.get("archived")
            or any(name.startswith(pfx) for pfx in SKIP_PREFIXES)
        ):
            continue

        raw_desc = (r.get("description") or "").strip()
        lang = r.get("language") or ""
        if name in CURATED_META:
            title, desc = CURATED_META[name]
        else:
            title = name.replace("_", " ").replace("-", " ")
            desc = raw_desc or (f"{lang} engineering repository" if lang else "Active repository")

        selected.append(
            {
                "name": name,
                "title": textwrap.shorten(title, width=22, placeholder="…"),
                "desc": textwrap.shorten(desc, width=48, placeholder="…"),
                "lang": lang,
                "date": format_month(r.get("pushed_at") or ""),
            }
        )
        if len(selected) >= MAX_ITEMS:
            break

    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    for mode in ("dark", "light"):
        svg = build_activity_svg(mode, selected).replace("36 public repos", f"{max(public_count, len(selected))} repos")
        ET.fromstring(svg.encode("utf-8"))
        out = ASSETS_DIR / f"recent-activity-{mode}.svg"
        out.write_text(svg.strip() + "\n", encoding="utf-8")
        print(f"Wrote {out.name} ({out.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
