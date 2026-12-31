<!-- SPDX-License-Identifier: MIT OR Apache-2.0 -->

# 1. Write the profile with one program

Status: accepted
Written down: 2026-12-31

## Context

The profile lists every repository with one sentence. The same names and sentences stand in several places, and by hand they drift apart. It also showed drawn panels once, each in a light and a dark form. The page dropped them for plain headings and links, which also work on a narrow screen.

## Decision

`tools/build.py` writes `profile/README.md` from `profile.toml`. Nobody edits the written file. The program uses the standard library of Python only.

## Consequences

A new text is one change in one file. `make check` writes everything again, so an edit by hand is overwritten. A test finds a text in `profile.toml` that the page does not show. The panels, their program and the preview went on 31 December 2026: no page showed them, and some of their sentences were no longer true.
