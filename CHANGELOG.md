# Changelog

All notable changes to this project will be documented in this file.

## [0.0.1] - 2026-12-20

### Highlights

* **One page for all of Beonux**: every repository with one sentence and a link, in one place.
* **Checks that anyone can repeat**: `make check` follows every link and compares every name and number in the repository.

### Changes

- Take out 56 drawn panels, their pictures and the preview. No page showed them, and some of their sentences were no longer true.
- List everything that comes from other people, with a reason for each, and hold the number of packages in `make check`.
- Check every link in the Markdown files in `make check`.
- Show how to check who signed the work, with the public keys in `KEYS.asc`.
- Check the style and the format of the Python code in CI.
- Initial `v0.0.1` release.
- Keep every program within 500 lines and every function within 60, held by a test.
- Every line of every Python program runs in a test, held by CI. The old check left out five programs, and 46% of the lines were run.
- Take out the Lean proofs that were copied from another repository and proved nothing about this one.
- Use smaller demo and desktop pictures. GitHub's image proxy refuses the full-size files.
- Draw the plain mark on a card in the theme's ink, so it shows on a light background.
- Follow standards v0.0.28. Diagrams say what they show, in light and dark, and a check keeps them so.
- Lighten Periwinkle, the accent on dark surfaces, from `#9CA2FF` to `#ACB2FF`.
- Name every test after what is true when it passes, and check the names of tests and functions in `make check`.
