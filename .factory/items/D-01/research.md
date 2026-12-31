# D-01 research — fully automated daily AI news podcast

Date: 2026-12-26; gaps covered 2026-12-27 (§2.7 from reports E–H, §2.8 from reports I–M, in
`survey/`); phase 2 deep read 2026-12-27 (§3–§4, from reports N–P). Phases 1 and 2 are written.

**Conventions.** Every claim cites a source id from `sources.yaml` or an operator answer as
`(operator, <date>)`. **[inference]** marks our own reasoning, built only on those. "Read" means
read through a fetch tool that returns a summary with short quotes, not raw pages; quotes should
be checked against the page before anyone relies on them outside this discovery. A source marked
*secondary* in `sources.yaml` is known only from search summaries and is labelled so where used.
All worker reports (A–P) are kept verbatim in `survey/`.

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
4. **Kokoro-82M is a baseline, not the answer.** Apache-2.0 and CPU-capable (S-33, S-34, S-35),
   but unreleased since January 2025 with 196 open issues (S-254, S-256). The operator asked for a
   better model (operator, 2026-12-27). The commercially licensed shortlist: Gradium Phonon 31M
   (Apache-2.0, CPU at 11.6x real time, 15 British presets, arena Elo 1105 vs Kokoro's 1060, but
   no pronunciation control) and inclusionAI Ming-3.0-tts (MIT, Elo 1175, GPU only, one British
   preset) (S-243, S-247, S-248, S-249, S-252). Most higher-ranked models fail the licence test,
   and Chatterbox is retired (S-253, S-257, S-258). No candidate has been heard yet.
   **Phase 2:** the operator chose to try ElevenLabs first (operator, 2026-12-27): default British
   voices only, Creator plan likely ($22), SynthID watermark built in, C2PA unconfirmed (S-4,
   S-400, S-404, S-405). Google Chirp 3 HD (free at our volume) and Kokoro become fallbacks; the
   OpenAI fallback in S-1 shuts down on 6 Jan 2027 (S-6, S-403).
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
   in audio and metadata (S-18, S-236). **Confirmed from the primary texts (§2.8.3):** a UK
   operator is in scope when output is used in the EU (S-321 Art. 2(1)(c); S-325 paras 10, 13);
   the review exemption covers text only, so the audio still needs two marking layers and a
   spoken disclaimer at the start (S-325 paras 133–138; S-326 Measures 1.1, 1.2.3). Claude's own
   text watermark marks the script, not the audio (S-331, S-333).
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
   defence that won Walters (S-184, S-186) [inference]. The operator is in the UK (operator,
   2026-12-27): the UK GDPR journalism exemption is not limited to professionals and rewards a
   documented decision process (S-279), the Defamation Act 2013 s.4 public-interest defence
   weighs verification (S-287, S-288), and "the AI said it" is no defence (S-298).
10. **TLDR AI arrives without email; Reddit cannot be a source.** TLDR publishes each issue at
   `tldr.tech/ai/YYYY-MM-DD` with an RSS feed, and its robots.txt allows both (S-374, S-375,
   S-376, S-377). Reddit is refused by Anthropic's tools under robots.txt, and Reddit closed RSS,
   anonymous JSON and new API sign-ups in late 2026 (S-363, S-366, S-367, S-368).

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
- Start on an ElevenLabs default voice (operator, 2026-12-27), with Chirp 3 HD and Kokoro as
  fallbacks behind the interface S-1 §4.5 describes (S-6, S-34, S-35); keep the raw ElevenLabs
  file so its marks survive our processing (S-394, S-405).
- Host tests on GitHub, unlisted and never submitted; produce on Transistor, whose feed is
  submitted once to Spotify, Apple and YouTube, since Spotify has no upload API (S-9, S-421,
  S-432).
- Run on GitHub Actions with the S-1 §5 safeguards; in a private repo the daily review gate is a
  pull request the operator merges or a manual publish job (S-15, S-450).
- Speak the AI disclosure at the start of every episode, and claim human review only while it
  really happens (S-53, S-55, S-142).
- Keep the show audio-first on RSS; treat Spotify video and YouTube monetization as later
  decisions (S-47, S-43, S-225, S-232). Hold public distribution while the operator reviews
  (operator, 2026-12-27); a news backlog adds little at launch (S-241).
- Reword facts, attribute and link sources, honour machine-readable opt-outs and paywalls
  (S-149, S-152, S-155).
- Build a law check into the plan — decided (operator, 2026-12-27): a skill or agent that checks
  every script and episode against the UK and EU laws of §2.7–§2.8, and watches those laws and
  their guidance for changes. It flags; the operator and, where needed, a lawyer decide
  [inference].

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
| Kokoro-82M as the voice (operator 2026-12-26) | Reopened; Phonon 31M and Ming-3.0-tts shortlisted, Kokoro the baseline | operator 2026-12-27; S-243, S-247, S-252 |
| Sources: a configured list (§4.1) | First source TLDR AI, read from its RSS feed and web issues, linking to originals | operator 2026-12-27; S-374, S-376 |
| No marking beyond disclosure (§9) | AudioSeal watermark + signed C2PA manifest on the audio; Claude's text watermark on the script | S-326, S-331, S-335, S-348 |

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

### 2.8 Second gap round (2026-12-27)

The operator's follow-ups: a better voice, UK law, deeper EU texts, marking, Reddit and the TLDR
intake (operator, 2026-12-27). Five workers (`survey/survey-I` to `-M`); sources S-243–S-390.

#### 2.8.1 Voice (S-243–S-274)

- **Leaderboard** (Artificial Analysis open weights, read today): Fish Drama 3 leads, but most
  models above the shortlist fail the licence test (S-243). TTS Arena V2 showed no rankings
  (S-245).
- **Gradium Phonon 31M** — Apache-2.0 weights, tokenizer and voices; 11.6x real time on one CPU
  core; 15 British presets; Elo 1105; released 2026-10-20. Reads raw text with no phoneme
  conversion or dictionary, splits into sentences; other sizes are CC BY-NC; whether the presets
  derive from real people is not stated (S-247, S-248, S-249, S-251).
- **inclusionAI Ming-3.0-tts 0.5B** — MIT, Elo 1175, best-ranked commercially usable model found,
  claims top pronunciation robustness; GPU only, young repository, one British preset
  (UK_George) (S-252).
- **Kokoro-82M** — Elo 1060; British voices graded B- to D by its author; no release since
  v1.0 (S-254, S-255, S-256).
