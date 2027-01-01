---
id: PRD-05
type: prd
title: "Daily running: schedule, publish on merge, fallbacks, alerts"
parent: D-01
stage: draft
created: 2027-01-01
updated: 2027-01-01
stages:
  - {stage: draft, at: 2027-01-01T20:51Z}
---

# PRD-05 · Daily running: schedule, publish on merge, fallbacks, alerts

## 1. Objective

Make the checked full episode arrive every morning without anyone starting it: a scheduled run at
05:00 UTC, a review pull request the operator can merge however late, a fallback voice when the
main one fails, and an alert whenever a morning's episode does not arrive.

## 2. Problem Statement

After PRD-04 the episode is the real show, but only when the operator starts it by hand. A daily
show has to run while the operator sleeps, travels or forgets. Things will fail on their own
schedule: a voice provider's outage, a scheduled run GitHub starts late or drops (D-01 P8, S-460), a
publish job that breaks. The operator may not review for a day or two, and chose to publish late
rather than lose a day (D-01 decisions 2027-01-01 Q5), so several review pull requests can be open
at once. Without this, a missed morning is noticed only by a listener.

## 3. Solution

A GitHub Actions schedule starts the episode run at 05:00 UTC for the previous day. It opens the
review pull request as before; several may be open at once, because each episode is its own folder
and the feed is rebuilt only when an episode is published. The operator merges whenever they
review, even days later; the episode then publishes with the merge time as its date and its intro
still naming the day it covers. If the Gemini voice fails, the run tries ElevenLabs, then Kokoro
on the runner, and the pull request says which voice was used. A heartbeat checks at 07:00 UTC that
the morning's pull request exists; if it does not, or any stage failed, an alert issue opens in the
repository, which GitHub sends to the operator. Each run logs its cost.

## 4. User Stories

1. As the operator, I want the episode made every morning without my starting it, so that the show
   is daily without my work.
2. As the operator, I want to merge a review days late and have it publish, so that a busy day does
   not lose an episode.
3. As the operator, I want a fallback voice when the main one fails, so that an outage does not lose
   a day.
4. As the operator, I want to be told when a morning's episode did not arrive, so that I hear of a
   failure before a listener does.
5. As the operator, I want each run's cost logged, so that I can see the show stays within budget.

## 5. Scenarios

**UC1 — An ordinary morning.**
Actor: the schedule, then the operator. Goal: a review pull request waiting at breakfast.
1. At 05:00 UTC on 2027-01-12 the schedule starts the run for 2027-01-11.
2. The run makes the episode, the checks pass, and the pull request opens by 05:40 UTC.
3. At 07:00 UTC the heartbeat finds it and does nothing.
4. The operator merges at 08:15 UTC; the episode publishes with 08:15 UTC as its date.

*Accept:* with no failure, a review pull request for the previous day exists by 07:00 UTC, and no
alert opens.

**UC2 — Late reviews.**
Actor: the operator. Goal: every reviewed episode publishes, in merge order.
1. The operator is away; pull requests for 2027-01-13, -14 and -15 are open.
2. On 2027-01-16 they merge the 13th's, then the 15th's, and close the 14th's.
3. The feed holds the 13th's and the 15th's episodes, each dated by its merge time; the 14th's is
   never published.

*Accept:* any number of open review pull requests can be merged in any order without conflict, and
each merged one appears in the feed.

**UC3 — The voice fails.**
Actor: the pipeline. Goal: the episode is still made.
1. Gemini's API returns errors for the whole retry window.
2. The run voices the script with ElevenLabs instead; the pull request says "voice: ElevenLabs
   (fallback)".

Extensions:
- 2a. ElevenLabs also fails: the run voices with Kokoro on the runner, and says so.
- 2b. All three fail: no pull request opens, and an alert issue names each failure.

*Accept:* the episode is made by the first voice that works, in the order Gemini, ElevenLabs, Kokoro,
and the pull request names it.

**UC4 — The morning's episode is missing.**
Actor: the heartbeat. Goal: the operator knows by 07:00 UTC.
1. GitHub does not start the 05:00 run.
2. At 07:00 UTC the heartbeat finds no pull request for the previous day.
3. It opens an alert issue, "No episode for 2027-01-17", with what it checked.

Extensions:
- 1a. The run starts but a stage fails: the run itself opens the alert issue, naming the stage.
- 3a. An alert issue for that day is already open: it adds a comment instead of a second issue.

*Accept:* a missing or failed morning yields one alert issue for that day.

## 6. Requirements

Area: operations

### ADDED

