# Survey N — Models and voice (S-3 to S-8, ElevenLabs)

Research date: 2026-12-27. Tools: WebSearch and WebFetch only.

Note on reading: WebFetch returns a model-written digest of each page, not the raw page. The Claude pricing and models pages came back as near-full markdown; every other page came back as a digest ("summary"). Quotes below are the quotes the digest gave.

## Summary

- **Claude cost is small.** Current IDs are `claude-opus-5-6` ($4 in / $20 out per MTok), `claude-sonnet-5-6` ($2 / $10), `claude-haiku-5-5` (from $0.10 / $0.50) and `claude-fable-5-2` ($8 / $40). The Batch API is 50% off. The models page says to "start with Claude Opus 5.6 for most workloads" (S-3, models overview). **[inference]** One daily script on Opus 5.6 (about 45k tokens in, about 7k out) costs about $0.32, or about $10 a month. Prompt caching barely helps a once-a-day job, because the longest cache lasts 1 hour.
- **ElevenLabs list API price:** "$0.08 per 1,000 characters on Eleven v4, v3, and Multilingual v2", and $0.04 on Flash/Turbo (S-4). **[inference]** 30 × 8,000 characters is 240,000 characters a month, so about $19.20 at list price on v4, or $9.60 on Flash.
- **Commercial use needs a paid plan.** Free plan: "you may only use the Services for non-commercial purposes". Paid plans "may use the Services for commercial purposes" (EEA/UK Terms §1(c), updated 9 Oct 2026). Starter ($6 a month, $1 the first month) is the cheapest plan that says "Commercial License". The two ElevenLabs pricing pages give **conflicting included quotas**: 30k credits on `/pricing` against 75,000 v4 characters on `/pricing/api` for Starter. Confirm in the account before choosing a plan.
- **Cloning is out, and that matches the operator's decision.** The PVC page says "You can only create a Professional Voice Clone of your own voice" and "Even with their consent, you cannot clone someone else's voice" (S-5). For stock use, the Default voices list includes British voices: George (`JBFqnCBsd6RMkjVDRZzb`), Alice (`Xb7hH8MSUJpSbSDYk0k2`), Daniel (`onwK4e9ZLuTAKqWW03F9`) and Lily (`pFZP5JQG7iQjIQuC4Bku`). Source: search summary of the official page, which returned 403 when fetched.
- **Prefer default voices to Voice Library voices.** A Voice Library voice can be withdrawn by its owner after a notice period. Output made before the end of that period "will continue to exist" (Voice Library Addendum, 21 Dec 2026). Library voices cannot be used through the API on the Free plan (S-4).
- **The ElevenLabs Prohibited Use Policy has an AI-transparency clause** (§10, updated 9 Oct 2026). It says: "You must clearly disclose when people are interacting with AI where required by law" and "You must not remove, alter, or conceal ElevenLabs watermarks, metadata or other provenance signals … for the purpose of disguising AI-generated content". §4 bars "Political campaigning without our prior written consent" and impersonating candidates or officials. There is no news-specific rule.
- **Marking:** ElevenLabs embeds Google DeepMind's **SynthID** audio watermark and says it has "C2PA credentials". Per a help-centre snippet (search summary), the rollout to all paid tiers was planned "throughout July 2026", and completion is unverified. **[inference]** This is the *provider's* machine-readable marking under Art. 50(2). Our ffmpeg loudness step may strip C2PA metadata, though ElevenLabs says SynthID survives re-encoding. The pipeline must not strip it *in order to hide* AI origin, and should keep the original file. It does not replace a spoken or written AI-disclosure label.
- **Data handling:** standard customer data is "hosted and stored in the U.S.". EU data residency and Zero Retention Mode (`enable_logging=false`) are **Enterprise-only**. Scripts we send are public news text, so the GDPR exposure is low **[inference]**.
- **Long-form:** the `/v1/text-to-speech` endpoint takes `previous_text`, `next_text`, `previous_request_ids` and `next_request_ids` (up to 3 IDs each, under 30 minutes old). Request stitching is "not available for eleven_v3". `eleven_v4` accepts 100,000 characters per request and `eleven_multilingual_v2` accepts 10,000, so an 8,000-character script fits in one request either way.
- **Fallbacks:** OpenAI's `gpt-4o-mini-tts` is **deprecated**, and the Speech API models shut down **6 January 2027** (S-7 guide). Do not adopt it. Google's Gemini 3.8 Flash TTS output price doubles on 1 January 2027, from $9 to $18 per million audio tokens. Chirp 3 HD costs $30 per million characters with 1M characters a month free (S-6), so it costs nothing at our volume **[inference]**.

