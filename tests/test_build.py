"""The builder of the profile page writes what is in Git, and nothing else."""

import contextlib
import importlib.util
import io
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("build_profile", ROOT / "tools/build.py")
build = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(build)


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
