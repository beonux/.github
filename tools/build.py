#!/usr/bin/env python3
"""Generate adaptive Dusk & Porcelain SVG assets, profile/README.md, and preview.html from profile.toml."""

import html
import os
import textwrap
import tomllib

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
ASSETS = os.path.join(ROOT, "assets")

THEMES = {
    "dark": {
        "bg": "#0D0D18",
        "surface": "#151628",
        "surface_alt": "#1B1D33",
        "border": "#2A2B45",
        "text": "#F3F4F8",
        "muted": "#A2A6C2",
        "accent": "#9CA2FF",
        "accent_soft": "#232544",
        "ok": "#A8E0B4",
    },
    "light": {
        "bg": "#F7F8FC",
        "surface": "#FFFFFF",
        "surface_alt": "#EEF0F8",
        "border": "#D8DCEB",
        "text": "#0D0D18",
        "muted": "#525775",
        "accent": "#4B52D4",
        "accent_soft": "#E6E8FA",
        "ok": "#1F7A4C",
    },
}

# Geometric Beonux 'b' mark path (normalized to 48x48)
B_MARK_SVG = """
  <rect x="0" y="0" width="56" height="56" rx="14" fill="{accent_soft}" stroke="{accent}" stroke-width="1.5"/>
  <path d="M19 13v30m0-17h11.5c4.7 0 8.5 3.8 8.5 8.5S35.2 43 30.5 43H19"
        fill="none" stroke="{text}" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round"/>
"""


def write_file(rel: str, content: str) -> None:
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def wrap_lines(text: str, width: int) -> list[str]:
    return textwrap.wrap(text, width=width, break_long_words=False)


def render_hero(cfg: dict, t: dict) -> str:
    org = cfg["org"]
    mark = B_MARK_SVG.format(**t)
    tagline_lines = wrap_lines(org["tagline"], 78)[:2]
    tlines = "".join(
        f'<text x="48" y="{172 + i * 24}" font-family="Inter,system-ui,sans-serif" font-size="16" fill="{t["muted"]}">{html.escape(line)}</text>'
        for i, line in enumerate(tagline_lines)
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 246" width="960" height="246" role="img" aria-label="{html.escape(org["title"])}">
  <defs>
    <linearGradient id="glow" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t["accent"]}" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="{t["bg"]}" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <rect width="960" height="246" rx="18" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="1.5"/>
  <rect width="960" height="246" rx="18" fill="url(#glow)"/>
  <g transform="translate(48, 38)">{mark}</g>
  <text x="122" y="72" font-family="Inter,system-ui,sans-serif" font-size="34" font-weight="700" fill="{t["text"]}" letter-spacing="-0.5">{html.escape(org["name"])}</text>
  <rect x="250" y="48" width="168" height="26" rx="13" fill="{t["accent_soft"]}" stroke="{t["accent"]}" stroke-width="1"/>
  <text x="334" y="65" text-anchor="middle" font-family="JetBrains Mono,monospace" font-size="11.5" font-weight="600" fill="{t["accent"]}">v{html.escape(org["version"])} · DUSK &amp; PORCELAIN</text>
  <text x="48" y="136" font-family="Inter,system-ui,sans-serif" font-size="22" font-weight="600" fill="{t["text"]}">Hermetic Arch Linux Desktop. Built for Precision.</text>
  {tlines}
</svg>
"""


def render_pillars(cfg: dict, t: dict) -> str:
    cols = []
    for idx, p in enumerate(cfg["pillars"][:4]):
        x = 24 + idx * 232
        cols.append(
            f'<rect x="{x}" y="18" width="216" height="76" rx="12" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1"/>'
            f'<text x="{x + 18}" y="50" font-family="Inter,system-ui,sans-serif" font-size="18" font-weight="700" fill="{t["accent"]}">{html.escape(p["value"])}</text>'
            f'<text x="{x + 18}" y="74" font-family="Inter,system-ui,sans-serif" font-size="12.5" fill="{t["muted"]}">{html.escape(p["label"])}</text>'
        )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 112" width="960" height="112" role="img" aria-label="Beonux Architecture Pillars">
  <rect width="960" height="112" rx="16" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="1"/>
  {"".join(cols)}
</svg>
"""


