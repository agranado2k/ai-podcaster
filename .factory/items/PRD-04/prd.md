---
id: PRD-04
type: prd
title: "Full episode: TLDR and nine lab blogs, five to eight stories"
parent: D-01
stage: draft
created: 2027-01-01
updated: 2027-01-01
stages:
  - {stage: draft, at: 2027-01-01T20:51Z}
---

# PRD-04 · Full episode: TLDR and nine lab blogs, five to eight stories

## 1. Objective

Turn the one-story tracer episode into the real show: read TLDR AI and nine AI labs' blogs for the
day covered, merge duplicate stories, pick the five to eight that matter, and publish a 6–10 minute
episode with one chapter and one source link per story.

## 2. Problem Statement

After PRD-01 to PRD-03 an episode is checked and lawful, but it holds one story from one
newsletter. The show's point is "listen, then dive": a listener hears the day's AI news and opens the
source only for what they liked (operator 2026-12-31). That needs the day's main stories, not the
first one, and a way to jump to each. TLDR alone misses launches a lab announces on its own blog,
which the operator wants covered from the start (D-01 decisions 2027-01-01 Q2, Q3). Two intakes
report the same launch twice, and a quiet day must make a shorter episode, never a padded one,
which is exactly what platforms punish as inauthentic (S-232).

## 3. Solution

For the day covered, the pipeline reads TLDR AI's issue and the new posts of nine lab blogs:
OpenAI, Google DeepMind with the Google AI blog, Anthropic, Meta AI, Microsoft Research, Mistral,
Hugging Face, xAI and DeepSeek, from a list the operator owns. It keeps only stories whose original
is on the allowlist and readable, merges reports of the same event into one story with every source,
and ranks them. The top five to eight go into the script, about a minute each, between the spoken AI
notice and the outro; fewer on a quiet day. Each story is a chapter: the MP3 carries chapter marks,
the feed links a chapters file, and the show notes list each story's headline, source links and
chapter time. The review pull request lists the stories left out and why, so the operator can see
what the ranking dropped.

## 4. User Stories

1. As a listener, I want the day's main AI stories in one episode, so that I hear what mattered
   without reading the newsletter.
2. As a listener, I want to jump to a story and open its source, so that I dive only into what I
   liked.
3. As the operator, I want launches from the labs' own blogs included, so that the show does not
   depend on one newsletter's choices.
4. As the operator, I want to see which stories were dropped and why, so that I can judge the
   ranking in my review.
5. As the operator, I want a quiet day to make a shorter episode, so that the show never pads.

## 5. Scenarios

**UC1 — A busy day.**
Actor: the pipeline, then the operator. Goal: a review pull request for a full episode.
1. For 2027-01-07 the intake reads TLDR AI's issue (18 stories) and the lab blogs' new posts (4).
2. It drops 3 stories whose originals are paywalled and 2 off the allowlist, each with its reason.
3. It merges TLDR's item on a Google model launch with Google DeepMind's own post into one story
   with both sources.
4. It ranks the remaining 16 and takes the top 7.
5. The writer scripts 7 stories of about a minute each; the episode runs 8 min 40 s.
6. The pull request shows the script, the chapters, the show notes, and the 9 stories left out with
   their reasons.

Extensions:
- 1a. A lab's feed cannot be read: the intake goes on without it, and the pull request names it.
- 5a. The script would run over 10 minutes: the lowest-ranked stories are dropped until it fits.

*Accept:* the episode has 5 to 8 stories, runs 6 to 10 minutes, and its pull request lists every
dropped story with a reason.

**UC2 — A quiet day.**
Actor: the pipeline. Goal: a shorter episode, not a padded one.
1. For 2027-01-10 only 3 stories survive the allowlist.
2. The writer scripts 3 stories; the episode runs 4 minutes.

Extensions:
- 1a. No story survives: no pull request opens, and the run's log says why.

*Accept:* the episode holds only the surviving stories, at their usual length each.

**UC3 — Listen, then dive.**
Actor: a listener. Goal: reach one story and its source.
1. The listener's app shows the episode's chapters by headline.
2. They skip to the fourth chapter, then open its source link from the show notes.

*Accept:* the app shows a chapter per story and the notes link each story's sources (manual).

## 6. Requirements

Area: episode

### ADDED

