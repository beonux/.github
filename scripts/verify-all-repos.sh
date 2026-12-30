#!/usr/bin/env bash
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau and Beonux contributors
# SPDX-License-Identifier: MIT OR Apache-2.0
#
# verify-all-repos.sh: Canonical organization-wide verification harness for github.com/beonux.
# Runs the Lean 4 proofs of each repository that has some, ShellCheck, unit/automation tests, 100% coverage gates,
# deterministic SPDX 2.3 SBOM verification, benchmarks, and `beonux.telemetry.v1` JSON checks
# across the Beonux repositories listed in ALL_REPOS.
set -euo pipefail

export PATH="$HOME/.local/bin:$HOME/.elan/bin:$PATH"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DEFAULT_ORG_DIR="$(cd "${SCRIPT_DIR}/../.." && pwd)"
ORG_DIR="${BEONUX_ORG_DIR:-$DEFAULT_ORG_DIR}"
DRY_RUN=0
SKIP_FETCH=0
ONLY_REPO=""

ALL_REPOS=(
    beonux-core
    beonux-upgrade
    beonux-recovery
    beonux-settings
    beonux-ai
    beonux-decisions
    beonux-fonts
    beonux-plymouth
    beonux-shell
    beonux-icons
    beonux.github.io
    beonux-wiki
    beonux-press
    .github
)

usage() {
    cat <<'EOF'
Usage: verify-all-repos.sh [OPTIONS]
  --org-dir DIR     Root directory containing the cloned beonux repositories
  --repo NAME       Verify only the named repository
  --skip-fetch      Do not run `git fetch origin` (offline mode)
  --dry-run         Print planned verification commands without executing them
  -h, --help        Show this help message
EOF
}

while [ $# -gt 0 ]; do
    case "$1" in
        --org-dir) ORG_DIR="${2:?--org-dir requires a path}"; shift 2 ;;
        --repo) ONLY_REPO="${2:?--repo requires a repository name}"; shift 2 ;;
        --skip-fetch) SKIP_FETCH=1; shift ;;
        --dry-run) DRY_RUN=1; shift ;;
        -h|--help) usage; exit 0 ;;
        *) printf 'Unknown option: %s\n' "$1" >&2; usage >&2; exit 1 ;;
    esac
done

run_step() {
    if [ "$DRY_RUN" -eq 1 ]; then
        printf '[dry-run] %s\n' "$*"
    else
        "$@"
    fi
}

verify_repo() {
    local r="$1"
    local repo_dir="${ORG_DIR}/${r}"
    printf '\n================ beonux/%s ================\n' "$r"
    if [ "$DRY_RUN" -eq 0 ] && [ ! -d "$repo_dir" ]; then
        printf '[ERROR] Missing repository checkout: %s\n' "$repo_dir" >&2
        return 1
    fi
    if [ "$DRY_RUN" -eq 1 ]; then
        printf '[dry-run] cd %s && run its checks\n' "$repo_dir"
        return 0
    fi

    (
        cd "$repo_dir"
        if [ "$SKIP_FETCH" -eq 0 ]; then
            git fetch origin --quiet || true
        fi
        git status --short --branch
        # The fonts call theirs "prove". beonux-decisions checks its own with Anneal in CI.
        if [ "$r" = "beonux-fonts" ]; then
            make prove
        elif grep -q '^lean:' Makefile; then
            make lean
        else
            printf '[proofs] %s has none to run here\n' "$r"
        fi

        if command -v shellcheck >/dev/null 2>&1; then
            local sh_files
            sh_files="$(find . -maxdepth 3 -name '*.sh' -not -path './.git/*' -not -path './target/*' -not -path './.lake/*')"
            if [ -n "$sh_files" ]; then
                # shellcheck disable=SC2086
                shellcheck -S warning $sh_files
            fi
        fi

        if [ "$r" = "beonux-shell" ]; then
            python3 scripts/check-readme.py
            python3 -m unittest discover -s tests -v
            make coverage
            make sbom
            make bench
        elif [ "$r" = "beonux-icons" ]; then
            make lint
            make test
            bash scripts/coverage.sh
            make sbom-spdx
            make bench
        elif [ "$r" = "beonux-decisions" ] || [ "$r" = "beonux-fonts" ]; then
            make test
            return 0
        else
            make test
            make coverage
            make sbom
            make bench
        fi
        make telemetry
    )
}

if [ "$DRY_RUN" -eq 0 ]; then
    lean --version
    lake --version
fi

TARGETS=()
if [ -n "$ONLY_REPO" ]; then
    TARGETS=("$ONLY_REPO")
else
    TARGETS=("${ALL_REPOS[@]}")
fi

for repo in "${TARGETS[@]}"; do
    verify_repo "$repo"
done

printf '\n=== Verified %d beonux repository(ies) successfully ===\n' "${#TARGETS[@]}"
