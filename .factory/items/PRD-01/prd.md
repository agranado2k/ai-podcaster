---
id: PRD-01
type: prd
title: "Tracer bullet: one story, by hand, to the public feed"
parent: D-01
stage: draft
created: 2027-01-01
updated: 2027-01-01
stages:
  - {stage: draft, at: 2027-01-01T20:51Z}
---

# PRD-01 · Tracer bullet: one story, by hand, to the public feed

## 1. Objective

Make one real one-story episode by hand, from a TLDR AI item to the public feed at
`podcast.agranado.com`, through the operator's review pull request, so that every stage of the
pipeline exists end to end before any stage is made good.

## 2. Problem Statement

The operator wants a daily AI-news show to listen to instead of reading the newsletter, then to
open the source only for the stories they liked (D-01, operator 2026-12-31). Nothing of it exists
yet: the repository holds only the agentic-sdlc kit, and every part of the pipeline so far has been
a throwaway spike (D-01 research.md, P1–P15). Until one episode goes all the way, from an intake
to a podcast app, no stage can be tested against the ones beside it, and the hard parts (the review
pull request, the publish on merge, the AI marking, the public feed) stay guesses.

## 3. Solution

The operator starts a run by hand for a date. The pipeline reads that day's TLDR AI issue, takes
its first story whose original article is on the operator's allowlist, and has the writer turn
the original into a short script: a spoken AI notice, a one-line intro naming the day covered,
the story, and an outro pointing to the show notes. Every sentence of the script names its source.
The voice reads the script, the audio is mastered to podcast loudness, tagged and signed, and a
review pull request opens with the script, the show notes and a link to the audio preview. The
operator reads, listens and merges. The merge publishes: the MP3 and a regenerated `feed.xml` go to
GitHub Pages at `podcast.agranado.com`, and the operator's phone app plays the new episode.

The checks that make an episode safe (PRD-02, PRD-03) are not in this PRD; the operator's review is
the only gate here, which is why the tracer bullet is run by hand.

## 4. User Stories

1. As the operator, I want to start one episode for a date by hand, so that I can see the whole
   pipeline work before it runs on its own.
2. As the operator, I want each episode to reach me as a pull request with its script, sources and
   audio, so that I review it where the record of my review is kept.
3. As the operator, I want my merge to publish the episode, so that nothing goes out that I did not
   approve.
4. As a listener, I want the episode in my podcast app with a link to each story's source, so that
   I can listen and then open only what I liked.
5. As the operator, legally responsible for the show, I want every episode to disclose and mark
   that it is AI-made, so that it meets the EU AI Act Art. 50 and platform rules from the first
   episode.

## 5. Scenarios

**UC1 — Make the tracer episode.**
Actor: the operator. Goal: a review pull request for one one-story episode.
1. The operator starts the `episode` workflow by hand on GitHub Actions for 2027-01-04.
2. The pipeline reads TLDR AI's RSS feed, finds the 2027-01-04 issue and takes its first story
   whose original is on the allowlist, say a lab's launch post.
3. It fetches the original and gives its text, never TLDR's summary, to the writer.
4. The writer returns a script: the spoken AI notice, an intro naming 4 January 2027, the story,
   and the outro; each sentence carries its source URL.
5. The voice (Gemini 3.8 Flash TTS, Charon) reads the script; the audio is mastered, tagged and
   signed.
6. A pull request "Episode 2027-01-04" opens with the script and its sources, the show notes and a
   link to the audio preview.

Extensions:
- 2a. No 2027-01-04 issue is in the feed: the run stops, opens no pull request, and its log says
  so.
- 2b. No story's original is on the allowlist, or every such original is paywalled or unreadable:
  the run stops, opens no pull request, and its log names each story skipped and why.
- 4a. The writer's reply is not a script in the expected shape: the run stops with the reason in
  its log; nothing is voiced.
- 5a. The voice call fails: the run stops with the reason in its log (fallback voices are PRD-05).

*Accept:* a pull request exists whose script names a source URL for every sentence, whose show
notes give the story's headline and link, and whose audio preview plays, with the spoken AI notice
first.

**UC2 — Publish by merging.**
Actor: the operator. Goal: the episode is in the public feed.
1. The operator reads the script, listens to the preview and merges the pull request.
2. The publish job adds the MP3 to the Pages site and regenerates `feed.xml` from every published
   episode.
3. The new item's publication date is the merge time, and its description carries the AI
   disclosure and the "reviewed by a human editor" line.

Extensions:
- 1a. The operator closes the pull request instead: nothing is published.
- 2a. The publish job fails: the feed is left as it was, and the job's failure shows on the merge
  commit.

