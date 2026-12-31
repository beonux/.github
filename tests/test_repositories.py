"""The profile, the README and the script that verifies them all name the same repositories."""

import re
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ROW = re.compile(r"^\| \[([^\]]+)\]\(https://github\.com/beonux/[^)]+\) \| (.*?) \|", re.MULTILINE)


def in_readme(text: str) -> set[str]:
    """Each repository in the table of the README, but for those that it calls archived."""
    return {name for name, about in ROW.findall(text) if "archived" not in about.lower()}


def in_profile(text: str) -> list[str]:
    """Each repository on the page of the organisation."""
    return [repo["name"] for pillar in tomllib.loads(text)["pillars"] for repo in pillar["repos"]]


def in_script(text: str) -> list[str]:
    """Each repository that the script verifies."""
    return re.search(r"^ALL_REPOS=\((.*?)^\)", text, re.MULTILINE | re.DOTALL)[1].split()


class TestRepositories(unittest.TestCase):
    """Thirteen repositories were missing on the profile until 31 December 2026, and no check looked."""

    def test_the_three_lists_name_the_same_repositories(self) -> None:
        """Each name stands once in the profile and once in the script."""
        wanted = sorted(in_readme((ROOT / "README.md").read_text(encoding="utf-8")))
        self.assertGreater(len(wanted), 20)
        self.assertEqual(sorted(in_profile((ROOT / "profile.toml").read_text(encoding="utf-8"))), wanted)
        self.assertEqual(sorted(in_script((ROOT / "scripts/verify-all-repos.sh").read_text(encoding="utf-8"))), wanted)

    def test_an_archived_repository_is_left_out(self) -> None:
        """It is in the README, so that people who look for it learn where to go."""
        row = "| [{0}](https://github.com/beonux/{0}) | {1} | Use |\n"
        self.assertEqual(in_readme(row.format("new", "Works.") + row.format("old", "Archived: use new.")), {"new"})


if __name__ == "__main__":
    unittest.main()
