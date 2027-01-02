# Domain glossary — Ubiquitous Language

The registry of canonical terms for ai-podcaster. Use these spellings and
meanings consistently across **code** (type names, function names, table names),
commit messages, PR titles, ADRs, the diary, and conversations with agents.

One name per concept. An agent given two names for one thing will invent a
distinction between them.

**Adding a term** — introduce it in the same change that first uses it in code.
Say what it *is*, not what it does, and cross-reference the ADR or spec section
that defines its behavior.

**Changing a term** — rename across the whole codebase in a single change, and
update this file in the same commit. Do **not** leave aliases: the point of a
ubiquitous language is that there is exactly one name per concept.

**Retiring a term** — keep the entry, mark it _(superseded by `NewName`)_, and
say what replaced it. A deleted entry loses the fact that the old name ever
meant something, which is exactly what a reader of old code needs.

> **Source of truth.** This file is canonical for domain *language*. Where other
> documents disagree on a name, this one wins and they are synced to it. They
> still win on architecture — this carve-out is for naming only.

---

<!--
Group terms by bounded context (or by module, or by subsystem — whatever your
seams actually are). One `##` per context. Within a context, no particular
order; alphabetical stops being useful past about thirty terms, and grouping by
aggregate reads better.

Entry shape:

  - **Term** — what it is, in one or two sentences. Its kind (Aggregate root /
    Entity / Value Object / read type / port / adapter). Where it is persisted,
    if it is. Ref: <ADR-NNNN or spec section>.
    - _Avoid_: <the near-synonym people reach for, and why it is wrong>

Keep definitions short enough to read in a session-start scan. When one needs a
page of explanation, that page is an ADR and the entry points at it.
-->

## Editorial

