# D-01 research — fully automated daily AI news podcast

Date: 2026-12-26; gaps covered 2026-12-27 (§2.7, from reports E–H in `survey/`). Phase 1
(survey) is written; phase 2 (deep read of the operator's sources) fills §3–§4.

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
5. **Disclosure is legally required in every episode, out loud, and the audio needs marking.**
   EU AI Act Art. 50 has applied since 2 Aug 2026, and the Digital Omnibus left it unchanged
   (S-124, S-132, S-133). Building the pipeline very likely makes the operator a *provider*
   owing machine-readable marking of the audio under 50(2); open source does not exempt it, and
   Kokoro marks nothing (S-122, S-123, S-145, S-146, S-147, S-34). The final Code expects signed
   metadata plus an imperceptible watermark, and a spoken disclaimer at the start of audio-only
   content (S-143, S-144). The 50(4) human-review exemption needs real fact-checking by a person
   holding editorial responsibility; an AI checker does not count (S-121, S-138, S-142). The
   operator's review weeks (operator, 2026-12-27) may qualify, but end when review ends, and it is
   unsettled whether TTS audio is "text" at all [inference from S-140]. Apple requires disclosure
   in audio and metadata (S-18, S-236).
6. **Spotify and YouTube take one RSS feed, with two catches.** Spotify video does not come by
   RSS and Transistor is not a video partner (S-47). YouTube turns each episode into a static-image
   video and its monetization rules exclude templated AI content and readings of news feeds
   (S-12, S-43) — a risk only once ads arrive.
7. **The market punishes "AI slop".** Directories now flag and remove low-effort AI feeds
   (S-66, S-67, S-68, S-77); indie daily AI news shows drew almost no audience (S-70), and a
   funded AI briefing app shut down (S-78). Overcast blocks every feed Podcast Index lists as
   low-effort AI (S-109), and YouTube demonetises mass-produced AI content with no creator
   perspective, naming an "AI podcast host" as its example (S-232, S-233, S-234). A distinct
   editorial angle matters as much as the pipeline [inference].
8. **The audible failures builders hit are pipeline bugs.** Kokoro silently truncates text over
   510 phonemes and fades at the end of long sentences (S-94, S-95); podcast generators read
   speaker tags aloud and repeat content across chunks (S-98, S-99). Without human review, the
   Washington Post's own tests failed 68–84% of its AI podcast scripts (S-106).
9. **Named people are the main legal exposure after Art. 50.** The GDPR journalism exemption
   varies by country and may not cover a fully automated show (S-165, S-166, S-169, S-170,
   S-168); wrong statements must be correctable (S-159, S-160), and an archive may be ordered to
   anonymise a name (S-188, S-189). A news show cannot lean on the chatbot "no reasonable reader"
   defence that won Walters (S-184, S-186) [inference].

**Recommendations so far** (to test in phases 2–5, not decisions):

- Use a verifier from a different provider than the writer — now decided (operator,
  2026-12-27) — checking atomic claims against the day's stored sources, with a verbatim quote
  each, checked by string match, and block on any contradiction (S-209, S-211, S-213, S-206).
- Run the operator's review weeks as a real gate: unlisted feed, one-click approve, default "do
  not publish" (S-217, S-219); end them on evidence, e.g. 30 clean episodes plus a seeded-error
  test (S-221) [inference].
- Mark the audio (metadata and watermark) as well as speaking the disclosure (S-143, S-144).
- Never name private individuals, victims or uncharged suspects; keep a correction and
  anonymisation path for published episodes (S-187, S-189).
- Keep the source allowlist the operator's, in config, and cite primary sources (S-27; S-1 §4.1).
- Start on Kokoro-82M on CPU; keep the TTS behind the interface S-1 §4.5 describes (S-34, S-35).
- Speak the AI disclosure at the start of every episode, and claim human review only while it
  really happens (S-53, S-55, S-142).
- Keep the show audio-first on RSS; treat Spotify video and YouTube monetization as later
  decisions (S-47, S-43, S-225, S-232). Hold public distribution while the operator reviews
  (operator, 2026-12-27); a news backlog adds little at launch (S-241).
- Reword facts, attribute and link sources, honour machine-readable opt-outs and paywalls
  (S-149, S-152, S-155).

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
  do not count and a rubber stamp is not enough (S-53, S-55), so the exemption is unavailable to a
  no-human pipeline [inference]; the operator's review weeks change this (see §2.7.2). 50(5): clear, at first exposure, perceivable; invisible marking alone is not enough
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
| No human in the loop (§1) | Operator reviews the first weeks; distribution held until then | operator 2026-12-27 |
| Spoken and metadata disclosure only (§9) | Also machine-readable marking of the audio (operator likely a provider) | S-143, S-144, S-145, S-147 |
| Kokoro on whole sections (§4.5) | Chunk at ~400 phonemes; normalise numbers and acronyms first | S-94, S-95 |
| Publish to YouTube by RSS (§4.8) | RSS can't set the AI flag; the Data API can (`containsSyntheticMedia`) | S-228, S-229 |

### 2.7 Gaps covered (2026-12-27)

The operator asked for every phase 1 gap to be covered before phase 2 (operator, 2026-12-27).
Four more workers reported (`survey/survey-E` to `-H`); sources S-82–S-241.

#### 2.7.1 Practitioners and forums (S-82–S-120)

Reddit stayed unreachable (fetch refused, search API 400); Hacker News, GitHub issues, dev.to,
Hugging Face forums and Podnews stood in.

- **Listeners** praised synthetic voices but disliked fake two-host banter, slow pace and
  uncritical hosts; they asked for chapters (S-82). Kokoro is called "mostly-natural" (S-91).
- **Blocking.** 45.7% of new feeds were AI by one classifier count; Podcast Index lists
  "low-effort AI" feeds and Overcast blocks them all (S-108, S-109); Castro de-indexed a mass AI
  network (S-90); Listen Notes flags AI shows as spam (S-89).
- **Errors that went out.** The Washington Post shipped despite 68–84% failing scripts, with
  fabricated quotes (S-106); HackerFM was called "full of factual errors" (S-82); invented facts
  and URLs (S-117).
- **TTS failures.** Silent truncation over 510 phonemes, warning muted on import (S-94); tail fade
  near the limit, fixed by ~400-phoneme chunks at punctuation (S-95); odd prosody on short lines
  (S-96); speaker tags read aloud, repeated content across chunks (S-98, S-99); years misread
  after a voice-model update (S-103, vendor source).
- **Copyright.** A network re-voiced The Verge and TechCrunch within minutes and was called
  plagiarism (S-107).
- **Audience.** Daily AI news Show HNs mostly drew 1–7 points (S-93); Hacker News Recap has 49
  ratings (S-114); measure with OP3, Spotify's numbers are opaque (S-88).
- **Cost** is pennies per episode; surprises are rate limits and quotas (S-104, S-105).

#### 2.7.2 EU texts: AI Act Art. 50 and copyright (S-121–S-155)

EUR-Lex still returned empty pages; the AI Act is quoted from the Commission's Service Desk and
the DSM Directive from legislation.gov.uk, both mirrors.

- **Timing.** Art. 50 applies from 2 Aug 2026 (S-124). The Digital Omnibus, Reg. (EU) 2026/1744,
  in force 27 Jul 2026, left Art. 50 unchanged and added a 50(2) grace period to 2 Dec 2026 only
  for systems placed on the market before 2 Aug 2026 (S-125, S-132, S-133): over, and not ours.
- **Provider.** "Putting into service" includes supply "for own use" (S-122). Wrapping a
  third-party model in a purpose-built workflow can make the builder the provider (S-145, S-146,
  S-147). Art. 2(12) keeps Art. 50 duties on open-source systems (S-123, S-141). Relying on an
  upstream vendor's marking is allowed but responsibility stays (S-139, secondary). AI summaries
  count as a change needing marking (S-140, secondary). So the operator very likely owes 50(2)
  marking, and must add it, since Kokoro marks nothing [inference from these and S-34].
- **Marking under the Code** (final, 10 Jun 2026, voluntary): at least two layers, signed
  metadata plus an imperceptible watermark; for audio-only content, a spoken disclaimer at the
  start (S-134, S-143, S-144). Not following the Code means proving compliance another way
  (S-135).
- **Human-review exemption, 50(4).** Guidelines adopted July 2026 (S-136; the adoption date
  conflicts across secondary sources, S-139 vs S-141): human-reviewed text need not be labelled
  (S-138), but review means fact-checking; AI reviewing AI, a cursory sign-off or spell-checking
  fail, and a substantive AI change after review voids it (S-142). Editorial responsibility means
  a named person with ultimate legal responsibility (S-139, secondary). The operator's review
  weeks could qualify; it ends when review ends [inference]. Whether a TTS-read script is "text"
  or a realistic synthetic narrator is a deep fake (no exemption) is unsettled (S-127, S-140).
- **How to disclose in audio.** "At the latest at the time of the first interaction or exposure"
  (S-121); a spoken line at the start (S-144). Mid-episode repetition appears only in draft-Code
  summaries, not confirmed in the final text.
- **Copyright.** DSM Art. 4 TDM covers copies for analysis, with a machine-readable opt-out
  (S-148); Art. 15 gives press publishers two years of rights over online use, excluding
  hyperlinks and "very short extracts" (S-149). The Advocate General in C-250/25 (3 Nov 2026,
  judgment pending): infringement where the article's expression is recognisable enough that the
  reader can do without the original; facts are free (S-152, S-153). GEMA v OpenAI: TDM does not
  cover regurgitation (S-154). Plain-language opt-outs were not machine-readable in LAION (S-155).
  Art. 53 binds model providers, not us (S-129).

#### 2.7.3 GDPR, DSA and defamation (S-156–S-192)

- **Lawful basis.** Naming people needs one, realistically Art. 6(1)(f) (S-158), unless a
  national Art. 85 exemption applies (S-156); Recital 153 reads journalism broadly and mentions
  archives (S-157).
- **National exemptions differ.** Ireland broad (S-170, applied in S-171); France only
  professional journalism within its deontology (S-169); Germany only broadcasters and press,
  with a correction right kept (S-167); Portugal no exemption from legal basis or sensitive data
  (S-168); Spain and the Netherlands only partly checked (S-166, S-172). The regimes are
  fragmented (S-165).
- **Does an automated show count as journalism?** The CJEU test is purpose — sole object of
  public disclosure, any medium, no professional needed (S-173, S-174). Untested for a fully
  automated show; documented human editorial responsibility is the best evidence [inference].
- **Rights against episodes.** Accuracy and rectification apply to LLM errors about people
  (S-159, S-160); erasure has a free-expression exemption (S-161), but the ECtHR upheld an order
  to anonymise a name in a newspaper archive, with seven criteria (S-188, S-189). Health and
  criminal data are high-risk in cyber-crime stories (S-163, S-164). noyb argues a disclaimer
  cannot cure inaccurate personal data (S-175); no decision as of 1 Nov 2026 (S-176).
- **DSA.** The operator publishing its own show is not an intermediary [inference from S-177].
  Hosts lose their shield unless they remove content expeditiously on notice (S-178, S-179),
  must give a statement of reasons (S-180), prioritise trusted flaggers (S-181) and may suspend
  frequent offenders (S-182). YouTube is a VLOP, Spotify is not listed (S-183).
- **Defamation.** Walters v OpenAI was won on the reasonable-reader point, disclaimers, no
  negligence and no damages (S-184, S-185); whether a publisher of AI text fares as well is open
  (S-186). Mitigations: verify and document claims, a complaints protocol, act on notice, avoid
  private individuals (S-187).
- **GPU prices** (undated pages, read 2026-12-27): Replicate CPU $0.0001/s, T4 $0.000225/s
  (S-190); RunPod A5000 pod $0.27/h, serverless 16 GB $0.58/h with cold start and idle billed
  (S-191, S-192).

#### 2.7.4 The other-provider checker, the review weeks, distribution (S-193–S-241)

- **Checker models** (official pages, read 2026-12-27; to recheck in phase 2): OpenAI
  `gpt-6.2-sol` $2/$10 per M tokens, strict JSON schema (S-193, S-195); Google `gemini-4-neon`
  $3/$15, schema subset (S-197, S-199); Mistral Large 4 $0.70/$2.10, but the marketing page says
  $0.5/$1.5 (S-200, S-201); open-weight via Together (S-203). For about 35k input and 17k output
  tokens a day: about $0.24 (gpt-6.2-sol), $0.06 (Mistral Large 4), $0.30 for a pair [inference].
- **Why another provider.** Judges recognise and favour their own outputs (S-204), tied to low
  perplexity (S-205); same-family lift 3.4–8.4 points after quality controls (S-206); a stronger
  judge is not less biased, structured mitigation cut it 31.5% (S-207); a debiased mid-tier judge
  beat a frontier one (S-208).
- **Method.** Atomic claims (S-209, S-213), checked against supplied sources rather than web
  search (S-211 vs S-210); Bespoke-MiniCheck-7B scores 77.4, near the frontier (S-212).
- **Review weeks.** AP treats AI output as unvetted source material (S-214); Reuters allows
  automation only once judged reliable (S-215); BBC and Guardian require a human's approval
  (S-216). n8n's Slack approval logs who approved and when (S-217). Transistor unlisted feeds
  work on a phone; an unlisted show can't be submitted to Spotify, and unchecking makes it public
  (S-218, S-219); its API creates, uploads and publishes (S-220). Zero errors in n episodes bounds
  the rate below about 3/n (S-221): 14 clean episodes prove under ~21%, 30 under 10%
  [inference].
- **Spotify.** Claim an external feed by an 8-digit code (S-222); no AI-label rule, impersonation
  banned (S-223); human supervision advised (S-224). Partner Program needs Spotify for Creators or
  a Distribution API host — Libsyn, Podigee, Audioboom, Audiomeans, Podspace, not Transistor
  (S-225, S-226, S-227).
- **YouTube.** RSS: static-image video, no ads in the audio, private first, audio not replaceable
  (S-228); no documented AI flag on RSS. Data API: `status.containsSyntheticMedia` on upload,
  uploads quota 100 a day (S-229, S-230). Disclosure only for realistic content (S-231).
  Monetisation: "inauthentic content" (15 Jul 2025, clarified 16 Jul 2026) demonetises
  mass-produced AI content without the creator's perspective (S-232, S-233, S-234, S-235).
- **Apple** 1.11 and 1.12 confirmed (S-236). **Hosts:** RSS.com allows AI shows and flags them
  (S-237, S-238), API on its Max plan (S-239); Buzzsprout has a publish API (S-240); no AI policy
  found for Transistor, Buzzsprout or Captivate. A backlog is "almost pointless" for news (S-241).

## 3. The operator's sources

*Phase 2.* S-1 (read in full), S-2 (not available), S-3 to S-18. Several were already touched by
the survey (see `phase1` notes in `sources.yaml`).

## 4. Synthesis

*Phase 2 and 3.* The comparison table and the operator's criteria go here.

## 5. Open questions

- **Verifier accuracy on our domain.** No measured recall for number and date errors; HaluEval,
  TRUE, AlignScore and RAGAS not reached (S-20 recommends a seeded test set of our own).
- **Provider or deployer** — the research says very likely provider (§2.7.2); a lawyer should
  confirm, with the operator's country known.
- **Which audio watermark** satisfies the Code, and does it survive Spotify's and YouTube's
  re-encoding? (S-143, S-144) Not researched; needs a test and a lawyer.
- **Is a TTS-read script "text" under 50(4), or a deep fake**, and does the operator's review meet
  the bar? (S-140, S-142) Needs a lawyer.
- **Mid-episode disclosure** in the final Code: unconfirmed (S-144); the Code and the adopted
  Guidelines PDFs were not readable.
- **The operator's country** decides the GDPR journalism exemption and national media and
  copyright law (S-166) — asked, not yet answered.
- **YouTube.** "Cannot contain advertisements" (S-228); the Data API quota and verification rules
  conflict between doc versions (S-230); RSS ingestion has no AI flag (S-228).
- **Transistor**: does a show keep its episodes when private becomes public? No AI policy found
  (S-218, S-219).
- **Model IDs and prices** for both writer and checker change monthly; recheck at build (S-193,
  S-200, S-201).
- **Kokoro on long scripts.** Drift and prosody at section boundaries over 750–1,400 words: needs a
  local test (S-34, S-72).
- **Categories.** Does IPTC cover AI and cybersecurity finely enough, or do we need our own map?
  (S-31)
- **Podcast Index "low-effort AI" criteria**, and whether other directories use that list (S-66).
- **Audience.** No retention data for single-narrator AI news (S-70).
- **Still unreachable:** Reddit (fetch refused, search API 400), EUR-Lex (empty pages; mirrors
  used), S-2 (not supplied).

## 6. Red flags and unread sources

**Red flags.**

- Phase 1 (reports A–D): none.
- **RunPod serverless pricing page (S-192):** the fetch tool reported embedded instructions aimed
  at AI agents. The worker did not see the exact text and followed none of it. S-192 is used for
  prices only.
- **Possible astroturfing (S-85, S-86):** new-looking accounts with similar names posted generic
  praise within minutes [inference]; that launch feedback is not relied on.
- **Search summaries that did not hold up** when the page was read: an aggregator's "Apple
  requires prominent disclosure" (S-236 is used instead), "35.4% of new podcast feeds are AI", and
  "YouTube terminated 16 channels"; none is used.
- **Unofficial mirror:** BBC guidance surfaced on bbcbreakingnews.pages.dev; not used.

**Process note.** One research worker ran a single read-only `grep` over a page it had saved
locally, against the instruction to use no shell. Nothing was written or run beyond that.

**Unread or partly read.**

- Could not read: S-30 (PMC CAPTCHA), S-62 (EUR-Lex empty), the BBC February 2025 report,
  cnet.com, Hollywood Reporter (licensing gate, not used), qz.com and TheWrap (HTTP 403),
  White & Case (HTTP 403), S-16 HyperFeeder (HTTP 404), Reddit (refused).
- Secondary only: S-25, S-28, S-41, S-59, S-63; the Omnibus adoption facts in S-57; the Lin et al.
  details in S-30.
- Partial: S-19–S-23 and S-32 (abstracts), S-29, S-51 (paywall), S-80 (first page), S-81 (README).
- Gap reports (E–H): Reddit and Lobsters (blocked); the Commission's adopted Art. 50 Guidelines
  PDF (unparseable binary, quoted only through S-139–S-142) and the final Code PDF; recitals
  135–137 (HTTP 429); Bird & Bird (HTTP 402) and Taylor Wessing (HTTP 403); the Irish Statute Book
  and RTÉ (HTTP 403); the Dutch official text and a TechReg paper (timeout); BBC and AP primary
  pages (blocked); Légifrance, CNIL's press recommendation and the full Hurbain, Satamedia and
  Buivids judgments (not attempted). Legal texts from mirrors are quoted in fragments and need
  checking against the Official Journal.
- Content cautions: S-103 is a vendor post drafted with AI; S-71 is AI-written and self-reported; S-65's author runs a competing company;
  the AI-slop percentages in S-66 and S-67 come from a classifier and swing by window; S-8 mislabels
  Higgs's license.
