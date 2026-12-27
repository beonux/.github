#!/usr/bin/env python3
"""Build adaptive Dusk & Porcelain SVG panels, profile README, and preview.html."""

from __future__ import annotations

import base64
import math
import tomllib
from functools import cache
from html import escape
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape, quoteattr

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ICONS_DIR = ASSETS / "icons"
# Where the profile page loads its drawings: a cloudcdn.pro route that reads
# assets/ on main and keeps the last good copy when GitHub's file server fails.
DRAWINGS = "https://cloudcdn.pro/live/beonux"
PROFILE_DIR = ROOT / "profile"

W = 1280
FONT_SANS = 'Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif'
FONT_SERIF = 'Georgia, "Newsreader", "Times New Roman", serif'

# Exact geometric 'b' mark from beonux-icons distributor-logo.svg (plain 'b', no circle)
BEONUX_LOGO_PATH = (
    "M-1.25 2.5C-1.25 2.168 -1.118 1.851 -0.884 1.616C-0.649 1.382 -0.332 1.25 0 1.25"
    "C0.332 1.25 0.649 1.382 0.884 1.616C1.118 1.851 1.25 2.168 1.25 2.5L1.25 15"
    "C1.25 15.332 1.118 15.649 0.884 15.884C0.649 16.118 0.332 16.25 0 16.25"
    "C-0.332 16.25 -0.649 16.118 -0.884 15.884C-1.118 15.649 -1.25 15.332 -1.25 15L-1.25 2.5Z"
    "M14.25 15C14.25 15.866 14.258 16.732 14.237 17.598C14.23 17.89 14.218 18.183 14.196 18.475"
    "C14.179 18.699 14.156 18.924 14.123 19.147C14.094 19.34 14.058 19.533 14.012 19.723"
    "C13.969 19.898 13.917 20.072 13.855 20.242C13.795 20.405 13.725 20.565 13.644 20.719"
    "C13.565 20.87 13.475 21.016 13.374 21.155C13.274 21.292 13.163 21.422 13.042 21.542"
    "C12.922 21.663 12.792 21.774 12.655 21.874C12.516 21.975 12.37 22.065 12.219 22.144"
    "C12.065 22.225 11.905 22.295 11.742 22.355C11.572 22.417 11.398 22.469 11.223 22.512"
    "C11.033 22.558 10.84 22.594 10.647 22.623C10.424 22.656 10.199 22.679 9.975 22.696"
    "C9.683 22.718 9.39 22.73 9.098 22.737C8.232 22.758 7.366 22.75 6.5 22.75"
    "C5.634 22.75 4.768 22.758 3.902 22.737C3.61 22.73 3.317 22.718 3.025 22.696"
    "C2.801 22.679 2.576 22.656 2.353 22.623C2.16 22.594 1.967 22.558 1.777 22.512"
    "C1.602 22.469 1.428 22.417 1.258 22.355C1.095 22.295 0.935 22.225 0.781 22.144"
    "C0.63 22.065 0.484 21.975 0.345 21.874C0.208 21.774 0.078 21.663 -0.042 21.542"
    "C-0.163 21.422 -0.274 21.292 -0.374 21.155C-0.475 21.016 -0.565 20.87 -0.644 20.719"
    "C-0.725 20.565 -0.795 20.405 -0.855 20.242C-0.917 20.072 -0.969 19.898 -1.012 19.723"
    "C-1.058 19.533 -1.094 19.34 -1.123 19.147C-1.156 18.924 -1.179 18.699 -1.196 18.475"
    "C-1.218 18.183 -1.23 17.89 -1.237 17.598C-1.258 16.732 -1.25 15.866 -1.25 15"
    "C-1.25 14.134 -1.258 13.268 -1.237 12.402C-1.23 12.11 -1.218 11.817 -1.196 11.525"
    "C-1.179 11.301 -1.156 11.076 -1.123 10.853C-1.094 10.66 -1.058 10.467 -1.012 10.277"
    "C-0.969 10.102 -0.917 9.928 -0.855 9.758C-0.795 9.595 -0.725 9.435 -0.644 9.281"
    "C-0.565 9.13 -0.475 8.984 -0.374 8.845C-0.274 8.708 -0.163 8.578 -0.042 8.458"
    "C0.078 8.337 0.208 8.226 0.345 8.126C0.484 8.025 0.63 7.935 0.781 7.856"
    "C0.935 7.775 1.095 7.705 1.258 7.645C1.428 7.583 1.602 7.531 1.777 7.488"
    "C1.967 7.442 2.16 7.406 2.353 7.377C2.576 7.344 2.801 7.321 3.025 7.304"
    "C3.317 7.282 3.61 7.27 3.902 7.263C4.768 7.242 5.634 7.25 6.5 7.25"
    "C7.366 7.25 8.232 7.242 9.098 7.263C9.39 7.27 9.683 7.282 9.975 7.304"
    "C10.199 7.321 10.424 7.344 10.647 7.377C10.84 7.406 11.033 7.442 11.223 7.488"
    "C11.398 7.531 11.572 7.583 11.742 7.645C11.905 7.705 12.065 7.775 12.219 7.856"
    "C12.37 7.935 12.516 8.025 12.655 8.126C12.792 8.226 12.922 8.337 13.042 8.458"
    "C13.163 8.578 13.274 8.708 13.374 8.845C13.475 8.984 13.565 9.13 13.644 9.281"
    "C13.725 9.435 13.795 9.595 13.855 9.758C13.917 9.928 13.969 10.102 14.012 10.277"
    "C14.058 10.467 14.094 10.66 14.123 10.853C14.156 11.076 14.179 11.301 14.196 11.525"
    "C14.218 11.817 14.23 12.11 14.237 12.402C14.258 13.268 14.25 14.134 14.25 15Z"
    "M11.75 15C11.75 14.155 11.759 13.309 11.738 12.464C11.732 12.213 11.722 11.963 11.703 11.713"
    "C11.691 11.548 11.674 11.384 11.65 11.22C11.633 11.103 11.611 10.985 11.583 10.87"
    "C11.562 10.785 11.538 10.701 11.508 10.619C11.486 10.559 11.46 10.5 11.43 10.443"
    "C11.408 10.399 11.382 10.357 11.354 10.318C11.33 10.285 11.303 10.254 11.275 10.225"
    "C11.246 10.197 11.215 10.17 11.182 10.146C11.143 10.118 11.101 10.092 11.057 10.07"
    "C11 10.04 10.941 10.014 10.881 9.992C10.799 9.962 10.715 9.938 10.63 9.917"
    "C10.515 9.889 10.397 9.867 10.28 9.85C10.116 9.826 9.952 9.809 9.787 9.797"
    "C9.537 9.778 9.287 9.768 9.036 9.762C8.191 9.741 7.345 9.75 6.5 9.75"
    "C5.655 9.75 4.809 9.741 3.964 9.762C3.713 9.768 3.463 9.778 3.213 9.797"
    "C3.048 9.809 2.884 9.826 2.72 9.85C2.603 9.867 2.485 9.889 2.37 9.917"
    "C2.285 9.938 2.201 9.962 2.119 9.992C2.059 10.014 2 10.04 1.943 10.07"
    "C1.899 10.092 1.857 10.118 1.818 10.146C1.785 10.17 1.754 10.197 1.725 10.225"
    "C1.697 10.254 1.67 10.285 1.646 10.318C1.618 10.357 1.592 10.399 1.57 10.443"
    "C1.54 10.5 1.514 10.559 1.492 10.619C1.462 10.701 1.438 10.785 1.417 10.87"
    "C1.389 10.985 1.367 11.103 1.35 11.22C1.326 11.384 1.309 11.548 1.297 11.713"
    "C1.278 11.963 1.268 12.213 1.262 12.464C1.241 13.309 1.25 14.155 1.25 15"
    "C1.25 15.845 1.241 16.691 1.262 17.536C1.268 17.787 1.278 18.037 1.297 18.287"
    "C1.309 18.452 1.326 18.616 1.35 18.78C1.367 18.897 1.389 19.015 1.417 19.13"
    "C1.438 19.215 1.462 19.299 1.492 19.381C1.514 19.441 1.54 19.5 1.57 19.557"
    "C1.592 19.601 1.618 19.643 1.646 19.682C1.67 19.715 1.697 19.746 1.725 19.775"
    "C1.754 19.803 1.785 19.83 1.818 19.854C1.857 19.882 1.899 19.908 1.943 19.93"
    "C2 19.96 2.059 19.986 2.119 20.008C2.201 20.038 2.285 20.062 2.37 20.083"
    "C2.485 20.111 2.603 20.133 2.72 20.15C2.884 20.174 3.048 20.191 3.213 20.203"
    "C3.463 20.222 3.713 20.232 3.964 20.238C4.809 20.259 5.655 20.25 6.5 20.25"
    "C7.345 20.25 8.191 20.259 9.036 20.238C9.287 20.232 9.537 20.222 9.787 20.203"
    "C9.952 20.191 10.116 20.174 10.28 20.15C10.397 20.133 10.515 20.111 10.63 20.083"
    "C10.715 20.062 10.799 20.038 10.881 20.008C10.941 19.986 11 19.96 11.057 19.93"
    "C11.101 19.908 11.143 19.882 11.182 19.854C11.215 19.83 11.246 19.803 11.275 19.775"
    "C11.303 19.746 11.33 19.715 11.354 19.682C11.382 19.643 11.408 19.601 1.43 19.557"
    "C11.46 19.5 11.486 19.441 11.508 19.381C11.538 19.299 11.562 19.215 11.583 19.13"
    "C11.611 19.015 11.633 18.897 11.65 18.78C11.674 18.616 11.691 18.452 11.703 18.287"
    "C11.722 18.037 11.732 17.787 11.738 17.536C11.759 16.691 11.75 15.845 11.75 15Z"
)

