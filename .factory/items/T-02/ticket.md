---
id: T-02
type: ticket
title: Feed rebuild from published episode folders
parent: PRD-01
stage: ready
created: 2027-01-01
updated: 2027-01-01
deps: [T-01]
priority: 3
stages:
  - {stage: ready, at: 2027-01-01T22:19Z}
---

# T-02 · Feed rebuild from published episode folders

Part of PRD-01 (Tracer bullet: one story, by hand, to the public feed): Make one real one-story episode by hand, from a TLDR AI item to the public feed at podcast.agranado.com, through the operator's review pull request, so that every stage of the pipeline exists end to end before any stage is made good.

## Behaviour

- Publishing builds the feed as a pure function of every published episode folder: valid RSS 2.0
  with the iTunes namespace and `itunes:block` set to yes.
- Each item's publication date is the merge time recorded in its episode folder, and its
  description carries the AI disclosure and "reviewed by a human editor".
- Adding an episode leaves every earlier item byte for byte.
- A CLI stage writes the feed from a directory of episode folders.

## Acceptance

- Unit tests on fixture episode folders: validity, the iTunes tags and `itunes:block`, the date,
  the disclosure, earlier items unchanged when a third is added.
- Demo: the stage run on two fixture episodes, and the feed opened in a validator.

Blocked by: T-01
Covers: R15, R16, R17, R18
Test-tier: R15 unit
Test-tier: R16 unit
Test-tier: R17 unit
Test-tier: R18 unit
Tier: implementer
Confidence: high
Label: ready-for-agent
Risk: low
Risk-confidence: high
