---
id: D-01
type: discovery
title: Fully automated daily AI news podcast
parent: ai-podcaster
stage: exploring
created: 2026-12-26
updated: 2026-12-26
stages:
  - {stage: exploring, at: 2026-12-26T17:48Z}
---

## Problem

> Draft from the operator's build spec (S-1), 2026-12-26. Phase 5 rewrites it from what the
> research and the grilling settle.

Keeping up with AI news takes time: launches, papers and announcements land every day across
lab blogs, arXiv, aggregators and the tech press (S-1 §4.1). The operator wants a daily audio
briefing of the last 24 hours of AI news, produced and published **with no human in the loop**
(S-1 §1). Doing that safely is the hard part: an unattended pipeline must not publish
unverified or fabricated claims, must disclose that it is AI-made, and must stay inside
platform rules and copyright (S-1 §1, §9).

## Target user

Listeners: tech-curious professionals, in English (S-1 §2, a placeholder default).
Operator: the show's owner, who wants to skim a weekly digest rather than approve each
episode (S-1 §2).

## Outcome

Every day, around 05:00 UTC, one 5–10 minute episode about the previous 24 hours of AI news is
published to a single RSS feed read by Spotify, Apple Podcasts, YouTube, Amazon Music and
Podcast Index (S-1 §1, §2). Every sentence is traceable to a cited source and passed a
fact-check; the episode passed audio QA; the AI disclosure is in the audio and the metadata.
When those gates fail, nothing is published and the operator is alerted (S-1 §1, §4.7).

## Scope

In, per S-1: gathering from configured sources; ranking and dedupe; script writing; an
independent fact-check gate; TTS with fallback providers; ffmpeg assembly to −16 LUFS; an audio
QA gate with speech-to-text matching; publishing through a host API; scheduling, heartbeat,
watchdog and alerts; compliance rules built in (S-1 §3–§5, §9).

Also in (operator, 2026-12-27): a law check, a skill or agent that always checks the UK and EU
laws in research.md §2.7–§2.8 (on every episode, and as a watch for changes to those laws);
ElevenLabs as the voice to try; GitHub-only hosting while testing, with Spotify and Transistor
evaluated for production; GitHub Actions to run the pipeline.

Optional or later, per S-1: SoundCloud upload, weekly digest, two-host format, a cloned voice
of the operator's own, ads (S-1 §2, §10).

Out: human approval before publishing; cloning anyone else's voice; paywalled sources
(S-1 §2, §4.1, §9).

## Hypotheses

> To be tested in phases 1–2, not yet findings.

- H1. An LLM fact-check gate against cited source text is enough to keep unsupported claims
  out of an unattended show.
- H2. Commercial TTS is good enough that a single synthetic narrator holds listeners for
  5–10 minutes daily.
- H3. One RSS feed from a hosted provider reaches every target directory, SoundCloud aside.
- H4. The whole thing runs for about $12–$55 a month (S-1 §8).