R22. WHEN a run starts for a date, the intake SHALL read that date's TLDR AI issue and the posts each
lab blog on the operator's list published in the 24 hours the episode covers. [UC1 1]
R23. The lab blog list SHALL be a config file the operator edits, holding OpenAI, Google DeepMind
with the Google AI blog, Anthropic, Meta AI, Microsoft Research, Mistral, Hugging Face, xAI and
DeepSeek at launch.
R24. IF a lab blog cannot be read, THEN the intake SHALL continue without it and the pull request
SHALL name it. [UC1 1a]
R25. The intake SHALL drop every story whose original is off the allowlist, paywalled or
unreadable, and record its reason. [UC1 2]
R26. WHEN two or more items report the same event, the intake SHALL merge them into one story
holding every source. [UC1 3]
R27. The pipeline SHALL put at most 8 stories in an episode, chosen by rank. [UC1 4]
R28. IF fewer than 5 stories survive, THEN the episode SHALL hold only those, with no filler.
[UC2 2]
R29. IF no story survives, THEN the pipeline SHALL open no pull request and log why. [UC2 1a]
R30. IF the script would run over 10 minutes, THEN the pipeline SHALL drop the lowest-ranked stories
until it does not. [UC1 5a]
R31. The review pull request SHALL list every story left out, with its reason. [UC1 6]
R32. The episode MP3 SHALL carry one chapter mark per story, titled with the story's headline.
[UC3 1]
R33. The feed item SHALL link a chapters file giving each chapter's start time and headline.
[UC3 1]
R34. The show notes SHALL give each story its headline, every source link and its chapter start
time. [UC3 2]
R35. The script SHALL keep the order: spoken AI notice, intro naming the day covered, the stories,
and an outro pointing to the show notes.

### MODIFIED

R1. WHEN the operator starts a run for a date, the pipeline SHALL build the episode from the stories
the intake keeps for that date (R22–R31), in place of TLDR AI's first allowlisted story.

## 7. Implementation Decisions

- **A story is the unit** from intake to show notes: one event, its sources, its rank, its script
  passage and its chapter. The glossary gains **story**, **intake**, **allowlist** and **episode**
  in the ticket that first names them in code.
- **Chapters are written twice**: ID3 chapter frames in the MP3, and a Podcasting 2.0 chapters file
  linked from the feed item [inference: apps read one or the other].
- **Ranking is the writer's**, asked to rank the kept stories for a tech-curious listener with a
  reason each; the reasons are what the pull request shows for dropped stories. A rule-based rank is
  an alternative if the review record shows the writer ranking badly.
- **How each blog is read**, from a check on 2027-01-01 (D-01 decisions): an RSS feed for OpenAI,
  Google DeepMind, the Google AI blog and Google Research, Microsoft Research, Mistral and Hugging
  Face, all answering 200 with dated items; the dated index page for Anthropic, Meta AI and
  DeepSeek, which publish no feed (Meta's newest post was July 2026); **xAI refuses automated
  reading** (403), so it is listed but skipped, and the pull request names it, until it offers a
  feed. OpenAI's and Microsoft's feeds are large (about 900 and 440 KB), so the intake sends
  conditional requests.
- **The allowlist and the lab list are separate files**: the lab list says where to look, the
  allowlist says which sites may be cited.

## 8. Testing Decisions

Tests check the episode the operator and listener get: the stories, their count and order, the
length, the chapters and the notes. Seams (confirmed by the operator, 2027-01-01):

1. **The intake with recorded feeds**: a TLDR issue and nine recorded blog feeds, with duplicates,
   paywalled and off-list items, and one unreadable feed. `suite` tier. Covers R22–R26, R31.
2. **The episode command end to end with faked writer and voice**, on a busy day, a quiet day and an
   empty day. `suite` tier. Covers R1, R27–R30, R35.
3. **Chapters and notes on the real tools**: read the chapter frames back from the MP3, validate the
   chapters file, and check the notes' links and times. `suite` tier. Covers R32–R34.
4. **A phone app showing chapters**, once by the operator. `manual` tier. Covers UC3.

## 9. Alternatives Considered

- **TLDR AI alone** (D-01 Q2, option A): lost to wider first-hand coverage (operator 2027-01-01).
- **The big five labs only** (Q3, option A): lost to covering open-weight labs too.
- **A fixed 10 stories**: lost to 5–8 with no padding (Q8).

## 10. Out of Scope

- arXiv and the tech press as intakes — *later*, if the review record shows gaps.
- Two hosts, or a weekly digest — *later* (D-01 brief, Later).
- Reddit — *never* (D-01 decisions 2026-12-27).

## 11. Open Issues

1. Merging "the same event" across differently worded items may be unreliable.
   Options: same canonical URL only; or the writer judging sameness; or both.
   Next step: measured by the first intake ticket on a week of recorded items.

## 12. Further Notes

- Depends on PRD-02 and PRD-03: more stories means more claims and more flags, and both gates must
  hold first (D-01 Q9).
- Prior art: D-01 research.md §2.8.5 (TLDR intake), P6; proposals.md option 2.
- Ids: the `episode` area has no living spec; PRD-01, not done, uses `R1`–`R21`, so this PRD adds
  `R22`–`R35` and modifies PRD-01's `R1`.
