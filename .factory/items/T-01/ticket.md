---
id: T-01
type: ticket
title: "Project setup: Python skeleton, context contracts, CI and the public repository"
parent: PRD-01
stage: done
created: 2027-01-01
updated: 2027-01-01
deps: []
priority: 3
stages:
  - {stage: ready, at: 2027-01-01T22:19Z}
  - {stage: build, at: 2027-01-01T22:43Z}
  - {stage: review, at: 2027-01-01T22:49Z}
  - {stage: qa, at: 2027-01-01T23:08Z}
  - {stage: done, at: 2027-01-01T23:08Z}
links:
  pr: "#1"
review:
  outcome: approved
  commit: "86a5383fd82ccfccd12602cc6b915a1347ed3fee"
  by: "agranado"
  at: 2027-01-01T23:08Z
qa:
  outcome: pass
  by: "agranado"
  at: 2027-01-01T23:08Z
---

# T-01 · Project setup: Python skeleton, context contracts, CI and the public repository

Part of PRD-01 (Tracer bullet: one story, by hand, to the public feed): Make one real one-story episode by hand, from a TLDR AI item to the public feed at podcast.agranado.com, through the operator's review pull request, so that every stage of the pipeline exists end to end before any stage is made good.

## Behaviour

- Lay down the Python project of ADR-0002 (Python 3.13, uv, pytest, pyright strict, pydantic) with
  one package per context of ADR-0001 (Editorial, Gates, Audio, Publishing, Review record, Workflow
  shell), each empty but for a smoke test, and an import-linter contract that refuses one context
  importing another.
- Fill the engineering article's test-tier table and run command, and drop its `.template` suffix
  once every mark is stamped, or record each mark left as a reason.
- Add a CI workflow that runs the tests, pyright, import-linter and the docs gate on every push and
  pull request.
- Write the decision record for the public repository (D-01 decisions 2027-01-01 Q6, reversing
  2026-12-30), citing the risk the operator accepted.
- **Ask the operator before** creating the public GitHub repository and pushing `main` to it; then
  create it, push, and turn on branch protection for `main`.

## Acceptance

- The repository is public on GitHub, `main` is protected, and CI is green on it.
- A test importing one context from another fails import-linter in CI (shown once, then removed).
- The decision record is indexed; the docs gate passes.
- Demo: the CI run on `main`, green.

Covers: none (prefactor)
Tier: implementer
Confidence: medium
Label: none
Risk: high irreversible
Risk-confidence: high
