---
id: PRD-03
type: prd
title: "Law check: blocks, flags and the legal watch"
parent: D-01
stage: draft
created: 2027-01-01
updated: 2027-01-01
stages:
  - {stage: draft, at: 2027-01-01T20:51Z}
---

# PRD-03 · Law check: blocks, flags and the legal watch

## 1. Objective

Check every episode against the UK and EU rules the show is bound by, blocking on its own only what
a rule can decide mechanically, raising everything else that may go against the law to the operator
in the review pull request, and watching the official texts behind those rules for changes.

## 2. Problem Statement

The show is public from its first episode and the operator is its publisher, in the UK (D-01
decisions 2027-01-01 Q6; operator 2026-12-31). The legal exposure is real and specific: the EU AI
Act's Art. 50 disclosure, in force since 2 August 2026; defamation, where in the UK publishing to
anyone can count; data protection for named people; copyright in quoted wording (D-01 research.md
§2.7–§2.8). The claim checker of PRD-02 asks whether a claim is supported, not whether it may be
published. The operator asked for a skill or agent that always checks these laws (operator
2026-12-27), and ruled that it raises anything that may go against the law for a human, and never
clears anything itself (operator 2026-12-31). The law also changes, and a check written against
last year's text silently goes stale.

## 3. Solution

A `law-check` status runs on every review pull request, after the fact gates, from one rules file
that holds the split the operator confirmed (D-01 research.md §5 answer 5; decisions 2027-01-01):

- **Blocks on its own**, with no judgement: a missing spoken AI notice or C2PA signature, a source
  off the allowlist or behind a paywall, and a claim the checker left unsupported or contradicted.
- **Flags to the operator**, found by a model and decided by the operator: a named private
  individual; an allegation of wrongdoing or crime, health or other sensitive data about a named
  person; quoted wording longer than a sentence or without acknowledgement; a claim resting on one
  company's word without saying so; anything about children; a correction request or complaint.
- **Goes to a lawyer**, which the operator escalates: a threat of legal action, and a story the
  operator wants to run despite a defamation or privacy flag.

Each flag appears in the pull request as a checkbox with the sentence, the rule and the reason. The
status stays failing until the operator ticks every box, which records that they read and decided
it; a lawyer-category flag says what to take to a lawyer. A weekly job fetches the official pages
the rules rest on and opens an issue for the operator whenever one has changed. The same rules file
is also a skill for agent sessions in this repository, so a change to the writer or the checks is
reviewed against it.

## 4. User Stories

1. As the operator, the show's publisher, I want every episode checked against the rules I am bound
   by, so that I do not publish something unlawful through not noticing it.
2. As the operator, I want anything that may go against the law brought to me with the sentence, the
   rule and the reason, so that I decide it, not a model.
3. As the operator, I want mechanical failures, such as a missing AI notice, to block on their own,
   so that they never depend on my attention.
4. As the operator, I want to know when an official text behind a rule changes, so that the check
   does not go stale.
5. As an agent working in this repository, I want the rules as a skill I can load, so that a change
   to the pipeline is checked against the law before it is proposed.

## 5. Scenarios

**UC1 — A clean episode.**
Actor: the pipeline. Goal: the law check passes and says what it checked.
1. The review pull request for 2027-01-06 has passed `fact-check` and `audio-check`.
2. The law check confirms the spoken AI notice opens the audio, the C2PA manifest is valid, and every
   source is on the allowlist.
3. The model finds no flag in the script.
4. `law-check` passes, and its comment lists the rules checked.

*Accept:* a pull request with no block and no flag has a passing `law-check` and a comment listing
every rule checked.

**UC2 — A flag the operator decides.**
Actor: the operator. Goal: a flagged episode publishes only after the operator's decision.
1. The script quotes three sentences of a lab's announcement word for word.
2. The law check flags it as "quoted wording longer than a sentence", with the sentence, the rule
   and its source; `law-check` fails with one unticked box.
3. The operator rewrites the passage as a summary and pushes; the episode is re-made and the checks
   re-run; the flag is gone; `law-check` passes.

Extensions:
- 3a. The operator judges the quote fair and ticks the box: `law-check` passes, and the tick stays in
  the pull request as the record of their decision.
- 3b. The flag is a lawyer-category flag: the box says what to take to a lawyer; the operator ticks
  it only once they have decided.

*Accept:* a flagged pull request cannot be merged until every flag's box is ticked or the flag is
gone from a re-run.

**UC3 — A mechanical block.**
Actor: the pipeline. Goal: a mechanical failure never reaches the operator as a choice.
1. The C2PA manifest is missing from the MP3.
2. `law-check` fails with "block: C2PA signature missing"; there is no box to tick.

*Accept:* a block has no checkbox, and the pull request stays unmergeable until a re-run clears it.

**UC4 — An official text changes.**
Actor: the weekly watch job. Goal: the operator hears of the change.
1. On Monday the job fetches each page on the watch list.
2. The Commission's Art. 50 guidelines page differs from last week's copy.
3. The job opens an issue naming the page, the rules resting on it, and the changed passages.

