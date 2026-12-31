<!-- SPDX-License-Identifier: MIT OR Apache-2.0 -->

# 2. Take out the copied proofs

Status: accepted
Written down: 2026-12-31

## Context

Lean proofs had been copied here from another repository. They proved nothing about the programs in this one, and a reader could believe otherwise.

## Decision

The proofs are gone. The owner said yes on 30 December 2026. Tests that run every line, and fuzzing of the parts that read files, check this repository.

## Consequences

No page here may speak of a proof. Repositories that prove something of their own keep their proofs.
