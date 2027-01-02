---
id: T-04
type: ticket
title: "Audio: voice, master, tag and sign the episode"
parent: PRD-01
stage: review
created: 2027-01-01
updated: 2027-01-01
deps: [T-01]
priority: 3
stages:
  - {stage: ready, at: 2027-01-01T22:19Z}
  - {stage: build, at: 2027-01-01T23:31Z}
  - {stage: review, at: 2027-01-01T23:50Z}
tests:
  commit: "0bec5db7375a61705ced7c8c0b0c13062d02e5ee"
  by: "agranado"
  at: 2027-01-01T23:29Z
links:
  pr: "#7"
---

# T-04 · Audio: voice, master, tag and sign the episode

Part of PRD-01 (Tracer bullet: one story, by hand, to the public feed): Make one real one-story episode by hand, from a TLDR AI item to the public feed at podcast.agranado.com, through the operator's review pull request, so that every stage of the pipeline exists end to end before any stage is made good.

## Behaviour

- Audio's stages read `script.json` and write the finished MP3 and `audio.json`.
- The voice port has a fake (a generated tone) and a Gemini 3.8 Flash TTS adapter, voice Charon.
- Mastering is ffmpeg two-pass loudnorm with a limiter: −16 ±1 LUFS, true peak at or below −2 dBTP.
- ID3 tags carry the title, the day covered, the show's name and an AI-disclosure comment.
- The MP3 is signed with c2patool (pinned, checksum-verified) using a certificate from the project's
  own CA, keeping the voice's manifest as parent where there is one. The CA key stays offline;
  the signing key and certificate come from the environment. Generating the CA and the signing
  certificate is done with the operator, who keeps the CA key.

## Acceptance

- Suite tests on a generated tone through real ffmpeg and c2patool: measured loudness and true
  peak, the tags read back, c2patool reporting the manifest valid.
- A live contract check against Gemini, run on demand (manual).
- Demo: a short real script voiced, mastered, tagged and signed, and the operator listening to it.

Blocked by: T-01
Covers: R7, R8, R9, R10
Test-tier: R7 manual
Test-tier: R8 suite
Test-tier: R9 suite
Test-tier: R10 suite
Accept-test: R8 tests/test_audio_finishing.py::test_the_mastered_episode_measures_minus_16_lufs_with_true_peak_at_or_below_minus_2_dbtp
Accept-test: R9 tests/test_audio_finishing.py::test_the_episode_mp3_carries_id3_tags_for_title_day_show_and_ai_disclosure
Accept-test: R10 tests/test_audio_finishing.py::test_the_episode_mp3_carries_a_c2pa_manifest_signed_with_the_project_certificate
Accept-test: R10 tests/test_audio_finishing.py::test_the_signed_episode_keeps_the_voice_manifest_as_its_parent_ingredient
Accept-test: R10 tests/test_audio_finishing.py::test_the_audio_finish_command_writes_a_signed_episode_and_audio_json_into_the_folder
Tier: implementer
Confidence: medium
Label: none
Risk: high security
Risk-confidence: high