## S-3 Claude pricing (platform.claude.com/docs/en/about-claude/pricing, plus the models overview one hop away)

Read fully (near-raw markdown). The page shows no date. Prices are as served on 2026-12-27.

**Claims (with evidence)**
- Current lineup (models overview): `claude-fable-5-2`, `claude-opus-5-6`, `claude-sonnet-5-6`, `claude-haiku-5-5`. All have a 1M context window and 128K max output. "Every Claude model ID is a pinned snapshot, including the dateless IDs." Retirement is "not sooner than" 21 Dec 2027 for Opus 5.6 and Sonnet 5.6, 9 Nov 2027 for Fable 5.2, and 7 Oct 2027 for Haiku 5.5.
- Prices per MTok, input / output: Fable 5.2 $8 / $40; Opus 5.6 $4 / $20; Sonnet 5.6 $2 / $10; Haiku 5.5 $0.10 / $0.50 for prompts up to 100k tokens, and $0.50 / $2.50 above that.
- Cache writes cost 1.25× base input for 5 minutes and 2× for 1 hour. A cache hit costs 0.05× base on Opus 5.6 and Sonnet 5.6 ($0.20 and $0.10 per MTok). "Cache multipliers stack with other pricing modifiers, including the Batch API discount."
- Batch API: "50 percent discount on both input and output tokens". Opus 5.6 batch is $2 / $10 and Sonnet 5.6 is $1 / $5.
- Tokenizer: "Claude 4.7 and later models … produces approximately 30% more tokens for the same text."
- Setting `inference_geo: "us"` applies a 1.1× multiplier. The default is global.
- Web search costs "$10 USD per 1,000 searches" plus tokens. Web fetch costs nothing beyond tokens.
- No free tier, and the minimum credit purchase is $5.

**Techniques we could reuse, and how**
- **[inference]** Worked cost for one episode: 20 articles at about 1,200 words each is about 24k words. At about 1.6 tokens per word on the new tokenizer that is about 40k tokens, plus about 5k of system prompt and style guide, so about 45k input tokens. Output is a 1,300-word script of about 2k tokens, plus about 5k of adaptive thinking, so about 7k.
  - Opus 5.6: 45k × $4/M + 7k × $20/M ≈ $0.18 + $0.14 = **$0.32 a day**, about $9.60 a month.
  - Sonnet 5.6: ≈ $0.16 a day (about $4.80 a month). Haiku 5.5: ≈ $0.008 a day.
  - Batch roughly halves each figure. Batches are asynchronous, so the pipeline needs slack before publish time.
- **[inference]** Prompt caching: the 1-hour cache cannot survive the 24-hour gap between runs. It helps only *within* one run, for example several calls (outline, draft, revise) that reuse the same 40k tokens of sources. With three such calls on Opus, two cache reads save about $0.33 against a $0.225 write premium.
- Read model IDs from configuration (the repo already keeps tier → model data in `scripts/agents.config.sh`). Do not hard-code them.

**What it leaves out**
- No latency figures for Batch. Fact-check costs on the other provider are not covered here.

## S-4 ElevenLabs API pricing (elevenlabs.io/pricing/api)

Read in two passes (summary). The page has no date. A banner says the "$1 offer … Ends January 12".

**Claims (with evidence)**
- "The Text to Speech API costs $0.08 per 1,000 characters on Eleven v4, v3, and Multilingual v2". Flash/Turbo costs $0.04 per 1K.
- "Dollar prices are the same on every plan. Self-serve plans deduct credits at a plan-specific rate."
- Monthly plans:

  | Plan | Price | v4 characters included | Turbo-class characters included |
  |---|---|---|---|
  | Free | $0 | 10,000 | 20,000 |
  | Starter | $6 | 75,000 | 150,000 |
  | Creator | $22 | 275,000 | 550,000 |
  | Pro | $99 | 1,238,000 | 2,475,000 |
  | Scale | $299 | 3,738,000 | 7,475,000 |
  | Business | $990 | 12,375,000 | 24,750,000 |

  Enterprise is custom.