- **Out:** Chatterbox retired Aug 2026 (S-253); Voxtral CC BY-NC (S-257); Higgs TTS 3 research
  licence (S-258); Magpie US voices only, 20 s a call (S-259, S-260); Qwen3-TTS and VoxCPM2 GPU and
  no British presets (S-261, S-262); NeuTTS 30 s a call (S-265); Dia2 2-minute cap (S-266);
  Orpheus stale (S-267); Piper's maintained fork is GPL (S-268). Pocket TTS and Kitten 2 Mini
  not assessed for British voices (S-263, S-264).
- **GPU cost for Ming** (not RunPod): Modal L4 $0.000206/s, HF Endpoint L4 $0.70–0.80/h,
  Replicate T4 $0.81/h (S-272, S-273, S-274): roughly 3–6 cents an episode [inference, no
  measured speed].
- None of the three watermarks its output (S-247, S-252, S-254).

#### 2.8.2 UK law (S-275–S-320)

Statute quotes are fragments through a summarising fetch tool; check legislation.gov.uk.

- **Named people.** Legitimate interests is "likely to be the most appropriate basis" for
  journalism (S-280). The special-purposes exemption (DPA 2018 Sch 2 Pt 5 para 26) needs a
  reasonable belief that publication is in the public interest and regard to the Editors' Code,
  Ofcom code or BBC guidelines (S-275, S-279). Journalism "is not limited to professional
  journalists"; keep a clear decision process and a record (S-279). Correct what was wrong when
  published; archives carry a strong public interest (S-282, S-283). The Data (Use and Access) Act
  2025 changed only cross-references in para 26; the journalism code is under review (S-275,
  S-278). A complaints route for controllers since June 2026 is from search snippets only.
- **Defamation.** Serious harm (S-284); truth, honest opinion, public interest (S-285, S-286,
  S-287); s.4 weighs "all the circumstances", with verification and right of reply still relevant
  after Economou (S-288). s.5 covers only others' posts (S-289). One-year limit and single
  publication rule (S-290, S-291); Scotland similar (S-294, S-295, S-296). No UK AI-defamation
  judgment; the UK Jurisdiction Taskforce treats AI output as words the user adopts (S-297,
  S-298).
- **Copyright.** s.30(2) fair dealing for reporting current events, any work but photographs,
  with sufficient acknowledgement (S-299, S-300); s.29A TDM is non-commercial only (S-302);
  headlines and extracts can be protected (S-303, NLA v Meltwater). The March 2026 report
  announced no TDM legislation (S-304, S-305).
- **AI labelling in the UK.** No statutory duty (S-306). The Online Safety Act does not reach a
  publisher's own content [inference from S-307, S-308]; Ofcom's on-demand regime covers moving or
  still images or legible text, so audio-only is likely out and the YouTube still-image version
  is a grey area (S-309, S-310).
- **EU reach.** AI Act Art. 2(1)(c) covers non-EU providers and deployers whose output is used in
  the Union (S-311, S-312); deployers need no EU representative. EU GDPR needs offering or
  monitoring (S-318); plain publishing is likely out, analytics or an email list could change
  that [inference] (S-319).

#### 2.8.3 EU primary texts (S-321–S-330)

EUR-Lex still returned empty pages on every route; the Publications Office archive served the
official OJ PDFs (`publications.europa.eu/resource/celex/<CELEX>`, then
`.../cellar/<id>.0006.01/DOC_1`), read in full or in part (S-321–S-324). Both Commission PDFs were
read this time (S-325, S-326).

- **Guidelines, C(2026) 7702 final, 5.11.2026** (S-325; the July C(2026) 5054 version is no longer
  served). Third-country providers and deployers are in scope where output is used in the EU,
  including by posting on the globally accessible internet (paras 10, 13). Modifying a system and
  running it under your own name makes you its provider; one entity can be provider and deployer
  (para 15). Open-source systems under Art. 50 must comply (paras 23–24). Reliance on upstream
  marking is allowed, responsibility stays (para 74). The 50(4) exemption is for text only;
  fact-checking is the minimum; automated review and cursory approval fail; the responsible
  person is published (paras 133–138). A voice clone of a newspaper podcast's presenters is a deep
  fake; a synthetic narrator with no deception as to identity is not (p. 36, para 113(iii)).
- **Code of Practice, 10 June 2026** (S-326). Two machine-readable layers: signed, time-stamped
  metadata (1.1.1) and an imperceptible watermark (1.1.2); fingerprinting or logging alone is "not
  considered sufficient"; a public detection solution (2.1); robustness to common alterations
  (3.3). Audio-only: a short audible plain-language disclaimer at the beginning, reminders in
  long-form content "where appropriate" and at least after interruptions (1.1, 1.2.3).
- **Digital Omnibus** (S-322): replaces 50(7) only; adds Art. 111(4) (pre-August systems had until
  2 Dec 2026); Art. 99(4)(g) keeps the EUR 15m / 3% cap, with "whichever is lower" for SMEs and
  small mid-caps.
- The Service Desk mirror matched the OJ text in the parts compared (S-330).

#### 2.8.4 Marking (S-331–S-362)

