#!/usr/bin/env python3
"""Build adaptive Dusk & Porcelain SVG panels, profile README, and preview.html."""

from __future__ import annotations

import base64
import tomllib
from collections.abc import Callable
from functools import cache
from html import escape
from pathlib import Path
from xml.sax.saxutils import escape as xml_escape
from xml.sax.saxutils import quoteattr

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ICONS_DIR = ASSETS / "icons"
PROFILE_DIR = ROOT / "profile"

W = 1280
FONT_SANS = 'Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif'
# How strong the light under the last panel is. With more, its small text falls under 7 to 1.
FINALE_GLOW = 0.08
FONT_SERIF = 'Georgia, "Newsreader", "Times New Roman", serif'

THEMES = {
    "light": {
        "mode": "light",
        "page": "#FFFFFF",
        "panel": "#F3F4F8",
        "tile": "#F3F4F8",
        "rule": "#D6D8E4",
        "ink": "#0D0D18",
        "mute": "#4A4D60",
        "accent": "#3E429A",
        "glow": "#7C83FF",
        "glow2": "#ACB2FF",
        "deep": "#0D0D18",
        "deep_ink": "#F3F4F8",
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
        "accent": "#ACB2FF",
        "glow": "#5865F2",
        "glow2": "#4349C8",
        "deep": "#F3F4F8",
        "deep_ink": "#0D0D18",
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
            f"<title>{xml_escape(self.title)}</title>"
            f"<defs><style>text{{font-kerning:normal}}{''.join(self.css)}</style>{''.join(self.defs)}</defs>"
            f"{''.join(self.body)}</svg>\n"
        )


def _panel(doc: Doc, fill: str, radius: int = 32) -> None:
    doc.add(f'<rect width="{doc.width}" height="{doc.height}" rx="{radius}" fill="{fill}"/>')


def _wallpaper_bg(doc: Doc, wall_kind: str, opacity: float, radius: int = 32) -> None:
    doc.defs.append(f'<clipPath id="clip-panel"><rect width="{doc.width}" height="{doc.height}" rx="{radius}"/></clipPath>')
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

    # Over a picture only the ink keeps 7 to 1.
    doc.text(88, 108, sp["eyebrow"], 16, t["deep_ink"], weight=600, tracking=0.14, upper=True)
    for n, line in enumerate(head):
        doc.text(86, 180 + n * 66, line, 60, t["deep_ink"], weight=500, serif=True, tracking=-0.015)
    y = 180 + len(head) * 66 + 20
    for n, line in enumerate(sp["lede"]):
        doc.text(88, y + n * 32, line, 21, t["deep_ink"], weight=400)
    doc.text(88, y + len(sp["lede"]) * 32 + 40, f"{sp['cta']} ›", 21, t["deep_ink"], weight=600)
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
    _glow(doc, "f", t["glow"], W / 2, 380, 560, FINALE_GLOW)
    for n, line in enumerate(fin["headline"]):
        doc.text(W / 2, 132 + n * 72, line, 64, t["ink"], weight=700, anchor="middle", tracking=-0.03)
    doc.text(W / 2, 270, fin["lede"], 22, t["mute"], weight=400, anchor="middle")
    doc.text(W / 2, 326, f"{fin['cta']} ›", 22, t["accent"], weight=600, anchor="middle")
    return doc


def project_url(gh: str, name: str) -> str:
    return f"{gh}/{name}"


def build_readme(cfg: dict) -> str:
    """Use native GitHub headings and links so navigation also works on narrow screens."""
    gh = cfg["github"]
    nav = " · ".join(f"[{link['label']}]({link['url']})" for link in cfg["links"])
    lines = [
        "<!-- Generated by tools/build.py from profile.toml. -->",
        "",
        '<img src="https://cloudcdn.pro/beonux-icons/v1/logos/beonux-icons.svg" width="72" alt="Beonux">',
        "",
        "# Beonux OS",
        "",
        (
            "Beonux is a free Linux desktop, used in place of Windows or macOS. "
            "Keep everything you open side by side, and scroll to what you need."
        ),
        "",
        nav,
        "",
        "## Desktop tour",
        "",
        cfg["showcase"]["lede"],
        "",
        f"[![Beonux desktop in Dusk](https://cloudcdn.pro/beonux-shell/v1/images/desktop-1600-0.0.1.webp)]({gh}/beonux-shell)",
        "",
        "[Watch the shell demo](https://cloudcdn.pro/beonux-shell/v1/images/demo-0.0.1.gif)",
        "",
        "## Ecosystem",
        "",
    ]
    for pillar in cfg["pillars"]:
        lines.extend([f"### {pillar['eyebrow']}", ""])
        for repo in pillar["repos"]:
            lines.append(f"- [{repo['name']}]({project_url(gh, repo['name'])}) — {repo['text']}")
        lines.append("")
    return "\n".join(lines)


def pillar_blocks(gh: str, pillar: dict, themed_picture: Callable[[str], str]) -> list[str]:
    """The heading, the cards and the link of one group of repositories."""
    cards = "".join(
        f'<a class="card-link" href="{project_url(gh, r["name"])}">{themed_picture(f"card-{r['name']}")}</a>' for r in pillar["repos"]
    )
    return [
        themed_picture(f"section-{pillar['key']}"),
        f'<div class="grid-2">{cards}</div>',
        f'<p class="more"><a href="{pillar["more"]}">{escape(pillar["more_label"])} ›</a></p>',
    ]


def build_preview_html(cfg: dict, alts: dict[str, str]) -> str:
    gh = cfg["github"]
    nav = " &nbsp;·&nbsp; ".join(f'<a href="{link["url"]}">{escape(link["label"])}</a>' for link in cfg["links"])
    sh = cfg["showcase"]

    def themed_picture(name: str, width: str = "100%") -> str:
        alt = escape(alts[name], quote=True)
        return (
            f'<span class="pic" style="width:{width}">'
            f'<picture class="sys"><source media="(prefers-color-scheme: dark)" srcset="assets/{name}-dark.svg">'
            f'<img src="assets/{name}-light.svg" alt="{alt}"></picture>'
            f'<img class="only-light" src="assets/{name}-light.svg" alt="{alt}">'
            f'<img class="only-dark" src="assets/{name}-dark.svg" alt="{alt}">'
            f"</span>"
        )

    blocks = [
        f'<a href="{gh}/beonux-core">{themed_picture("hero")}</a>',
        f'<p class="nav">{nav}</p>',
        themed_picture("numbers"),
        themed_picture(f"section-{sh['key']}"),
        f'<a class="media-frame" href="{gh}/beonux-shell"><img src="https://cloudcdn.pro/beonux-shell/v1/images/demo-1200-0.0.1.webp" alt="Beonux OS live desktop tour"></a>',
        (
            '<div class="grid-3">'
            f'<a class="media-frame" href="{gh}/beonux-shell"><img src="https://cloudcdn.pro/beonux-shell/v1/images/desktop-1600-0.0.1.webp" alt="Beonux Dusk Desktop"></a>'
            f'<a class="media-frame" href="{gh}/beonux-shell"><img src="https://cloudcdn.pro/beonux-shell/v1/images/launcher-0.0.1.webp" alt="Beonux App Launcher"></a>'
            f'<a class="media-frame" href="{gh}/beonux-shell"><img src="https://cloudcdn.pro/beonux-shell/v1/images/light-0.0.1.webp" alt="Porcelain desktop"></a>'
            "</div>"
        ),
        f'<p class="more"><a href="{sh["more"]}">{escape(sh["more_label"])} ›</a></p>',
    ]
    for pillar in cfg["pillars"]:
        blocks += pillar_blocks(gh, pillar, themed_picture)
    blocks.append(f'<a href="{cfg["spotlight"]["url"]}">{themed_picture("spotlight")}</a>')
    hl = "".join(
        f'<a class="card-link" href="{item["url"]}">{themed_picture(f"highlight-{i}")}</a>'
        for i, item in enumerate(cfg["highlights"], start=1)
    )
    blocks.append(f'<div class="grid-3">{hl}</div>')
    blocks.append(f'<p class="more"><a href="{gh}">Browse all Beonux repositories ›</a></p>')
    blocks.append(f'<a href="{cfg["finale"]["url"]}">{themed_picture("finale")}</a>')
    blocks.append(
        '<p class="foot">Built from <code>profile.toml</code> in Beonux Dusk &amp; Porcelain. '
        "Immutable Arch &amp; CachyOS Linux · EROFS + dm-verity · beonux-shell.</p>"
    )

    page = (ROOT / "tools/preview.html").read_text(encoding="utf-8")
    return page.replace("@FONT@", FONT_SANS).replace("@BLOCKS@", "".join(blocks))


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

    readme = build_readme(cfg)
    (PROFILE_DIR / "README.md").write_text(readme, encoding="utf-8")
    (ROOT / "preview.html").write_text(build_preview_html(cfg, alts), encoding="utf-8")
    print(f"Generated {len(written)} SVG panels, profile/README.md, and preview.html")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
