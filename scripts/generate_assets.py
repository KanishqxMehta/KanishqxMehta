#!/usr/bin/env python3
"""Generate all custom CSS-animated dark/light SVG assets for KanishqxMehta's GitHub profile."""

from __future__ import annotations

import math
import xml.etree.ElementTree as ET
from html import escape
from pathlib import Path

ASSETS_DIR = Path(__file__).resolve().parent.parent / "assets"

FONT_SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Roboto, Helvetica, Arial, sans-serif"
FONT_MONO = "'SFMono-Regular', ui-monospace, Menlo, Monaco, Consolas, 'Liberation Mono', monospace"

THEMES = {
    "dark": {
        "bg": "#0d1117",
        "bg2": "#161b22",
        "bg3": "#1c2330",
        "border": "#30363d",
        "fg": "#e6edf3",
        "muted": "#8b949e",
        "subtle": "#6e7681",
        "cyan": "#00c2c6",
        "green": "#3fb950",
        "blue": "#58a6ff",
        "purple": "#a371f7",
        "gold": "#f2cc60",
        "gold2": "#d29922",
        "orange": "#f0883e",
        "pill_bg": "#121d28",
        "pill_border": "#263545",
        "term_header": "#161b22",
    },
    "light": {
        "bg": "#ffffff",
        "bg2": "#f6f8fa",
        "bg3": "#eaeef2",
        "border": "#d0d7de",
        "fg": "#1f2328",
        "muted": "#57606a",
        "subtle": "#6e7781",
        "cyan": "#008b8f",
        "green": "#1a7f37",
        "blue": "#0969da",
        "purple": "#8250df",
        "gold": "#bf8700",
        "gold2": "#9a6700",
        "orange": "#bc4c00",
        "pill_bg": "#eef6f8",
        "pill_border": "#b6dde2",
        "term_header": "#eaeef2",
    },
}


def save_svg(filename: str, content: str) -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    # Validate XML strictly so GitHub Camo renders every SVG without error
    ET.fromstring(content.encode("utf-8"))
    out = ASSETS_DIR / filename
    out.write_text(content.strip() + "\n", encoding="utf-8")
    print(f"Wrote {out.name} ({out.stat().st_size:,} bytes)")