*Accept:* `https://podcast.agranado.com/feed.xml` lists the episode with the merge time as its
date, earlier items unchanged, and the MP3 URL answers 200 and a ranged request 206.

**UC3 — Listen on the phone.**
Actor: a listener (first, the operator). Goal: the episode plays and its source is one tap away.
1. The listener's app has the feed added by URL.
2. The app shows the new episode, plays it and seeks within it.
3. The listener opens the show notes and taps the story's link, which opens the original.

*Accept:* the operator confirms on their phone that the episode plays, seeks, and that its show
notes link to the original article (manual).

## 6. Requirements

Area: episode

### ADDED

R1. WHEN the operator starts a run for a date, the pipeline SHALL read that date's TLDR AI issue
from its RSS feed and take the issue's first story whose original's site is on the allowlist.
[UC1 2]
R2. IF the date has no TLDR AI issue, or no story in it has an allowlisted original that can be
read without a paywall, THEN the pipeline SHALL stop without opening a pull request and log each
story skipped with its reason. [UC1 2a, 2b]
R3. The pipeline SHALL give the writer the original article's text as the story's facts, and never
TLDR's own summary. [UC1 3]
R4. The script SHALL name, for every sentence, the URL of the original it rests on. [UC1 4]
R5. The script SHALL open with the spoken AI notice, followed by an intro that names the day the
episode covers. [UC1 4]
R6. IF the writer's reply is not a script in the expected shape, THEN the pipeline SHALL stop
before voicing and log the reason. [UC1 4a]
R7. The pipeline SHALL voice the script with the configured voice, Gemini 3.8 Flash TTS with the
voice Charon. [UC1 5]
R8. The mastered episode SHALL measure −16 ±1 LUFS integrated, with a true peak at or below −2 dBTP.
[UC1 5]
R9. The episode MP3 SHALL carry ID3 tags for its title, the day covered, the show's name and an
AI-disclosure comment. [UC1 5]
R10. The episode MP3 SHALL carry a C2PA manifest signed with the project's own certificate, which
c2patool reads back as valid, and SHALL keep the voice's own manifest as its parent ingredient
where the voice supplies one. [UC1 5]
R11. WHEN an episode is built, the pipeline SHALL open a review pull request holding the script with
its sources, the show notes and a link to the audio preview. [UC1 6]
R12. The show notes SHALL give each story its headline and its original's link. [UC1 6, UC3 3]
R13. WHEN the operator merges a review pull request, the publish job SHALL put the episode's MP3 on
the Pages site and regenerate `feed.xml` from every published episode. [UC2 2]
R14. IF the operator closes a review pull request without merging it, THEN the pipeline SHALL
publish nothing from it. [UC2 1a]
R15. The feed item's publication date SHALL be the merge time. [UC2 3]
R16. The feed item's description SHALL carry the AI disclosure and the line "reviewed by a human
editor". [UC2 3]
R17. WHEN an item is added, the feed SHALL keep every earlier item byte for byte. [UC2 Accept]
R18. The feed SHALL be valid RSS 2.0 with the iTunes namespace, and SHALL carry `itunes:block` set
to `yes` until the show is submitted to directories. [UC2 Accept]
R19. The Pages site SHALL serve each episode MP3 with 200, and answer a ranged request with 206.
[UC2 Accept]
R20. IF the publish job fails, THEN the feed SHALL stay as it was before the merge. [UC2 2a]
R21. No API key or signing key SHALL appear in the repository, a pull request, a run log or an
episode artifact; keys SHALL come from Actions secrets.

## 7. Implementation Decisions

- **One public repository** holds the code, the review pull requests and the Pages site
  (D-01 decisions 2027-01-01 Q6, reversing 2026-12-30). The custom domain `podcast.agranado.com`
  moves from the spike repository `agranado2k/ai-podcaster-feed-spike` to this one; the Cloudflare
  record stays DNS-only (P14). The first ticket writes the decision record for going public.
- **The episode is a folder**, one per day covered, holding the script with its sources, the show
  notes and the episode's metadata; it is what the review pull request adds and what the publish
  job reads. `feed.xml` is never edited in a pull request: it is regenerated at publish from every
  published episode, so several open pull requests never conflict (D-01 Q5, Q6).
- **Published MP3s live in the repository's Pages content**, not Git LFS (rejected, D-01 research
  §4) and not Actions artifacts, which expire. The audio preview in the pull request is an Actions
  artifact, public to signed-in GitHub users (D-01 decisions, Q6 consequences).
- **Three providers behind three ports**: the writer (Claude Opus 5.6 through the Anthropic API,
  research §4, about $10 a month), the voice (Gemini 3.8 Flash TTS, operator 2027-01-01), and
  later the checker (OpenAI, PRD-02). Each port has a fake for tests; the live adapters are the
  only code that calls out.
