"""The builder of the profile page writes what is in Git, and nothing else."""

import contextlib
import importlib.util
import io
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("build_profile", ROOT / "tools/build.py")
build = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(build)


def parts(colour: str) -> list[int]:
    """Return red, green and blue."""
    return [int(colour[at : at + 2], 16) for at in (1, 3, 5)]


def blend(over: str, under: str, share: float) -> str:
    """Return the colour that is seen when one lies over another."""
    return "#" + "".join(f"{round(a * share + b * (1 - share)):02X}" for a, b in zip(parts(over), parts(under), strict=True))


def contrast(one: str, two: str) -> float:
    """Return the contrast of two colours, as WCAG 2.2 defines it."""
    lights = []
    for colour in (one, two):
        red, green, blue = (c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in (v / 255 for v in parts(colour)))
        lights.append(0.2126 * red + 0.7152 * green + 0.0722 * blue)
    return (max(lights) + 0.05) / (min(lights) + 0.05)


class TestBuild(unittest.TestCase):
    """Each test builds in a copy, so the files in Git stay as they are."""

    def setUp(self) -> None:
        """Copy what the builder reads, and a drawing that nothing asks for."""
        self.copy = Path(self.enterContext(tempfile.TemporaryDirectory()))
        for folder in ("assets", "profile", "tools"):
            shutil.copytree(ROOT / folder, self.copy / folder)
        shutil.copy(ROOT / "profile.toml", self.copy)
        (self.copy / "assets/old-dark.svg").write_text("<svg/>", encoding="utf-8")
        self.enterContext(mock.patch.multiple(build, ROOT=self.copy, ASSETS=self.copy / "assets", PROFILE_DIR=self.copy / "profile"))
        self.enterContext(contextlib.redirect_stdout(io.StringIO()))

    def test_a_build_writes_every_file_that_is_in_git(self) -> None:
        """The profile page, its preview and the panels are the same, and the old drawing is gone."""
        self.assertEqual(build.main(), 0)
        self.assertFalse((self.copy / "assets/old-dark.svg").exists())
        names = ["profile/README.md", "preview.html", *(f"assets/{path.name}" for path in (ROOT / "assets").glob("*.svg"))]
        for name in names:
            with self.subTest(name=name):
                self.assertEqual((self.copy / name).read_bytes(), (ROOT / name).read_bytes())

    def test_every_text_of_a_panel_reaches_seven_to_one(self) -> None:
        """Ink, quiet text and accent are measured on the page, the panel, the tile and the light under the last panel."""
        for name, theme in build.THEMES.items():
            lit = blend(theme["glow"], theme["panel"], build.FINALE_GLOW)
            for ink in ("ink", "mute", "accent"):
                for ground in (theme["page"], theme["panel"], theme["tile"], lit):
                    with self.subTest(theme=name, ink=ink, ground=ground):
                        self.assertGreaterEqual(contrast(theme[ink], ground), 7)

    def test_words_over_the_picture_have_the_colour_of_ink(self) -> None:
        """Quiet text and the accent had 4 to 5 to 1 there."""
        config = tomllib.loads((ROOT / "profile.toml").read_text(encoding="utf-8"))
        for name, theme in build.THEMES.items():
            drawn = build.draw_spotlight(theme, config["spotlight"]).render()
            with self.subTest(theme=name):
                self.assertEqual(set(re.findall(r'<text[^>]*fill="(#\w{6})"', drawn)), {theme["deep_ink"]})

    def test_the_builder_starts_from_the_command_line(self) -> None:
        """It says what it wrote."""
        done = subprocess.run([sys.executable, str(ROOT / "tools/build.py")], capture_output=True, text=True, check=True)
        self.assertRegex(done.stdout, r"^Generated \d+ SVG panels, profile/README.md, and preview.html$")

    def test_a_long_text_goes_on_in_the_next_line(self) -> None:
        """No word is lost, and no text gives no line."""
        lines = build.wrap_text("one desktop for every screen you have", 20, 150)
        self.assertGreater(len(lines), 1)
        self.assertEqual(" ".join(lines), "one desktop for every screen you have")
        self.assertEqual(build.wrap_text("", 20, 150), [])


if __name__ == "__main__":
    unittest.main()