THEMES = {
    "light": {
        "mode": "light",
        "page": "#FFFFFF",
        "panel": "#F3F4F8",
        "tile": "#F3F4F8",
        "rule": "#D6D8E4",
        "ink": "#0D0D18",
        "mute": "#52546A",
        "accent": "#4349C8",
        "glow": "#7C83FF",
        "glow2": "#9CA2FF",
        "deep": "#0D0D18",
        "deep_ink": "#F3F4F8",
        "deep_mute": "#A4A6BE",
        "deep_accent": "#9CA2FF",
        "wall": "light",
        "deep_wall": "dark",
    },
    "dark": {
        "mode": "dark",
        "page": "#0D1117",
        "panel": "#0D0D18",
        "tile": "#161626",
        "rule": "#2A2B40",
        "ink": "#F3F4F8",
        "mute": "#A4A6BE",
        "accent": "#9CA2FF",
        "glow": "#5865F2",
        "glow2": "#4349C8",
        "deep": "#F3F4F8",
        "deep_ink": "#0D0D18",
        "deep_mute": "#52546A",
        "deep_accent": "#4349C8",
        "wall": "dark",
        "deep_wall": "light",
    },
}

LANGS = {
    "Shell": "#89e051",
    "QML": "#44a51c",
    "Python": "#3572A5",
    "Rust": "#dea584",
    "Makefile": "#427819",
}


