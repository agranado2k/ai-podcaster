---
id: PRD-02
type: prd
title: "Fact gates: claim checker and audio check"
parent: D-01
stage: draft
created: 2027-01-01
updated: 2027-01-01
stages:
  - {stage: draft, at: 2027-01-01T20:51Z}
---

# PRD-02 · Fact gates: claim checker and audio check

## 1. Objective

Block every episode whose script makes a claim its cited originals do not support, or whose audio
does not say what the script says, by adding two checks to the review pull request: a strict claim
checker from OpenAI, and a speech-to-text check of the audio.

## 2. Problem Statement

PRD-01 makes an episode the operator reviews, but the operator is then the only thing between a
writer's mistake and a public feed. Language models state wrong numbers, dates and names with
confidence, and overstate what a source says (D-01 research.md §1, §2.10). The operator, legally
responsible for every episode (operator 2026-12-31), cannot re-read every source each morning.
The voice can also drop or garble a sentence the script has right (S-1 §4.7). Without checks that
run before the review, the review weeks would measure the writer's error rate on the operator's
time, and a tired morning would publish an error.

## 3. Solution

After the script is written and before the pull request is ready for review, a checker from a
different company than the writer (OpenAI's gpt-6.2-sol, the strict setting, operator 2027-01-01)
breaks the script into its factual claims and judges each against the text of the originals it
cites, knowing the episode's date. After the audio is made, a local Whisper model transcribes it and
compares the words with the script. Both post their results in the pull request as a status check
and a table: each claim with its verdict and the source passage, and each sentence the audio drops
or changes. A claim judged unsupported or contradicted, a check that could not run, or audio that
does not match fails the status check, and the repository's branch protection then refuses the
merge. The operator fixes a failure by editing the script in the pull request; the edit re-voices
the episode and runs both checks again.

## 4. User Stories

1. As the operator, I want every factual claim checked against its source before I review, so that
   my review starts from the claims a second model doubts rather than from nothing.
2. As the operator, I want an episode with an unsupported claim to be unmergeable, so that a tired
   morning cannot publish it.
3. As the operator, I want the audio checked against the script, so that a dropped or garbled
   sentence is caught without my listening word by word.
4. As the operator, I want to fix a flagged claim by editing the script in the pull request, so
   that the episode is re-made and re-checked without starting again.
5. As the operator, I want to know the checker still catches errors after any change to it, so
   that a new model or prompt does not quietly weaken the gate.

## 5. Scenarios

**UC1 — A clean episode passes.**
Actor: the pipeline, then the operator. Goal: a pull request whose checks pass and show their work.
1. The writer finishes the script for 2027-01-05, each sentence with its source URL.
2. The checker receives the script, the originals' text and the date 2027-01-05, and returns one
   verdict per claim: supported, unsupported or contradicted, with the source passage.
3. Every claim is supported; the `fact-check` status passes and its table is posted.
4. After voicing, Whisper transcribes the audio; every script sentence is present and the word error
   rate is 4%; the `audio-check` status passes.
5. The operator reviews, seeing the two tables, and merges.

Extensions:
- 2a. The checker's API fails or times out: `fact-check` fails with "check did not run"; it never
  passes by default.
- 2b. The checker's reply does not match the schema: `fact-check` fails with the reason.

*Accept:* the pull request carries both tables and both statuses pass, and only then can it be
merged.

**UC2 — A wrong claim blocks the merge, and an edit fixes it.**
Actor: the operator. Goal: the episode publishes with the claim fixed.
1. The script says a model "was trained on forty billion tokens"; the source says four billion.
2. The checker judges the claim contradicted and quotes the source passage; `fact-check` fails.
3. Branch protection refuses the merge.
4. The operator edits the sentence in the pull request's script and pushes.
5. The push re-voices the episode, re-masters it, and runs both checks again; both pass.
6. The operator merges.

Extensions:
- 4a. The operator removes the sentence instead; the same re-run follows.
- 5a. The edited script still fails: the pull request stays unmergeable with the new table.

*Accept:* a contradicted or unsupported claim leaves the pull request unmergeable until a pushed
edit makes every claim supported.

**UC3 — Audio that does not match blocks the merge.**
Actor: the pipeline. Goal: garbled audio never reaches review as passing.
1. The voice drops the third sentence of the story.
2. Whisper's transcript lacks it; `audio-check` fails and names the missing sentence.

Extensions:
- 2a. Every sentence is present but the word error rate, after numbers are written out, is above
  10%: `audio-check` fails with the rate.

*Accept:* a missing sentence, or a word error rate above 10%, fails `audio-check`.

**UC4 — The seeded set still passes.**
Actor: the operator or a ticket's session, whenever the checker's model, prompt or schema changes.
Goal: proof the checker still catches planted errors.
1. The seeded run gives the checker the practice script with its 11 planted errors (D-01 P9).
2. The run reports each planted error caught or missed, and the count of other flags.

*Accept:* all 11 planted errors are flagged; a miss fails the run.

## 6. Requirements

Area: gates

### ADDED

R1. WHEN a script is written, the checker SHALL judge every factual claim in it against the text
of the originals it cites, as supported, unsupported or contradicted, quoting the passage it
relied on. [UC1 2]
R2. The checker SHALL be given the date the episode covers with every request. [UC1 2]
R3. The checker SHALL run on a model from a different provider than the writer, configured as
OpenAI gpt-6.2-sol.
R4. IF any claim is judged unsupported or contradicted, THEN the `fact-check` status SHALL fail.
[UC2 2]
R5. IF the checker's call fails, times out or returns a reply outside its schema, THEN the
`fact-check` status SHALL fail with the reason, and never pass. [UC1 2a, 2b]
R6. The `fact-check` status SHALL post a table of every claim with its verdict, its source URL and
the quoted passage in the pull request. [UC1 3]
R7. WHEN the episode audio is made, the audio check SHALL transcribe it with a local Whisper model
and compare the transcript with the script. [UC1 4]
R8. IF a script sentence is missing from the transcript, THEN the `audio-check` status SHALL fail
and name the sentence. [UC3 2]
R9. IF the word error rate, after numbers are normalised, is above 10%, THEN the `audio-check`
status SHALL fail with the rate. [UC3 2a]
R10. The repository's default branch SHALL require the `fact-check` and `audio-check` statuses to
pass before a review pull request can be merged. [UC2 3]
R11. WHEN the operator pushes an edit to a review pull request's script, the pipeline SHALL
re-voice and re-master the episode and run both checks again. [UC2 5]
R12. WHEN the seeded run is started, it SHALL report each of the 11 planted errors as caught or
missed, and fail if any is missed. [UC4 2]
R13. Each check SHALL log its cost in US dollars for the run.

## 7. Implementation Decisions

- **The checker is a port** beside PRD-01's writer and voice ports, with an OpenAI adapter on the
  Responses API using a strict JSON schema (D-01 P9) and a fake for tests.
- **A check's result is a GitHub status on the pull request's head commit** plus a comment table;
  branch protection, free on a public repository, makes a failing status block the merge. The
  operator's merge stays the publishing gate (D-01 Q1); these checks only refuse.
- **No override**: a failing check is fixed by editing the script, never waived. A flag the operator
  thinks wrong is removed by rewording or dropping the sentence.
- **Whisper runs locally on the runner**, with the model size pinned in config; no audio leaves
  the runner for this check (P5: 2.9% word error rate before normalising numbers).
- **The seeded set** is D-01's invented practice script with 11 planted errors and its answer key
  (P9), kept in the repository as test data; it contains no real person.

## 8. Testing Decisions

Tests check the statuses, tables and blocked merges the operator sees, not the checker's prompt.
Seams (proposed, to confirm with the operator):

1. **The check stage with the checker faked**: recorded replies for all-supported, one
   contradicted, an API failure and a reply outside the schema; assert each status and table.
   `suite` tier. Covers R1, R2, R4–R6.
2. **The audio check on a real Whisper model** with a short recorded clip and its script, and the
   same clip with a sentence cut out; assert pass, the missing sentence named, and the rate.
   `suite` tier. Covers R7–R9.
3. **The seeded run on the live checker**, on demand and whenever the checker's model, prompt or
   schema changes; not in every CI run, because it costs about $0.12 a run. `manual` tier. Covers
   R3, R12.
4. **The edit-and-re-run loop and branch protection on GitHub**, once by the operator. `manual`
   tier. Covers R10, R11.

Prior art: D-01's `p9_checker.py` spike and its key (reference, not code to copy).

## 9. Alternatives Considered

- **A Gemini checker**: each caught 11 of 11 but flagged fewer overstatements (1–6 extra flags
  against 23 on gpt-6.2-sol); the operator chose the stricter setting (2027-01-01).
- **gpt-6-luna as the checker**, at $0.004 a run: less strict (9 extra flags); it stays the
  reviewer tier's model for code review instead.
- **A waivable flag**: rejected, so the gate cannot be clicked past on a tired morning.

## 10. Out of Scope

- The law check's flags — *later*, PRD-03, which uses this PRD's status and table format.
- Checking claims against sources outside the cited originals — *never*, by the allowlist rule.
- A panel of several checkers — *later*, if the review record shows the checker missing errors.

## 11. Open Issues

1. The Whisper model size and its time on a GitHub runner are unmeasured.
   Options: tiny, base or small; measured on an 8-minute episode.
   Next step: a `/prototype` spike as the first ticket; it shapes the audio-check ticket.
2. These seams are unconfirmed by the operator.
   Options: as listed in §8, or changed.
   Next step: a question to the operator before tickets are cut.

## 12. Further Notes

- Depends on PRD-01 (the pull request, the episode folder and the ports).
- Prior art: D-01 research.md §2.10 and §5 answer 3; P5 and P9.
- Ids: the `gates` area has no living spec and no other PRD in flight uses it: `R1` to `R13`.