- **Claude's text watermark** exists: announced 14 Aug 2026, SynthID-style word-choice marking,
  automatic, no hidden characters; may be absent on some older models with non-default sampling;
  detection is a private preview; C2PA only on images Claude generates (S-331, S-332, S-333;
  the docs page confirmed through Anthropic's documentation search, 2026-12-27). Text watermarks
  degrade under paraphrase (S-334). It does not mark the audio [inference].
- **Audio watermarks:** AudioSeal (MIT incl. weights, public detector, survives MP3 and
  resampling, weak to speed change) (S-335, S-336, S-337); Timbre most robust but GPL (S-344);
  SilentCipher weights licence unstated (S-342); WavMark fails MP3 (S-343); Perth vendor-only
  evidence (S-340); AlignMark unbenchmarked (S-345). No scheme survives all distortions (S-337,
  S-339); no Spotify or YouTube transcoding study found.
- **Metadata:** c2pa-rs supports MP3 (ID3), WAV, M4A, FLAC; c2patool 0.29.1 (S-346, S-347,
  S-348); YouTube can label from C2PA (S-350); Apple 1.11 (S-351); `podcast:txt ai-content`
  (S-352).
- A stack to test [inference]: default sampling for the Claude watermark; spoken disclaimer;
  AudioSeal; MP3 at 128 kbps or more; signed C2PA with `trainedAlgorithmicMedia`; feed tag and
  description line; re-download each platform's copy daily and run the detectors.

#### 2.8.5 Reddit and the TLDR intake (S-363–S-390)

- **Reddit.** All four attempts were refused on Anthropic's side; Anthropic's tools honour
  robots.txt (S-363, S-364, S-365). Reddit's robots.txt has blocked crawlers without an agreement
  since 2024; it licenses data to Google and OpenAI (S-371, S-372); Reddit v Anthropic was remanded
  to state court and survived a dismissal bid in Sept 2026 (S-369, S-370). In late 2026 RSS
  returns Not Found, anonymous JSON is blocked, old.reddit needs a login, new API sign-ups closed
  31 Oct and the public API ends March 2027 (S-366, S-367, S-368). Operator tests: `survey-M`
  §A4.
- **TLDR AI.** Archive and dated issue pages, RSS at `tldr.tech/api/rss/ai` (one item per issue,
  no body), robots.txt allows both (S-374–S-377). The terms are silent on automated access and
  reuse (S-378): use TLDR as a list of links and summarise the originals. The RSS title and the
  operator's sample disagree on "Grok 1.8" vs "4.8", a reminder to check originals.
- **Email fallback.** Gmail API, Cloudflare Email Workers (trust the first Authentication-Results
  header), SES, Postmark, SendGrid Inbound Parse (S-381–S-389); treat newsletter text as untrusted
  per OWASP LLM01 (S-390).

### 2.9 The operator's own voice (2026-12-30)

The operator asked to investigate cloning their own voice with ElevenLabs (operator, 2026-12-30);
report `survey/survey-Q-own-voice.md`, sources S-470–S-499.

- **Plan and cost.** Professional Voice Cloning (PVC) needs Creator ($22 a month) and gives one
  slot; Instant Voice Cloning is on Starter (S-470, S-471, S-472). A cloned voice costs the same
  per character as a default voice (S-473). Paid plans include API use (S-474); the pricing
  page's "API use needs Pro or above" sits in the image and video FAQ (S-472) — P1 settles it.
- **Making it.** ElevenLabs gives conflicting amounts of audio: about 20 minutes for v4, at least
  an hour, or 30–180 minutes (S-470). Recordings: MP3 at 192 kbps, -23 to -18 LUFS, one speaker,
  one style. A voice captcha checks that the voice is the account holder's; training takes
  3–24 hours; the clone works on v4, Multilingual v2 and Flash (S-470).
- **Ownership.** The clone cannot be exported, and is unusable below Creator (S-470). Audio made
  on a paid plan keeps its commercial licence after the plan ends (S-479). ElevenLabs gets a
  perpetual licence to the recordings to run and improve its services, says it will not sell the
  voice on its own, and offers a training opt-out that does not undo earlier use (S-475 §4(d),
  §4(i)). Voice data is kept up to 3 years after the last interaction (S-477). Sharing to the
  Voice Library is opt-in (S-478): never share it.
- **Law.** A realistic clone of a real person fits the AI Act's "deep fake" definition
  (S-482 Art. 3(60)), and nothing exempts a clone made with consent or of oneself (S-481,
  S-483) [inference]. So Art. 50(4) disclosure applies at first exposure, and for audio-only
  content the Code expects a spoken disclaimer at the start (S-481 Art. 50(5); S-487, secondary
  reading of the Code). The show already plans that line (§2.8.3). Apple 1.11 names
  "AI-synthesized replicas of real individuals" (S-491). YouTube calls cloning one's own voice
  for voice-overs a minor edit needing no label (S-494); Spotify's rules target impersonating
  others (S-492, S-493). Under UK GDPR, a voice is special-category data only when processed to
  identify someone — ElevenLabs' verification, not the speech itself (S-489, S-490)
  [inference; the ICO pages were unreadable].
- **Risk.** A BBC reporter passed Santander and Halifax voice ID with a clone of her own voice
  (S-499, search summary). Mitigations: turn off bank voice ID, ElevenLabs 2FA (S-480), never
  share the voice, keep raw recordings offline and out of the public repo, keep the API key in
  Actions secrets only (S-497, S-498) [inference].
- **Correction.** survey-N (§3.3, S-5) read the operator's rule as "clone no one, the operator
  included"; S-1 §2 and the operator allow the operator's own voice (operator, 2026-12-30).

### 2.10 Phase 3 follow-up (2026-12-31)

At the end of phase 3 the operator answered the open questions and asked for four more
looks (operator, 2026-12-31); report `survey/survey-R-followup.md`, sources S-500–S-528.

- **Google voice first.** The operator asked to try Google's model before the ElevenLabs API
  key (operator, 2026-12-31). Chirp 3 HD is $30 per 1M characters with 1M free a month (S-6), so
  about 210,000 characters a month costs $0 [inference]; it needs Google Cloud credentials,
  not a plain key (S-502). Gemini TTS takes a plain AI Studio key (S-501) and costs per token:
  an 8-minute episode is 12,000 audio tokens (S-6), so about $0.11 on 3.8 Flash TTS in 2026 and
  $0.22 from 1 Jan 2027, or $0.07 / $0.15 on 3.8 Flash-Lite TTS [inference, arithmetic in the
  report]. Gemini TTS takes at most 4,000 bytes of text and about 655 s of audio a request, so an
  episode is two or three requests joined (S-503) [inference]. en-GB is Preview (S-503). Use
  the paid tier only: the unpaid tier's content trains Google's models and is read by people
  (S-504). No page mentions a watermark or C2PA for Google's output, so we mark it ourselves,
  as we must for ElevenLabs after mastering (P2).
- **Who signs the episode.** Legally the operator, as the person publishing the show
  (operator, 2026-12-31). Technically, a certificate that validators trust is issued only to a
  product that passed the C2PA conformance programme (S-505, S-506); SSL.com's free Level 1
  certificate needs a conformance record ID, the paid one is $500 (S-508). The trusted CAs are
  DigiCert, SSL.com, Tauth Labs and Trufo (S-507). A self-signed certificate still gives a
  machine-readable manifest, but validators decide whether to trust its chain (S-510)
  [inference: it will show as untrusted]. CAWG adds an optional identity for a person (S-509).
  Whether c2patool signs MP3 and keeps the ElevenLabs manifest as an ingredient is unverified
  (S-511 unread): a spike.
- **Cloudflare.** Bot Fight Mode cannot be skipped by any rule on the Free plan (S-513, S-514);
  Browser Integrity Check can be turned off per path by a Configuration Rule (S-515, S-516).
  The Security Events log names the feature that fired (S-513). The github.io address
  redirects to the Cloudflare domain (checked 2026-12-31), because the user site's domain
  covers every project site (S-519). Ways out, smallest first [inference]: (a) give the feed
  repo its own subdomain, such as `podcast.agranado.com`, as a DNS-only CNAME to
  `agranado2k.github.io` (S-517, S-519, S-520), leaving the main site's protection as it is;
  (b) if Browser Integrity Check fired, a Configuration Rule turning it off for the feed's path;
  (c) turn Bot Fight Mode off for the whole zone. Production moves the feed to Transistor
  anyway (§3.5), so this is for the test period.
- **Checker: OpenAI or Google.** No neutral benchmark measures checking a script against
  supplied sources. Vectara's summarisation leaderboard has OpenAI and Google models at
  3–12% (S-523); Google runs FACTS (S-522); AA-Omniscience measures recall, not grounding
  (S-524). OpenAI's strict schema constrains the output (S-526); Gemini follows a subset and
  asks the app to validate (S-527). OpenAI's API does not train on our data by default
  (S-528); Gemini only on the paid tier (S-504). A run costs $0.24 on gpt-6.2-sol and $0.09–0.18
  on gemini-3.8-flash (S-525, S-500). If Google voices the show, an OpenAI checker keeps three
  companies apart: Anthropic writes, OpenAI checks, Google speaks [inference]. P9 decides it on
  our own seeded claims.

## 3. The operator's sources

*Phase 2, read 2026-12-27.* S-1 read again in full; S-2 not supplied; S-3 to S-18 read by three
workers (reports `survey/survey-N-models-voice.md`, `-O-hosting.md`, `-P-ops-prior-art.md`),
with one-hop and extra-question pages added as S-391–S-469. Reads are fetch-tool digests, not
raw pages (see Conventions). Each section: claims, what we reuse, where it meets §2, what it
leaves out.

### 3.1 S-1 — the build spec

- **Claims.** A Python 3.12 CLI pipeline with per-stage checkpoints in `runs/<date>/`, SQLite
  state, idempotent publish, config files for show and sources, secrets from the environment
  (S-1 §3, §6). Two gates: a sentence-level fact-check with a repair/drop loop (§4.4) and audio
  QA with duration, silence, loudness and a Whisper WER ≤ 10% check (§4.7). Fail safe: fewer
  than 3 qualifying stories means no episode (§4.2). Compliance list: Apple 1.11/1.12, Spotify
  impersonation, YouTube synthetic label, Art. 50, `podcast:txt`, copyright, music licences,
  defamation framing, corrections (§9).
- **Reuse.** Almost all of it: the stage list, checkpoint-and-resume, the script JSON with
  `source_ids` per sentence, the source rule (a primary source or 2 independent outlets), the
  risk filter, the word-count loop, the publisher and TTS interfaces, the test list (§10).
- **Against §2 and the operator's later answers** — what phase 2 found out of date:
  - "No human in the loop" (§1, §2) is superseded: the operator reviews daily (operator,
    2026-12-27). The review must gate publishing (§3.6 below).
  - The model IDs `claude-sonnet-5-5` / `claude-opus-5-5` (§4.3, §4.4) are now one generation
    old: current are `claude-sonnet-5-6` and `claude-opus-5-6` (S-3, S-391). The fact-check
    default is the same provider; the operator has decided on another provider (operator,
    2026-12-27).
  - `eleven_v3` (§4.5) has a 5,000-character limit and no request stitching; `eleven_v4` or
    Multilingual v2 fit better (S-392, S-395).
  - The OpenAI TTS fallback (§4.5) shuts down on 6 Jan 2027 (S-403).
  - The Gemini 2.5 Flash TTS price in §4.5 still matches S-6; the newer Gemini 3.8 Flash TTS
    doubles in price on 1 Jan 2027 (S-6).
  - "Private repository" with GitHub Actions (§5) rules out environment approval gates and, on
    the Free plan, environment secrets (S-450).
  - The music bed and stings (§4.6) need licensed assets; none are chosen yet.
  - Reddit and the S-1 §4.1 starter list are replaced by the operator's trusted list, starting
    with TLDR AI (operator, 2026-12-27).
- **Leaves out.** The marking layers Art. 50(2) needs (§2.8.4); UK law (§2.8.2); the operator's
  review step; a law check (operator, 2026-12-27); how the test feed stays private.

### 3.2 S-3 — Claude pricing and models

- **Claims.** IDs `claude-opus-5-6` ($4 / $20 per MTok), `claude-sonnet-5-6` ($2 / $10),
  `claude-haiku-5-5` ($0.10 / $0.50 up to 100k tokens), `claude-fable-5-2` ($8 / $40); all 1M
  context; pinned snapshots; Opus 5.6 is the recommended start; Batch API 50% off; 1-hour cache
  at most (S-3, S-391).
- **Reuse.** The writer on Opus 5.6 costs about $0.32 a day, about $10 a month, at 45k tokens in
  and 7k out [inference, survey-N]. Keep the model ID in config (S-1 §4.3).
- **Leaves out.** The checker's price at the other provider.

### 3.3 S-4 and S-5 — ElevenLabs pricing and cloning

- **Claims.** $0.08 per 1,000 characters on v4, v3 and Multilingual v2; $0.04 on Flash (S-4).
  Two ElevenLabs pages disagree on what a plan includes: Creator has 275k characters on S-4 and
  121k credits on S-393. Free is non-commercial only; paid plans may be used commercially
  (S-399 §1(c)). Cloning is limited to your own voice (S-5).
- **Reuse.** Creator ($22) is the likely plan and is also the minimum for 192 kbps MP3 (S-396)
  [inference]. Default voices only: Voice Library voices can be withdrawn by their owners
  (S-400). British defaults Alice and Daniel are tagged "news" (S-404, search summary).
- **ElevenLabs beyond the pages.** It watermarks with SynthID and says it adds C2PA credentials;
  the rollout to all paid tiers was planned through July 2026 and is unconfirmed (S-405, S-406,
  search summaries). Its policy requires AI disclosure where law requires it and bans removing
  provenance signals to disguise AI origin (S-394 §10). Data is stored in the US; zero retention
  and EU residency are Enterprise-only (S-401, S-408). `previous_request_ids` chains up to 3
  requests under 30 minutes old (S-395).
- **Against §2.** This reverses the open-source start (operator, 2026-12-27): the §2.2 open
  models remain fallbacks. ElevenLabs carries the provider's 50(2) marking for us, which §2.8.4
  had put on us [inference]; our ffmpeg step may strip the C2PA part (survey-N) [inference].
- **Leaves out.** Which quota is real; whether C2PA reaches every plan; the voice pages (403).

### 3.4 S-6, S-7, S-8 — other voices

- **Claims.** Google Chirp 3 HD: $30 per 1M characters, 1M free a month (S-6). OpenAI
  `gpt-4o-mini-tts` is deprecated and shuts down 6 Jan 2027 (S-7, S-403). Modal's 2025 list:
  Higgs, Kokoro, Dia, Chatterbox, Orpheus, Sesame (S-8).
- **Reuse.** Chirp 3 HD is a free second voice at our volume, from a vendor other than the
  writer [inference, survey-N]. Kokoro stays the zero-cost CPU fallback (S-8, §2.8.1).
- **Leaves out.** Google's licence and marking terms; anything after August 2025 (S-8).

### 3.5 S-9, S-10 — Transistor

- **Claims.** Upload: `authorize_upload`, PUT, `POST /v1/episodes` (draft), `PATCH …/publish`
  with `draft`, `scheduled` or `published`; 10 requests per 10 s; webhooks; private shows with
  subscribers (S-9). Starter $19 a month, 40k downloads, unlimited shows, API included, no
  shut-off on overage (S-10). A 301 out is a setting (S-430).
- **Reuse.** A draft per episode fits the daily review: CI uploads a draft, the operator approves,
  a second job publishes [inference, survey-O]. A second, private show can stage
  production-like tests on the same plan (S-9, S-10).
- **Leaves out.** Transcript fields; idempotency on create (search first); AI policy.

### 3.6 S-11, S-12, S-13, S-18 — directories

- **Claims.** Spotify takes an external host's RSS feed and has **no** upload or publish API, and
  none is planned (S-11, S-421). YouTube turns RSS episodes into static-image videos, bans ads,
  and cannot change audio once published (S-12). A host move needs a 301 or
  `itunes:new-feed-url` (S-13, search summary; S-432). Apple 1.11: disclose synthetic voices
  "prominently … in the content and metadata for each episode and show"; 1.12: no AI-fabricated
  news; 2.2: no defamation (S-18).
- **Reuse.** One disclosure check — spoken line, episode description, show description — serves
  Apple 1.11 and Art. 50 together, inside the law check (S-18, operator 2026-12-27)
  [inference]. Plain-text descriptions suit YouTube (S-12). A corrections policy that replaces
  the enclosure under the same GUID suits Apple 1.9 and YouTube's fixed audio [inference].
- **Against §2.** "The Spotify API" (operator, 2026-12-27) can only mean submitting the RSS feed
  once (S-421). Spotify has no AI-labelling rule; it bans cloning a creator's voice (S-426).
- **Leaves out.** YouTube's synthetic-content label for RSS uploads (not read); the YouTube
  country list.

### 3.7 GitHub as the test host (operator's choice, 2026-12-27)

- **Claims.** Pages: 1 GB site, 100 GB a month soft bandwidth, not for running a business, public
  repos only on Free (S-410, S-411). Releases: files under 2 GiB, no total-size or bandwidth cap
  (S-414); downloads redirect to a signed URL typed `application/octet-stream` (S-419, search
  summary). LFS: 10 GiB of bandwidth on Free (S-416). Pages cannot send a 301, which a feed move
  needs (S-432) [inference].
- **Reuse.** A test feed on Pages or Releases, unlisted: never submitted to a directory,
  `itunes:block`, an unguessable path, subscribed by URL on the operator's phone [inference,
  survey-O]. Start production on Transistor under a new feed URL with stable GUIDs.