R1. The schedule SHALL start the episode run every day at 05:00 UTC for the previous day. [UC1 1]
R2. The pipeline SHALL let any number of review pull requests be open at once, each changing only
its own episode's folder. [UC2 1]
R3. WHEN a review pull request is merged, the publish job SHALL publish that episode whatever the
date it covers, with the merge time as its publication date. [UC2 2]
R4. WHEN several review pull requests are merged, the feed SHALL hold each merged episode, ordered by
publication date. [UC2 3]
R5. IF the main voice fails after its retries, THEN the pipeline SHALL voice the script with the next
voice in the order Gemini, ElevenLabs, Kokoro. [UC3 2, 2a]
R6. The review pull request SHALL name the voice used, and mark it a fallback when it is not the main
voice. [UC3 2]
R7. IF every voice fails, THEN the pipeline SHALL open no pull request and open an alert issue naming
each failure. [UC3 2b]
R8. WHEN the heartbeat runs at 07:00 UTC and finds no review pull request for the previous day, it
SHALL open an alert issue for that day. [UC4 3]
R9. IF a stage of the episode run fails, THEN the run SHALL open an alert issue naming the stage.
[UC4 1a]
R10. IF an alert issue for that day is already open, THEN a new alert SHALL be a comment on it, not a
second issue. [UC4 3a]
R11. Each run SHALL log its cost in US dollars by provider, and the pull request SHALL show the total.
R12. IF a publish job fails, THEN it SHALL open an alert issue, and the feed SHALL stay as it was.

## 7. Implementation Decisions

- **Alerts are GitHub issues with an `alert` label**: GitHub already notifies the operator by email
  and on the phone, so no new service or credential is added.
- **The feed is rebuilt at publish from every published episode**, never edited in a pull request
  (PRD-01), which is what makes R2 and R4 hold.
- **Kokoro runs on the runner** as the free last resort (D-01 P4: 0.5× real time on 2 cores; a
  4-core runner is expected to be faster [inference]).
- **ElevenLabs on the Starter plan** covers fallback days (40,000 credits, about 15 episodes a month
  at 0.40 credits a character, P1); moving to Creator is needed only if it becomes the main voice.

## 8. Testing Decisions

Tests check what the operator sees: pull requests, issues and the feed. Seams (proposed, to confirm
with the operator):

1. **The voice chain with faked voices**: main works, main fails, two fail, all fail. `suite` tier.
   Covers R5–R7.
2. **Publishing several episodes in any order** onto a feed: merge order, a closed one skipped.
   `unit` tier. Covers R2–R4, R12.
3. **The heartbeat and alert logic with a faked GitHub**: pull request present, absent, alert already
   open. `suite` tier. Covers R8–R10.
4. **A week of real scheduled runs**, checked by the operator. `manual` tier. Covers R1, R11.

## 9. Alternatives Considered

- **Skip an unreviewed day** (Q5, option A): lost to publishing late (operator 2027-01-01).
- **An email or push service for alerts**: issues reach the operator with no new account.

## 10. Out of Scope

- Publishing without the operator's merge — *later*, the operator's decision on the review record
  (D-01 Q1).
- Transistor and the directories — *later*, when the show is listed.
- A dead-man's switch outside GitHub — *later*; see Open Issues.

## 11. Open Issues

1. GitHub can start scheduled runs late or drop them (S-460); the spike's delay measurement (P8) was
   not read before the spike repository is deleted.
   Options: read P8's delays; run at 04:30 to leave margin; both.
   Next step: read P8's run history as the first ticket, before the spike repository is deleted.
2. If GitHub Actions is down, the heartbeat is down too, and no alert opens.
   Options: an outside check (a free uptime service polling the feed); accept the gap.
   Next step: a question to the operator.
3. Whether the publish job should also need the operator's approval on a deployment environment,
   as a second lock beside the merge (D-01 decisions, Q6 consequences).
   Options: merge only (one click); merge plus environment approval (two).
   Next step: a question to the operator; recommended: merge only, since only the operator can merge.
4. Pages' 1 GB limit (PRD-01 Open Issue 3) arrives in about eight months of daily episodes.
   Next step: a question to the operator before month six.
5. These seams are unconfirmed by the operator.
   Next step: a question to the operator before tickets are cut.

## 12. Further Notes

- Depends on PRD-04 (the full episode) and, through it, PRD-01 to PRD-03.
- Prior art: D-01 research.md §3 (S-15 watchdog, S-456 heartbeat), P1, P4, P8.
- Ids: the `operations` area has no living spec and no other PRD in flight uses it: `R1` to `R12`.
