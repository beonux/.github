# Development (beonux-.github)

Run `make test coverage bench` before pushing. CI runs the same, and `ruff check .` with `ruff format --check .`. `make check` is the first part of `make test`, for a quick look.

See `AGENTS.md` for repository rules and versioning (`0.0.1` increments).

## What the checks cover

The checks run on Ubuntu alone. This repository holds Markdown and pictures, and GitHub shows them. No part of it runs on the computer of a reader.

## In a container

An editor that knows dev containers opens this repository with everything that `make test` needs. The image is Ubuntu 26.04, held by its checksum, and CI builds and uses it.