- "Voice Library voices cannot be used through the API on Free."
- Pay-as-you-go credits "convert at your plan's rate and expire 12 months after purchase".
- Commercial licensing is stated on this page only for Music ("Commercial use licensing on Starter+ plans").

**Conflicts**
- The main `/pricing` page (one hop) gives different quotas for the same plans: Free 10k, Starter 30k, Creator 121k, Pro 600k, Scale 1.8M and Business 6M **credits**. It also says "Through the API, Eleven v4, v3, and Multilingual v2 also cost 1 credit" per character, and that "Turbo, Flash, and v3 Conversational models cost 0.5". Its overage is quoted per minute: about $0.20 a minute on Starter, $0.18 on Creator and $0.17 on Pro and above.
- `/pricing` also contains "API use needs Pro or above." It sits in the Image & Video FAQ, so it probably covers only image and video API use **[inference]**. A search summary of the ElevenLabs getting-started docs says "all plans, even the free plan, come with access to the API".
- **Open:** verify the real included quota and API access on a Starter or Creator account before committing.

**What it leaves out**
- Per-1K overage prices per plan. Whether pay-as-you-go credits carry a commercial licence (the Terms say paid users may use the Services commercially, so probably yes **[inference]**).

## S-5 ElevenLabs Professional Voice Cloning (docs)

Read (summary). No page date shown.

**Claims (with evidence)**
- "You can only create a Professional Voice Clone of your own voice." "Even with their consent, you cannot clone someone else's voice." "For now, we only allow you to clone your own voice."
- A clone requires voice-captcha verification and the Creator plan or above. Clones "stay in your ElevenLabs account" and cannot be exported.
- Prohibited uses are deferred to the Prohibited Use Policy: "malicious use of our technology towards any purpose which can be deemed illegal or harmful".
- The page does not mention stock or default voices.

**What we must NOT do**
- Clone anyone's voice, the operator's included, for this show. That follows the operator's rule, which is stricter than ElevenLabs'.
- Use a Library voice that imitates a real person. Policy §3 bans "Cloning, synthesizing, or impersonating the voice … of any living individual without their explicit and informed consent".

**Techniques we could reuse, and how**
- None directly. The page's training-audio loudness target (−23 to −18 LUFS input) does not concern our output target of −16 LUFS.

## S-6 Google Cloud Text-to-Speech pricing

Read (summary). No last-updated date shown.

**Claims (with evidence)**
- Character-priced voices, per 1M characters, with the monthly free tier:

  | Voice type | Price | Free each month |
  |---|---|---|
  | Standard | $4 | 4M characters |
  | WaveNet | $4 | 4M characters |
  | Neural2 | $16 | 1M characters |
  | Polyglot (Preview) | $16 | 1M characters |
  | Chirp 3: HD | $30 | 1M characters |
  | Studio | $160 | 1M characters |
  | Instant custom voice | $60 | none |

- Gemini-TTS is billed per 1M tokens, with "25 tokens per second of audio" and no free tier:
  - Gemini 3.8 Flash TTS (Preview): $0.50 in / $9 out through 31 Dec 2026, then $1 / $18 from 1 Jan 2027.
  - Gemini 3.8 Flash-Lite TTS: $6 out, rising to $12.
  - Gemini 2.5 Flash TTS: $0.50 / $10. Gemini 2.5 Pro TTS: $1 / $20.

**Techniques we could reuse, and how**
- **[inference]** Fallback cost per episode (about 8 minutes, 480 seconds):
  - Gemini 3.8 Flash TTS from 2027: 12,000 audio tokens × $18/M ≈ $0.22 per episode, about $6.50 a month.
  - Chirp 3 HD: 240k characters a month sits inside the 1M free tier, so $0.
- That makes Google a cheap second voice if ElevenLabs disappoints. It is also a different vendor from the script model.

**What it leaves out**
- Licence terms, watermarking (Google uses SynthID elsewhere, not checked here) and voice names.

## S-7 OpenAI gpt-4o-mini-tts

Read (summary), plus the TTS guide one hop away.

**Claims (with evidence)**
- The model page says `gpt-4o-mini-tts` "is deprecated". Snapshots `-2025-12-15` and `-2025-03-20` are deprecated too.
- Price is $0.60 per 1M text tokens in and $12 per 1M audio tokens out. Max input is 2,000 tokens. Endpoint is `v1/audio/speech` only.
- TTS guide: the Speech API models (`gpt-4o-mini-tts`, `tts-1`, `tts-1-hd`) "shut down on January 6, 2027". The recommended model is `gpt-realtime-2.1-mini`, through the Realtime API only.
- Disclosure rule (TTS guide): "provide a clear disclosure to end users that the TTS voice they are hearing is AI-generated".
- The Usage Policies (effective 17 Dec 2026) contain no explicit voice-disclosure rule. They ban impersonation, use of "someone's … voice without their consent", "ways that could confuse authenticity", and election interference.