- **Leaves out.** Whether release URLs work as enclosures (type, byte ranges): a `/prototype`
  curl spike decides it. At about 0.4 GB a month, Pages is full in 2–3 months (S-410)
  [inference].

### 3.8 S-14 — loudness

- **Claims.** -16 LUFS ±1 dB, true peak at most -1 dBFS (S-14, S-435); Spotify's ad spec caps true
  peak at -2 dBTP (S-466, search summary).
- **Reuse.** Two-pass `loudnorm` with explicit `I=-16:TP=-2:LRA=11`, `linear=true`, and `-ar`
  set, since the defaults are -24 and dynamic mode upsamples (S-436). Normalise the whole episode
  after concatenation, not per chunk [inference, survey-P].

### 3.9 S-15 — GitHub Actions cron, and running the pipeline on Actions

- **Claims.** Scheduled runs can be delayed or dropped, run only from the default branch, and
  auto-disable after 60 days only in public repos (S-15, S-439, S-440). One daily cron ran 8–14.5
  hours late on a new public repo (S-460). ffmpeg is not on `ubuntu-latest` (S-445). Free plan:
  $12 a month of compute, about 2,000 Linux minutes (S-441, S-442). Environment approvals and
  wait timers are public-repo only; on Free, so are environment secrets (S-450).
