---
id: T-05
type: ticket
title: "Episode workflow: a review pull request by hand"
parent: PRD-01
stage: ready
created: 2027-01-01
updated: 2027-01-01
deps: [T-03, T-04]
priority: 3
stages:
  - {stage: ready, at: 2027-01-01T22:19Z}
---

# T-05 · Episode workflow: a review pull request by hand

Part of PRD-01 (Tracer bullet: one story, by hand, to the public feed): Make one real one-story episode by hand, from a TLDR AI item to the public feed at podcast.agranado.com, through the operator's review pull request, so that every stage of the pipeline exists end to end before any stage is made good.

## Behaviour

- The Workflow shell gets an `episode` workflow, started by hand for a date, that runs Editorial's
  and Audio's stages in order over one episode folder.
- It opens a review pull request adding the episode folder: the script with its sources, the show
  notes with each story's headline and original link, and a link to the audio preview uploaded as
  an Actions artifact.
- Keys come from Actions secrets only. A test scans the repository, the episode folder and the
  run's logs for the shape of each key in use and fails on any hit.
- Setting the Actions secrets is the operator's step, asked for in the pull request.

## Acceptance

- Suite tests of the shell with a faked `gh`: the pull request's title, body and files.
- Unit tests of the show notes.
- The key-scan test, green, and red on a planted fake key.
- Demo: the operator starts the workflow for a real date, and a review pull request appears with a
  playable preview.

Blocked by: T-03, T-04
Covers: R11, R12, R21
Test-tier: R11 suite
Test-tier: R12 unit
Test-tier: R21 suite
Tier: implementer
Confidence: medium
Label: none
Risk: high security
Risk-confidence: high