@cache
def wallpaper_uri(kind: str) -> str:
    data = (ASSETS / f"wallpaper-{kind}.jpg").read_bytes()
    return "data:image/jpeg;base64," + base64.b64encode(data).decode("ascii")


@cache
def icon_uri(name: str) -> str:
    data = (ICONS_DIR / f"{name}.svg").read_bytes()
    return "data:image/svg+xml;base64," + base64.b64encode(data).decode("ascii")


@cache
def logo_uri(fill: str) -> str:
    svg = (ICONS_DIR / "distributor-logo.svg").read_text(encoding="utf-8")
    svg = svg.replace('fill="#FFFFFF"', f'fill="{fill}"')
    return "data:image/svg+xml;base64," + base64.b64encode(svg.encode("utf-8")).decode("ascii")


def wrap_text(text: str, size: float, max_width: float, bold: bool = False) -> list[str]:
    factor = 0.56 if bold else 0.52
    lines: list[str] = []
    cur = ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if cur and len(trial) * size * factor > max_width:
            lines.append(cur)
            cur = word
        else:
            cur = trial
    if cur:
        lines.append(cur)
    return lines


class Doc:
    def __init__(self, width: int, height: int, title: str) -> None:
        self.width = width
        self.height = height
        self.title = title
        self.defs: list[str] = []
        self.css: list[str] = []
        self.body: list[str] = []

    def add(self, markup: str) -> None:
        self.body.append(markup)

    def text(
        self,
        x: float,
        y: float,
        s: str,
        size: float,
        fill: str,
        *,
        weight: int = 400,
        serif: bool = False,
        anchor: str = "start",
        tracking: float = 0.0,
        upper: bool = False,
    ) -> None:
        if upper:
            s = s.upper()
        family = FONT_SERIF if serif else FONT_SANS
        spacing = f' letter-spacing="{tracking * size:.2f}"' if tracking else ""
        self.add(
            f'<text x="{x:.1f}" y="{y:.1f}" font-family={quoteattr(family)} '
            f'font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}"{spacing}>{xml_escape(s)}</text>'
        )

    def render(self) -> str:
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.width}" height="{self.height}" '
            f'viewBox="0 0 {self.width} {self.height}" role="img" aria-label={quoteattr(self.title)}>'
            f'<title>{xml_escape(self.title)}</title>'
            f'<defs><style>text{{font-kerning:normal}}{"".join(self.css)}</style>{"".join(self.defs)}</defs>'
            f'{"".join(self.body)}</svg>\n'
        )


def _panel(doc: Doc, fill: str, radius: int = 32) -> None:
    doc.add(f'<rect width="{doc.width}" height="{doc.height}" rx="{radius}" fill="{fill}"/>')


def _wallpaper_bg(doc: Doc, wall_kind: str, opacity: float, radius: int = 32) -> None:
    doc.defs.append(
        f'<clipPath id="clip-panel"><rect width="{doc.width}" height="{doc.height}" rx="{radius}"/></clipPath>'
    )
    doc.add(
        f'<image href="{wallpaper_uri(wall_kind)}" width="{doc.width}" height="{doc.height}" '
        f'preserveAspectRatio="xMidYMid slice" opacity="{opacity}" clip-path="url(#clip-panel)"/>'
    )