**Techniques we could reuse, and how**
- Do not build on it, because it shuts down in 10 days. The disclosure wording is a good model for our own on-air label.

**Agrees / disagrees with the survey so far**
- Any earlier plan that names `gpt-4o-mini-tts` as a fallback is now stale.

## S-8 Modal — open-source TTS (blog)

Read (summary). Published 6 August 2025 by Modal, no named author. It is about 16 months old.

**Claims (with evidence)**

| Model | Maker | Size | Licence | Notes from the post |
|---|---|---|---|---|
| Higgs Audio V2 | Boson AI | 5.77B | Apache 2.0 | Expressive, cloning |
| Kokoro v1.0 | Hexgrad | 82M | Apache 2.0 | No cloning; weaker naturalness (44% TTS Arena V2 win rate); low compute |
| Dia | Nari Labs | 1.6B | Apache 2.0 | English, dialogue, nonverbal sounds |
| Chatterbox | Resemble AI | 0.5B | MIT | Cloning, low WER; "we highly recommend starting with" it |
| Orpheus | Canopy Labs | 3B / 1B / 400M / 150M | Apache 2.0 | Streaming |
| Sesame CSM | Sesame | 1B | Apache 2.0 | Two-speaker; less natural |

- No per-model latency numbers.

**Techniques we could reuse, and how**
- **[inference]** Kokoro (82M) can run on a CPU GitHub Actions runner as a zero-cost emergency fallback. It needs no GPU host, which matters because RunPod is out of scope.

**What it leaves out**
- British-English voice quality, provenance or watermarking (open models add none, so Art. 50(2) marking would fall on us **[inference]**), and anything released after August 2025.

## ElevenLabs models, limits and British voices

**Models** (docs/overview/models, summary):

| model_id | Characters per request | Notes |
|---|---|---|
| `eleven_v4` | 100,000 (~100 min) | "Highest-quality"; 90+ languages; audiobooks and long text |
| `eleven_v4_turbo` | not stated | ~100 ms; real-time |
| `eleven_v3` | 5,000 | Previous generation; dramatic; no request stitching |
| `eleven_multilingual_v2` | 10,000 | 29 languages; "Most stable on long-form generations"; better number normalisation; the API default |
| `eleven_flash_v2_5` | 40,000 | ~100 ms; about 50% cheaper; number normalisation off by default |
| `eleven_flash_v2` | 30,000 | English only |
| `eleven_turbo_v2_5`, `eleven_turbo_v2` | — | **Deprecated**, migrate to Flash |

- The PVC page adds: "Style, Speed, and SSML are not available on Eleven v4."

**British default voices** (search summary of elevenlabs.io/docs/voices/default-voices, which returned 403 when fetched):

| Voice | Description | voice_id |
|---|---|---|
| Alice | "confident, news" | `Xb7hH8MSUJpSbSDYk0k2` |
| Daniel | "authoritative, news" | `onwK4e9ZLuTAKqWW03F9` |
| George | "warm, narration" | `JBFqnCBsd6RMkjVDRZzb` |
| Lily | British; description cut off | `pFZP5JQG7iQjIQuC4Bku` |

- Default voices are "made available to all ElevenLabs users by default". The API still filters them with `category == "premade"`.
- Sources disagree on whether "Bill" is British or American.

**[inference]** For a UK news bulletin: Daniel or Alice, on `eleven_multilingual_v2` for stability and number handling, or on `eleven_v4`. Run an A/B listen test on 2–3 real scripts.

## ElevenLabs terms: commercial use, voice licences, disclosure, news and politics

