---
id: PRD-07
type: prd
title: "Review record: labels, weekly summary, clean run"
parent: D-01
stage: draft
created: 2027-01-01
updated: 2027-01-01
stages:
  - {stage: draft, at: 2027-01-01T20:51Z}
---

# PRD-07 · Review record: labels, weekly summary, clean run

## 1. Objective

Record every change the operator asks for in a review pull request under one of five labels, and
publish a weekly summary with the current run of clean episodes, the number on which the operator
will one day decide to publish without review.

## 2. Problem Statement

The operator reviews every episode, with no end date set (operator 2026-12-31), and automatic
publishing is a later goal switched on only by their decision from the review record (D-01
decisions 2027-01-01 Q1). A record that only says "merged" or "changed" cannot support that
decision: a fixed typo would count the same as a fabricated claim. Research gives the number to
watch: with no error in n reviewed episodes, the error rate is below about 3/n, so 30 clean episodes
in a row show under 10% (S-221). Without labels and a count, the decision would rest on the
operator's memory.

## 3. Solution

When the operator asks for a change in a review pull request, they start the comment with one of
five labels: `fact` (wrong or unsupported), `law`, `source` (a bad or missing link), `editorial`
(tone, choice of story) or `audio` (voice or pronunciation). The pipeline applies the matching label
to the pull request. An episode is **clean** when it is merged with no `fact` or `law` label. Every
Monday a job updates one pinned issue, "Review record", with the week's episodes merged, closed and
still open, the count of each label, and the current run of clean episodes in a row with its bound
on the error rate. An untagged change-request comment gets a reply asking for its label, so the
record has no gaps.

## 4. User Stories

1. As the operator, I want to tag each change I ask for with what kind of error it was, so that the
   record separates errors that matter from cosmetic ones.
2. As the operator, I want a weekly summary of my reviews, so that I see the show's error rate
   without counting.
3. As the operator, I want the current run of clean episodes and what it proves, so that I can
   decide when publishing without review is justified.
4. As the operator, I want an untagged request pointed out, so that the record stays complete.

## 5. Scenarios

**UC1 — A tagged change.**
Actor: the operator. Goal: the change is recorded under its label.
1. In the 2027-01-21 pull request the operator comments "fact: the launch was on Tuesday, not
   Monday".
2. The pipeline applies the `fact` label to the pull request.
3. The operator fixes the script, the checks pass, and they merge.
4. The episode counts as not clean, and the clean run resets to 0.

Extensions:
- 1a. The comment starts "editorial:": the `editorial` label is applied; the episode is still clean.
- 1b. The comment has no label: the pipeline replies asking for one of the five.

*Accept:* a comment opening with a label puts that label on the pull request, and a `fact` or `law`
label makes the merged episode not clean.

**UC2 — The weekly summary.**
Actor: the Monday job. Goal: the operator sees the week and the run.
1. On Monday 2027-02-01 the job reads the review pull requests of 25–31 January.
2. It updates the pinned "Review record" issue: 6 merged, 1 closed, 0 open; 2 `editorial`, 1
   `audio`; clean run 12, "error rate below about 25% (3/12)".

*Accept:* the pinned issue shows the week's counts by label and state, and the clean run with its
bound.

## 6. Requirements

Area: review

### ADDED

R1. WHEN a comment on a review pull request starts with `fact:`, `law:`, `source:`, `editorial:` or
`audio:`, the pipeline SHALL apply the matching label to the pull request. [UC1 2]
R2. IF a change-request comment on a review pull request starts with none of the five labels, THEN
the pipeline SHALL reply asking for one. [UC1 1b]
R3. A merged episode SHALL count as clean exactly when its pull request carries neither the `fact`
nor the `law` label. [UC1 4]
R4. WHEN the weekly job runs on Monday, it SHALL update one pinned "Review record" issue with the past
week's review pull requests by state (merged, closed, open) and by label. [UC2 2]
R5. The summary SHALL show the current run of clean episodes in a row, by merge order, and its bound
on the error rate, 3 divided by the run. [UC2 2]
R6. The summary SHALL never change a pull request or its labels.

## 7. Implementation Decisions

- **Labels live on GitHub**, on the pull requests, so the record is kept where the reviews are and
  needs no store of its own (D-01 Q4, Q7).
- **The bound is the rule of three** (S-221), shown as "below about 3/n"; the summary makes no claim
  stronger than that.
- **A closed (never merged) episode** counts in the week's figures but neither extends nor resets the
  clean run.

## 8. Testing Decisions

Tests check labels, replies and the summary's numbers. Seams (proposed, to confirm with the
operator):

1. **Comment handling with a faked GitHub**: each of the five labels, no label, a label mid-comment.
   `suite` tier. Covers R1, R2.
2. **The summary from recorded pull requests**: a week with a reset, one with a closed episode, one
   with open ones. `unit` tier. Covers R3–R6.
3. **A real week of reviews**, read by the operator. `manual` tier.

## 9. Alternatives Considered

- **Merged-unchanged against changed only** (Q7, option B): lost; a typo would count like a false
  claim.
- **No formal record** (Q7, option C): lost; the Q1 decision would have nothing to rest on.

## 10. Out of Scope

- Switching on publishing without review — *later*, the operator's decision, as its own discovery or
  PRD (D-01 Q1).
- Listener feedback and complaints — *later*; complaints already raise a law flag (PRD-03).

## 11. Open Issues

1. These seams are unconfirmed by the operator.
   Next step: a question to the operator before tickets are cut.

## 12. Further Notes

- Depends on PRD-01 (the review pull requests). It can be built any time after PRD-01, earlier than
  its place in the order if the operator wants the count to start sooner (D-01 Q9).
- Prior art: D-01 research.md §5 answer 6, S-221.
- Ids: the `review` area has no living spec and no other PRD in flight uses it: `R1` to `R6`.