Extensions:
- 2a. A page cannot be fetched: the issue says which and why; after two weeks it is raised as an
  alert.

*Accept:* a changed page yields an issue naming it and the rules that rest on it; an unchanged week
opens none.

## 6. Requirements

Area: law

### ADDED

R1. The law check SHALL read its blocks, its flag categories and its lawyer categories from one
rules file in the repository.
R2. IF the spoken AI notice does not open the audio, or the C2PA manifest is missing or invalid,
THEN `law-check` SHALL fail with a block naming it. [UC3 2]
R3. IF a source is off the allowlist or behind a paywall, THEN `law-check` SHALL fail with a block
naming it.
R4. IF `fact-check` left any claim unsupported or contradicted, THEN `law-check` SHALL fail with a
block.
R5. WHEN the script names a private individual, alleges wrongdoing, crime, health or other sensitive
data about a named person, quotes more than a sentence or without acknowledgement, rests a claim on
one company's word without saying so, concerns children, or carries a correction request or
complaint, the law check SHALL raise a flag. [UC2 2]
R6. Each flag SHALL appear in the pull request as a checkbox with the sentence, the rule, the reason
and the source. [UC2 2]
R7. WHILE any flag's box is unticked, `law-check` SHALL fail. [UC2 Accept]
R8. WHEN the operator ticks every flag's box and no block remains, `law-check` SHALL pass. [UC2 3a]
R9. The law check SHALL never tick a box, and never clear a flag except by a re-run in which the
flag is no longer found.
R10. WHERE a flag is in a lawyer category, its box SHALL say what to take to a lawyer. [UC2 3b]
R11. A block SHALL carry no checkbox. [UC3 2]
R12. WHEN `law-check` passes, its comment SHALL list every rule it checked. [UC1 4]
R13. IF the model's call fails or its reply is outside its schema, THEN `law-check` SHALL fail with
the reason.
R14. WHEN the weekly watch job finds a page on the watch list changed, it SHALL open an issue naming
the page, the rules that rest on it and the changed passages. [UC4 3]
R15. IF a watched page cannot be fetched for two weeks running, THEN the watch job SHALL open an
alert issue. [UC4 2a]
R16. The watch job SHALL treat fetched pages as data: it SHALL never run, follow or act on their
content beyond comparing it.
R17. The rules file SHALL be loadable as an agent skill in this repository.

## 7. Implementation Decisions

- **The flag finder runs on OpenAI**, the checker's provider, not the writer's, so the script is
  never judged by the family that wrote it (D-01 decisions 2026-12-27).
- **Ticked boxes are the operator's decision record**: the pull request body holds the checkboxes,
  the status re-evaluates on every edit of the body, and git and GitHub keep who ticked what and when.
- **The rules file cites its sources**: each rule names the official text it rests on and the D-01
  source id (research.md §2.7–§2.8), and the watch list is the set of those texts.
- **The watch compares normalised text**, not raw HTML, so layout changes do not raise issues; the
  issue shows the changed passages as data.

## 8. Testing Decisions

Tests check statuses, boxes, comments and issues, never the model's prompt. Seams (proposed, to
confirm with the operator):

1. **The law-check stage with the model faked**: a clean script, a quote flag, a lawyer-category flag,
   and each mechanical block; assert the status, the boxes and the comment. `suite` tier. Covers
   R1–R13.
2. **Ticking boxes on a real pull request body**, parsed as GitHub renders it: unticked fails, all
   ticked passes. `unit` tier. Covers R7, R8.
3. **The watch job with recorded pages**: unchanged, changed and unreachable. `suite` tier. Covers
   R14–R16.
4. **A seeded law set**: an invented script with one planted case per flag category, run on the live
   model on demand; every case flagged. `manual` tier. Covers R5.
5. **The skill**: an agent session loads it by name. `manual` tier. Covers R17.

## 9. Alternatives Considered

- **A law check that clears low-risk flags itself**: rejected by the operator's rule that it raises
  anything that may go against the law and never clears it (2026-12-31).
- **The law check inside the claim checker's single call**: rejected; supported and lawful are
  different questions, and one status per question keeps the operator's view clear.

## 10. Out of Scope

- Legal advice: the check finds and routes; the lawyer decides — *never* the pipeline's.
- The journalism-exemption policy, defamation protocol and insurance — *later*, with a lawyer
  (D-01 research.md §5, UK points).
- Laws outside the UK and EU — *later*, if the audience or the operator moves.

## 11. Open Issues

1. The seeded law set does not exist.
   Options: invent one case per category, as P9 did for facts.
   Next step: the first ticket writes it, with invented names only.
2. These seams are unconfirmed by the operator.
   Options: as listed in §8, or changed.
   Next step: a question to the operator before tickets are cut.

## 12. Further Notes

- Depends on PRD-01 (pull request, episode folder) and PRD-02 (its status and table format, and
  `fact-check`'s verdicts for R4).
- Prior art: D-01 research.md §2.7, §2.8 and §5 answer 5; survey-F, survey-J, survey-K.
- Ids: the `law` area has no living spec and no other PRD in flight uses it: `R1` to `R17`.