- **The spoken AI notice** is fixed text, the first line of every script: "This episode was written
  and voiced by AI from public sources, and reviewed by a human editor." It is not the writer's to
  word. The disclosure in the feed and the ID3 comment say the same.
- **Signing**: c2patool from a pinned, checksum-verified release (P13, 0.27.23), with a signing
  certificate from the project's own CA; the signing key is an Actions secret, and the CA key
  stays offline (D-01 research §5 answer 2).
- **Mastering** is ffmpeg's two-pass loudnorm with a limiter (P3).

## 8. Testing Decisions

A test here checks what the operator or a listener could see: the pull request's content, the
episode files, the feed and the audio's measured properties, never how a stage does its work. The
seams, confirmed by the operator (2027-01-01):

1. **The episode command, end to end, with the outside services faked**: a recorded TLDR feed and
   original article in; fake writer and voice; out comes the episode folder and the MP3. Most
   tests, `suite` tier. Covers R1–R7, R11, R12.
2. **Publishing**: an approved episode folder plus the current feed in, the new feed out; valid
   RSS, the enclosure URL and byte length, the merge time as date, the disclosure, earlier items
   unchanged, a failed publish leaving the feed alone. `unit` tier. Covers R13–R18, R20.
3. **Audio finishing on the real tools**: a short generated tone through the real ffmpeg and
   c2patool; measured loudness −16 ±1 LUFS and true peak ≤ −2 dBTP, the notice first, ID3 tags
   present, the manifest valid. `suite` tier. Covers R8–R10.
4. **The GitHub flow, once by the operator**: a run by hand, the pull request, the merge, the feed
   and the phone (UC3). `manual` tier, with a workflow linter on every push. Covers R19 and UC3.
5. **Live contract checks**, on demand and never in CI: one real call each to TLDR, the writer and
   the voice, so a provider's change is caught. `manual` tier.

R21 is held by a test that scans the repository, the episode folder and the run's logs for the
shape of each key in use. There is no prior art in the codebase; the spike scripts of D-01 (P1,
P3, P12, P13) are reference, not code to copy.

## 9. Alternatives Considered

- **A private project repository with a separate public feed repository**: lost to one public
  repository (D-01 Q6); the operator accepted that a flagged draft in a public pull request is
  already published.
- **ElevenLabs as the voice**: the operator found both fine and chose Gemini on price
  (D-01 decisions 2027-01-01); ElevenLabs stays as the fallback in PRD-05.
- **Start with the full episode (option 1 of proposals.md as a private briefing)**: option 2 was
  chosen; the tracer bullet is its first slice.

## 10. Out of Scope

- The claim checker and the audio check — *later*, PRD-02.
- The law check — *later*, PRD-03.
- More than one story, the lab blogs, chapters — *later*, PRD-04.
- The daily schedule, fallback voices, alerts — *later*, PRD-05.
- The AudioSeal watermark — *later*, PRD-06.
- The review labels and weekly summary — *later*, PRD-07.
- Directories and Transistor, and `itunes:block` off — *later*, when the operator decides to list
  the show.
- Publishing without the operator's merge — *later*, reopened only by the operator's decision on the
  review record (D-01 Q1).

## 11. Open Issues

1. The language, the code's structure and its test tooling are not chosen.
   Options: Python (every spike, AudioSeal and Whisper are Python), or another stack.
   Next step: a `/design-brief` ticket first, with the operator's yes; it blocks every other ticket.
2. The writer needs an Anthropic API key, which the operator has not yet given.
   Options: a key in `~/.config/ai-podcaster/anthropic.key` locally and an Actions secret; or
   another writer from a provider other than OpenAI.
   Next step: ask the operator when the live contract check (seam 5) is reached.
3. GitHub Pages caps a site at 1 GB; at about 4 MB an episode that lasts about eight months.
   Options: move to Transistor before then; prune old episodes; an object store.
   Next step: a question to the operator at PRD-05, or when the show is listed.
4. Creating the public repository and pushing to it is an outward action.
   Options: the operator creates it, or approves an agent creating it.
   Next step: ask the operator at the ticket that first pushes.

## 12. Further Notes

- Depends on nothing. PRD-02, PRD-03 and PRD-07 build on its pull request and episode folder.
- Prior art: D-01 research.md §4 and the prototype table (P3 loudness, P6 TLDR feed, P12 Gemini
  voice, P13 signing, P14 the custom domain); proposals.md option 2.
- Ids: the `episode` area has no living spec and no other PRD in flight uses it, so this PRD
  numbers `R1` to `R21`. PRD-04 and PRD-06 continue the same area.