- **Reuse.** S-1 §5 already has the right shape: an odd cron minute, `workflow_dispatch`, a
  concurrency group, a watchdog and a heartbeat (healthchecks.io free plan; S-455, S-456). In a
  private repo the review gate becomes a pull request the operator merges, or a manual publish
  job (S-450, S-452) [inference].
- **Leaves out.** How long delays run for private repos.

### 3.10 S-16, S-17 — prior art

- **S-16 HyperFeeder** returned 404 everywhere on 2026-12-27 and is probably gone; the search
  summary describes a plugin per stage and resumable runs (S-465), which S-1 §3 already has.
- **S-17 n8n** sends a Telegram digest: TTS per line, then ffmpeg concat, with no fact-check, QA,
  loudness or RSS.
- **Closest live analogue:** dynamicdevices/audionews: an Actions cron at 05:00 UTC, Claude and
  ElevenLabs, MP3s in Git LFS, RSS on Pages; GPL-3.0, so read it, don't copy it (S-462). A private
  AI podcast write-up found Apple needed byte ranges and that reruns need idempotency (S-464).

### 3.11 What changed in our view

- **Voice** moves from open-source first to ElevenLabs first, with Chirp 3 HD and Kokoro as
  fallbacks; the OpenAI fallback is dropped (§3.3, §3.4).
- **Marking** gets easier: ElevenLabs supplies SynthID, and C2PA if confirmed; our job becomes
  keeping the marks and checking them, plus the spoken and written disclosure (§3.3).
- **Distribution** is RSS only. Transistor's API is the only scripted publish; Spotify is one
  feed submission (§3.5, §3.6).
- **The review gate** shapes the repo: private means a PR or manual job; public would allow an
  environment approval but exposes drafts (§3.9).
- **No source settles** whether GitHub URLs work as enclosures, or which ElevenLabs quota applies:
  both are quick tests.

## 4. Synthesis

*Phase 2; phase 3 adds the operator's criteria from their questions.*

### Choices against the criteria

Criteria: cost per month (30 episodes), how easy it is to undo, fit with the operator's
decisions, compliance, and time to the first slice. All figures are list prices from §3; ratings
are **[inference]**.

