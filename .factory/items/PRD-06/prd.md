---
id: PRD-06
type: prd
title: "Watermark: AudioSeal on every episode"
parent: D-01
stage: draft
created: 2027-01-01
updated: 2027-01-01
stages:
  - {stage: draft, at: 2027-01-01T20:51Z}
---

# PRD-06 · Watermark: AudioSeal on every episode

## 1. Objective

Embed an inaudible AudioSeal watermark carrying the episode's identity in every published episode,
and check it is detectable before publishing, so that the audio is marked as AI-made even after a
platform strips its metadata and signature.

## 2. Problem Statement

From PRD-01 each episode discloses it is AI-made in speech, in its tags and in a C2PA signature.
The signature and tags live in the file's metadata, and re-encoding removes them: ffmpeg drops the
voice's C2PA manifest even on a loudness pass (D-01 P2), and directories re-encode what they serve
(S-337, S-339). EU AI Act Art. 50 expects AI-generated audio to be marked in a machine-readable way
that is robust "as far as technically feasible" (D-01 research.md §2.7.2). A mark in the sound
itself survives what metadata does not. AudioSeal survived MP3 at 128 and 64 kbps and AAC at 96
kbps with its message intact, and never showed in unmarked audio, but it took 38 minutes to mark 8
minutes of audio on the spike machine (P15), so its cost on a runner is the open question.

## 3. Solution

After mastering and before signing, the pipeline embeds an AudioSeal watermark whose 16-bit message
identifies the episode. It then detects the mark in the mastered file, and in a 64 kbps re-encode of
it, and fails the episode's `law-check` block "watermark missing" if either detection is weak, so a
badly marked episode cannot be merged. The review pull request shows the detection rate. A detect
command lets the operator check any copy of an episode, such as one downloaded from a directory,
and reports the episode it came from. The first ticket times AudioSeal on a GitHub runner; if it
does not fit the run, the ticket reports that before the rest is built.

## 4. User Stories

1. As the operator, the show's publisher, I want each episode marked in its sound, so that it is
   still identifiable as AI-made after a platform strips the metadata.
2. As the operator, I want a weak watermark to block the episode, so that an unmarked episode is
   never published by mistake.
3. As the operator, I want to check any copy of an episode, so that I can tell whether a file
   circulating is one of mine and which.

## 5. Scenarios

**UC1 — Mark and check an episode.**
Actor: the pipeline. Goal: a marked episode whose mark is proven detectable.
1. The mastered 2027-01-20 episode is 8 min 30 s long.
2. The pipeline embeds the watermark with the message for 2027-01-20.
3. It detects the mark in the file: 100% of 10-second chunks, message intact.
4. It re-encodes a copy at 64 kbps mono and detects the mark there: 100%, message intact.
5. The pull request shows "watermark: 100% / 100%, episode 2027-01-20", and signing follows.

Extensions:
- 3a. Detection is below 90% of chunks, or the message differs: the `law-check` block "watermark
  missing" fails the pull request.
- 2a. Embedding runs past its time budget: the run fails with an alert issue (PRD-05), naming the
  stage.

*Accept:* every published episode's file and its 64 kbps re-encode both show the watermark in at
least 90% of chunks with its own episode's message.

**UC2 — Check a copy.**
Actor: the operator. Goal: know whether a file is an episode, and which.
1. The operator downloads an episode from a podcast app's cache.
2. They run the detect command on it.
3. It reports "watermark found in 97% of chunks: episode 2027-01-20".

Extensions:
- 3a. No mark is found: it reports "no watermark found" with the rate.

*Accept:* the detect command names the episode for a marked copy, and reports no watermark for an
unmarked file.

## 6. Requirements

Area: episode

### ADDED

R36. WHEN an episode is mastered, the pipeline SHALL embed an AudioSeal watermark whose message
identifies the episode, before the C2PA signature is made. [UC1 2]
R37. WHEN the watermark is embedded, the pipeline SHALL detect it in the episode file and in a 64 kbps
mono re-encode of it. [UC1 3, 4]
R38. IF either detection finds the mark in fewer than 90% of 10-second chunks, or its message differs
from the episode's, THEN `law-check` SHALL fail with the block "watermark missing". [UC1 3a]
R39. The review pull request SHALL show both detection rates and the decoded episode. [UC1 5]
R40. IF embedding runs past its time budget, THEN the run SHALL fail and open an alert issue naming the
stage. [UC1 2a]
R41. WHEN the detect command is given an audio file, it SHALL report the share of chunks with the mark
and the episode the message names, or that no watermark was found. [UC2 3, 3a]
R42. The watermark SHALL be inaudible at the level measured in P15: at least 25 dB below the speech.

## 7. Implementation Decisions

- **AudioSeal 0.2.0**, MIT (S-335), with the model weights pinned by checksum; the `torch.jit.script`
  shim the spike needed on torch 2.16 is a known constraint (D-01 P15).
- **Ten-second chunks**, as in the spike, to bound memory (P15).
- **Order: master, watermark, then sign**, so the C2PA manifest covers the marked audio.
- **The 16-bit message** maps to the episode through a table kept in the repository; 65,536 values is
  about 180 years of daily episodes.

## 8. Testing Decisions

Tests check detection and blocking, not the model. Seams (proposed, to confirm with the operator):

1. **Mark and detect on the real model** with a 30-second clip: marked, re-encoded and unmarked.
   `suite` tier. Covers R36, R37, R41, R42.
2. **The block in `law-check`** with a faked detection result below and above 90%. `unit` tier.
   Covers R38, R39.
3. **The runner timing** on a real 8-minute episode on GitHub Actions. `manual` tier. Covers R40's
   budget.

## 9. Alternatives Considered

- **Metadata marking only** (ID3 and C2PA): it is stripped by re-encoding (P2); kept, but not alone.
- **A provider's own watermark**, such as SynthID on Google's voice: not under our control or
  detectable by us [inference]; not relied on.

## 10. Out of Scope

- Proving the mark survives Spotify's, Apple's and YouTube's own re-encoding — *later*, tested on
  published copies once the show is listed (D-01 research.md §5).
- Detection of a file sped up in the file itself — *never* promised; AudioSeal loses the mark at
  1.25× (P15).

## 11. Open Issues

1. AudioSeal's time on a GitHub runner is unknown; 38 minutes on the spike machine would crowd the
   05:00–07:00 window.
   Options: the standard runner; a larger runner; embedding chunks in parallel.
   Next step: a `/prototype` timing on a runner as the first ticket; it blocks the rest and may
   reopen this PRD.
2. These seams are unconfirmed by the operator.
   Next step: a question to the operator before tickets are cut.

## 12. Further Notes

- Depends on PRD-05 (the daily run and its alerts) and PRD-03 (the block it adds to `law-check`).
- Prior art: D-01 research.md §5 answer 2, P2, P15; survey-L.
- Ids: the `episode` area has no living spec; PRD-01 uses `R1`–`R21` and PRD-04 `R22`–`R35`, so this
  PRD adds `R36`–`R42`.
