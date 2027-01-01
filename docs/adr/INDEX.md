# Architecture Decision Records

Each ADR captures **one** architectural decision for ai-podcaster, in
[MADR format](https://adr.github.io/madr/). The record is the contract; the
development chronology lives in `docs/diary.md`.

Copy `NNNN-template.md` to start a new one.

## Index

<!--
One row per ADR, in numeric order. The Status column carries the *live* status
plus the date it reached it, and any supersession/amendment note — so this table
alone answers "what is currently binding?" without opening 40 files.
-->

| # | Title | Status |
|---|---|---|
| 0001 | [Adopt a functional core over an episode-folder pipeline](0001-adopt-a-functional-core-over-an-episode-folder-pipeline.md) | Accepted 2027-01-01 |
| 0002 | [Adopt Python for the pipeline](0002-adopt-python-for-the-pipeline.md) | Accepted 2027-01-01 |
| 0003 | [Host the project in one public repository](0003-host-the-project-in-one-public-repository.md) | Accepted 2027-01-01 |

## Conventions

- **File name**: `NNNN-short-kebab-title.md`, zero-padded to four digits.
  Numbers are never reused, even for a rejected ADR.
- **`the kit's ADR-NNNN` is not one of these.** The files the kit ships cite
  the kit's own decision records that way; those live in the kit's repository
  (its `docs/adr/`), never arrive here, and do not share this index's
  numbering.
- **Status values**: `Proposed` · `Accepted` · `Rejected` · `Deprecated` ·
  `Superseded by NNNN`.
- **The "Decision outcome" section is the contract.** Implementation detail and
  historical context go in `More information` at the bottom, kept short.
- **When a decision is reversed or revised, do NOT edit the old ADR.** Write a
  new one and set the old one's status to `Superseded by NNNN`. An amendment
  that only *narrows or clarifies* the same decision may be recorded in place,
  dated and labelled as an amendment — but a reversal never is.
- **Write the ADR when the decision is made**, not when the code lands. An ADR
  written after the fact documents a rationalization, not a decision.
- **One decision per record.** If the title needs an "and", it is two ADRs.

## Decisions recorded in the diary, not as ADRs

<!--
Some material decisions do not warrant a standalone record but are still binding
policy. List them here with a date, so "it is not in docs/adr/" never means "it
was never decided". If one grows consequential enough, promote it to an ADR and
leave a back-reference in the diary entry.
-->

- _None yet._