def _glow(doc: Doc, gid: str, color: str, cx: float, cy: float, r: float, alpha: float, radius: int = 32) -> None:
    doc.defs.append(
        f'<radialGradient id="{gid}" cx="{cx}" cy="{cy}" r="{r}" gradientUnits="userSpaceOnUse">'
        f'<stop offset="0" stop-color="{color}" stop-opacity="{alpha}"/>'
        f'<stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient>'
    )
    doc.add(f'<rect width="{doc.width}" height="{doc.height}" rx="{radius}" fill="url(#{gid})"/>')


def _lattice(doc: Doc, t: dict, cx: float, cy: float) -> None:
    doc.defs.append(
        '<linearGradient id="fade" x1="0" x2="1">'
        '<stop offset=".48" stop-color="#fff" stop-opacity="0"/>'
        '<stop offset=".80" stop-color="#fff"/></linearGradient>'
        '<mask id="m"><rect width="100%" height="100%" fill="url(#fade)"/></mask>'
    )
    dots = []
    for i in range(-14, 15):
        for j in range(-8, 9):
            x, y = cx + i * 46 + j * 14, cy + i * 9 + j * 44
            d = math.hypot(x - cx, y - cy)
            if 20 < x < W - 20 and 20 < y < doc.height - 20 and d < 460:
                k = 1 - d / 460
                dots.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{1.2 + 2.6 * k:.2f}" opacity="{0.14 + 0.78 * k:.2f}"/>')
    doc.add(f'<g mask="url(#m)" fill="{t["accent"]}">{"".join(dots)}</g>')


def _plain_logo(doc: Doc, fill: str, cx: float, cy: float, size: float) -> None:
    """Draw the plain Beonux 'b' mark directly from beonux-icons distributor-logo.svg."""
    x = cx - size / 2
    y = cy - size / 2
    doc.add(f'<image href="{logo_uri(fill)}" x="{x:.1f}" y="{y:.1f}" width="{size:.1f}" height="{size:.1f}"/>')


def draw_hero(t: dict, cfg: dict) -> Doc:
    h = cfg["hero"]
    title = f"{h['eyebrow']}. {' '.join(h['headline'])} {' '.join(h['lede'])}"
    doc = Doc(W, 600, title)
    _panel(doc, t["panel"])
    # Plain Beonux 'b' mark on the right (no circle, no background clutter)
    _plain_logo(doc, t["ink"], 1072, 300, 220)

    doc.text(88, 168, h["eyebrow"], 18, t["accent"], weight=600, tracking=0.14, upper=True)
    for n, line in enumerate(h["headline"]):
        doc.text(84, 268 + n * 86, line, 74, t["ink"], weight=700, tracking=-0.032)
    for n, line in enumerate(h["lede"]):
        doc.text(88, 450 + n * 38, line, 25, t["mute"], weight=400, tracking=-0.01)
    return doc


def draw_numbers(t: dict, cfg: dict) -> Doc:
    num = cfg["numbers"]
    stats = num["stats"]
    alt = f"{num['headline']} " + ", ".join(f"{s['value']} {s['label']}" for s in stats) + f". {num['note']}"
    doc = Doc(W, 430, alt)
    _panel(doc, t["panel"])
    doc.defs.append(
        f'<linearGradient id="n" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0" stop-color="{t["ink"]}"/>'
        f'<stop offset="1" stop-color="{t["accent"]}"/></linearGradient>'
    )
    doc.text(W / 2, 88, num["eyebrow"], 16, t["accent"], weight=600, anchor="middle", tracking=0.14, upper=True)
    doc.text(W / 2, 148, num["headline"], 52, t["ink"], weight=700, anchor="middle", tracking=-0.025)
    col = (W - 160) / len(stats)
    for n, s in enumerate(stats):
        x = 80 + col * (n + 0.5)
        doc.text(x, 266, s["value"], 64, "url(#n)", weight=700, anchor="middle", tracking=-0.035)
        for k, line in enumerate(wrap_text(s["label"], 18, col - 24)):
            doc.text(x, 308 + k * 26, line, 18, t["mute"], weight=400, anchor="middle")
        if n:
            doc.add(f'<rect x="{80 + col * n:.1f}" y="206" width="1" height="130" fill="{t["rule"]}"/>')
    doc.text(W / 2, 394, num["note"], 14, t["mute"], weight=400, anchor="middle")
    return doc


def draw_section(t: dict, sec: dict, index: int) -> Doc:
    lede = wrap_text(sec["lede"], 22, 1000)
    doc = Doc(W, 190 + 32 * len(lede), f"{index:02d}. {sec['eyebrow']}. {sec['headline']} {sec['lede']}")
    doc.add(f'<rect x="0" y="0" width="{W}" height="1" fill="{t["rule"]}"/>')
    doc.text(0, 150, f"{index:02d}", 132, t["accent"], weight=500, serif=True, tracking=-0.04)
    doc.text(212, 72, sec["eyebrow"], 16, t["accent"], weight=600, tracking=0.14, upper=True)
    doc.text(208, 132, sec["headline"], 52, t["ink"], weight=700, tracking=-0.025)
    for n, line in enumerate(lede):
        doc.text(212, 180 + n * 32, line, 22, t["mute"], weight=400)
    return doc