| Area | Option | Cost | Undo | Fits decisions | Compliance | First slice |
| --- | --- | --- | --- | --- | --- | --- |
| Writer | Claude Opus 5.6 | ~$10 (S-3) | easy (config) | yes | — | fast |
| Checker | another provider's model | not priced yet | easy | yes (operator) | supports Apple 1.12, defamation | fast |
| Voice | ElevenLabs Creator, default voice | $22 (S-4) | easy (interface) | yes (operator) | SynthID; C2PA unconfirmed (S-405) | fast |
| Voice | Google Chirp 3 HD | $0 at our volume (S-6) | easy | fallback | marking not checked | fast |
| Voice | Kokoro on CPU | $0 (S-8) | easy | fallback | we add all marking (§2.8.4) | medium |
| Test host | GitHub Pages or Releases, unlisted | $0 (S-410, S-414) | the URL can't move (no 301) | yes (operator) | `itunes:block`; public by URL | fast, after a spike |
| Production host | Transistor Starter | $19 (S-10) | easy (301 out, S-430) | yes (operator) | disclosure in descriptions | medium |
| Production host | Spotify for Creators | $0 | 301 out (S-423) | no API (S-421) | — | blocked for automation |
| Runner | GitHub Actions, private repo | within $12 credit (S-441) | easy | yes (operator) | gate = PR or manual job (S-450) | fast |
| Runner | GitHub Actions, public repo | $0 (S-441) | hard (drafts were public) | yes | env approval gate (S-450) | fast |

### Adopt, adapt, reject

- **Adopt:** S-1's stages, checkpoints, gates and tests (§3.1); Opus 5.6 as writer (S-3);
  ElevenLabs default voice (operator, 2026-12-27); Transistor's draft/publish API for production
  (S-9); two-pass loudnorm (S-436); watchdog and heartbeat (S-15, S-456).
- **Adapt:** the review gate to the repo's visibility (S-450); the test feed to stay unlisted and
  off the production URL (S-432); marking to ElevenLabs' own plus our check (S-394, S-405); the
  disclosure check to Apple 1.11 and Art. 50 in one rule, inside the law check (S-18).
- **Reject:** the OpenAI TTS fallback (S-403); Spotify for Creators as host (S-421); Git LFS for
  audio (S-416); Voice Library voices (S-400); ElevenLabs Studio's podcast endpoint, which
  rewrites the script with its own model (S-407) [inference].

### Prototype plan

Each piece still under investigation is proved by a throwaway `/prototype` spike (operator,
2026-12-30): code in the session scratchpad, never committed; the finding goes to
`docs/diary.md` and back here. Each question is falsifiable.

| # | Question (true/false) | Needs | Status |
| --- | --- | --- | --- |
| P1 | One ~8,000-character script on an ElevenLabs default British voice costs what the pricing pages say, measured by the account's character count before and after (S-4, S-393) | ElevenLabs MCP sign-in on Starter (operator, 2026-12-30); an API key for the API rate | half done: through the MCP connector every model costs 0.5 credits a character (a 50% launch discount), so the full script is 3,304.5 credits, quoted at $0.66; the account's character count did not move after 744 credits were charged; **measured** (2026-12-31): the API charged 2,644 credits for the 6,609-character script, 0.40 a character, about $0.40 on Starter; a daily show needs about 79k credits a month, so Creator (diary) |
| P2 | ElevenLabs output carries a C2PA manifest, and it survives our two-pass loudnorm (S-405, S-406) | two MCP clips | false: each MP3 carries a signed C2PA manifest (ID3 GEOB, 17 KB, `trainedAlgorithmicMedia`), and ffmpeg drops it on loudnorm and even on `-c copy`; we must sign the mastered episode ourselves (diary 2026-12-30) |
| P3 | Two-pass loudnorm lands the episode at -16 ±1 LUFS with true peak ≤ -2 dBTP (S-14, S-436) | ffmpeg, any voice output | **true** (2026-12-30): -16.4 LUFS; limiter + linear gives -3.7 dBTP (diary) |
| P4 | Kokoro voices a 1,300-word script on a 2-core CPU in well under the run budget, without truncation (S-34, S-94) | a scratch venv | **true, slow here**: 0.5× real time on 2 cores / 3.8 GB; no truncation (diary) |
| P5 | Local Whisper transcribes the episode with WER ≤ 10% against the script (S-1 §4.7) | P4 output | **true**: WER 2.9% before normalising numbers; no missing sentence (diary) |
| P6 | TLDR AI's RSS feed and issue page give the day's outbound article links without email (S-374, S-376) | network | **true**: RSS 200, 18 story links tagged `utm_source=tldrai` (diary) |
| P7 | A GitHub release asset or Pages file plays and seeks as an episode enclosure in podcast apps (S-414, S-419) | `agranado2k/ai-podcaster-feed-spike`, public, throwaway (operator, 2026-12-30) | server side true; phone playback waits for the operator; the account's Cloudflare domain challenges the feed (see diary 2026-12-30) |
| P8 | A GitHub Actions job installs ffmpeg and runs the audio steps; how late do scheduled runs start (S-15, S-460) | P7 repo | true for the job (67 s, ffmpeg via apt 33 s); hourly cron at :07 measuring the delay over the next days |
| P9 | A checker from another provider flags seeded false claims in a script (S-20, S-1 §10) | OpenAI and Google keys; run both on the same seeded set (§2.10) | **true** (2026-12-31): gpt-6.3-astra, gpt-6.2-sol, gpt-6-luna and gemini-3.8-flash each caught 11 of 11 planted errors; they differ in other flags (24, 23, 9, 1), many of them real overreach; the checker must be given the episode date; gemini-3.1-pro-preview and gemini-4-carbon also 11 of 11, with 5 and 6 (diary) |
| P10 | Transistor's API uploads a draft and publishes to a private show (S-9) | Transistor trial (operator) | later, production |
| P12 | Gemini TTS (3.8 Flash, en-GB) voices the practice script in two or three joined requests at about $0.11, and sounds right to the operator (§2.10) | a paid-tier AI Studio key (operator) | **true** (2026-12-31): one request, 6 min 32 s, $0.089 at paid rates ($0.177 from 2027); ran on the free tier by mistake; listening verdict pending (diary) |
| P13 | c2patool signs our mastered MP3 with a test certificate, keeps the voice's manifest as an ingredient, and reads back (§2.10) | c2patool from a pinned release, read before use | **true** (2026-12-31): signed with ElevenLabs' manifest as parent; Valid but untrusted with our own CA, as is ElevenLabs' own manifest against the official Trust List (diary) |
| P14 | A DNS-only `podcast.agranado.com` serves the spike feed to curl and to a podcast app with 200 (§2.10) | a Cloudflare DNS record and the repo's custom domain (operator) | **true** server side (2026-12-31): over HTTPS 200, ranged 206, no challenge, HTTP 301 to HTTPS; phone test pending (diary) |
| P15 | An AudioSeal watermark survives MP3 and a platform-style re-encode, with no false positive (S-335, S-337) | the spike venv | **true** (2026-12-31): 100% detection after MP3 128k, MP3 64k mono, AAC 96k; lost at 1.25× speed; control 0%; slow on this machine (diary) |
| P11 | A Professional Voice Clone of the operator's own voice sounds right on a real script (§2.9) | Creator plan, 20–60+ min of the operator's recordings, the captcha (operator) | research done; needs recordings |

