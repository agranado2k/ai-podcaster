---
id: D-01
type: discovery
title: Reviewed daily AI news podcast
parent: ai-podcaster
stage: shaped
created: 2026-12-26
updated: 2027-01-01
stages:
  - {stage: exploring, at: 2026-12-26T17:48Z}
  - {stage: shaped, at: 2027-01-01T14:47Z}
---

## Problem

Keeping up with AI news takes time: launches, papers and announcements land every day across
lab blogs, arXiv, aggregators and the tech press (S-1 §4.1). Newsletters such as TLDR AI
collect them, but they still have to be read. The operator wants a daily audio show instead:
**listen to the day's AI news, then open the source only for the stories you liked**
(operator, 2026-12-31). Doing that in public, with an AI writer and an AI voice, is the hard
part: the show must not publish unsupported or fabricated claims, must disclose and mark that
it is AI-made (EU AI Act Art. 50, in force since 2 Aug 2026, research.md §2.7.2), and must
stay inside UK and EU law on named people and copyright (research.md §2.7–§2.8). Research found
the strongest controls are a fixed source allowlist, an independent checker from another
provider, and a human editor until the error record says otherwise (research.md §1).

## Target user

- **Listeners**: tech-curious professionals who already get AI news by newsletter and would
  rather hear it, in English (S-1 §2; operator, 2026-12-31).
- **The operator**: the show's editor and publisher, legally responsible for each episode
  (operator, 2026-12-31). Reviews a pull request each morning, on a phone or a laptop, and
  merges it to publish (decisions 2027-01-01 Q4).

## Outcome

Each day, around 05:00 UTC, the pipeline opens a review PR for one 6–10 minute episode of 5–8
stories from the previous day's AI news (decisions Q8). Every sentence cites an original source;
the strict checker (gpt-6.2-sol, P9) and the audio check found nothing unsupported, and the law
check raised anything doubtful for the operator. When the operator merges, the episode is
published to `https://podcast.agranado.com/feed.xml`, with a spoken AI notice, C2PA signature,
ID3 notes, one chapter and one source link per story (decisions Q6, Q8). A gate that fails
blocks the episode and says why in the PR. The review record counts clean episodes in a row, the
number on which publishing without review may later be switched on (decisions Q1, Q7).

## Scope

**In:**
- intake from TLDR AI and nine lab blogs (OpenAI, Google DeepMind with the Google AI blog,
  Anthropic, Meta AI, Microsoft Research, Mistral, Hugging Face, xAI, DeepSeek), originals
  only as facts, an operator-owned allowlist, duplicates merged (Q2, Q3);
- script writing, the strict claim checker from OpenAI, a speech-to-text check of the audio;
- the law check: blocks on its own (missing AI notice or signature, source off the allowlist,
  unsupported claim), flags to the operator (named private people, allegations, sensitive
  data, long quotes, children, complaints), sends to a lawyer (legal threats, a story run
  despite a flag), and a watch on the official legal pages (research.md §5 answer 5);
- Gemini 3.8 Flash TTS as the voice, ElevenLabs as fallback, Kokoro as the free backup;
  loudness; spoken AI notice, C2PA signature with our own certificate, AudioSeal watermark, ID3;
- one public repository holding code, review PRs and feed, on GitHub Actions and GitHub Pages
  (Q6, reversing the 2026-12-30 decision);
- the daily schedule, publish on merge however late (Q5), the operator's approval on the
  publish step, heartbeat and alerts;
- the review record: labelled change requests and a weekly summary (Q7).

**Later:** Transistor and the directories (Apple, Spotify, YouTube, Amazon, Podcast Index);
publishing without review, switched on by the operator (Q1); the C2PA conformance programme;
a weekly digest, two hosts, the operator's own cloned voice (option 3), SoundCloud, ads.

**Out:** cloning anyone else's voice; paywalled sources; Reddit as a source; padding a quiet
day (S-232).

## Hypotheses

- H1. A strict checker from another provider, against the cited originals, catches
  unsupported claims. **Supported in a spike**: every model caught 11 of 11 planted errors (P9);
  the live rate is measured by the review record.
- H2. A synthetic voice is good enough to listen to daily. **Supported**: the operator found
  Gemini and ElevenLabs both fine (decisions 2026-12-31); listener retention is untested.
- H3. One RSS feed reaches every target directory. **Partly**: the feed works over HTTPS (P14);
  Spotify has no upload API, so production goes through Transistor (research.md §3.5).
- H4. It runs for about $25 a month: Gemini voice about $5, the checker about $4, with writing
  and the rest inside that, and Transistor $19 more once in the directories (P1, P9, P12,
  proposals.md) [inference from spike costs].

## PRDs

In order (decisions 2027-01-01 Q9: gates first, then the full episode). Each is one
`/factory-prd` run.

1. **Tracer bullet.** One story by hand: TLDR item → original → script → Gemini voice →
   loudness → spoken AI notice, ID3 and C2PA signature → review PR → merge → the public feed on
   Pages. Depends on nothing. Written as **PRD-01** (draft, 2027-01-01).
2. **Fact gates.** The strict gpt-6.2-sol claim checker and the speech-to-text audio check, each
   posting its flags in the PR and blocking a failure. Depends on 1. Written as **PRD-02** (draft, 2027-01-01).
3. **Law check.** The skill or agent with the confirmed split, and the watch on the official
   legal pages. Depends on 1; uses 2's flag format. Written as **PRD-03** (draft, 2027-01-01).
4. **Full episode.** TLDR plus the nine lab blogs, dedupe, ranking, 5–8 stories, chapters and
   show notes. Starts with a spike of each blog's feed. Depends on 2 and 3. Written as **PRD-04** (draft, 2027-01-01).
5. **Daily running.** The 05:00 UTC schedule, several open PRs at once, publish on merge with
   the feed rebuilt at publish time, an environment approval, ElevenLabs and Kokoro fallbacks,
   heartbeat and alerts. Depends on 4. Written as **PRD-05** (draft, 2027-01-01).
6. **Watermark.** AudioSeal on each episode, first timed on GitHub's runners. Depends on 5. Written as **PRD-06** (draft, 2027-01-01).
7. **Review record.** Change-request labels, weekly summary, clean-run count. Depends on 1; can
   move forward. Written as **PRD-07** (draft, 2027-01-01).
8. **Later.** Directories through Transistor; then publishing without review (Q1), as its own
   discovery or PRD when the operator decides.

A decision record is due with PRD 1 for the public repository (Q6): hard to reverse, and a
surprise to a later reader.
