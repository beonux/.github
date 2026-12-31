<!-- SPDX-License-Identifier: MIT OR Apache-2.0 -->

# What comes from other people

Nothing on this list reaches a reader, or a computer that runs Beonux. It helps us to make and check the work.

## Packages

The lock files hold 1 package. `dependency-baseline.json` keeps that number and `make check` holds it. It may only get smaller, and a new package needs the owner's yes by name.

| Package | Where it is fixed | Why it is here |
| --- | --- | --- |
| `ruff` | `.github/ruff.txt` | Checks our Python code in CI. Approved by the owner on 28 December 2026. |

## Programs

| Program | Why it is here |
| --- | --- |
| ruff | Checks the style and complexity of the Python code. Needs no other package. |

Python itself comes with its standard library, and our programs use nothing else.

## GitHub Actions

Each one is fixed to a commit, and Dependabot proposes newer ones.

| Action | Why it is here |
| --- | --- |
| `actions/checkout` | Brings the code of the commit into the job. |
| `github/codeql-action/analyze` | Ends that search and reports. |
| `github/codeql-action/init` | Starts the search for faults in the code. |
| `github/codeql-action/upload-sarif` | Shows the findings of the fuzzers and of Scorecard on GitHub. |
| `google/clusterfuzzlite/actions/build_fuzzers` | Builds the fuzzers of `fuzz/`. |
| `google/clusterfuzzlite/actions/run_fuzzers` | Runs them on each pull request and every night. |
| `ossf/scorecard-action` | Measures how the repository is kept, from outside. |

## For fuzzing only

The fuzzers run on the Python image of OSS-Fuzz, fixed by its digest, with Atheris. Both are approved for every repository of the owner.