def draw_card(t: dict, repo: dict, version: str) -> Doc:
    lines = wrap_text(repo["text"], 21, 540)[:2]
    doc = Doc(630, 230, f"{repo['name']}: {repo['text']} ({repo['lang']})")
    _panel(doc, t["tile"], radius=26)
    # The plain mark is drawn in white, so give it the theme's ink.
    icon = logo_uri(t["ink"]) if repo["icon"] == "distributor-logo" else icon_uri(repo["icon"])
    doc.add(f'<image href="{icon}" x="42" y="42" width="38" height="38"/>')
    doc.text(92, 71, repo["name"], 30, t["ink"], weight=600, tracking=-0.02)
    doc.add(
        f'<path d="M572 52L590 52L590 70M590 52L568 74" '
        f'stroke="{t["accent"]}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
    )
    for n, line in enumerate(lines):
        doc.text(44, 122 + n * 30, line, 21, t["mute"], weight=400)
    doc.add(f'<circle cx="52" cy="189" r="7" fill="{LANGS.get(repo["lang"], t["accent"])}"/>')
    doc.text(68, 195, repo["lang"], 17, t["ink"], weight=500)
    doc.text(586, 195, f"v{version}", 17, t["mute"], weight=400, anchor="end")
    return doc


def draw_spotlight(t: dict, sp: dict) -> Doc:
    head = wrap_text(sp["headline"], 60, 740, bold=True)
    height = 316 + len(head) * 66 + len(sp["lede"]) * 32
    doc = Doc(W, height, f"{sp['eyebrow']}. {sp['headline']} {' '.join(sp['lede'])} {sp['cta']}.")
    _panel(doc, t["deep"])
    _wallpaper_bg(doc, t["deep_wall"], 0.28 if t["mode"] == "light" else 0.22)
    _glow(doc, "sp", t["glow"], 1090, 230, 420, 0.36)
    # Plain Beonux 'b' mark (no circle)
    _plain_logo(doc, t["deep_ink"], 1070, 235, 180)

    doc.text(88, 108, sp["eyebrow"], 16, t["deep_accent"], weight=600, tracking=0.14, upper=True)
    for n, line in enumerate(head):
        doc.text(86, 180 + n * 66, line, 60, t["deep_ink"], weight=500, serif=True, tracking=-0.015)
    y = 180 + len(head) * 66 + 20
    for n, line in enumerate(sp["lede"]):
        doc.text(88, y + n * 32, line, 21, t["deep_mute"], weight=400)
    doc.text(88, y + len(sp["lede"]) * 32 + 40, f"{sp['cta']} ›", 21, t["deep_accent"], weight=600)
    return doc


def draw_highlight(t: dict, item: dict) -> Doc:
    lines = wrap_text(item["title"], 25, 350, bold=True)[:4]
    doc = Doc(420, 300, f"{item['topic']}. {item['title']} {item['meta']}.")
    _panel(doc, t["tile"], radius=24)
    doc.text(34, 54, item["topic"], 13, t["accent"], weight=600, tracking=0.12, upper=True)
    for n, line in enumerate(lines):
        doc.text(32, 102 + n * 33, line, 25, t["ink"], weight=600, tracking=-0.015)
    doc.text(34, 266, item["meta"], 16, t["mute"], weight=400)
    return doc


def draw_finale(t: dict, fin: dict) -> Doc:
    doc = Doc(W, 380, f"{' '.join(fin['headline'])} {fin['lede']} {fin['cta']}.")
    _panel(doc, t["panel"])
    _glow(doc, "f", t["glow"], W / 2, 380, 560, 0.22)
    for n, line in enumerate(fin["headline"]):
        doc.text(W / 2, 132 + n * 72, line, 64, t["ink"], weight=700, anchor="middle", tracking=-0.03)
    doc.text(W / 2, 270, fin["lede"], 22, t["mute"], weight=400, anchor="middle")
    doc.text(W / 2, 326, f"{fin['cta']} ›", 22, t["accent"], weight=600, anchor="middle")
    return doc


def picture(dark_src: str, light_src: str, alt: str, width: str = "100%") -> str:
    return (
        f'<picture>'
        f'<source media="(prefers-color-scheme: dark)" srcset="{dark_src}">'
        f'<img src="{light_src}" width="{width}" alt="{escape(alt, quote=True)}">'
        f'</picture>'
    )


def project_url(gh: str, name: str) -> str:
    return f"{gh}/{name}" + ("" if name == "beonux-icons" else "/tree/feat/v0.0.1")


