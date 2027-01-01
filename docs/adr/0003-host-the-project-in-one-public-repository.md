# ADR-0003: Host the project in one public repository

- **Status**: Accepted
- **Date**: 2027-01-01
- **Deciders**: Arthur Granado
- **Supersedes / amends**: the 2026-12-30 decision to keep the repository private while building (D-01 decisions; no ADR recorded it)
- **Superseded by**: —

## Context and problem statement

The pipeline needs somewhere to keep its code, to open the daily review pull request the operator
merges, and to serve the feed. On 2026-12-30 the operator decided to keep the repository private
until the output reached a minimal confidence, then make it public.

During D-01's phase 5 grilling (Q6, 2027-01-01) the operator chose instead one public repository
holding the code, the review pull requests and the feed from the start. This is hard to reverse:
anything pushed to a public repository, a pull request's text included, can be copied the moment it
is pushed, and making the repository private later does not take it back.

## Decision drivers

1. The simplest setup that runs the daily review (operator, 2027-01-01).
2. No key, and none of the operator's raw voice recordings, is ever exposed.
3. The publish step can wait on a human, not only on the merge.

## Considered options

1. **One public repository for code, review pull requests and feed** — chosen.
2. **A private repository, made public later** (the 2026-12-30 decision) — rejected: on the free
   plan a private repository cannot use Actions environment required reviewers (D-01 decisions,
   2026-12-27), and GitHub Pages on a private repository needs a paid plan.
3. **A private repository for code and review, a public one for the feed only** — rejected: two
   repositories and a cross-repository publish for a one-person show; not the simplest setup.

## Decision outcome

Chosen: **one public repository**, `agranado2k/ai-podcaster`, with `main` protected so that only a
merged pull request changes it. The feed and show notes are served from it on GitHub Pages at
podcast.agranado.com; the MP3s are GitHub Release assets of the same repository (PRD-01).

**The risk the operator accepted** (D-01 decisions, Q6): a review pull request shows the full
script and every flag the checks raised, so a flagged line — about a named person, say — is already
public before the operator rejects it (D-01 research §2.7.3). The audio preview, an Actions
artifact, can be downloaded by any signed-in GitHub user, so it is public too.

## Consequences

- **Good**: one place for everything; Actions environment required reviewers are available, so the
  publish job can sit behind the operator's approval as well as the merge.
- **Bad**: every draft, flag and preview is public before review. The law-check (PRD-03) reduces
  what reaches a pull request; it does not make a pull request private.
- **Neutral**: keys live in Actions secrets and on the operator's machine only; the operator's raw
  recordings stay offline. A key scan runs on every pull request (PRD-01 R21).

## More information

- D-01 `decisions.md`, 2026-12-30 ("Repo: private while building") and 2027-01-01 Q6 and its
  consequences.
- The first push to the public repository is the operator's go, asked for by ticket T-01.
