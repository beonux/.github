<!-- SPDX-License-Identifier: MIT OR Apache-2.0 -->

# 1. Write the profile with one program

Status: accepted
Written down: 2026-12-31

## Context

The profile shows its panels in a light and a dark form. Drawn by hand, two forms of the same panel drift apart, and a changed colour has to be changed in every file.

## Decision

`tools/build.py` writes `profile/README.md` and every panel in `assets/` from `profile.toml`. Nobody edits the written files. The program uses the standard library of Python only.

## Consequences

A new text is one change in one file. `make check` writes everything again, so a panel that was edited by hand is overwritten.