def render_section(sec: dict, t: dict) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 74" width="960" height="74" role="img" aria-label="{html.escape(sec["title"])}">
  <text x="4" y="32" font-family="JetBrains Mono,monospace" font-size="12" font-weight="700" fill="{t["accent"]}">{html.escape(sec["number"])}</text>
  <text x="34" y="32" font-family="Inter,system-ui,sans-serif" font-size="22" font-weight="700" fill="{t["text"]}">{html.escape(sec["title"])}</text>
  <text x="4" y="58" font-family="Inter,system-ui,sans-serif" font-size="13.5" fill="{t["muted"]}">{html.escape(sec["subtitle"])}</text>
</svg>
"""


def render_card(card: dict, t: dict) -> str:
    lines = wrap_lines(card["desc"], 46)[:2]
    dlines = "".join(
        f'<text x="24" y="{88 + i * 21}" font-family="Inter,system-ui,sans-serif" font-size="13.5" fill="{t["muted"]}">{html.escape(line)}</text>'
        for i, line in enumerate(lines)
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 468 142" width="468" height="142" role="img" aria-label="{html.escape(card["name"])}">
  <rect width="468" height="142" rx="14" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1.5"/>
  <text x="24" y="42" font-family="Inter,system-ui,sans-serif" font-size="19" font-weight="700" fill="{t["text"]}">{html.escape(card["name"])}</text>
  <rect x="304" y="22" width="142" height="24" rx="12" fill="{t["accent_soft"]}"/>
  <text x="375" y="38" text-anchor="middle" font-family="JetBrains Mono,monospace" font-size="11" font-weight="600" fill="{t["accent"]}">{html.escape(card["tag"])}</text>
  {dlines}
</svg>
"""


def render_hardware(t: dict) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 124" width="960" height="124" role="img" aria-label="Bare-Metal Hardware and Live ISO Support">
  <rect width="960" height="124" rx="16" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1.5"/>
  <text x="28" y="38" font-family="JetBrains Mono,monospace" font-size="11.5" font-weight="700" fill="{t["accent"]}">03 · LIVE ISO &amp; BARE-METAL TARGETS</text>
  <text x="28" y="66" font-family="Inter,system-ui,sans-serif" font-size="18" font-weight="700" fill="{t["text"]}">Geekom A9 (AMD Zen 5 · znver4)  ·  Apple MacBook Air 2019 (Intel T2 · x86-64-v3)</text>
  <text x="28" y="94" font-family="Inter,system-ui,sans-serif" font-size="13.5" fill="{t["muted"]}">Wayland live session with Stable (linux-cachyos), Apple T2 (linux-t2), and LTS kernels · Min 3 GB RAM, 30 GB disk, 8 GB+ USB.</text>
</svg>
"""


def render_finale(t: dict) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 96" width="960" height="96" role="img" aria-label="Discover Beonux OS">
  <rect width="960" height="96" rx="16" fill="{t["accent_soft"]}" stroke="{t["accent"]}" stroke-width="1.5"/>
  <text x="32" y="44" font-family="Inter,system-ui,sans-serif" font-size="20" font-weight="700" fill="{t["text"]}">Boot without modifying your drive, or install Beonux in minutes.</text>
  <text x="32" y="70" font-family="Inter,system-ui,sans-serif" font-size="13.5" fill="{t["muted"]}">Explore beonux-iso for Live USB images or beonux-src to build hermetic mkosi + dm-verity images from source.</text>
</svg>
"""


def picture(rel_base: str, alt: str, width: str = "100%") -> str:
    return (
        f'<picture><source media="(prefers-color-scheme: dark)" srcset="{rel_base}-dark.svg">'
        f'<img src="{rel_base}-light.svg" width="{width}" alt="{html.escape(alt)}"></picture>'
    )


