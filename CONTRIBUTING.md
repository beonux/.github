# Contributing to beonux-.github

1. Branch from `main` as `feat/v<next-version>` (never commit directly to `main`).
2. Run `make test`, `ruff check .` and `ruff format --check .`. Each must end without a warning, and CI runs them too. A change to a script comes with a test that fails without it.
3. Add no unapproved third-party dependencies.
4. Open a pull request against `main`.

## Beonux typography

Beonux Sans is the only type family: use it for interface text, articles and headlines, and Beonux Sans Mono for commands and code. [Beonux typography standard](https://github.com/beonux/beonux-fonts/blob/feat/v0.0.1/docs/TYPOGRAPHY.md).
