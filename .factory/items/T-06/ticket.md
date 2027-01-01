---
id: T-06
type: ticket
title: Publish on merge to GitHub Releases and the Pages feed
parent: PRD-01
stage: ready
created: 2027-01-01
updated: 2027-01-01
deps: [T-02, T-05]
priority: 3
stages:
  - {stage: ready, at: 2027-01-01T22:19Z}
---

# T-06 · Publish on merge to GitHub Releases and the Pages feed

Part of PRD-01 (Tracer bullet: one story, by hand, to the public feed): Make one real one-story episode by hand, from a TLDR AI item to the public feed at podcast.agranado.com, through the operator's review pull request, so that every stage of the pipeline exists end to end before any stage is made good.

## Behaviour

- Merging a review pull request runs a publish job that attaches the episode's MP3 to a GitHub
  Release for that episode, records the merge time in the episode folder, and rebuilds the feed
  with Publishing's stage onto GitHub Pages at podcast.agranado.com, its enclosures pointing at the
  release assets.
- Closing a review pull request without merging publishes nothing.
- A failed publish job leaves the live feed as it was.
- The custom domain moves from the spike repository to this one, with the operator, and the
  Cloudflare record stays DNS-only.

## Acceptance

- A suite test of the publish job's steps with a faked Pages deploy: a failure leaves the feed
  unchanged.
- Manual, by the operator: merge a real review pull request; the feed lists it with the merge time;
  the MP3 URL answers 200 after redirects and a ranged request 206; a closed pull request publishes nothing; the episode
  plays and seeks on their phone, and its show notes link to the original (UC3).
- Demo: the operator's phone playing the episode.

Blocked by: T-02, T-05
Covers: R13, R14, R19, R20
Test-tier: R13 manual
Test-tier: R14 manual
Test-tier: R19 manual
Test-tier: R20 suite
Tier: implementer
Confidence: medium
Label: none
Risk: high irreversible
Risk-confidence: medium