- **episode** — one day's show: the script, its audio and its show notes, for
  the day it covers. Entity, one per day covered. Ref: ADR-0001, PRD-01.
  - _Avoid_: show (the whole podcast), issue (TLDR's word for its newsletter).
- **episode folder** — the folder holding everything one episode's stages read
  and write; the published language between contexts. Value object, in the
  repository. Ref: ADR-0001.
- **intake** — the stage that reads TLDR AI and the lab blogs for the day
  covered and keeps the stories that may be used. Ref: PRD-04.
- **story** — one news event, with every source that reports it, its rank and
  its script passage; one chapter of the episode. Entity. Ref: PRD-04.
  - _Avoid_: item, article (an article is one source of a story).
- **source** — an original article a sentence of the script rests on, by URL.
  Value object. Ref: PRD-01 R4.
- **allowlist** — the operator's list of sites that may be cited. Config file.
  Ref: PRD-01 R1.
- **lab list** — the operator's list of lab blogs the intake reads; separate
  from the allowlist. Config file. Ref: PRD-04 R23.
- **script** — the episode's words, one source per sentence, opening with the
  spoken AI notice. Value object, `script.json`. Ref: PRD-01 R4, R5.
- **spoken AI notice** — the fixed first line of every script, not the
  writer's to word. Ref: PRD-01 §7.

## Gates

- **fact-check** — the status that judges every claim of the script against
  its sources. Ref: PRD-02.
- **audio check** — the status that compares the audio's transcript with the
  script. Ref: PRD-02.
- **law-check** — the status that applies the law rules: blocks, flags and
  lawyer flags. Ref: PRD-03.
- **block** — a failure a rule decides mechanically; no checkbox, fixed only
  by a re-run. Ref: PRD-03.
- **flag** — a possible legal problem the operator decides, shown as a
  checkbox in the review pull request. Ref: PRD-03.
  - _Avoid_: warning (a flag blocks until ticked).

## Audio

- **voice** — the text-to-speech provider that reads the script: Gemini,
  then ElevenLabs, then Kokoro. Port. Ref: PRD-01, PRD-05.
- **tone voice** — the voice port's fake: a generated tone in place of speech,
  for tests and dry runs (`PODCASTER_VOICE=tone`). Ref: PRD-01 R7.
- **mastering** — loudness to −16 LUFS with a limiter. Ref: PRD-01 R8.
- **watermark** — the AudioSeal mark in the sound itself. Ref: PRD-06.
- **signature** — the C2PA manifest on the episode MP3, signed with the
  project's signing certificate; the voice's own audio is its parent
  ingredient. Ref: PRD-01 R10.
  - _Avoid_: watermark (that is in the sound; the signature is beside it).
- **signing certificate** — the leaf certificate the signature is made with,
  issued by the project's own CA, whose key stays offline. Ref: PRD-01 R10.
- **tags** — the episode MP3's ID3 tags: title, day covered, show name and
  the AI-disclosure comment. Ref: PRD-01 R9.
- **audio record** — `audio.json`, what Audio made, for the gates and
  Publishing to read. Ref: PRD-01 R7-R10.
- **finish** — Audio's stage, `podcaster audio finish`: voice, master, tag and
  sign the script into the episode MP3 and the audio record. Ref: PRD-01 R7-R10.

## Publishing

- **review pull request** — the pull request holding one episode for the
  operator's review; merging it publishes. Ref: PRD-01 R11.
  - _Avoid_: PR alone in code names (say which pull request).
- **feed** — `feed.xml`, rebuilt at publish from every published episode.
  Ref: PRD-01 R13.

## Review record

- **clean episode** — a merged episode whose review pull request carries no
  `fact` or `law` label. Ref: PRD-07 R3.
- **clean run** — the number of clean episodes in a row, by merge order.
  Ref: PRD-07 R5.

## Workflow shell

- **stage** — one step of the episode workflow: a CLI command that reads the
  episode folder and writes its own file. Ref: ADR-0001.

---

## Context map

<!--
The edges between the contexts above — which context's model flows into
which, and on what terms. One line per edge, in the shape

  - **<Context A> → <Context B>**: <relationship> — <role>; <what crosses>.

and EVERY edge is declared from both sides, each under the context that is
speaking: the same relationship word on both lines, and only the role
differs (upstream on one, downstream on the other). Two declarations of one
edge that name different relationships are the disagreement itself, made
visible before it becomes a bug. An edge declared from one side only is half
a decision — a reader can tell, because the other context's block does not
mention it.

The relationships are Evans's set. Name exactly one per edge:

  - upstream / downstream — not a relationship but the two ROLES on any
    edge: the upstream's model flows to the downstream, and the downstream
    has no veto.
  - conformist — the downstream adopts the upstream's model as-is, no
    translation.
  - anti-corruption layer — the downstream translates the upstream's model
    into its own at the edge, and nothing upstream leaks past it.
  - published language — a documented interchange model both sides
    translate to and from, owned by neither.
  - shared kernel — a small, named subset of the model owned jointly and
    changed only by agreement of both; the roles are then "co-owner".
  - separate ways — no integration at all; duplication accepted on purpose.

The design brief writes this section; the grilling loop keeps it current.
-->

### Editorial

- **Editorial → Audio**: published language — upstream; writes `script.json`
  in the episode folder.
- **Editorial → Gates**: published language — upstream; writes `script.json`
  and the sources' text.
- **Editorial → Publishing**: published language — upstream; writes the show
  notes and the stories' chapters.
- **Editorial → Review record**: separate ways — none.

### Gates

- **Gates → Editorial**: published language — downstream; reads `script.json`
  and the sources' text.
- **Gates → Audio**: published language — downstream; reads `audio.json` and
  the episode's audio.
- **Gates → Workflow shell**: published language — upstream; writes
  `status.json` and `comment.md` for the shell to post, and reads the `pr.json`
  the shell saves (the untested seam of ADR-0001).
- **Gates → Publishing**: separate ways — none; branch protection stands between
  them.
- **Gates → Review record**: separate ways — none.

### Audio

- **Audio → Editorial**: published language — downstream; reads `script.json`.
- **Audio → Gates**: published language — upstream; writes `audio.json` and the
  episode's audio.
- **Audio → Publishing**: published language — upstream; writes the finished,
  signed MP3.
- **Audio → Review record**: separate ways — none.

### Publishing

- **Publishing → Editorial**: published language — downstream; reads the show
  notes and chapters.
- **Publishing → Audio**: published language — downstream; reads the finished
  MP3.
- **Publishing → Gates**: separate ways — none.
- **Publishing → Review record**: separate ways — none.

### Review record

- **Review record → Workflow shell**: published language — downstream; reads the
  review pull requests' labels from the JSON the shell fetches with `gh`.
- **Review record → Editorial**: separate ways — none.
- **Review record → Gates**: separate ways — none.
- **Review record → Audio**: separate ways — none.
- **Review record → Publishing**: separate ways — none.

### Workflow shell

- **Workflow shell → Gates**: published language — downstream; posts the
  statuses and comments Gates writes, and saves `pr.json` into the folder.
- **Workflow shell → Review record**: published language — upstream; fetches
  the review pull requests' labels with `gh` as JSON.

---

## Words this project does not use

<!--
The other half of a ubiquitous language, and the half that is usually missing:
the terms that are ambiguous here and are therefore banned. Each line names the
banned word and the word to use instead. The docs gate reads this section: every
use of a banned word in the manual layer, the skills, and this glossary's own
entries is a warning (the banned-words advisory); this section and every
`_Avoid_` line are the exceptions, because writing the word is their job. A word that is legitimate in ONE sense keeps that sense
with an `Except:` clause naming the permitted phrases as code spans — see the
example below; a use inside one of those phrases is silent.
-->

- **strategic design** — ambiguous here: Evans's name for the work above, and
  Ousterhout's "strategic" (design as continuous investment) is the sense the
  engineering article's design brief uses. Use **context map** for the edges
  and **subdomain classification** for the core / supporting / generic split.
- **<banned word>** — ambiguous here (<why>). Use **<term>** or **<term>**.
  Except: **<the legitimate sense>** — `<phrase>`, `<phrase>`.
