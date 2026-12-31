# Architecture of the organisation's repository

`beonux/.github` holds three things: the page that people see at github.com/beonux, the
rules of the community, and the checks that every repository of Beonux can be tried with.
Nothing in it runs on a computer of a user.

## From a list to the profile page

```mermaid
%%{init: {"flowchart": {"nodeSpacing": 48, "rankSpacing": 76}}}%%
flowchart TB
    LIST["<b>List</b><br/>profile.toml"]:::ingress
    BUILD["<b>Writer</b><br/>tools/build.py"]:::control
    CHECK["<b>Checks</b><br/>make test"]:::security
    PAGE["<b>Profile page</b><br/>profile/README.md"]:::storage
    LIST --> BUILD
    BUILD --> CHECK
    CHECK --> PAGE
    classDef ingress fill:#E8F0FE,stroke:#1D4ED8,stroke-width:2px,color:#0F172A
    classDef control fill:#FEF3E2,stroke:#9A4A00,stroke-width:2px,color:#0F172A
    classDef security fill:#E7F6EC,stroke:#166534,stroke-width:2px,color:#0F172A
    classDef storage fill:#EEF2F6,stroke:#334155,stroke-width:2px,color:#0F172A
```

Figure 1. How a repository gets onto the profile page - its row is written once,
in the list, and a program makes the page from it.

**Legend:** blue is what people write, amber is a program, green is a check,
grey is what GitHub shows. A solid line shows the order.

**Terms & units:** TOML: a text format for lists and settings. SBOM: software
bill of materials, the list of contents.

## The rules of the community

GitHub shows `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md`, `SECURITY.md` and
`SUPPORT.md` of this repository for each public one of Beonux that has none of
its own. The same holds for the forms in `.github/ISSUE_TEMPLATE/`.

## The checks

- `scripts/check*.py` read the pages, links, names, versions and report forms
  of this repository. `make check` runs them.
- `scripts/verify-all-repos.sh` runs the checks of every repository that lies
  beside this one on the computer. `make verify-org` starts it. CI does not.
- `scripts/sbom.py` writes the list of contents, and `scripts/observability.py`
  a short report in JSON. `make sbom` and `make telemetry` start them.
- `scripts/i18n_catalog.py` holds five short messages in six languages, and the
  reader for checksum lists that the fuzzers try. Only the tests read the
  messages. The profile page itself is in English.
- `fuzz/` has three targets that send made-up text to those readers. `make test`
  plays the kept inputs again. ClusterFuzzLite makes new ones after the merge.

## What always holds

1. The profile page is never written by hand. A test makes it again and
   compares it.
2. A release is made twice from the same commit, and stops when one byte
   differs. See [what a release has](PACKAGING.md).
3. The programs here use nothing but Python itself. [The list of what comes from
   others](DEPENDENCIES.md) names the tools of CI.