def build_hero() -> str:
    bars = []
    n_bars = 108
    start_x = 48
    step = (1200 - 96) / n_bars
    for i in range(n_bars):
        x = start_x + i * step
        wave = 0.45 + 0.55 * abs(math.sin(i * 0.19) * math.cos(i * 0.07))
        h = round(18 + wave * 54, 1)
        y = round(296 - h, 1)
        delay = round(-(i * 0.055), 2)
        dur = round(1.35 + (i % 7) * 0.11, 2)
        bars.append(
            f'<rect class="b" x="{x:.1f}" y="{y}" width="5.5" height="{h}" rx="2.75" '
            f'fill="url(#waveGrad)" style="animation-delay:{delay}s;animation-duration:{dur}s"/>'
        )

    bars_svg = "\n    ".join(bars)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 320" width="1200" height="320" role="img" aria-label="Kanishq Mehta — Full-Stack and iOS Software Engineer">
  <defs>
    <linearGradient id="heroBg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0a0e14"/>
      <stop offset="52%" stop-color="#0b1f26"/>
      <stop offset="100%" stop-color="#0d3538"/>
    </linearGradient>
    <linearGradient id="waveGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#00c2c6"/>
      <stop offset="38%" stop-color="#3fb950"/>
      <stop offset="72%" stop-color="#58a6ff"/>
      <stop offset="100%" stop-color="#a371f7"/>
    </linearGradient>
    <linearGradient id="scanBeam" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#00c2c6" stop-opacity="0"/>
      <stop offset="50%" stop-color="#00c2c6" stop-opacity="0.12"/>
      <stop offset="100%" stop-color="#58a6ff" stop-opacity="0"/>
    </linearGradient>
    <radialGradient id="orbRight" cx="85%" cy="22%" r="45%">
      <stop offset="0%" stop-color="#00c2c6" stop-opacity="0.22"/>
      <stop offset="60%" stop-color="#3fb950" stop-opacity="0.06"/>
      <stop offset="100%" stop-color="#0d1117" stop-opacity="0"/>
    </radialGradient>
    <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M 32 0 L 0 0 0 32" fill="none" stroke="#ffffff" stroke-opacity="0.045" stroke-width="1"/>
    </pattern>
    <clipPath id="heroClip">
      <rect x="0" y="0" width="1200" height="320" rx="18"/>
    </clipPath>
  </defs>
  <style>
    .title {{ font: 800 54px {FONT_SANS}; fill: #f0f6fc; letter-spacing: -1.2px; }}
    .sub {{ font: 500 20px {FONT_SANS}; fill: #9ecbff; }}
    .meta {{ font: 600 12.5px {FONT_MONO}; fill: #7ee787; letter-spacing: 0.9px; }}
    .chip {{ font: 600 12.5px {FONT_MONO}; fill: #c9d1d9; }}
    .b {{
      transform-box: fill-box;
      transform-origin: bottom;
      animation: eq 1.6s ease-in-out infinite alternate;
    }}
    .dot {{ animation: blink 1.8s ease-in-out infinite; }}
    .scan {{ animation: sweep 6s linear infinite; }}
    .fade {{ animation: rise 0.9s ease-out both; }}
    @keyframes eq {{
      0% {{ transform: scaleY(0.32); opacity: 0.55; }}
      100% {{ transform: scaleY(1); opacity: 0.98; }}
    }}
    @keyframes blink {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.25; }}
    }}
    @keyframes sweep {{
      0% {{ transform: translateX(-280px); }}
      100% {{ transform: translateX(1260px); }}
    }}
    @keyframes rise {{
      from {{ opacity: 0; transform: translateY(8px); }}
      to {{ opacity: 1; transform: translateY(0); }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      .b, .dot, .scan, .fade {{ animation: none; }}
    }}
  </style>

  <g clip-path="url(#heroClip)">
    <rect width="1200" height="320" fill="url(#heroBg)"/>
    <rect width="1200" height="320" fill="url(#orbRight)"/>
    <rect width="1200" height="320" fill="url(#grid)"/>
    <rect class="scan" x="0" y="0" width="240" height="320" fill="url(#scanBeam)"/>

    <!-- Top status badge -->
    <g transform="translate(48, 34)">
      <rect width="346" height="30" rx="15" fill="#0d1117" fill-opacity="0.72" stroke="#2ea043" stroke-opacity="0.6"/>
      <circle class="dot" cx="18" cy="15" r="4.8" fill="#3fb950"/>
      <text class="meta" x="32" y="19.5">SHIPPING WEB &amp; iOS IN PROD · IST</text>
    </g>

    <!-- Top-right quick telemetry badges -->
    <g transform="translate(792, 34)">
      <rect width="176" height="30" rx="15" fill="#0d1117" fill-opacity="0.68" stroke="#00c2c6" stroke-opacity="0.55"/>
      <text class="chip" x="88" y="19.5" text-anchor="middle">🖥️ Portfolio.OS</text>
    </g>
    <g transform="translate(980, 34)">
      <rect width="172" height="30" rx="15" fill="#0d1117" fill-opacity="0.68" stroke="#3fb950" stroke-opacity="0.55"/>
      <text class="chip" x="86" y="19.5" text-anchor="middle">📱 Voxyn · App Store</text>
    </g>

    <!-- Headline & Subtitle -->
    <g class="fade">
      <text class="title" x="48" y="132">Kanishq Mehta</text>
      <text class="sub" x="48" y="168">Full-Stack &amp; iOS Software Engineer  ·  Next.js &amp; NestJS  ·  Native Swift  ·  Cloud &amp; CI/CD</text>
      <text x="48" y="198" font-family="{FONT_MONO}" font-size="13.5" fill="#8b949e">Full-Stack Intern @ Locofast  ·  Creator of Portfolio.OS &amp; Voxyn  ·  B.E. SE @ Chitkara (9.14 CGPA)</text>
    </g>

    <!-- Animated spectrum wave -->
    <g>
    {bars_svg}
    </g>

    <rect x="0.75" y="0.75" width="1198.5" height="318.5" rx="17.25" fill="none" stroke="#30363d" stroke-width="1.5"/>
  </g>
</svg>"""


def build_open_to_work(mode: str) -> str:
    t = THEMES[mode]
    pills = [
        ("Next.js · NestJS", t["cyan"]),
        ("Swift · SwiftUI", t["orange"]),
        ("Postgres · Supabase", t["blue"]),
        ("Docker · K8s · CI", t["purple"]),
    ]
    pill_nodes = []
    px = 28
    for label, color in pills:
        w = int(len(label) * 7.3 + 22)
        pill_nodes.append(
            f'<g transform="translate({px}, 102)">'
            f'<rect width="{w}" height="28" rx="14" fill="{t["pill_bg"]}" stroke="{color}" stroke-opacity="0.55"/>'
            f'<text x="{w/2:.1f}" y="18.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="11.5" font-weight="600" fill="{t["fg"]}">{escape(label)}</text>'
            f"</g>"
        )
        px += w + 8

    eq_bars = []
    for i in range(6):
        bx = 744 + i * 11
        delay = round(-i * 0.18, 2)
        eq_bars.append(
            f'<rect class="eq" x="{bx}" y="38" width="6" height="38" rx="3" fill="url(#otwGrad)" style="animation-delay:{delay}s"/>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 150" width="840" height="150" role="img" aria-label="Open to Full-Stack and iOS Software Engineering roles">
  <defs>
    <linearGradient id="otwGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['cyan']}"/>
      <stop offset="50%" stop-color="{t['green']}"/>
      <stop offset="100%" stop-color="{t['purple']}"/>
    </linearGradient>
  </defs>
  <style>
    .glow {{ animation: borderPulse 3.2s ease-in-out infinite; }}
    .ring {{
      transform-box: fill-box;
      transform-origin: center;
      animation: radar 2.1s ease-out infinite;
    }}
    .eq {{
      transform-box: fill-box;
      transform-origin: bottom;
      animation: bounce 1.2s ease-in-out infinite alternate;
    }}
    @keyframes borderPulse {{
      0%, 100% {{ stroke-opacity: 0.55; }}
      50% {{ stroke-opacity: 1; }}
    }}
    @keyframes radar {{
      0% {{ transform: scale(0.8); opacity: 0.9; }}
      100% {{ transform: scale(2.4); opacity: 0; }}
    }}
    @keyframes bounce {{
      0% {{ transform: scaleY(0.3); }}
      100% {{ transform: scaleY(1); }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      .glow, .ring, .eq {{ animation: none; }}
    }}
  </style>

  <rect x="2" y="2" width="836" height="146" rx="14" fill="{t['bg2']}" stroke="{t['border']}" stroke-width="1"/>
  <rect class="glow" x="2" y="2" width="836" height="146" rx="14" fill="none" stroke="url(#otwGrad)" stroke-width="2"/>

  <!-- Status beacon -->
  <circle class="ring" cx="36" cy="34" r="6" fill="none" stroke="{t['green']}" stroke-width="2"/>
  <circle cx="36" cy="34" r="5" fill="{t['green']}"/>
  <text x="50" y="38.5" font-family="{FONT_MONO}" font-size="12" font-weight="700" fill="{t['green']}" letter-spacing="0.6">OPEN TO WORK · SDE / FULL-STACK / iOS · REMOTE OR HYBRID</text>

  <!-- Main role headline -->
  <text x="28" y="76" font-family="{FONT_SANS}" font-size="24" font-weight="800" fill="{t['fg']}">Full-Stack &amp; Native iOS Software Engineer</text>

  <!-- Skill pills -->
  {"".join(pill_nodes)}

  <!-- Right equalizer & CTA -->
  {"".join(eq_bars)}
  <text x="812" y="104" text-anchor="end" font-family="{FONT_MONO}" font-size="11.5" font-weight="600" fill="{t['cyan']}">kanishqmehta06@gmail.com ↗</text>
  <text x="812" y="124" text-anchor="end" font-family="{FONT_SANS}" font-size="11.5" fill="{t['muted']}">Click card to get in touch</text>
</svg>"""


def build_achievements(mode: str) -> str:
    t = THEMES[mode]
    rows = [
        ("📱", "App Store Publisher", "Shipped Voxyn AI speech coach end-to-end", t["green"]),
        ("🥇", "1st Place Winner", "Innovation Challenge · IoT Hydroponic System", t["gold"]),
        ("🎓", "9.14 / 10 CGPA", "B.E. Software Eng · Team Lead @ Infosys (10 devs)", t["purple"]),
    ]
    row_svg = []
    for idx, (icon, bold_txt, desc_txt, accent) in enumerate(rows):
        ry = 22 + idx * 46
        row_svg.append(
            f'<g transform="translate(332, {ry})">'
            f'<rect width="484" height="38" rx="9" fill="{t["bg"]}" stroke="{t["border"]}"/>'
            f'<circle cx="18" cy="19" r="4" fill="{accent}"/>'
            f'<text x="32" y="23.5" font-family="{FONT_SANS}" font-size="12.5" fill="{t["fg"]}">'
            f'<tspan font-weight="700">{escape(icon)} {escape(bold_txt)}</tspan>'
            f'<tspan fill="{t["muted"]}">  ·  {escape(desc_txt)}</tspan>'
            f"</text></g>"
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 176" width="840" height="176" role="img" aria-label="Portfolio.OS AI SaaS Platform, App Store Publisher of Voxyn, 1st Place Innovation Challenge, 9.14 CGPA">
  <defs>
    <linearGradient id="accentBar" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{t['cyan']}"/>
      <stop offset="100%" stop-color="{t['blue']}"/>
    </linearGradient>
    <linearGradient id="shine" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0"/>
      <stop offset="50%" stop-color="#ffffff" stop-opacity="0.38"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="cardClip">
      <rect x="2" y="2" width="836" height="172" rx="14"/>
    </clipPath>
    <clipPath id="badgeClip">
      <rect x="20" y="18" width="292" height="140" rx="10"/>
    </clipPath>
  </defs>
  <style>
    .iconFloat {{
      transform-box: fill-box;
      transform-origin: center;
      animation: floatIcon 2.6s ease-in-out infinite alternate;
    }}
    .tw {{
      transform-box: fill-box;
      transform-origin: center;
      animation: twinkle 2.2s ease-in-out infinite;
    }}
    .sh {{ animation: gleam 4.5s ease-in-out infinite; }}
    @keyframes floatIcon {{
      0% {{ transform: translateY(0px); }}
      100% {{ transform: translateY(-4px); }}
    }}
    @keyframes twinkle {{
      0%, 100% {{ opacity: 0.25; transform: scale(0.75); }}
      50% {{ opacity: 1; transform: scale(1.15); }}
    }}
    @keyframes gleam {{
      0%, 20% {{ transform: translateX(-160px) skewX(-18deg); }}
      80%, 100% {{ transform: translateX(360px) skewX(-18deg); }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      .iconFloat, .tw, .sh {{ animation: none; }}
    }}
  </style>

  <g clip-path="url(#cardClip)">
    <rect x="2" y="2" width="836" height="172" rx="14" fill="{t['bg2']}" stroke="{t['border']}" stroke-width="1.5"/>
    <rect x="2" y="2" width="7" height="172" fill="url(#accentBar)"/>

    <!-- Left Portfolio.OS Flagship SaaS Spotlight -->
    <g transform="translate(28, 38)">
      <g class="iconFloat">
        <rect x="0" y="0" width="46" height="36" rx="7" fill="{t['bg']}" stroke="{t['cyan']}" stroke-width="2"/>
        <line x1="0" y1="10" x2="46" y2="10" stroke="{t['cyan']}" stroke-width="1.5"/>
        <circle cx="8" cy="5" r="1.6" fill="#ff5f56"/>
        <circle cx="14" cy="5" r="1.6" fill="#ffbd2e"/>
        <circle cx="20" cy="5" r="1.6" fill="#27c93f"/>
        <path d="M14 19 L9 23 L14 27 M32 19 L37 23 L32 27 M26 17 L20 29" fill="none" stroke="{t['cyan']}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
      </g>
    </g>
    <path class="tw" d="M84 32 L85.8 36.2 L90 38 L85.8 39.8 L84 44 L82.2 39.8 L78 38 L82.2 36.2 Z" fill="{t['cyan']}"/>

    <g clip-path="url(#badgeClip)">
      <text x="88" y="54" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" fill="{t['green']}" letter-spacing="0.7">● LIVE AI SAAS PLATFORM</text>
      <text x="88" y="83" font-family="{FONT_SANS}" font-size="29" font-weight="900" fill="{t['cyan']}" letter-spacing="-0.6">Portfolio.OS</text>
      <text x="28" y="112" font-family="{FONT_SANS}" font-size="13" font-weight="600" fill="{t['fg']}">Resume → Live Portfolio Website</text>
      <text x="28" y="134" font-family="{FONT_MONO}" font-size="11" fill="{t['muted']}">portfolioos.dev · Next.js + Prisma</text>
      <text x="28" y="151" font-family="{FONT_MONO}" font-size="10.5" fill="{t['subtle']}">Dockerized Postgres · Playwright CI</text>
      <rect class="sh" x="20" y="18" width="95" height="140" fill="url(#shine)"/>
    </g>

    <line x1="316" y1="22" x2="316" y2="154" stroke="{t['border']}" stroke-width="1"/>

    <!-- Right proof pills -->
    {"".join(row_svg)}
  </g>
</svg>"""


def build_divider(mode: str) -> str:
    t = THEMES[mode]
    bars = []
    count = 96
    for i in range(count):
        x = 24 + i * ((1200 - 48) / count)
        edge_fade = math.sin(math.pi * (i + 0.5) / count)
        h = round(4 + 14 * edge_fade * (0.55 + 0.45 * abs(math.sin(i * 0.35))), 1)
        y = round(14 - h / 2, 1)
        op = round(0.18 + 0.72 * edge_fade, 2)
        delay = round(-(i * 0.04), 2)
        color = t["cyan"] if i % 2 == 0 else t["green"]
        bars.append(
            f'<rect class="b" x="{x:.1f}" y="{y}" width="4" height="{h}" rx="2" fill="{color}" fill-opacity="{op}" style="animation-delay:{delay}s"/>'
        )
    bars_str = "\n  ".join(bars)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 28" width="1200" height="28" role="presentation">
  <style>
    .b {{
      transform-box: fill-box;
      transform-origin: center;
      animation: pulse 1.8s ease-in-out infinite alternate;
    }}
    @keyframes pulse {{
      0% {{ transform: scaleY(0.38); }}
      100% {{ transform: scaleY(1); }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      .b {{ animation: none; }}
    }}
  </style>
  {bars_str}
</svg>"""


def build_fullstack_orb(mode: str) -> str:
    t = THEMES[mode]
    inner_bars = []
    heights = [18, 32, 46, 36, 52, 34, 44, 26, 16]
    for i, h in enumerate(heights):
        bx = 172 + i * 9.2
        by = 148 - h / 2
        delay = round(-i * 0.14, 2)
        inner_bars.append(
            f'<rect class="bar" x="{bx:.1f}" y="{by:.1f}" width="4.8" height="{h}" rx="2.4" fill="#ffffff" fill-opacity="0.92" style="animation-delay:{delay}s"/>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 330" width="420" height="330" role="img" aria-label="Animated Full-Stack and Native iOS Telemetry Orb">
  <defs>
    <radialGradient id="orbCore" cx="38%" cy="35%" r="68%">
      <stop offset="0%" stop-color="#79c0ff"/>
      <stop offset="45%" stop-color="{t['cyan']}"/>
      <stop offset="100%" stop-color="{t['green']}"/>
    </radialGradient>
    <radialGradient id="orbHalo" cx="50%" cy="45%" r="48%">
      <stop offset="0%" stop-color="{t['cyan']}" stop-opacity="0.28"/>
      <stop offset="65%" stop-color="{t['blue']}" stop-opacity="0.06"/>
      <stop offset="100%" stop-color="{t['bg2']}" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <style>
    .core {{
      transform-box: fill-box;
      transform-origin: center;
      animation: breathe 3s ease-in-out infinite alternate;
    }}
    .ring {{
      transform-box: fill-box;
      transform-origin: center;
      animation: ripple 3.6s ease-out infinite;
    }}
    .bar {{
      transform-box: fill-box;
      transform-origin: center;
      animation: speak 0.95s ease-in-out infinite alternate;
    }}
    .sat {{
      transform-box: fill-box;
      transform-origin: center;
      animation: floatSat 3.2s ease-in-out infinite alternate;
    }}
    .l1 {{ animation: swap1 6s steps(1) infinite; }}
    .l2 {{ animation: swap2 6s steps(1) infinite; }}
    @keyframes breathe {{
      0% {{ transform: scale(0.94); }}
      100% {{ transform: scale(1.05); }}
    }}
    @keyframes ripple {{
      0% {{ transform: scale(0.62); opacity: 0.78; }}
      100% {{ transform: scale(1.62); opacity: 0; }}
    }}
    @keyframes speak {{
      0% {{ transform: scaleY(0.32); }}
      100% {{ transform: scaleY(1); }}
    }}
    @keyframes floatSat {{
      0% {{ transform: translateY(-3px); }}
      100% {{ transform: translateY(3px); }}
    }}
    @keyframes swap1 {{
      0%, 49% {{ opacity: 1; }}
      50%, 100% {{ opacity: 0; }}
    }}
    @keyframes swap2 {{
      0%, 49% {{ opacity: 0; }}
      50%, 100% {{ opacity: 1; }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      .core, .ring, .bar, .sat, .l1, .l2 {{ animation: none; }}
      .l2 {{ opacity: 0; }}
    }}
  </style>

  <rect x="2" y="2" width="416" height="326" rx="16" fill="{t['bg2']}" stroke="{t['border']}" stroke-width="1.5"/>
  <circle cx="210" cy="148" r="138" fill="url(#orbHalo)"/>

  <!-- Top header label -->
  <text x="210" y="30" text-anchor="middle" font-family="{FONT_MONO}" font-size="11" font-weight="700" fill="{t['muted']}" letter-spacing="1.1">END-TO-END PRODUCT ENGINE</text>

  <!-- Expanding ripples -->
  <circle class="ring" cx="210" cy="148" r="66" fill="none" stroke="{t['cyan']}" stroke-width="1.8"/>
  <circle class="ring" style="animation-delay:-1.2s" cx="210" cy="148" r="66" fill="none" stroke="{t['green']}" stroke-width="1.6"/>
  <circle class="ring" style="animation-delay:-2.4s" cx="210" cy="148" r="66" fill="none" stroke="{t['blue']}" stroke-width="1.4"/>

  <!-- Satellite stack pills -->
  <g transform="translate(26, 62)">
    <g class="sat">
      <rect width="84" height="24" rx="12" fill="{t['bg']}" stroke="{t['cyan']}" stroke-opacity="0.65"/>
      <text x="42" y="15.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" fill="{t['cyan']}">Next.js 15</text>
    </g>
  </g>
  <g transform="translate(310, 62)">
    <g class="sat" style="animation-delay:-0.8s">
      <rect width="84" height="24" rx="12" fill="{t['bg']}" stroke="{t['orange']}" stroke-opacity="0.65"/>
      <text x="42" y="15.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" fill="{t['orange']}">SwiftUI</text>
    </g>
  </g>
  <g transform="translate(26, 212)">
    <g class="sat" style="animation-delay:-1.6s">
      <rect width="84" height="24" rx="12" fill="{t['bg']}" stroke="{t['purple']}" stroke-opacity="0.65"/>
      <text x="42" y="15.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" fill="{t['purple']}">NestJS</text>
    </g>
  </g>
  <g transform="translate(310, 212)">
    <g class="sat" style="animation-delay:-2.2s">
      <rect width="84" height="24" rx="12" fill="{t['bg']}" stroke="{t['green']}" stroke-opacity="0.65"/>
      <text x="42" y="15.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" fill="{t['green']}">Docker/K8s</text>
    </g>
  </g>

  <!-- Glowing core sphere + inner waveform -->
  <g class="core">
    <circle cx="210" cy="148" r="56" fill="url(#orbCore)"/>
    {"".join(inner_bars)}
  </g>

  <!-- Alternating status bar -->
  <rect x="44" y="268" width="332" height="38" rx="19" fill="{t['bg']}" stroke="{t['border']}"/>
  <g class="l1">
    <circle cx="68" cy="287" r="4.5" fill="{t['cyan']}"/>
    <text x="82" y="291.5" font-family="{FONT_MONO}" font-size="11.5" font-weight="600" fill="{t['fg']}">web · Portfolio.OS → Next.js + Prisma</text>
  </g>
  <g class="l2">
    <circle cx="68" cy="287" r="4.5" fill="{t['green']}"/>
    <text x="82" y="291.5" font-family="{FONT_MONO}" font-size="11.5" font-weight="600" fill="{t['fg']}">ios · Voxyn live on Apple App Store</text>
  </g>
</svg>"""


def build_architecture(mode: str) -> str:
    t = THEMES[mode]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 370" width="840" height="370" role="img" aria-label="End-to-end architecture across Web, Native iOS, NestJS/Next.js APIs, AI pipelines, PostgreSQL/Supabase, and CI/CD">
  <defs>
    <marker id="arrowC" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="{t['cyan']}"/>
    </marker>
    <marker id="arrowG" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="{t['green']}"/>
    </marker>
  </defs>
  <style>
    .flow {{
      stroke-dasharray: 6 5;
      animation: march 1.1s linear infinite;
    }}
    .pulse {{ animation: glowNode 2.8s ease-in-out infinite alternate; }}
    @keyframes march {{
      to {{ stroke-dashoffset: -22; }}
    }}
    @keyframes glowNode {{
      0% {{ stroke-opacity: 0.55; }}
      100% {{ stroke-opacity: 1; }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      .flow, .pulse {{ animation: none; }}
    }}
  </style>

  <rect x="2" y="2" width="836" height="366" rx="16" fill="{t['bg2']}" stroke="{t['border']}" stroke-width="1.5"/>

  <!-- Header -->
  <text x="28" y="34" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" fill="{t['cyan']}" letter-spacing="0.9">PRODUCTION BLUEPRINT · HOW MY WEB &amp; iOS APPS RUN END-TO-END</text>

  <!-- Column 1: Clients -->
  <rect x="24" y="54" width="176" height="222" rx="12" fill="{t['bg']}" stroke="{t['border']}" stroke-dasharray="4 3"/>
  <text x="112" y="76" text-anchor="middle" font-family="{FONT_MONO}" font-size="11" font-weight="700" fill="{t['muted']}">CLIENT SURFACES</text>

  <rect class="pulse" x="38" y="90" width="148" height="76" rx="9" fill="{t['bg2']}" stroke="{t['cyan']}" stroke-width="1.5"/>
  <text x="50" y="113" font-family="{FONT_SANS}" font-size="13" font-weight="700" fill="{t['fg']}">🖥️ Next.js 15 Web</text>
  <text x="50" y="132" font-family="{FONT_MONO}" font-size="10.5" fill="{t['muted']}">SSR · Live Preview</text>
  <text x="50" y="149" font-family="{FONT_MONO}" font-size="10.5" fill="{t['cyan']}">Portfolio.OS UI</text>

  <rect class="pulse" x="38" y="182" width="148" height="78" rx="9" fill="{t['bg2']}" stroke="{t['orange']}" stroke-width="1.5"/>
  <text x="50" y="205" font-family="{FONT_SANS}" font-size="13" font-weight="700" fill="{t['fg']}">📱 Native iOS App</text>
  <text x="50" y="224" font-family="{FONT_MONO}" font-size="10.5" fill="{t['muted']}">SwiftUI · UIKit · Vision</text>
  <text x="50" y="241" font-family="{FONT_MONO}" font-size="10.5" fill="{t['orange']}">Voxyn · FMS · Rehab</text>

  <!-- Column 2: API & Real-time Core -->
  <rect x="238" y="54" width="356" height="222" rx="12" fill="{t['bg']}" stroke="{t['green']}" stroke-opacity="0.55" stroke-dasharray="5 3"/>
  <text x="416" y="76" text-anchor="middle" font-family="{FONT_MONO}" font-size="11" font-weight="700" fill="{t['green']}">CONTAINERIZED APPLICATION &amp; AI LAYER</text>

  <rect x="254" y="90" width="156" height="76" rx="9" fill="{t['bg2']}" stroke="{t['blue']}" stroke-width="1.4"/>
  <text x="266" y="113" font-family="{FONT_SANS}" font-size="13" font-weight="700" fill="{t['fg']}">🔐 API Gateway</text>
  <text x="266" y="132" font-family="{FONT_MONO}" font-size="10.5" fill="{t['muted']}">NestJS · Next.js API</text>
  <text x="266" y="149" font-family="{FONT_MONO}" font-size="10.5" fill="{t['blue']}">JWT Auth + RBAC</text>

  <rect x="424" y="90" width="154" height="76" rx="9" fill="{t['bg2']}" stroke="{t['purple']}" stroke-width="1.4"/>
  <text x="436" y="113" font-family="{FONT_SANS}" font-size="13" font-weight="700" fill="{t['fg']}">🧠 AI Workers</text>
  <text x="436" y="132" font-family="{FONT_MONO}" font-size="10.5" fill="{t['muted']}">Resume → Site AST</text>
  <text x="436" y="149" font-family="{FONT_MONO}" font-size="10.5" fill="{t['purple']}">Speech Pace &amp; Clarity</text>

  <rect x="254" y="182" width="324" height="78" rx="9" fill="{t['bg2']}" stroke="{t['green']}" stroke-width="1.4"/>
  <text x="268" y="206" font-family="{FONT_SANS}" font-size="13" font-weight="700" fill="{t['fg']}">⚡ Real-Time Sync &amp; Event Triggers</text>
  <text x="268" y="226" font-family="{FONT_MONO}" font-size="10.5" fill="{t['muted']}">Sub-second MapKit driver/admin sync (FMS) · SQL metadata triggers (Voxyn)</text>
  <text x="268" y="244" font-family="{FONT_MONO}" font-size="10.5" fill="{t['green']}">20% fewer prod bugs via strict schema validation &amp; code review gates</text>

  <!-- Column 3: Data & Cloud -->
  <rect x="632" y="54" width="184" height="222" rx="12" fill="{t['bg']}" stroke="{t['border']}" stroke-dasharray="4 3"/>
  <text x="724" y="76" text-anchor="middle" font-family="{FONT_MONO}" font-size="11" font-weight="700" fill="{t['muted']}">DATA &amp; STORAGE</text>

  <rect x="646" y="90" width="156" height="76" rx="9" fill="{t['bg2']}" stroke="{t['cyan']}" stroke-width="1.4"/>
  <text x="658" y="113" font-family="{FONT_SANS}" font-size="13" font-weight="700" fill="{t['fg']}">🗄️ Relational SQL</text>
  <text x="658" y="132" font-family="{FONT_MONO}" font-size="10.5" fill="{t['muted']}">PostgreSQL + Prisma</text>
  <text x="658" y="149" font-family="{FONT_MONO}" font-size="10.5" fill="{t['cyan']}">Tuned MySQL Queries</text>

  <rect x="646" y="182" width="156" height="78" rx="9" fill="{t['bg2']}" stroke="{t['green']}" stroke-width="1.4"/>
  <text x="658" y="205" font-family="{FONT_SANS}" font-size="13" font-weight="700" fill="{t['fg']}">☁️ BaaS &amp; Cloud</text>
  <text x="658" y="224" font-family="{FONT_MONO}" font-size="10.5" fill="{t['muted']}">Supabase · Firebase</text>
  <text x="658" y="241" font-family="{FONT_MONO}" font-size="10.5" fill="{t['green']}">AWS · MongoDB</text>

  <!-- Animated connectors -->
  <line class="flow" x1="188" y1="128" x2="250" y2="128" stroke="{t['cyan']}" stroke-width="2" marker-end="url(#arrowC)"/>
  <line class="flow" x1="188" y1="220" x2="250" y2="220" stroke="{t['green']}" stroke-width="2" marker-end="url(#arrowG)"/>
  <line class="flow" x1="410" y1="128" x2="422" y2="128" stroke="{t['cyan']}" stroke-width="1.8"/>
  <line class="flow" x1="580" y1="128" x2="642" y2="128" stroke="{t['cyan']}" stroke-width="2" marker-end="url(#arrowC)"/>
  <line class="flow" x1="580" y1="220" x2="642" y2="220" stroke="{t['green']}" stroke-width="2" marker-end="url(#arrowG)"/>

  <!-- Bottom CI/CD & Infra Bar -->
  <rect x="24" y="294" width="792" height="54" rx="11" fill="{t['bg']}" stroke="{t['border']}"/>
  <circle cx="46" cy="321" r="5" fill="{t['green']}"/>
  <text x="62" y="317" font-family="{FONT_SANS}" font-size="13" font-weight="700" fill="{t['fg']}">CI/CD &amp; Infrastructure Pipeline</text>
  <text x="62" y="335" font-family="{FONT_MONO}" font-size="11" fill="{t['muted']}">Playwright E2E  →  Docker &amp; Kubernetes  →  Jenkins + GitHub Actions (-15% delivery time)  →  Vercel / AWS / App Store</text>
</svg>"""


def build_project_card(
    mode: str,
    badge: str,
    title: str,
    subtitle: str,
    bullets: list[str],
    tags: list[str],
    accent_key: str,
) -> str:
    t = THEMES[mode]
    accent = t[accent_key]

    bullet_nodes = []
    for idx, b in enumerate(bullets):
        by = 104 + idx * 23
        bullet_nodes.append(
            f'<circle cx="28" cy="{by - 4}" r="3" fill="{accent}"/>'
            f'<text x="39" y="{by}" font-family="{FONT_SANS}" font-size="12.2" fill="{t["muted"]}">{escape(b)}</text>'
        )

    tag_nodes = []
    tx = 22
    for tag in tags:
        tw = int(len(tag) * 6.3 + 16)
        tag_nodes.append(
            f'<g transform="translate({tx}, 178)">'
            f'<rect width="{tw}" height="23" rx="11.5" fill="{t["bg"]}" stroke="{accent}" stroke-opacity="0.45"/>'
            f'<text x="{tw/2:.1f}" y="15.2" text-anchor="middle" font-family="{FONT_MONO}" font-size="10" font-weight="600" fill="{t["fg"]}">{escape(tag)}</text>'
            f"</g>"
        )
        tx += tw + 6

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 410 218" width="410" height="218" role="img" aria-label="{escape(title)}: {escape(subtitle)}">
  <style>
    .dot {{ animation: pulseDot 2s ease-in-out infinite; }}
    .bar {{
      stroke-dasharray: 5 4;
      animation: slide 1.4s linear infinite;
    }}
    @keyframes pulseDot {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.3; }}
    }}
    @keyframes slide {{
      to {{ stroke-dashoffset: -18; }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      .dot, .bar {{ animation: none; }}
    }}
  </style>

  <rect x="1.5" y="1.5" width="407" height="215" rx="14" fill="{t['bg2']}" stroke="{t['border']}" stroke-width="1.5"/>
  <line class="bar" x1="22" y1="2" x2="388" y2="2" stroke="{accent}" stroke-width="2.5"/>

  <!-- Status pill -->
  <rect x="22" y="18" width="{int(len(badge) * 7.2 + 30)}" height="22" rx="11" fill="{t['bg']}" stroke="{accent}" stroke-opacity="0.55"/>
  <circle class="dot" cx="34" cy="29" r="3.8" fill="{accent}"/>
  <text x="44" y="33" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" fill="{accent}">{escape(badge)}</text>
  <text x="388" y="33" text-anchor="end" font-family="{FONT_MONO}" font-size="12" fill="{t['muted']}">↗</text>

  <!-- Title & subtitle -->
  <text x="22" y="64" font-family="{FONT_SANS}" font-size="19" font-weight="800" fill="{t['fg']}">{escape(title)}</text>
  <text x="22" y="83" font-family="{FONT_SANS}" font-size="12.5" font-weight="600" fill="{accent}">{escape(subtitle)}</text>

  <!-- Bullets -->
  {"".join(bullet_nodes)}

  <!-- Tech tags -->
  {"".join(tag_nodes)}
</svg>"""


def build_neofetch(mode: str) -> str:
    t = THEMES[mode]
    specs = [
        ("Role", "Full-Stack Intern @ Locofast"),
        ("Lead", "Team Lead @ Infosys (10 devs)"),
        ("SaaS", "portfolioos.dev · Next.js + AI"),
        ("iOS", "Voxyn · Live on App Store"),
        ("Degree", "B.E. SE · Chitkara (9.14 CGPA)"),
        ("Stack", "TS · Swift · NestJS · Prisma"),
        ("Data", "PostgreSQL · MySQL · Supabase"),
        ("Infra", "Docker · K8s · Terraform · CI"),
    ]
    spec_svg = []
    for idx, (k, v) in enumerate(specs):
        y = 120 + idx * 23
        spec_svg.append(
            f'<text x="116" y="{y}" font-family="{FONT_MONO}" font-size="11.5" fill="{t["fg"]}">'
            f'<tspan font-weight="700" fill="{t["cyan"]}">{escape(k)}</tspan>'
            f'<tspan fill="{t["muted"]}">: </tspan>'
            f'<tspan>{escape(v)}</tspan>'
            f"</text>"
        )

    swatches = ["#ff5f56", "#ffbd2e", "#3fb950", "#00c2c6", "#58a6ff", "#a371f7", "#f0883e", "#8b949e"]
    swatch_svg = [
        f'<rect x="{222 + i * 21}" y="315" width="15" height="12" rx="3" fill="{c}"/>'
        for i, c in enumerate(swatches)
    ]

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 410 348" width="410" height="348" role="img" aria-label="Terminal neofetch summary for Kanishq Mehta">
  <defs>
    <linearGradient id="logoGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['cyan']}"/>
      <stop offset="55%" stop-color="{t['blue']}"/>
      <stop offset="100%" stop-color="{t['green']}"/>
    </linearGradient>
  </defs>
  <style>
    .cur {{ animation: blinkCur 1.1s steps(1) infinite; }}
    .pulseLogo {{ animation: softGlow 3s ease-in-out infinite alternate; }}
    @keyframes blinkCur {{
      0%, 49% {{ opacity: 1; }}
      50%, 100% {{ opacity: 0; }}
    }}
    @keyframes softGlow {{
      0% {{ opacity: 0.85; }}
      100% {{ opacity: 1; }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      .cur, .pulseLogo {{ animation: none; }}
    }}
  </style>

  <rect x="1.5" y="1.5" width="407" height="345" rx="14" fill="{t['bg2']}" stroke="{t['border']}" stroke-width="1.5"/>
  <path d="M2 15 Q2 2 15 2 H395 Q408 2 408 15 V38 H2 Z" fill="{t['term_header']}"/>
  <line x1="2" y1="38" x2="408" y2="38" stroke="{t['border']}"/>

  <!-- macOS traffic lights -->
  <circle cx="20" cy="20" r="5" fill="#ff5f56"/>
  <circle cx="36" cy="20" r="5" fill="#ffbd2e"/>
  <circle cx="52" cy="20" r="5" fill="#27c93f"/>
  <text x="210" y="24" text-anchor="middle" font-family="{FONT_MONO}" font-size="11" font-weight="600" fill="{t['muted']}">kanishq@build-lab — zsh</text>

  <!-- Command line -->
  <text x="20" y="62" font-family="{FONT_MONO}" font-size="11.5" fill="{t['fg']}">
    <tspan fill="{t['green']}" font-weight="700">kanishq@lab</tspan><tspan fill="{t['muted']}">:</tspan><tspan fill="{t['blue']}" font-weight="700">~</tspan><tspan fill="{t['muted']}">$ </tspan><tspan>neofetch --short</tspan>
  </text>

  <!-- Crisp Vector KM Monogram Tile (replaces jagged ASCII blocks) -->
  <g class="pulseLogo" transform="translate(20, 82)">
    <rect x="0" y="0" width="80" height="80" rx="14" fill="{t['bg']}" stroke="url(#logoGrad)" stroke-width="2"/>
    <path d="M20 22 V58 M20 40 L36 22 M26 34 L38 58" fill="none" stroke="{t['cyan']}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
    <path d="M44 58 V24 L53 42 L62 24 V58" fill="none" stroke="{t['green']}" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  <rect x="20" y="172" width="80" height="22" rx="6" fill="{t['bg']}" stroke="{t['border']}"/>
  <circle cx="31" cy="183" r="3.5" fill="{t['green']}"/>
  <text x="56" y="186.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" fill="{t['fg']}">ONLINE</text>

  <rect x="20" y="202" width="80" height="22" rx="6" fill="{t['bg']}" stroke="{t['border']}"/>
  <text x="60" y="216.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.5" font-weight="600" fill="{t['muted']}">UTC+5:30</text>

  <!-- System Identity & Specs -->
  <text x="116" y="92" font-family="{FONT_MONO}" font-size="12.5" font-weight="700" fill="{t['green']}">kanishq<tspan fill="{t['muted']}">@</tspan><tspan fill="{t['cyan']}">build-lab</tspan></text>
  <line x1="116" y1="99" x2="390" y2="99" stroke="{t['border']}"/>
  {"".join(spec_svg)}

  <!-- Footer prompt & swatches -->
  <line x1="20" y1="302" x2="390" y2="302" stroke="{t['border']}" stroke-opacity="0.7"/>
  <text x="20" y="325" font-family="{FONT_MONO}" font-size="11.5" fill="{t['green']}" font-weight="700">kanishq@lab<tspan fill="{t['muted']}">:~$ </tspan></text>
  <rect class="cur" x="126" y="313" width="7.5" height="14" rx="1.5" fill="{t['cyan']}"/>
  {"".join(swatch_svg)}
</svg>"""


def main() -> None:
    save_svg("hero.svg", build_hero())
    for mode in ("dark", "light"):
        save_svg(f"open-to-work-{mode}.svg", build_open_to_work(mode))
        save_svg(f"achievements-{mode}.svg", build_achievements(mode))
        save_svg(f"divider-{mode}.svg", build_divider(mode))
        save_svg(f"fullstack-orb-{mode}.svg", build_fullstack_orb(mode))
        save_svg(f"architecture-{mode}.svg", build_architecture(mode))
        save_svg(f"neofetch-{mode}.svg", build_neofetch(mode))

        save_svg(
            f"card-portfolio-os-{mode}.svg",
            build_project_card(
                mode,
                badge="LIVE AI PLATFORM",
                title="Portfolio.OS",
                subtitle="Resume → Live Customizable Portfolio",
                bullets=[
                    "Next.js + Prisma APIs on Dockerized PostgreSQL",
                    "Playwright E2E suite wired into GitHub Actions CI",
                    "Live theme engine & responsive portfolio templates",
                ],
                tags=["Next.js", "TypeScript", "Prisma", "Postgres", "Playwright"],
                accent_key="cyan",
            ),
        )
        save_svg(
            f"card-voxyn-{mode}.svg",
            build_project_card(
                mode,
                badge="SHIPPED ON APP STORE",
                title="Voxyn",
                subtitle="AI Public-Speaking & Fluency Coach",
                bullets=[
                    "Real-time feedback on clarity, pace & vocal fluency",
                    "Hybrid SwiftUI + UIKit live audio visualizer",
                    "Supabase backend with SQL analytics triggers",
                ],
                tags=["Swift", "SwiftUI", "UIKit", "Supabase"],
                accent_key="green",
            ),
        )
        save_svg(
            f"card-fms-{mode}.svg",
            build_project_card(
                mode,
                badge="TEAM LEAD · INFOSYS",
                title="FMS · Fleet Management",
                subtitle="Sub-Second Real-Time iOS Fleet Sync",
                bullets=[
                    "Led 10 engineers shipping admin & driver iOS apps",
                    "Real-time MapKit & Firebase synchronization engine",
                    "CI/CD & review gates cut production bugs by 20%",
                ],
                tags=["Swift", "SwiftUI", "Firebase", "MapKit"],
                accent_key="orange",
            ),
        )
        save_svg(
            f"card-touch-therapy-{mode}.svg",
            build_project_card(
                mode,
                badge="ON-DEVICE VISION AI",
                title="Touch Therapy",
                subtitle="Vision-Guided Stroke Rehabilitation",
                bullets=[
                    "On-device Apple Vision pose & hand tracking",
                    "Interactive guided motor-recovery exercises",
                    "Zero-cloud-latency native SwiftUI experience",
                ],
                tags=["Swift", "Vision", "SwiftUI", "CoreML"],
                accent_key="purple",
            ),
        )


if __name__ == "__main__":
    main()