def build_readme(cfg: dict, alts: dict[str, str]) -> str:
    gh = cfg["github"]
    nav = " &nbsp;·&nbsp; ".join(f'<a href="{l["url"]}">{escape(l["label"])}</a>' for l in cfg["links"])
    sh = cfg["showcase"]
    lines = [
        "<!-- Generated by tools/build.py from profile.toml. Edit those, not this file. -->",
        "",
        f'<a href="{gh}/beonux-iso/tree/feat/v0.0.1">{picture("assets/hero-dark.svg", "assets/hero-light.svg", alts["hero"])}</a>',
        "",
        f'<p align="center">{nav}</p>',
        "",
        picture("assets/numbers-dark.svg", "assets/numbers-light.svg", alts["numbers"]),
        "",
        picture(f"assets/section-{sh['key']}-dark.svg", f"assets/section-{sh['key']}-light.svg", alts[f"section-{sh['key']}"]),
        "",
        f'<a href="{gh}/beonux-shell/tree/feat/v0.0.1"><img src="https://cloudcdn.pro/beonux-shell/v1/images/demo-1200-0.0.1.webp" width="100%" alt="Beonux Shell opens the launcher and control centre, then switches to Porcelain."></a>',
        "",
        "<p>",
        '<a href="https://github.com/beonux/beonux-shell/tree/feat/v0.0.1"><img src="https://cloudcdn.pro/beonux-shell/v1/images/desktop-1600-0.0.1.webp" width="32.6%" alt="Beonux OS Dusk Wayland desktop with Niri scrollable tiling and beonux-shell top bar"></a>',
        '<a href="https://github.com/beonux/beonux-shell/tree/feat/v0.0.1"><img src="https://cloudcdn.pro/beonux-shell/v1/images/launcher-0.0.1.webp" width="32.6%" alt="Beonux Shell application launcher in Dusk theme with instant keyboard search"></a>',
        '<a href="https://github.com/beonux/beonux-shell/tree/feat/v0.0.1"><img src="https://cloudcdn.pro/beonux-shell/v1/images/light-0.0.1.webp" width="32.6%" alt="Porcelain desktop with the floating dock"></a>',
        "</p>",
        "",
        f'<p align="right"><a href="{sh["more"]}">{escape(sh["more_label"])} ›</a></p>',
        "",
    ]

    for pillar in cfg["pillars"]:
        sec_key = f"section-{pillar['key']}"
        lines.append(picture(f"assets/{sec_key}-dark.svg", f"assets/{sec_key}-light.svg", alts[sec_key]))
        lines.append("")
        lines.append("<p>")
        for repo in pillar["repos"]:
            repo_url = project_url(gh, repo["name"])
            ckey = f"card-{repo['name']}"
            lines.append(f'<a href="{repo_url}">{picture(f"assets/{ckey}-dark.svg", f"assets/{ckey}-light.svg", alts[ckey], "49%")}</a>')
        lines.append("</p>")
        lines.append("")
        lines.append(f'<p align="right"><a href="{pillar["more"]}">{escape(pillar["more_label"])} ›</a></p>')
        lines.append("")

    sp = cfg["spotlight"]
    lines.append(f'<a href="{sp["url"]}">{picture("assets/spotlight-dark.svg", "assets/spotlight-light.svg", alts["spotlight"])}</a>')
    lines.append("")
    lines.append("<p>")
    for idx, item in enumerate(cfg["highlights"], start=1):
        hkey = f"highlight-{idx}"
        lines.append(f'<a href="{item["url"]}">{picture(f"assets/{hkey}-dark.svg", f"assets/{hkey}-light.svg", alts[hkey], "32.6%")}</a>')
    lines.append("</p>")
    lines.append("")
    lines.append(f'<p align="right"><a href="{gh}">Browse all Beonux repositories ›</a></p>')
    lines.append("")
    fin = cfg["finale"]
    lines.append(f'<a href="{fin["url"]}">{picture("assets/finale-dark.svg", "assets/finale-light.svg", alts["finale"])}</a>')
    lines.append("")
    lines.append(
        '<p align="center"><sub>'
        'Built from <a href="profile.toml">profile.toml</a> in Beonux Dusk &amp; Porcelain. '
        'Immutable Arch &amp; CachyOS Linux · EROFS + dm-verity · Niri + beonux-shell.'
        '</sub></p>'
    )
    return "\n".join(lines) + "\n"


