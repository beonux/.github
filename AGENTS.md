# Beonux Organization Profile Agent Instructions

Until the launch merge to `origin/main`, keep all release work on `feat/v0.0.1`. The launch waits for the signed Beonux image and has no date. Do not increment the release version or merge the launch PR before the owner says so.

- **Versioning:** Starts at `0.0.1` and increments by `0.0.1`.
- **Branching:** Work on `feat/v<next-version>`; `main` stays empty until PR merge.
- **Verification:** Always run `make check` after changes.
- **Principles:** Data-first (`profile.toml` -> `tools/build.py`), zero third-party dependencies, Dusk (`#0D0D18` / `#ACB2FF` / `#F3F4F8`) & Porcelain (`#F7F8FC` / `#4B52D4` / `#0D0D18`) adaptive SVGs.
