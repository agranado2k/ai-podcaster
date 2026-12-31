# D-01 proposals — phase 4

Date: 2026-12-31. Inputs: research.md §1–§4 (with §2.10 and the prototype plan), the operator's
criteria in §4, and decisions.md.

## The operator's ideas

Asked "Now that you've seen the landscape, what solutions do you see?" (2026-12-31, twice), the
operator gave no idea of their own and asked to move on: "Let's get moving to the next phase"
(operator, 2026-12-31). The options below are therefore the session's, built on the operator's
criteria; the operator's differentiator, "listen instead of reading, then open the source only
for the stories you liked" (operator, 2026-12-31), is part of every option, because each story
carries its source link.

What the prototypes settled for all options: Gemini TTS and ElevenLabs both voice a full script
acceptably (operator, 2026-12-31; P1, P12); four checker models from two other providers each
caught 11 of 11 planted errors (P9); we can re-sign the mastered file with c2patool and keep the
voice provider's manifest (P13); GitHub Pages on `podcast.agranado.com` serves the feed and
seekable audio over HTTPS (P7, P14); Actions runs the audio steps (P8).

## Option 1 — Private briefing (the smallest thing that could work)

- **Objective.** Every morning the operator has a private 5–10 minute audio briefing of the day's
  TLDR AI stories, each with its link, on their own phone.
- **Users and scenario.** One listener, the operator. The episode lands in an unlisted feed by
  breakfast; they tap the link of any story they want to read.
- **What it changes.** A scheduled Actions job: TLDR RSS (P6) → script by Claude → checker →
  voice (Gemini 3.8 Flash TTS, P12) → loudness (P3) → private feed. No directories, no public
  page, no review gate needed before listening; the operator's ear is the review.
- **Rough slices.** (1) one manual run end to end into the private feed; (2) checker flags in
  the show notes; (3) daily schedule and failure alert.
- **Cost and risk.** About $15 a month: writer about $10 (§3.2), voice about $5 at 2027 rates
  (P12), checker under $4 (P9). Lowest legal exposure: nothing is published to the public
  [inference; a private feed is still a copy, so source reuse rules still apply].
- **Rules out.** An audience, directories, and the "show" itself; S-1's public podcast.
- **Evidence.** School I, personal briefings (§2.4); P3, P6, P8, P9, P12.

## Option 2 — Reviewed public daily show, "listen, then dive" (recommended)

- **Objective.** A public daily AI-news podcast whose every episode the operator approves, where
  each story has a chapter mark and a source link so listeners jump straight to what they liked.
- **Users and scenario.** Listeners who get TLDR-style news but would rather hear it; the operator
  as editor, reviewing a pull request each morning during the review weeks.
- **What it changes.** The S-1 pipeline with the operator's gate (flow.excalidraw): RSS → script
  with a story list → atomic-claim checker from another provider (P9) → law check, which only
  flags and sends anything doubtful to the operator (operator, 2026-12-31) → voice → Whisper
  check (P5) → loudness → spoken AI notice at the start, C2PA signature (P13) and ID3 notes →
  a PR holding script, flags and an audio preview → the operator merges → publish feed, show
  notes with one link per story, and chapters [inference: Podcasting 2.0 chapters]. Private
  feed until the operator's confidence is reached, then public (decisions 2026-12-30); GitHub
  first, Transistor and the directories later.
- **Rough slices.** (1) tracer bullet: one story, manual run, into the private feed;
  (2) full episode plus show notes and chapters; (3) the checker and law check posting flags in
  the PR; (4) the daily schedule and publish-on-merge; (5) marking: spoken notice, C2PA, ID3;
  (6) going public: Transistor, Apple, Spotify.
- **Cost and risk.** About $20 a month on Gemini voice, or about $35 on ElevenLabs Creator
  ($22), plus Transistor $19 once public (S-10). Risks: defamation and copyright on a public
  feed (§2.7.3, §2.8.2), mitigated by trusted sources only, the law check and the operator's
  merge; the "inauthentic content" rules on YouTube (S-232) and low-effort lists (S-66), which
  the per-story editorial review helps answer [inference].
- **Rules out.** Publishing without the operator's merge during the review weeks.
- **Evidence.** Schools A, B, D and J (§2.1, §2.4); P1–P9, P12–P14; operator's criteria.

## Option 3 — Editor-led show in the operator's own voice (bold)

- **Objective.** The same daily show, voiced by a Professional Voice Clone of the operator, with
  one line of the operator's own take on each story typed during review.
- **Users and scenario.** Listeners who want a person behind the news; the operator, who reviews
  the PR and adds "why I picked this" lines, which the clone reads.
- **What it changes.** Option 2 plus: PVC on ElevenLabs Creator (§2.9, P11), a "take" field per
  story in the PR, and deep-fake disclosure for a realistic clone (S-482 Art. 3(60), S-481).
- **Rough slices.** Option 2's slices, then (7) record 20–60 minutes and train the clone;
  (8) the take field and its check; (9) voice switch with Gemini as the fallback voice.
- **Cost and risk.** About $35–55 a month (Creator $22); 20–60+ minutes of studio-quality
  recording first. Risks: a clone of a real voice is a security risk (bank voice ID, S-499) and
  is the strictest disclosure case; a daily writing task for the operator.
- **Rules out.** A fully automated show; any day the operator cannot review.
- **Evidence.** §2.9; S-232 (creator perspective against "inauthentic content"); S-470–S-499.

## Comparison

Criteria from research.md §4, the operator's criteria included. Diagrams `option-1`, `option-2`
and `option-3`.

| Criterion | 1 Private briefing | 2 Reviewed public show | 3 Own-voice editor show |
| --- | --- | --- | --- |
| Complexity | low: 3 slices | medium: 6 slices | high: 9 slices and recordings |
| Reversibility | high | high while private; going public is a step | low: the clone and voice identity |
| Cost a month | ~$15 | ~$20 (Gemini) / ~$35 (ElevenLabs), +$19 public | ~$35–55, +$19 public |
| Fits the decisions (repo private while building, daily review, GitHub first) | yes, but no show | yes | yes, adds work each day |
| Time to first slice | about a day [inference] | about a day: its slice 1 is option 1's | weeks: recordings and training |
| Trusted sources, other-provider check | yes | yes | yes |
| Law check raises issues to a human | barely needed | yes, in the PR | yes, plus deep-fake disclosure |
| "Listen, then dive" | links only | links and chapters | links and chapters |
| Stands out from AI filler | n/a (no audience) | editorial review, per-story links | strongest: a person's voice and take |

**Recommendation: option 2.** It is the only option that delivers the public show of S-1 with
every operator criterion met; its first slice *is* option 1 (a private feed), so it starts as
small and keeps option 3 open: the own-voice clone can replace the voice later without changing
the pipeline [inference]. Option 1 alone gives up the audience; option 3 front-loads weeks of
recording and the strictest legal case before the show is proven.

## The operator's choice

**Option 2, the reviewed public show** (operator, 2026-12-31): "Let's take the options 2."
Option 1 lives on as option 2's first slice, a private feed. Option 3 lost for now on the weeks
of recording, the daily writing and the strictest disclosure case before the show is proven; its
own voice can replace the voice later without changing the pipeline [inference].