def main() -> None:
    with open(os.path.join(ROOT, "profile.toml"), "rb") as f:
        cfg = tomllib.load(f)

    for mode, t in THEMES.items():
        write_file(f"assets/hero-{mode}.svg", render_hero(cfg, t))
        write_file(f"assets/pillars-{mode}.svg", render_pillars(cfg, t))
        write_file(f"assets/hardware-{mode}.svg", render_hardware(t))
        write_file(f"assets/finale-{mode}.svg", render_finale(t))
        for sec in cfg["sections"]:
            write_file(f"assets/section-{sec['id']}-{mode}.svg", render_section(sec, t))
            for card in sec["cards"]:
                write_file(f"assets/card-{card['name']}-{mode}.svg", render_card(card, t))

    nav = " &nbsp;·&nbsp; ".join(
        f'<a href="{html.escape(link["url"])}">{html.escape(link["label"])}</a>'
        for link in cfg["links"]
    )

    sections_md = []
    for sec in cfg["sections"]:
        sections_md.append(picture(f"../assets/section-{sec['id']}", f"{sec['number']}. {sec['title']}. {sec['subtitle']}"))
        cards_html = "\n".join(
            f'<a href="{html.escape(c["url"])}">{picture(f"../assets/card-{c["name"]}", f"{c["name"]}: {c["desc"]}", "49%")}</a>'
            for c in sec["cards"]
        )
        sections_md.append(f"<p>\n{cards_html}\n</p>")

    profile_md = f"""<!-- Generated by tools/build.py from profile.toml. Edit those, not this file. -->

<a href="{html.escape(cfg["org"]["website"])}">{picture("../assets/hero", cfg["org"]["title"])}</a>

<p align="center">{nav}</p>

{picture("../assets/pillars", "Hermetic /usr, A/B Rollback, Zero Listening Ports, Niri + Dusk Desktop")}

{chr(10).join(sections_md)}

<a href="https://github.com/beonux/beonux-iso">{picture("../assets/hardware", "Geekom A9 and Apple MacBook Air 2019 Live ISO Support")}</a>

<a href="https://github.com/beonux/beonux-iso">{picture("../assets/finale", "Boot Beonux Live ISO or build from source")}</a>

<p align="center"><sub>Generated from <a href="../profile.toml">profile.toml</a> in the Dusk &amp; Porcelain palette of Beonux OS.</sub></p>
"""
    write_file("profile/README.md", profile_md)

    repo_readme = f"""# beonux `.github`

Organization profile and adaptive Dusk & Porcelain SVG assets for **https://github.com/beonux**.

- Source of truth: [profile.toml](profile.toml)
- Generator: [tools/build.py](tools/build.py)
- Rendered profile: [profile/README.md](profile/README.md)

## Targets

- `make build` — regenerate SVGs, `profile/README.md`, and `preview.html`
- `make check` — build and verify outputs
- `make preview` — open local Dusk & Porcelain preview in your browser
"""
    write_file("README.md", repo_readme)

    # Local dual-theme preview page for user review
    cards_dark = "".join(
        f'<a href="{c["url"]}"><img src="assets/card-{c["name"]}-dark.svg" style="width:49%;margin-bottom:8px;"></a> '
        for sec in cfg["sections"] for c in sec["cards"]
    )
    cards_light = "".join(
        f'<a href="{c["url"]}"><img src="assets/card-{c["name"]}-light.svg" style="width:49%;margin-bottom:8px;"></a> '
        for sec in cfg["sections"] for c in sec["cards"]
    )
    preview_html = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Beonux GitHub Org Preview</title>
<style>
  body {{ margin:0; font-family:Inter,system-ui,sans-serif; }}
  .wrap {{ max-width:980px; margin:0 auto; padding:32px 20px; }}
  .dusk {{ background:#0D0D18; color:#F3F4F8; }}
  .porcelain {{ background:#F7F8FC; color:#0D0D18; }}
  img {{ display:inline-block; vertical-align:top; }}
  .nav {{ text-align:center; margin:16px 0; font-size:14px; }}
  .dusk a {{ color:#9CA2FF; text-decoration:none; }}
  .porcelain a {{ color:#4B52D4; text-decoration:none; }}
  h2 {{ font-size:13px; letter-spacing:0.1em; text-transform:uppercase; opacity:0.7; margin:0 0 16px; }}
</style></head><body>
<section class="dusk"><div class="wrap">
  <h2>Dusk Theme (Dark Mode)</h2>
  <img src="assets/hero-dark.svg" width="100%">
  <div class="nav">{nav}</div>
  <img src="assets/pillars-dark.svg" width="100%" style="margin-bottom:16px;">
  <div>{cards_dark}</div>
  <img src="assets/hardware-dark.svg" width="100%" style="margin-top:8px;">
  <img src="assets/finale-dark.svg" width="100%" style="margin-top:12px;">
</div></section>
<section class="porcelain"><div class="wrap">
  <h2>Porcelain Theme (Light Mode)</h2>
  <img src="assets/hero-light.svg" width="100%">
  <div class="nav">{nav}</div>
  <img src="assets/pillars-light.svg" width="100%" style="margin-bottom:16px;">
  <div>{cards_light}</div>
  <img src="assets/hardware-light.svg" width="100%" style="margin-top:8px;">
  <img src="assets/finale-light.svg" width="100%" style="margin-top:12px;">
</div></section>
</body></html>
"""
    write_file("preview.html", preview_html)


if __name__ == "__main__":
    main()
