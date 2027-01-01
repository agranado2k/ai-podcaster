---
id: T-02
type: ticket
title: Feed rebuild from published episode folders
parent: PRD-01
stage: review
created: 2027-01-01
updated: 2027-01-01
deps: [T-01]
priority: 3
stages:
  - {stage: ready, at: 2027-01-01T22:19Z}
  - {stage: build, at: 2027-01-01T23:27Z}
  - {stage: review, at: 2027-01-01T23:33Z}
tests:
  commit: "31bf82b28f868e89be3d0ed1fa0b240e04a2eb2e"
  by: "agranado"
  at: 2027-01-01T23:24Z
links:
  pr: "#5"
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
Accept-test: R15 tests/test_feed_acceptance.py::test_r15_item_publication_date_is_the_merge_time
Accept-test: R16 tests/test_feed_acceptance.py::test_r16_item_description_carries_the_ai_disclosure_and_human_review
Accept-test: R17 tests/test_feed_acceptance.py::test_r17_adding_an_episode_keeps_every_earlier_item_byte_for_byte
Accept-test: R18 tests/test_feed_acceptance.py::test_r18_feed_is_rss_2_with_the_itunes_namespace_and_blocked
Accept-test: R18 tests/test_feed_acceptance.py::test_r18_the_feed_stage_writes_the_rebuilt_feed
