"""Nobody is sent to a repository that is closed."""

import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# Both are read-only on GitHub. The system builds its own USB image and has its own installer.
ARCHIVED = ("beonux-iso", "beonux-calamares")


def old_links(text: str) -> list[str]:
    """Each line that leads to a closed repository and does not say so."""
    names = re.compile(rf"github\.com/beonux/(?:{'|'.join(ARCHIVED)})\b")
    return [line.strip() for line in text.splitlines() if names.search(line) and "archived" not in line.lower()]


class TestArchived(unittest.TestCase):
    """The pages that people read, against the closed repositories."""

    def test_no_page_leads_to_a_closed_repository_without_saying_so(self) -> None:
        """The USB guide on the profile once led to the old ISO builder, and no check looked."""
        pages = subprocess.run(["git", "ls-files", "*.md"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split()
        self.assertTrue(pages)
        for page in pages:
            with self.subTest(page=page):
                self.assertEqual(old_links((ROOT / page).read_text(encoding="utf-8")), [])

    def test_an_old_link_is_found_and_an_explained_one_is_not(self) -> None:
        """A list of projects may name a closed one, when it says that it is archived."""
        old = "[Try it from USB](https://github.com/beonux/beonux-iso)"
        self.assertEqual(old_links(f"{old}\n[iso](https://github.com/beonux/beonux-iso): archived.\n"), [old])


if __name__ == "__main__":
    unittest.main()
