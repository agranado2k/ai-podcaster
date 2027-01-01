---
id: T-03
type: ticket
title: "Editorial: one TLDR story to a validated script"
parent: PRD-01
stage: review
created: 2027-01-01
updated: 2027-01-01
deps: [T-01]
priority: 3
stages:
  - {stage: ready, at: 2027-01-01T22:19Z}
  - {stage: build, at: 2027-01-01T23:28Z}
  - {stage: review, at: 2027-01-01T23:41Z}
tests:
  commit: "9359c6e39e0233ec098b91d35a1f6cfd5efcd455"
  by: "agranado"
  at: 2027-01-01T23:25Z
links:
  pr: "#6"
---

# T-03 · Editorial: one TLDR story to a validated script

Part of PRD-01 (Tracer bullet: one story, by hand, to the public feed): Make one real one-story episode by hand, from a TLDR AI item to the public feed at podcast.agranado.com, through the operator's review pull request, so that every stage of the pipeline exists end to end before any stage is made good.

## Behaviour

- Editorial's intake stage reads TLDR AI's RSS for a date and takes the issue's first story whose
  original's site is on the allowlist; with no issue, or no usable original, it stops and logs each
  story skipped with its reason.
- It fetches the original and hands its text, never TLDR's summary, to the writer port.
- The writer port has a fake for tests and an Anthropic adapter (Claude Opus 5.6, the key from the
  environment).
- The writer's reply is validated into `script.json`: the spoken AI notice first, an intro naming
  the day covered, and a source URL for every sentence; a reply outside that shape stops the run
  before voicing.
- The allowlist is a config file the operator owns; the glossary's Editorial terms are used.

## Acceptance

- Suite tests with a recorded TLDR feed and original and the fake writer: a folder with a valid
  `script.json`; no issue, no usable original, a malformed reply, each stopping with its reason.
- Unit tests on the script model: the notice first, the day named, a source per sentence.
- A live contract check against TLDR and the writer, run on demand (manual).
- Demo: the stage run for a real date, printing the script with its sources.

Blocked by: T-01
Covers: R1, R2, R3, R4, R5, R6
Test-tier: R1 suite
Test-tier: R2 suite
Test-tier: R3 suite
Test-tier: R4 unit
Test-tier: R5 unit
Test-tier: R6 unit
Tier: implementer
Confidence: high
Label: ready-for-agent
Risk: low
Risk-confidence: medium
Accept-test: R1 tests/test_editorial_script_stage.py::test_intake_takes_the_first_story_whose_original_is_on_the_allowlist
Accept-test: R2 tests/test_editorial_script_stage.py::test_a_day_with_no_issue_stops_without_a_script
Accept-test: R2 tests/test_editorial_script_stage.py::test_an_issue_with_no_usable_original_stops_and_logs_each_story_skipped
Accept-test: R3 tests/test_editorial_script_stage.py::test_the_writer_is_given_the_original_text_and_never_the_tldr_summary
Accept-test: R4 tests/test_editorial_script_stage.py::test_every_story_sentence_in_the_script_names_its_source
Accept-test: R5 tests/test_editorial_script_stage.py::test_the_script_opens_with_the_spoken_ai_notice
Accept-test: R5 tests/test_editorial_script_stage.py::test_the_intro_after_the_notice_names_the_day_covered
Accept-test: R6 tests/test_editorial_script_stage.py::test_a_reply_with_a_sentence_missing_its_source_stops_without_a_script
Accept-test: R6 tests/test_editorial_script_stage.py::test_a_reply_that_is_not_a_script_stops_without_a_script
