# D-01 research — fully automated daily AI news podcast

Date: 2026-12-26. Phase 1 (survey) is written; phase 2 (deep read of the operator's sources)
fills §3–§4.

**Conventions.** Every claim cites a source id from `sources.yaml` or an operator answer as
`(operator, <date>)`. **[inference]** marks our own reasoning, built only on those. "Read" means
read through a fetch tool that returns a summary with short quotes, not raw pages; quotes should
be checked against the page before anyone relies on them outside this discovery. A source marked
*secondary* in `sources.yaml` is known only from search summaries and is labelled so where used.
The four phase 1 worker reports are kept verbatim in `survey/`.

## 1. Summary

**The question.** How do we run a daily, 5–10 minute AI news podcast that publishes with no
human approving it (S-1 §1), from a fixed list of trusted sources the operator provides, with a
second AI model reviewing the script for hallucinations, stories grouped by category, an
open-source voice, distribution focused on Spotify and YouTube, and full compliance with platform
rules and EU law (operator, 2026-12-26)?

**The answer so far.**

1. **A second model is a weak gate on its own.** The best claim-vs-source checkers score about
   77% balanced accuracy, two of them disagree on which claims are bad (overlap under 50% on 5 of
   14 datasets), and they catch unsupported claims worse than they pass supported ones (S-20,
   S-19). Same-family judges favour their own family's output (S-22). Cross-family panels are
   cheaper and less biased (S-23). S-1 §4.4 defaults both writer and checker to the same model
   family; the evidence argues against that.
2. **The allowlist is the strongest single control.** Google traced its AI Overviews failures to
   the sources admitted, not the generator (S-27); AP treats AI output as unvetted
   (S-28, secondary). The operator's fixed list matches this (operator, 2026-12-26).
3. **Audio QA must catch invented speech, not just glitches.** Builders report TTS adding fluent
   speech that was not in the script (about 67 s in one case), garbling and skipping words; the
   working fix is transcribing the audio and diffing it against the script (S-71, S-72). S-1 §4.7
   already plans this.
4. **Kokoro-82M is the realistic open-source starting voice.** Apache-2.0, mid-table on the open
   leaderboard, CPU-capable at about 1.5x real time (S-33, S-34, S-35). Several stronger models
   are non-commercial, unmaintained or capped (S-36–S-41), which matters because S-1 §1 keeps ads
   possible later.
5. **Disclosure is legally required in every episode, out loud.** EU AI Act Art. 50(4) has
   applied since 2 Aug 2026; its exemption needs a human reviewer with editorial responsibility,
   which a no-human pipeline cannot have, and invisible marking alone does not count (S-52, S-53,
   S-55). Apple requires the same in audio and metadata (S-18).
6. **Spotify and YouTube take one RSS feed, with two catches.** Spotify video does not come by
   RSS and Transistor is not a video partner (S-47). YouTube turns each episode into a static-image
   video and its monetization rules exclude templated AI content and readings of news feeds
   (S-12, S-43) — a risk only once ads arrive.
7. **The market punishes "AI slop".** Directories now flag and remove low-effort AI feeds
   (S-66, S-67, S-68, S-77); indie daily AI news shows drew almost no audience (S-70), and a
   funded AI briefing app shut down (S-78). A distinct editorial angle matters as much as the
   pipeline [inference].

**Recommendations so far** (to test in phases 2–5, not decisions):

- Use a verifier from a different model family than the writer, and publish a sentence only if
  every check passes it (S-20, S-22, S-23).
- Keep the source allowlist the operator's, in config, and cite primary sources (S-27; S-1 §4.1).
- Start on Kokoro-82M on CPU; keep the TTS behind the interface S-1 §4.5 describes (S-34, S-35).
- Speak the AI disclosure at the start of every episode and never claim human review (S-53, S-55).
- Keep the show audio-first on RSS; treat Spotify video and YouTube monetization as later
  decisions (S-47, S-43).

## 2. Landscape

The field splits differently in each of the four areas the operator named, so the schools are
given per area. One colour per school will carry into the phase 3 diagrams.

### 2.1 Keeping facts right

- **School A — restrict the sources.** A fixed allowlist, no user-generated content, structured
  citations tying each sentence to a source span. Fits always; cheap; costs coverage, since
  single-source stories need "reported by" framing. Used by Google after May 2024 (S-27) and,
  in spirit, by AP (S-28, secondary). A valid citation pointer is not proof of support (S-29).
- **School B — split into claims and check each.** Break text into atomic facts, retrieve evidence
  for each, drop or rewrite what fails. SAFE agreed with annotators 72% of the time, won 76% of
  disagreements, at over 20x less cost than people (S-21). For us retrieval would be limited to
  the day's stored allowlisted articles [inference].
- **School C — small dedicated grounding checkers.** NLI-style models on (document, claim) pairs:
  GPT-4-level accuracy at about 400x lower cost (S-19), but they miss errors that copy the source's
  wording and split evidence (S-20). A cheap first pass.
- **School D — a second LLM as judge, or a jury.** Catches reasoning errors (wrong number, actor,
  inverted claim). Same-family judges are biased toward the writer (S-22); juries of disjoint
  families are cheaper and less biased (S-23).

Incidents behind all four: 45% of AI assistants' news answers had a significant issue (S-24);
CNET corrected 41 of 77 AI articles (S-26); Apple paused news summaries after inverting a BBC
story (S-25, secondary); NotebookLM-style errors cluster in conclusions (S-76).

**Grouping stories.** Event clustering by embeddings plus an LLM "same event?" check with
matching dates is the emerging pattern (S-32; a Dec 2024 paper known only from search). IPTC
Media Topics offers a standard taxonomy of 1,200+ terms (S-31); whether it fits "AI" and
"cyber threats" as sections is unchecked.

### 2.2 Voice

- **School E — CPU-first permissive small model.** Kokoro-82M plus ffmpeg on the CI runner:
  Apache-2.0, no GPU cost, about 10–15 minutes of synthesis on a private 2-vCPU GitHub runner
  [inference from S-35, S-50]. Preset voices only, one maintainer (S-34). Builders use it at
  £0.02–0.03 an episode (S-73).
- **School F — serverless GPU with a larger expressive model.** Higgs, Orpheus, Dia on a rented
  GPU for about $0.06 an episode [inference from S-49]. Better prosody and multi-speaker; license
  fine print (Higgs: 100k annual users, attribution, S-38) and churn (Chatterbox retired, S-36).
- **School G — top-of-leaderboard research licenses.** Fish Audio, Voxtral, VibeVoice: the best
  quality but non-commercial or research-only (S-33, S-37, S-39, S-41), which rules them out while
  ads stay possible [inference from S-1 §1].
- Watermarking splits the field: Chatterbox marks every output (S-36), Kyutai ships none by design
  (S-40), Kokoro is silent (S-34). This matters for EU marking (§2.3).

### 2.3 Rules

- **EU AI Act Art. 50.** 50(4): a deployer publishing AI-generated text to inform the public on
  matters of public interest must disclose it, unless a human reviewed the substance and someone
  holds editorial responsibility (S-52, S-53). "Superficial, solely formal, or procedural checks"
  do not count and a rubber stamp is not enough (S-53, S-55), so the exemption is unavailable here
  [inference]. 50(5): clear, at first exposure, perceivable; invisible marking alone is not enough
  (S-53, S-55). 50(2) provider marking got a grace period to 2 Dec 2026, nothing else did (S-57,
  S-53). A realistic synthetic voiceover may need disclosure even with no intent to deceive (S-56).
  The Code of Practice is final and voluntary, with optional EU icons (S-54).
- **Platforms.** Apple 1.11: prominent AI disclosure, synthetic voices included, in content and
  metadata of every episode and the show; 1.12: no AI-fabricated news; 1.9: duplicates removed
  (S-18). Spotify: no podcast AI-disclosure rule; impersonation and synthetic media presented as
  authentic are banned (S-45, S-46). YouTube: disclosure only for realistic depictions (S-42);
  monetization excludes templated AI content and readings of news feeds (S-43, S-44).
- **Copyright and liability.** Claims over "substitutive summaries" and over invented text shown
  under a publisher's name survived dismissal (S-58). A non-binding EU Advocate General opinion
  says facts are free but reusing an article's expression so the reader no longer needs it may
  infringe (S-60). AI disclaimers may limit defamation liability, but that is unsettled (S-61).
  The pending US cases have no merits ruling (S-59, secondary).
- **Feed-level disclosure.** De facto `<podcast:txt purpose="ai-content">`, used by Castos,
  RSS.com and Spreaker, displayed by no major app (S-48, S-79).

### 2.4 Distribution and prior art

- **Spotify:** audio by RSS from any host; video only through partner hosts, not Transistor
  (S-47). Verified badges need sustained listening (S-45).
- **YouTube:** RSS delivery in 98 countries; each episode a static show-art video that can't be
  edited after publishing; the help page says podcast content "cannot contain advertisements",
  meaning unclear (S-12).
- **Loudness:** −16 LUFS, true peak ≤ −1 dBTP, about −19 LUFS for mono; Spotify and YouTube
  normalize to −14 themselves (S-14).
- **School H — mass-volume programmatic networks** (Inception Point / Quiet Please): about $1 an
  episode, thousands a week, audible glitches, backlash and removal from apps (S-51, S-64, S-66,
  S-68). What this project must not look like [inference].
- **School I — personal briefings** (Huxe, n8n, PostCast): low stakes, no directory exposure;
  commoditized by platforms (S-78, S-17, S-74).
- **School J — single-show pipelines with engineered QA** (Daily Circuit, d33ply, the Kokoro
  HackerNoon build): ASR diff, read-back checks, provider fallback, bounded retrieval, $0.03–$1
  an episode — closest to S-1's design, none reporting a real audience (S-71, S-72, S-73).
- **School K — grounded notebook overviews** (NotebookLM, podcastfy): fewer hallucinations, not
  none; 500+ such shows deleted from Listen Notes in one weekend (S-76, S-77, S-80).

Recurring build lessons (S-71–S-75, S-69, S-80): generate dates in code; strip stage directions
before Kokoro; use about 7 sections, not 30+ chunks; enforce length in code; read back after every
write; stable GUIDs and idempotent publishing; check music licenses before launch; never expose a
URL-fetching endpoint.

### 2.5 Emerging

- Cross-family judge panels and verifier thresholds tuned to system-level error rather than
  average accuracy (S-23, S-20).
- Directory-side AI detection: Podcast Index's `/recent/problematic` API, criteria unpublished
  (S-66).
- Fast turnover of open TTS leaders and frequent withdrawals (S-33, S-36, S-37).
- Platform moves toward authenticity signals: YouTube's inauthentic-content rules, Spotify's
  verified badges (S-43, S-44, S-45).

### 2.6 Where the survey changes S-1

| S-1 says | The survey says | Source |
|---|---|---|
| Fact-check with the same model family as the writer (§4.4) | Use a different family, or a panel | S-20, S-22, S-23 |
| ElevenLabs stock voice (§2, §4.5) | Operator chose open source; Kokoro-82M fits | operator 2026-12-26; S-34, S-35 |
| Higgs is Apache-2.0 (via S-8) | Community license, 100k-user cap, attribution | S-38 |
| Transistor host (§4.8) | Fine for audio; not a Spotify video partner | S-47 |
| HyperFeeder as an example (§11) | Repository returns 404 | S-16 |
| Disclosure line "researched, written and voiced by AI" (§9) | Must not imply human review; spoken at the start | S-53, S-55 |
| Model IDs `claude-sonnet-5-5`, `claude-opus-5-5` (§4.3) | Newer versions exist; check S-3 in phase 2 | [inference] |

## 3. The operator's sources

*Phase 2.* S-1 (read in full), S-2 (not available), S-3 to S-18. Several were already touched by
the survey (see `phase1` notes in `sources.yaml`).

## 4. Synthesis

*Phase 2 and 3.* The comparison table and the operator's criteria go here.

## 5. Open questions

- **Verifier accuracy on our domain.** No measured recall for number and date errors; HaluEval,
  TRUE, AlignScore and RAGAS not reached (S-20 recommends a seeded test set of our own).
- **Who counts as a provider.** Does building the pipeline make the operator a "provider" owing
  Art. 50(2) machine-readable marking, possibly two layers under the Code? (S-52, S-54) Needs a
  lawyer.
- **Is a no-ads show a professional deployer**, and how often must disclosure repeat within an
  episode? (S-55, S-56) Needs a lawyer.
- **Audio watermark.** Does a non-watermarking model (Kokoro) plus spoken and metadata disclosure
  satisfy Art. 50? (S-34, S-40, S-53)
- **YouTube.** Can the "AI use" label be set on RSS-ingested videos or by API? What does "cannot
  contain advertisements" cover? (S-12, S-42)
- **Kokoro on long scripts.** Drift and prosody at section boundaries over 750–1,400 words: needs a
  local test (S-34, S-72).
- **Categories.** Does IPTC cover AI and cybersecurity finely enough, or do we need our own map?
  (S-31)
- **Podcast Index "low-effort AI" criteria**, and whether other directories use that list (S-66).
- **Audience.** No retention data for single-narrator AI news (S-70).
- **Not researched:** GDPR for named people, the DSA, the DSM Directive's text (EUR-Lex empty),
  Reddit (refused by the search tool), Replicate and RunPod pricing.

## 6. Red flags and unread sources

**Red flags.** None: no fetched page contained instructions aimed at AI readers or agents
(all four reports in `survey/`).

**Process note.** One research worker ran a single read-only `grep` over a page it had saved
locally, against the instruction to use no shell. Nothing was written or run beyond that.

**Unread or partly read.**

- Could not read: S-30 (PMC CAPTCHA), S-62 (EUR-Lex empty), the BBC February 2025 report,
  cnet.com, Hollywood Reporter (licensing gate, not used), qz.com and TheWrap (HTTP 403),
  White & Case (HTTP 403), S-16 HyperFeeder (HTTP 404), Reddit (refused).
- Secondary only: S-25, S-28, S-41, S-59, S-63; the Omnibus adoption facts in S-57; the Lin et al.
  details in S-30.
- Partial: S-19–S-23 and S-32 (abstracts), S-29, S-51 (paywall), S-80 (first page), S-81 (README).
- Content cautions: S-71 is AI-written and self-reported; S-65's author runs a competing company;
  the AI-slop percentages in S-66 and S-67 come from a classifier and swing by window; S-8 mislabels
  Higgs's license.