- **Which terms apply:** UK and EEA residents are under separate terms, `/terms-of-use-eu`, updated 9 Oct 2026. The contracting party is Eleven Labs Inc., New York. New York law governs business users; consumers get the law of their country of residence (§13).
- **Commercial use:** free users may use the Services "only … for non-commercial purposes"; paid users "may use the Services for commercial purposes" (§1(c)). There is no attribution requirement.
- **Output:** "you retain all rights in and to your Output" (§4(c)(ii)). §4(d) gives ElevenLabs a broad, perpetual licence to your Content. Training opt-out is available (non-EEA terms §4(i)). Also: "You are responsible for reviewing Output before use or distribution", which fits the daily review.
- **Default voices:** the Terms say nothing specific about them. **[inference]** Their licence is the general paid-plan commercial grant. Retiring a default voice is not addressed, so pin `voice_id` in config and keep a second voice ready.
- **Voice Library voices** (VLA, updated 21 Dec 2026):
  - The owner "may choose to remove a User Voice Model … at any time". It "will remain accessible for the duration of the Notice Period".
  - "any Outputs generated … prior to the end of the Notice Period will continue to exist", so published episodes stay usable **[inference: "continue to exist" is weaker than an explicit licence to keep distributing; ask ElevenLabs if we ever use a Library voice]**.
  - ElevenLabs "may remove any voice at its sole discretion, with or without notice". Fees may apply.
  - Recommendation: use default voices only.
- **AI disclosure** (Prohibited Use Policy §10, updated 9 Oct 2026): "You must clearly disclose when people are interacting with AI where required by law or where failing to do so would materially mislead them." It also bans removing provenance signals "for the purpose of disguising AI-generated content or evading detection".
- **News and politics:**
  - There is no news or journalism clause.
  - §4 bars election interference, "Impersonating political candidates or elected officials without authorization", and "Political campaigning without our prior written consent".
  - §11 bars relying on Output for consequential decisions without human oversight. That does not apply to us, but the operator's daily review is human oversight anyway.
  - **[inference]** Reporting on politics is not "campaigning". Still, never voice a politician's quote in a way that sounds like them, and attribute quotes ("the minister said…").

## ElevenLabs marking: C2PA, watermark, classifier and EU AI Act Art. 50(2)

- **SynthID** (search summaries of elevenlabs.io/blog/synthid, which returned 404 when fetched, and of help-centre articles, which returned 403):
  - ElevenLabs partnered with Google DeepMind to embed SynthID, "a digital watermark embedded directly into audio generated by ElevenLabs". The company says this "complements our existing ecosystem … which also includes C2PA credentials".
  - Coverage started with free-tier TTS and "select paid features", "expanding to all subscription tiers … throughout July 2026". Completion is unverified.
  - "No ElevenLabs audio created prior to June 2026 carries a SynthID watermark."
  - ElevenLabs says the mark survives trimming, compression, speed changes and metadata removal.
- **Audio Detector** (docs, summary): it checks for the watermark first and falls back to the legacy **AI Speech Classifier** ("99% precision, 80% recall" on unmodified audio). It needs sign-in and is web-only. "No other platforms can currently detect ElevenLabs watermarks." Third-party models on the platform are generally not watermarked. The page does not mention C2PA or the AI Act.
- A third-party write-up (classmethod.jp, search summary) describes a beta `POST /v1/content-provenance/watermark` detection endpoint. Unverified.
- **[inference] Art. 50(2) fit:**
  - Art. 50(2) puts machine-readable marking on the *provider* of the generating system, here ElevenLabs. Their SynthID and C2PA work is that provider's effort.
  - Our duties are separate: keep the marks (the policy bans stripping them to disguise AI origin) and disclose AI use to listeners.
  - Pipeline actions:
    - Keep the raw ElevenLabs file in the artifacts.
    - Check whether the ffmpeg re-encode keeps C2PA metadata. It probably does not.
    - Optionally re-attach a C2PA manifest ourselves.
    - Run a QA check through the detector where possible.
  - Legal interpretation belongs to the law survey.

## ElevenLabs data handling (retention, zero retention, processing location)

