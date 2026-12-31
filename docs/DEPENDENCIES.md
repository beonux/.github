<!-- SPDX-License-Identifier: MIT OR Apache-2.0 -->

# What comes from other people

Nothing on this list reaches a reader, or a computer that runs Beonux. It helps us to make and check the work.

## Packages

The lock files hold 13 packages. `dependency-baseline.json` keeps that number and `make check` holds it. It may only get smaller, and a new package needs the owner's yes by name.

| Package | Where it is fixed | Why it is here |
| --- | --- | --- |
| `ruff` | `.github/ruff.txt` | Checks our Python code in CI. Approved by the owner on 28 December 2026. |
| `reuse` | `.github/reuse.txt` | Checks in CI that every file names its licence. Approved by the owner by name; the list with its checksums on 31 December 2026. |
| `chardet` | `.github/reuse.txt` | Tells `reuse` in which letters a file is written. Approved by the owner by name. |
| `attrs` | `.github/reuse.txt` | Holds the settings of `reuse`. |
| `boolean.py` | `.github/reuse.txt` | Reads “and” and “or” in the name of a licence, for `license-expression`. |
| `charset-normalizer` | `.github/reuse.txt` | `reuse` can use it in place of `chardet`; fixed so that no other version comes in. |
| `click` | `.github/reuse.txt` | Reads the options of `reuse`. |
| `jinja2` | `.github/reuse.txt` | Writes the reports of `reuse`. |
| `license-expression` | `.github/reuse.txt` | Reads names such as `MIT OR Apache-2.0`. |
| `markupsafe` | `.github/reuse.txt` | Needed by `jinja2`. |
| `python-debian` | `.github/reuse.txt` | Reads the older form of a licence list. |
| `python-magic` | `.github/reuse.txt` | Tells text from pictures. |
| `tomlkit` | `.github/reuse.txt` | Reads `REUSE.toml`. |

## Programs

| Program | Why it is here |
| --- | --- |
| ruff | Checks the style and complexity of the Python code. Needs no other package. |

Python itself comes with its standard library, and our programs use nothing else.

## GitHub Actions

Each one is fixed to a commit, and Dependabot proposes newer ones.

| Action | Why it is here |
| --- | --- |
| `actions/attest-build-provenance` | Signs who built the files of a release. |
| `actions/checkout` | Brings the code of the commit into the job. |
| `actions/download-artifact` | Hands the files of a release to the next job. |
| `actions/upload-artifact` | Keeps the files of a rehearsal for a week. |
| `github/codeql-action/analyze` | Ends that search and reports. |
| `github/codeql-action/init` | Starts the search for faults in the code. |
| `github/codeql-action/upload-sarif` | Shows the findings of the fuzzers and of Scorecard on GitHub. |
| `google/clusterfuzzlite/actions/build_fuzzers` | Builds the fuzzers of `fuzz/`. |
| `google/clusterfuzzlite/actions/run_fuzzers` | Runs them on each pull request and every night. |
| `ossf/scorecard-action` | Measures how the repository is kept, from outside. |

## For fuzzing only

The fuzzers run on the Python image of OSS-Fuzz, fixed by its digest, with Atheris. Both are approved for every repository of the owner.

## For the container only

`.devcontainer/` starts from the official image `ubuntu:26.04`, held by its checksum. The owner approved it on 30 December 2026. It adds `ca-certificates`, `git`, `make`, `python3` from Ubuntu. Nothing of it is in a release.
