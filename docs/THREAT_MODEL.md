# Threat Model: Beonux Organization Governance & Verification Hub (`.github`)

## Scope and Trust Boundaries

The profile of the organization is one page of text, and the shared rules are files for people. Neither runs anywhere. So the question is whether a reader finds the right repository, and whether the checks can be trusted.

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 48, "rankSpacing": 76}}}%%
flowchart TB
    EXT["<b>Input not trusted</b><br/>Files and downloads"]:::ingress
    READ["<b>Strict reading</b><br/>Refuses the unknown"]:::security
    CORE["<b>.github</b><br/>Rules checked by tests"]:::control
    CI["<b>CI</b><br/>Actions pinned to a commit"]:::control
    OUT["<b>Result</b><br/>Checked files and a report"]:::storage
    EXT --> READ
    READ --> CORE
    CORE --> OUT
    CI -.-> OUT
    classDef ingress fill:#E8F0FE,stroke:#1D4ED8,stroke-width:2px,color:#0F172A
    classDef control fill:#FEF3E2,stroke:#9A4A00,stroke-width:2px,color:#0F172A
    classDef security fill:#E7F6EC,stroke:#166534,stroke-width:2px,color:#0F172A
    classDef storage fill:#EEF2F6,stroke:#334155,stroke-width:2px,color:#0F172A
```

Figure 1. Where trust begins - input is read strictly before .github uses
it, and CI checks the result.

**Legend:** blue is what is not trusted, green is a check, amber is what does
the work, grey is what is kept. A solid line is the way of the data, a dotted
line is a check from outside.

**Terms & units:** CI: continuous integration, the checks GitHub runs. Pinned: fixed
to one exact version by its commit.

## What could go wrong, and what stops it

| What could happen | What stops it | Where to see it |
| :--- | :--- | :--- |
| The page sends a reader to a wrong repository | `make check` writes the page from one file again, and follows every link between our files. A person opens the others | `tools/build.py`, `scripts/check_links.py` |
| A tool of the build is replaced | Each action and each package is fixed to a commit or a checksum, and their number may only get smaller | `docs/DEPENDENCIES.md` |
| Someone changes our work under our name | The owner signs what enters a release branch, and the public keys are in the repository | [Check who signed it](VERIFYING.md) |
| A job of GitHub does more than it has to | Each job names its rights, and reads only unless it says why | `.github/workflows/` |
| The files of a release are not those of the source | They are made twice from the packed source and compared, and GitHub signs who built them | `scripts/release.py` |
| A broken file stops our programs | Fuzzers try random input, and each input that once failed runs in the tests | `fuzz/` |

## What this does not cover

GitHub shows the page. What GitHub itself does with it, we cannot check. We have not asked anybody from outside to test this repository.

## Vulnerability Disclosure

Security vulnerabilities MUST be reported privately via GitHub Private
Vulnerability Reporting as documented in [SECURITY.md](../SECURITY.md).