def build_preview_html(cfg: dict, alts: dict[str, str]) -> str:
    gh = cfg["github"]
    nav = " &nbsp;·&nbsp; ".join(f'<a href="{l["url"]}">{escape(l["label"])}</a>' for l in cfg["links"])
    sh = cfg["showcase"]

    def pic(name: str, width: str = "100%") -> str:
        alt = escape(alts[name], quote=True)
        return (
            f'<span class="pic" style="width:{width}">'
            f'<picture class="sys"><source media="(prefers-color-scheme: dark)" srcset="assets/{name}-dark.svg">'
            f'<img src="assets/{name}-light.svg" alt="{alt}"></picture>'
            f'<img class="only-light" src="assets/{name}-light.svg" alt="{alt}">'
            f'<img class="only-dark" src="assets/{name}-dark.svg" alt="{alt}">'
            f'</span>'
        )

    blocks = [
        f'<a href="{gh}/beonux-iso/tree/feat/v0.0.1">{pic("hero")}</a>',
        f'<p class="nav">{nav}</p>',
        pic("numbers"),
        pic(f"section-{sh['key']}"),
        f'<a class="media-frame" href="{gh}/beonux-shell/tree/feat/v0.0.1"><img src="https://cloudcdn.pro/beonux-shell/v1/images/demo-1200-0.0.1.webp" alt="Beonux OS live desktop tour"></a>',
        '<div class="grid-3">'
        f'<a class="media-frame" href="{gh}/beonux-shell/tree/feat/v0.0.1"><img src="https://cloudcdn.pro/beonux-shell/v1/images/desktop-1600-0.0.1.webp" alt="Beonux Dusk Desktop"></a>'
        f'<a class="media-frame" href="{gh}/beonux-shell/tree/feat/v0.0.1"><img src="https://cloudcdn.pro/beonux-shell/v1/images/launcher-0.0.1.webp" alt="Beonux App Launcher"></a>'
        f'<a class="media-frame" href="{gh}/beonux-shell/tree/feat/v0.0.1"><img src="https://cloudcdn.pro/beonux-shell/v1/images/light-0.0.1.webp" alt="Porcelain desktop"></a>'
        '</div>',
        f'<p class="more"><a href="{sh["more"]}">{escape(sh["more_label"])} ›</a></p>',
    ]
    for pillar in cfg["pillars"]:
        sec_key = f"section-{pillar['key']}"
        blocks.append(pic(sec_key))
        cards = "".join(
            f'<a class="card-link" href="{project_url(gh, r["name"])}">{pic(f"card-{r["name"]}")}</a>'
            for r in pillar["repos"]
        )
        blocks.append(f'<div class="grid-2">{cards}</div>')
        blocks.append(f'<p class="more"><a href="{pillar["more"]}">{escape(pillar["more_label"])} ›</a></p>')

    blocks.append(f'<a href="{cfg["spotlight"]["url"]}">{pic("spotlight")}</a>')
    hl = "".join(
        f'<a class="card-link" href="{item["url"]}">{pic(f"highlight-{i}")}</a>'
        for i, item in enumerate(cfg["highlights"], start=1)
    )
    blocks.append(f'<div class="grid-3">{hl}</div>')
    blocks.append(f'<p class="more"><a href="{gh}">Browse all Beonux repositories ›</a></p>')
    blocks.append(f'<a href="{cfg["finale"]["url"]}">{pic("finale")}</a>')
    blocks.append(
        '<p class="foot">Built from <code>profile.toml</code> in Beonux Dusk &amp; Porcelain. '
        'Immutable Arch &amp; CachyOS Linux · EROFS + dm-verity · Niri + beonux-shell.</p>'
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Beonux · GitHub Organization Profile Preview</title>
<style>
  :root{{--bg:#ffffff;--fg:#0D0D18;--mute:#52546A;--rule:#D6D8E4;--chip:#F3F4F8;--accent:#4349C8;--sel:#0D0D18;--selfg:#F3F4F8;--wall:url('assets/wallpaper-light.jpg')}}
  @media (prefers-color-scheme: dark){{:root{{--bg:#0D1117;--fg:#F3F4F8;--mute:#A4A6BE;--rule:#2A2B40;--chip:#161626;--accent:#9CA2FF;--sel:#F3F4F8;--selfg:#0D0D18;--wall:url('assets/wallpaper-dark.jpg')}}}}
  body.force-light{{--bg:#ffffff;--fg:#0D0D18;--mute:#52546A;--rule:#D6D8E4;--chip:#F3F4F8;--accent:#4349C8;--sel:#0D0D18;--selfg:#F3F4F8;--wall:url('assets/wallpaper-light.jpg')}}
  body.force-dark{{--bg:#0D1117;--fg:#F3F4F8;--mute:#A4A6BE;--rule:#2A2B40;--chip:#161626;--accent:#9CA2FF;--sel:#F3F4F8;--selfg:#0D0D18;--wall:url('assets/wallpaper-dark.jpg')}}
  *{{box-sizing:border-box}}
  body{{margin:0;background:var(--bg);color:var(--fg);font:15px/1.6 {FONT_SANS};transition:background .2s;position:relative}}
  body::before{{content:"";position:fixed;inset:0;background-image:var(--wall);background-size:cover;background-position:center;opacity:.14;pointer-events:none;z-index:-1}}
  .bar{{position:sticky;top:0;z-index:10;background:color-mix(in srgb,var(--bg) 90%,transparent);backdrop-filter:blur(12px);border-bottom:1px solid var(--rule)}}
  .bar-in{{max-width:1012px;margin:0 auto;padding:12px 24px;display:flex;gap:16px;align-items:center;flex-wrap:wrap}}
  .bar-title{{font-weight:600;font-size:14px;display:flex;align-items:center;gap:10px}}
  .bar-title img{{width:24px;height:24px;border-radius:6px}}
  .seg{{display:inline-flex;background:var(--chip);border-radius:999px;padding:3px;margin-left:auto}}
  .seg button{{border:0;background:none;color:var(--fg);font:inherit;font-size:13px;padding:5px 14px;border-radius:999px;cursor:pointer}}
  .seg button[aria-pressed=true]{{background:var(--sel);color:var(--selfg)}}
  main{{max-width:1012px;margin:0 auto;padding:28px 24px 64px;display:grid;gap:18px}}
  a{{color:var(--accent);text-decoration:none}}
  a:hover{{text-decoration:underline}}
  .pic{{display:block}}
  .pic img{{width:100%;height:auto;display:block}}
  .pic .only-light,.pic .only-dark,.pic .sys{{display:none}}
  body.mode-system .pic .sys{{display:block}}
  body.mode-light .pic .only-light{{display:block}}
  body.mode-dark .pic .only-dark{{display:block}}
  .media-frame{{display:block;overflow:hidden;border-radius:16px;border:1px solid var(--rule)}}
  .media-frame img{{width:100%;height:auto;display:block}}
  .nav{{text-align:center;margin:2px 0 6px;font-size:14px}}
  .grid-2{{display:grid;grid-template-columns:1fr 1fr;gap:14px}}
  .grid-3{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:14px}}
  .card-link{{display:block}}
  .more{{text-align:right;margin:0 0 8px;font-size:14px}}
  .foot{{text-align:center;color:var(--mute);font-size:12px;margin-top:8px}}
  @media (max-width:720px){{.grid-2,.grid-3{{grid-template-columns:1fr}}}}
</style>
</head>
<body class="mode-system">
<div class="bar"><div class="bar-in">
  <div class="bar-title"><img src="assets/beonux-org-avatar.png" alt="Beonux avatar"><span>beonux / .github — Local Profile Preview</span></div>
  <div class="seg" role="group" aria-label="Theme">
    <button data-mode="system" aria-pressed="true">System</button>
    <button data-mode="light" aria-pressed="false">Light</button>
    <button data-mode="dark" aria-pressed="false">Dark</button>
  </div>
</div></div>
<main>
{"".join(blocks)}
</main>
<script>
const btns = document.querySelectorAll('.seg button');
function setMode(m) {{
  document.body.className = 'mode-' + m + (m === 'light' ? ' force-light' : m === 'dark' ? ' force-dark' : '');
  btns.forEach(b => b.setAttribute('aria-pressed', b.dataset.mode === m));
}}
btns.forEach(b => b.addEventListener('click', () => setMode(b.dataset.mode)));
</script>
</body>
</html>
"""


def main() -> int:
    cfg = tomllib.loads((ROOT / "profile.toml").read_text(encoding="utf-8"))
    ASSETS.mkdir(parents=True, exist_ok=True)
    PROFILE_DIR.mkdir(parents=True, exist_ok=True)

    sh = cfg["showcase"]
    panels = {
        "hero": lambda t: draw_hero(t, cfg),
        "numbers": lambda t: draw_numbers(t, cfg),
        f"section-{sh['key']}": lambda t: draw_section(t, sh, 1),
        "spotlight": lambda t: draw_spotlight(t, cfg["spotlight"]),
        "finale": lambda t: draw_finale(t, cfg["finale"]),
    }
    for idx, pillar in enumerate(cfg["pillars"], start=2):
        panels[f"section-{pillar['key']}"] = lambda t, p=pillar, i=idx: draw_section(t, p, i)
        for repo in pillar["repos"]:
            panels[f"card-{repo['name']}"] = lambda t, r=repo, v=cfg["version"]: draw_card(t, r, v)
    for idx, item in enumerate(cfg["highlights"], start=1):
        panels[f"highlight-{idx}"] = lambda t, it=item: draw_highlight(t, it)

    alts: dict[str, str] = {}
    written: set[Path] = set()
    for name, draw in panels.items():
        for mode, theme in THEMES.items():
            doc = draw(theme)
            path = ASSETS / f"{name}-{mode}.svg"
            path.write_text(doc.render(), encoding="utf-8")
            written.add(path)
        alts[name] = doc.title

    for orphan in set(ASSETS.glob("*.svg")) - written:
        orphan.unlink()

    readme = build_readme(cfg, alts)
    readme = readme.replace('src="assets/', f'src="{DRAWINGS}/').replace('srcset="assets/', f'srcset="{DRAWINGS}/')
    (PROFILE_DIR / "README.md").write_text(readme, encoding="utf-8")
    (ROOT / "preview.html").write_text(build_preview_html(cfg, alts), encoding="utf-8")
    print(f"Generated {len(written)} SVG panels, profile/README.md, and preview.html")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
