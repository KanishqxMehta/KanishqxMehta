#!/usr/bin/env python3
"""Refresh the <!-- recent_pushes starts --> ... <!-- recent_pushes ends --> block in README.md."""

from __future__ import annotations

import json
import os
import re
import textwrap
import urllib.request
from pathlib import Path

USER = "KanishqxMehta"
README_PATH = Path(__file__).resolve().parent.parent / "README.md"
MAX_ITEMS = 6

SKIP_PREFIXES = ("SIT", "9.2HD", "calculator", "reactualtor", "Mini_CSS", "my-app", "Counter", "Full_Stack")

CURATED_DESCRIPTIONS = {
    "Portfolio.OS": "AI platform converting resumes into live customizable portfolios",
    "Voxyn": "AI public-speaking & fluency coach shipped on the Apple App Store",
    "restraunt_system": "Full-stack TypeScript restaurant ordering & management system",
    "Invoice-System": "TypeScript invoicing, billing & workflow management platform",
    "VedaAI-Assignment": "Full-stack TypeScript web application deployed on Vercel",
    "ai-resume-analyzer": "AI-powered resume scoring & feedback analyzer in TypeScript",
    "FMS": "Real-time iOS fleet management app in SwiftUI, Firebase & MapKit",
    "TouchTherapy": "WWDC25 Swift Student Challenge Vision-guided rehab app",
    "robot-controller-api": "RESTful robot navigation & control backend built in C# / .NET",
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


def format_repo_line(repo: dict) -> str:
    name = repo["name"]
    html_url = repo["html_url"]
    pushed = (repo.get("pushed_at") or "")[:10]
    lang = repo.get("language") or ""
    raw_desc = (repo.get("description") or "").strip()
    desc = CURATED_DESCRIPTIONS.get(name) or raw_desc or (f"{lang} project" if lang else "Active repository")
    desc = textwrap.shorten(desc, width=72, placeholder="…")
    lang_badge = f" `{lang}`" if lang else ""
    return f"- **[{name}]({html_url})**{lang_badge} — {desc} · _{pushed}_"


def main() -> None:
    repos = fetch_repos()
    selected: list[str] = []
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
        selected.append(format_repo_line(r))
        if len(selected) >= MAX_ITEMS:
            break

    body = "\n".join(selected) if selected else "_Updates automatically every day from my public repos._"
    replacement = f"<!-- recent_pushes starts -->\n\n{body}\n\n<!-- recent_pushes ends -->"

    readme = README_PATH.read_text(encoding="utf-8")
    updated, count = re.subn(
        r"<!-- recent_pushes starts -->.*?<!-- recent_pushes ends -->",
        replacement,
        readme,
        flags=re.DOTALL,
    )
    if count == 0:
        raise RuntimeError("Markers <!-- recent_pushes starts/ends --> not found in README.md")
    if updated != readme:
        README_PATH.write_text(updated, encoding="utf-8")
        print(f"Updated README.md with {len(selected)} recent repos.")
    else:
        print("README.md is already up to date.")


if __name__ == "__main__":
    main()