- "Standard customer data is hosted and stored in the U.S." Isolated EU, India and Singapore environments exist but are Enterprise-only (docs/overview/administration/data-residency, summary).
- Zero Retention Mode: "When enable_logging is set to false zero retention mode will be used … history features are unavailable … including request stitching. Zero retention mode may only be used by enterprise customers." (TTS API reference)
- The Terms give no retention period and point to the Privacy Policy's Voice Processing Notice (not read).
- **[inference]** Our input is a script built from public news with no listener data, so US processing has little UK GDPR weight. The ElevenLabs account itself (the operator's details) sits under their privacy policy.

## ElevenLabs long-form (stitching, Studio, chunking)

- **TTS API parameters:**
  - `previous_text` and `next_text`: context strings, ignored if request IDs are sent.
  - `previous_request_ids` and `next_request_ids`: "Up to 3", "Works best with the same model".
  - `seed`: 0–4294967295; "determinism isn't guaranteed".
  - `apply_text_normalization`: `auto`, `on` or `off`.
  - `pronunciation_dictionary_locators`: up to 3.
  - `language_code`: not supported on multilingual_v2.
  - `output_format`: default `mp3_44100_128`. "MP3 with 192kbps … requires … Creator tier or above." "PCM and WAV … 44.1kHz … requires … Pro tier or above."
- **Request stitching cookbook:**
  - Maximum 3 previous IDs; more returns a 400. IDs must be "no older than 30 minutes".
  - "not available for eleven_v3"; the examples use `eleven_v4`.
  - "Available on every plan except enterprise accounts with increased privacy requirements".
  - No chunk-size advice; the examples use paragraph-sized chunks.
- **Studio:** a "Create Podcast" endpoint exists (search summary only). It has a `bulletin` single-narrator mode, an optional intro and outro of up to 1,500 characters, and an instructions prompt of up to 3,000 characters. Its LLM writes the content, and it needs workspace allowlisting.
  - **[inference]** Do not use it: it would replace our own fact-checked script with ElevenLabs' LLM rewrite.
- **[inference] Recommended approach:**
  - An 8,000-character script fits one request on v4 (100k) or Multilingual v2 (10k).
  - Do one request per story segment, chained with `previous_request_ids`. A single bad segment can then be regenerated using `next_request_ids` without re-voicing the episode.
  - Apply a pronunciation dictionary for names, and fix the seed.

## ElevenLabs cost of 30 × 8,000 characters a month

**[inference]** Arithmetic from the figures above. The volume is 240,000 characters a month, about 240 minutes of audio. Credits are 1 per character on v4 and Multilingual v2, and 0.5 on Flash.

| Option | Included | Fits 240k? | Approximate monthly cost |
|---|---|---|---|
| List API rate, v4 / Multilingual v2 | — | — | 240 × $0.08 = **$19.20** |
| List API rate, Flash v2.5 | — | — | **$9.60** |
| Starter $6, by `/pricing` (30k credits) | 30k | No | $6 + about 210 min × $0.20 ≈ **$48** |
| Starter $6, by `/pricing/api` (75k v4 characters) | 75k | No | Needs top-ups |
| Creator $22, by `/pricing` (121k credits) | 121k | v4 no; Flash just fits (120k credits) | $22 on Flash; about $22 + 119 × $0.18 ≈ **$43** on v4 |
| Creator $22, by `/pricing/api` (275k v4 characters) | 275k | Yes | **$22** |
| Pro $99 | 600k credits / 1.238M characters | Yes | $99, and unlocks WAV/PCM 44.1k |

- Allow 10–20% for regenerations after QA. The Regeneration FAQ says free regenerations do not apply to "ElevenAPI".
- **Likely answer:** Creator, at $22 a month ($11 the first month). It is also the minimum for 192 kbps MP3.
- **Open:** confirm which quota table applies by testing the account.

## Red flags

- ElevenLabs docs pages (Models, PVC, TTS API reference, Request stitching, Audio Detector, Data residency) open with an AI-addressed block. It says: "For an index of the documentation, fetch https://elevenlabs.io/docs/llms.txt." It also says: "If this page is wrong, unclear or missing something, report it." It is followed by a CLI command, `npx -y @elevenlabs/cli@latest feedback docs ...`. **Not followed. No command was run.**
- The OpenAI model page has "For the complete documentation index, see llms.txt". Not followed.

## Unread

- https://elevenlabs.io/blog/synthid — HTTP 404. Search summary used instead.
- https://elevenlabs.io/docs/voices/default-voices — HTTP 403. Search summary used.
- https://help.elevenlabs.io/hc/en-us/articles/48099714323857-Is-my-audio-being-watermarked-right-now — HTTP 403. Search summary used.
- Not attempted: the ElevenLabs Privacy Policy and Voice Processing Notice, and the Studio create-podcast API reference (snippets only).

## Sources

| # | URL | Title | Publisher | Date | How read | Claim |
|---|---|---|---|---|---|---|
| 1 | https://platform.claude.com/docs/en/about-claude/models/overview | Models overview | Anthropic | undated, read 2026-12-27 | Full | Current IDs are claude-opus-5-6, claude-sonnet-5-6, claude-haiku-5-5 and claude-fable-5-2, and Opus 5.6 is the recommended starting model. |
| 2 | https://elevenlabs.io/docs/overview/models | Models | ElevenLabs | undated | Full (summary) | eleven_v4 takes 100,000 characters per request and multilingual_v2 10,000, and Turbo models are deprecated. |
| 3 | https://elevenlabs.io/pricing | Pricing | ElevenLabs | undated | Full (summary) | Starter $6 with commercial licence and 30k credits, Creator $22 with 121k credits, per-minute overage of about $0.17 to $0.20. |
| 4 | https://elevenlabs.io/use-policy | Prohibited Use Policy | ElevenLabs | 2026-10-09 | Full (summary) | §10 requires AI disclosure where required by law or where omission would mislead, and bans stripping provenance signals. |
| 5 | https://elevenlabs.io/docs/developers/guides/cookbooks/text-to-speech/request-stitching | Request Stitching | ElevenLabs | undated | Full (summary) | Up to 3 previous request IDs under 30 minutes old, and not available on eleven_v3. |
| 6 | https://elevenlabs.io/docs/api-reference/text-to-speech/convert | Create speech | ElevenLabs | undated | Full (summary) | Lists previous_text and next_text, and says zero retention via enable_logging=false is Enterprise-only. |
| 7 | https://elevenlabs.io/docs/eleven-creative/audio-tools/audio-detector | Audio Detector | ElevenLabs | undated | Full (summary) | ElevenLabs audio is watermarked, and only ElevenLabs can detect its watermark. |
| 8 | https://elevenlabs.io/terms-of-use | Terms of Service (non-EEA) | ElevenLabs | 2026-10-09 | Full (summary) | Free use is non-commercial, and UK and EEA users are directed to separate terms. |
| 9 | https://elevenlabs.io/terms-of-use-eu | Terms of Service (EEA, Switzerland, UK) | ElevenLabs | 2026-10-09 | Full (summary) | Paid users may use the Services commercially and retain rights in Output, and the contracting party is Eleven Labs Inc. |
| 10 | https://elevenlabs.io/vla | Voice Library Addendum | ElevenLabs | 2026-12-21 | Full (summary) | Shared voices can be removed after a notice period, and earlier Outputs continue to exist. |
| 11 | https://elevenlabs.io/docs/overview/administration/data-residency | Data residency | ElevenLabs | undated | Full (summary) | Standard data is stored in the US, and EU residency is Enterprise-only. |
| 12 | https://openai.com/policies/usage-policies/ | Usage policies | OpenAI | 2026-12-17 | Full (summary) | No explicit voice-disclosure rule, but bans impersonation and use of a voice without consent. |
| 13 | https://developers.openai.com/api/docs/guides/text-to-speech | Text to speech guide | OpenAI | undated | Full (summary) | The Speech API TTS models shut down on 6 January 2027, and users must be told the voice is AI-generated. |
| 14 | https://elevenlabs.io/docs/voices/default-voices | Default Voices | ElevenLabs | undated | Search summary | Alice, Daniel, George and Lily are British default voices available to all users. |
| 15 | https://elevenlabs.io/blog/synthid | SynthID partnership | ElevenLabs | 2026 | Search summary | ElevenLabs embeds the SynthID watermark alongside C2PA credentials. |
| 16 | https://help.elevenlabs.io/hc/en-us/articles/48099714323857-Is-my-audio-being-watermarked-right-now | Is my audio being watermarked right now? | ElevenLabs | 2026 | Search summary | The watermark covered free TTS and select paid features, expanding to all tiers through July 2026. |
| 17 | https://elevenlabs.io/docs/api-reference/studio/create-podcast | Create Podcast | ElevenLabs | undated | Search summary | The Studio API has a bulletin single-narrator podcast mode, and it needs allowlisting. |
| 18 | https://elevenlabs.io/docs/eleven-api/resources/zero-retention-mode | Zero retention mode | ElevenLabs | undated | Search summary | Zero Retention Mode is for select Enterprise customers and covers API use only. |
| 19 | https://dev.classmethod.jp/en/articles/elevenlabs-content-provenance-api/ | ElevenLabs Content Provenance API | Classmethod | 2026 | Search summary | A beta watermark-detection endpoint returns is_detected. |