### Operator's criteria

From the operator's answers so far; phase 3 adds more.

- Facts only from the operator's trusted sources, checked by a model from another provider
  (operator, 2026-12-26 and 2026-12-27).
- The operator reviews every script and audio daily until confident (operator, 2026-12-27).
- UK and EU law are followed, with a law check built in (operator, 2026-12-27).
- Low running cost, GitHub-first while testing (operator, 2026-12-27) [inference: inferred from
  the choice of GitHub hosting and Actions].
- **Google's voice is tried first**, before the ElevenLabs API (operator, 2026-12-31).
- **The operator is responsible for each episode**, and wants the digital signature and its
  certificate researched (operator, 2026-12-31).
- **The checker is OpenAI or Google**, whichever checks best (operator, 2026-12-31).
- **The test feed must reach podcast apps**: change Cloudflare's configuration or find another
  way (operator, 2026-12-31).
- **The law check never clears anything itself.** Anything that may go against the law is
  raised for human review (operator, 2026-12-31).
- **The review weeks have no end date yet** (operator, 2026-12-31).
- **What makes the show worth it:** instead of reading the newsletter, the listener hears it,
  then opens the newsletter or another source only for the stories they liked (operator,
  2026-12-31). So each story needs an easy way back to its source [inference: show notes with
  one link per story, and chapters].

## 5. Open questions

### Answered before phase 5 (2026-12-31)

The operator asked to answer the explainer's seven open questions before phase 5 (operator,
2026-12-31). Each answer says whether it is closed, or a proposal phase 5 confirms.

1. **The API price — closed.** A direct API call costs **0.40 credits a character** on
   Multilingual v2: 2,644 credits for the 6,609-character script, read from the response and the
   account counter (P1). Thirty such episodes need about 79,000 credits; an 8,000-character
   script, about 96,000. Both of the conflicting Creator figures cover that (121k credits or
   275k characters; S-4, S-393); Starter's 40,000 does not. Gemini 3.8 Flash TTS costs about
   $0.18 an episode from 1 Jan 2027 (P12), and the operator found both voices fine (operator,
   2026-12-31), so the voice is a price choice for phase 5.
2. **Who signs, with what, and which watermark — answered; the certificate tier is a choice.**
   The operator is responsible (operator, 2026-12-31). The pipeline signs the mastered MP3 with
   c2patool, keeping the voice's manifest as the parent ingredient (P13). A certificate on the
   official Trust List needs the C2PA conformance programme (S-505, S-506, S-508); until then a
   certificate of our own gives a valid but untrusted manifest, as ElevenLabs' own is today
   against that list (P13). The key lives in an Actions secret; the private CA key stays
   offline [inference, S-507, S-510]. Watermark: **AudioSeal** (MIT, S-335): embedded at 27.6 dB below the speech, it was found in 100% of 10-second chunks with the 16-bit message intact after MP3 128 kbps, MP3 64 kbps mono and AAC 96 kbps, lost after a 1.25× speed change in the file (as S-337 warned; app playback speed does not alter the file [inference]), and never found in the unwatermarked control (P15). It is slow on this 2-core, 3.8 GB machine (38 min to embed 8.3 min of audio, memory-bound); its time on an Actions runner is measured in the build [inference: a 4-core, 16 GB runner should be far faster].
3. **The checker — closed on evidence; the model is a choice.** Seven models from OpenAI and
   Google each caught 11 of 11 planted errors (P9). They differ in strictness: OpenAI's flag
   the writer's overstatements (23–24 extra flags on gpt-6.2-sol and gpt-6.3-astra, 9 on
   gpt-6-luna); Gemini's flag fewer (1–6). Price per run: $0.004 (gpt-6-luna) to $0.35
   (gpt-6.3-astra); gpt-6.2-sol $0.12. With Anthropic writing and Google possibly voicing,
   OpenAI keeps three companies apart [inference]. The checker must be given the episode date
   (P9).
4. **Cloudflare and the test feed — closed.** A DNS-only `podcast.agranado.com` CNAME to
   GitHub Pages serves the feed and seekable audio over HTTPS with no challenge, and leaves the
   main site's protection alone (P14). Production moves to Transistor (§3.5).
5. **The law check's split — the operator's rule; the list is a proposal.** The law check never
   clears anything: whatever may go against the law goes to the operator (operator,
   2026-12-31). Proposed split [inference, from §2.7.3, §2.8.2, §2.8.3]:
   - *Blocks publishing on its own* (mechanical, no judgement): a missing spoken AI notice or C2PA
     signature (Art. 50; P13); a source not on the allowlist or behind a paywall; a claim the
     checker left contradicted or unsupported.
   - *Flags to the operator* (the model finds, the operator decides): any named private
     individual; any allegation of wrongdoing, crime, health or other sensitive data about a
     named person (S-163, S-164, S-284–S-288); quoted wording longer than a sentence or without
     acknowledgement (S-299, S-300, S-303); a claim resting on one company's word without saying
     so; anything about children; a correction request or complaint.
   - *Goes to a lawyer* (the operator escalates): a threat of legal action; a story the operator
     wants to run despite a defamation or privacy flag; the journalism-exemption policy, the
     defamation protocol and insurance (§5, UK points).
   - *Change watch*: a scheduled job diffs the official pages behind these rules and raises any
     change to the operator.
6. **When the review ends — deferred by the operator.** No end date for now (operator,
   2026-12-31). What will inform it: zero errors in n reviewed episodes bounds the error rate
   below about 3/n, so 30 clean episodes show under 10% (S-221) [inference]; the daily PR records
   every change the operator makes, which is that count. Once review stops, the human-review
   exemption for the script's text ends (S-121, S-138, S-142), so the show's "reviewed by a
   human editor" line must change at the same time.
