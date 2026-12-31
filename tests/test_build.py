"""The builder of the profile page writes what is in Git, and nothing else."""

import contextlib
import importlib.util
import io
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


class TestBuild(unittest.TestCase):
    """The page comes from profile.toml, and shows every project in it."""

    def test_a_build_writes_the_page_that_is_in_git(self) -> None:
        """It is built in a copy, so the file in Git stays as it is."""
        copy = Path(self.enterContext(tempfile.TemporaryDirectory()))
        shutil.copy(ROOT / "profile.toml", copy)
        (copy / "profile").mkdir()
        self.enterContext(mock.patch.object(build, "ROOT", copy))
        self.enterContext(contextlib.redirect_stdout(io.StringIO()))
        self.assertEqual(build.main(), 0)
        self.assertEqual((copy / "profile/README.md").read_bytes(), (ROOT / "profile/README.md").read_bytes())

    def test_the_page_uses_every_text_of_its_source(self) -> None:
        """Drawings with outdated sentences lay here until 31 December 2026, and no page showed them."""
        page = (ROOT / "profile/README.md").read_text(encoding="utf-8")

        def check(value: object) -> None:
            """Look for each text, however deep it lies."""
            if isinstance(value, str):
                self.assertIn(value, page)
            else:
                for inner in value.values() if isinstance(value, dict) else value:
                    check(inner)

        config = tomllib.loads((ROOT / "profile.toml").read_text(encoding="utf-8"))
        self.assertEqual(config.pop("org"), "beonux")
        check(config)

    def test_the_builder_starts_from_the_command_line(self) -> None:
        """It says what it wrote."""
        done = subprocess.run([sys.executable, str(ROOT / "tools/build.py")], capture_output=True, text=True, check=True)
        self.assertEqual(done.stdout, "Generated profile/README.md\n")


if __name__ == "__main__":
    unittest.main()