7. **The angle — the operator's answer.** "Instead of reading the newsletter, listen, then open
   the newsletter or any other source only for the stories you liked" (operator, 2026-12-31).
   So every story carries a chapter and a link in the show notes; with the operator's daily
   review, the trusted-source rule and the corrections line, that is what separates the show
   from mass-produced AI content (S-66, S-232) [inference].

- **Verifier accuracy on our domain.** No measured recall for number and date errors; HaluEval,
  TRUE, AlignScore and RAGAS not reached (S-20 recommends a seeded test set of our own).
- **Provider and deployer** — the Guidelines support both roles for a UK operator running an
  open-source voice under its own name (S-325 paras 10, 13, 15); a lawyer should confirm.
- **Does AudioSeal plus C2PA survive Spotify's, Apple's and YouTube's re-encoding?** No study
  found (S-337, S-339); needs a test on our own published files.
- **Does the operator's review meet the bar for the script** (fact-checking, published editor
  details)? The Guidelines set the test (S-325 paras 133–138); the audio is not covered either way.
- **Mid-episode reminders** for a 5–10 minute episode: the Code says "where appropriate" and after
  interruptions (S-326 Measure 1.2.3); with no ads, a start-only disclaimer may suffice
  [inference].
- **Phonon's preset voices**: do any derive from identifiable people? Ask Gradium in writing
  (S-249).
- **No voice has been heard.** A blind local bake-off of Phonon, Ming and Kokoro on one 1,300-word
  script (`survey-I`).
- **UK points for a lawyer:** a written journalism-exemption policy for an individual; a defamation
  protocol, and whether a second-LLM check counts as verification; Ofcom notification for the
  YouTube version; media liability insurance (`survey-J`).
- **TLDR's sending time** and sender domain (for the email fallback) are not published (S-376).
- **YouTube.** "Cannot contain advertisements" (S-228); the Data API quota and verification rules
  conflict between doc versions (S-230); RSS ingestion has no AI flag (S-228).
- **Transistor**: does a show keep its episodes when private becomes public? No AI policy found
  (S-218, S-219).
- **Model IDs and prices.** Claude rechecked in phase 2 (S-3, S-391); the checker's provider and
  price are not chosen yet (S-193, S-200, S-201).
- **ElevenLabs quota.** Creator includes 275k characters on one page and 121k credits on another
  (S-4, S-393); check on the account. The account reads Starter, 40,000 a month, no PVC slot
  (2026-12-30). C2PA is on Starter output and ffmpeg drops it (P2). The operator is
  responsible (operator, 2026-12-31); a trusted certificate needs the C2PA conformance programme
  (§2.10). Whether a one-person show can enter it, and whether a self-signed manifest is enough
  for Art. 50(2), are open; a lawyer point.
- **GitHub URLs as enclosures.** Release downloads redirect to an `octet-stream` signed URL; do
  podcast apps play and seek them? A `/prototype` curl spike (S-414, S-419, S-464).
- **Public or private repo.** Public gives free runners and an environment approval gate but
  shows drafts; private needs a PR or manual publish job as the gate (S-441, S-450).
- **YouTube's synthetic-content label** for RSS uploads: not read (S-1 §9, S-12).
- **Kokoro on long scripts.** Drift and prosody at section boundaries over 750–1,400 words: needs a
  local test (S-34, S-72).
- **Categories.** Does IPTC cover AI and cybersecurity finely enough, or do we need our own map?
  (S-31)
- **Podcast Index "low-effort AI" criteria**, and whether other directories use that list (S-66).
- **Audience.** No retention data for single-narrator AI news (S-70).
- **The law check's split.** Which checks a model can run on each script (named private people,
  attribution, disclosure line, reused wording) and which stay with the operator or a lawyer
  (public interest, defamation risk); and which official pages the change watch reads
  (legislation.gov.uk, ICO, the AI Office, the Publications Office) — to settle in phase 5.
- **Still unreachable:** Reddit (closed, §2.8.5), EUR-Lex HTML (the Publications Office archive
  serves the same OJ texts), the July 2026 Guidelines version, S-2 (not supplied).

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
- **Gradium blog (S-250):** a link labelled "Hey AI, look over here" pointing to `/llm-info`; not
  followed. Several Hugging Face model cards carry "paste this into your coding agent" blocks;
  ignored.
- **The Register** redirected bots to a pay-per-crawl gateway (`tollbit.theregister.com`); not
  followed.
- **RunPod is excluded** from all further research (operator, 2026-12-27).
- Reports I–M otherwise found no page addressing AI readers.
- **survey-R (2026-12-31):** five Cloudflare docs pages carry front matter addressed to AI
  agents pointing at a search endpoint; Google AI Studio pages open with an "AI Agent Context"
  block (agent setup prompt, MCP server). None followed. Unread: S-511 (c2patool usage, empty
  body), S-512 (DigiCert, empty), S-521 (FACTS leaderboard, title only).
- **ElevenLabs docs (phase 2, survey-N):** several pages open with a block addressed to AI readers,
  pointing to `llms.txt` and asking them to run `npx -y @elevenlabs/cli@latest feedback docs …`.
  Not followed; no command run. OpenAI's and n8n's pages point to `llms.txt`; not followed.
- **flaviocopes.com (S-464):** ends with a "starter prompt" addressed to coding agents to build the
  whole system. Not followed.
- **dev.to/morinaga (S-461)** says it is AI-assisted; weighed lower. The accepted answer in GitHub
  discussion #201738 (S-460) makes unsourced "trust score" claims; not relied on.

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
- Second round (I–M): ico.org.uk (403, a mirror used), Ofcom (403), BAILII and the Supreme Court
  (Serafin), the Economou PDF (binary), EDPB scope guidelines (404), AI Act recital 22 (429);
  Ming's Hugging Face card (401); TTS Arena V2 rankings (empty); the RAW-Bench PDF (binary);
  Reddit's own policy pages (refused or 403, so Reddit terms are from secondary sources); the
  unread pages of S-325 and S-326 listed in `survey-K`.
- Content cautions: S-103 is a vendor post drafted with AI; S-71 is AI-written and self-reported; S-65's author runs a competing company;
  the AI-slop percentages in S-66 and S-67 come from a classifier and swing by window; S-8 mislabels
  Higgs's license.
- Phase 2 (N–P): S-16 HyperFeeder (404 everywhere; probably deleted); S-13 SoundCloud (403,
  search summary); ElevenLabs default voices, SynthID blog and watermark help pages (403/404,
  search summaries); web.archive.org (refused); Spotify Web API docs, Spotify for Creators terms,
  YouTube's synthetic-content article and country list (not fetched).
