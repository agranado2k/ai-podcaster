# Survey H — Cross-provider verifier, human review gate, held distribution

Research date: 2026-12-27. Only web search and web fetch were used. "Read" means the page was fetched and summarised by the fetch tool. "Snippet" means the claim comes only from search-result text. [inference] marks my own reasoning.

## Summary

- **Verifier candidates (Dec 2026, from the official pricing pages):** OpenAI `gpt-6.2-sol` ($2 input / $10 output per 1M tokens) and `gpt-6.3-astra` ($8 / $40); Google `gemini-4-neon` ($3 / $15) and `gemini-helium` ($1.50 / $7.50); Mistral Large 4 ($0.70 / $2.10); open-weight GLM-5.3 or DeepSeek V4.1 Flash, hosted by Together or Mistral. OpenAI and Gemini both document JSON-schema structured outputs, and their models have context windows of about 1M tokens. A script with 20 source articles (about 35k tokens) fits in one call. [inference] One verification pass costs roughly **$0.06–$0.90 a day**, depending on the model. Gemini 3.8 Flash doubles in price on 2027-01-01.
- **Evidence for a cross-family judge:** Self-preference is documented. Judges recognise and favour their own outputs (Panickssery et al., NeurIPS 2024), the bias follows how familiar the text is, measured as low perplexity (Wataoka et al. 2024), and a 2026 study found a same-family lift of 3.4–8.4 points even after controlling for quality (arXiv 2609.17857). Mitigation reduces the bias without removing it. A model's capability does not predict low bias (arXiv 2604.22891). Cross-family judging is therefore justified, but it should be paired with claim-level decomposition and an order/format-neutral prompt.
- **Claim-level method:** Use FActScore-style atomic claims (Min et al. 2023), with extraction in the manner of Claimify (Metropolitansky & Larson, ACL 2025), and check each claim against the *supplied* sources in the manner of MiniCheck (Tang et al., EMNLP 2024), not against web search as SAFE does. Small grounding checkers such as Bespoke-MiniCheck-7B score close to frontier LLMs on LLM-AggreFact.
- **Review gate:** Newsrooms all converge on the same rule: a human approves before anything is published. AP treats AI output as "unvetted source material", Reuters says "Be skeptical and verify" and allows fully automated publication only once journalists judge the technology reliable, the BBC publishes nothing AI-assisted until a journalist approves it, and the Guardian requires a senior editor's permission. Practical channels are an approval button in Slack or Telegram (n8n "Send and Wait for Response") plus a private or unlisted feed for listening on a phone (Transistor).
- **When to remove the human:** [inference] Use the statistical "rule of three". With zero errors in n episodes, the 95% upper bound on the error rate is about 3/n. 30 clean episodes therefore only show an error rate below 10%, and 100 clean episodes show below 3%. Define "error" per claim, not per episode, so the sample is larger. Any change to the model or prompt resets the count.
- **Biggest distribution risk is YouTube monetisation, not ingestion.** The YouTube Partner Program "inauthentic content" policy (renamed 2025-07-15, clarified July 2026) demonetises "mass-produced AI content without the creator's own perspective" and AI personas acting as experts on finance, health, legal or political topics. A daily AI news-summary show built from templates is close to this line. YouTube's RSS ingestion produces static-image videos and allows no ads. The synthetic-content flag can be set only through Studio or the API (`status.containsSyntheticMedia`), not through RSS.
- **Spotify:** Claim an externally hosted RSS feed with an 8-digit code sent to the feed's email. No AI-disclosure rule was found, but the May 2026 impersonation ban applies. The Partner Program requires hosting on Spotify for Creators (or Megaphone) unless the host is on the Distribution API. As of 2026-05-14 the hosts on it are Libsyn, Podigee, Audioboom, Audiomeans and Podspace. Transistor, Buzzsprout, RSS.com and Captivate are not listed.
- **Apple 1.11** requires prominent AI disclosure "in the content and metadata for each episode and show". Apple 1.12 bans AI that fabricates news. Plan a spoken disclosure line plus disclosure in the show notes from day one. On Transistor, an unlisted show can be made public with one checkbox. The feed URL changes, so submit to directories only after going public. A backlog has little value for a news show (Daniel J. Lewis calls it "almost pointless").

---

## A. Cross-provider verifier

### A1. Current non-Anthropic models (official pages, read 2026-12-27)

**OpenAI** (developers.openai.com/api/docs/pricing; standard tier, input up to 272K; prices per 1M tokens: input / cached input / output). The page has no "last updated" date. Its latest dated note is 2026-07-30.

| Model ID | Input | Cached | Output |
|---|---|---|---|
| gpt-6.3-astra | $8.00 | $0.40 | $40.00 |
| gpt-6.2-sol | $2.00 | $0.10 | $10.00 |
| gpt-6.1-terra | $1.00 | $0.05 | $5.00 |
| gpt-6-luna | $0.10 | $0.01 | $0.50 |
| gpt-5.6-sol | $5.00 | $0.50 | $30.00 |
| gpt-5.4-mini | $0.75 | $0.075 | $4.50 |

- The models page gives gpt-6.3-astra, gpt-6.2-sol, gpt-6.1-terra and gpt-6-luna a 1.05M-token context and 128K max output. It says: "If you're not sure where to start, use GPT-6.3 Astra." (developers.openai.com/api/docs/models)
- Structured Outputs "constrains completed, non-refusal model output to your supplied JSON Schema". In the Responses API this is `text.format` with type `json_schema` and `strict: true`. The app must still handle refusals and incomplete outputs. Some JSON Schema features are unsupported. (developers.openai.com/api/docs/guides/structured-outputs, read up to 100k characters)
- Note: openai.com/api/pricing now shows ChatGPT seat pricing only.

**Google Gemini** (aistudio.google.com/docs/pricing, redirected from ai.google.dev; paid tier, text, per 1M tokens). No page date. Read up to 100k of 124k characters.

| Model ID | Input | Output | Notes |
|---|---|---|---|
| gemini-4-carbon | $4.00 | $20.00 | strongest reasoning |
| gemini-4-neon | $3.00 | $15.00 | 1M context |
| gemini-helium | $1.50 | $7.50 | 1M context, "high-volume work" |
| gemini-4-hydrogen | $1.50 | $7.50 | |
| gemini-3.8-flash | $0.75 → **$1.50 from 2027-01-01** | $3.75 → **$7.50** | stable, previous generation |
| gemini-3.5-flash-lite | $0.30 | $2.50 | |
| gemini-3.1-pro-preview | $2 (≤200k) / $4 | $12 / $18 | |

- The models page lists 1M context for carbon, neon and helium. Output appears as "64K / 1M", which is ambiguous (aistudio.google.com/docs/models).
- Structured output uses `response_format` with `mime_type: application/json` and `schema`. It supports a subset of JSON Schema. `minLength` and similar keywords are stripped. `allOf` is ignored. Very large schemas return 400. The examples use `gemini-helium`. Combining structured output with tools is in preview and limited to Gemini 3 and 4. API revision header: 2026-05-20. (aistudio.google.com/docs/structured-output)

**Mistral** (docs.mistral.ai/inference/pricing; no date; the page gives slugs, not confirmed API IDs).

| Model (slug) | Input | Cached | Output |
|---|---|---|---|
| Mistral Large 4 (`mistral-large-4-0`) | $0.70 | $0.07 | $2.10 |
| Mistral Small 4 | $0.15 | — | $0.60 |
| Magistral Medium | $2.00 | — | $5.00 |
| Mistral 5 Flash | $0.21 | $0.025 | $0.60 |
| GLM-5.3 (hosted by Mistral) | $1.40 | $0.14 | $4.40 |
| DeepSeek V4.1 Flash 1017 (hosted) | $0.30 | $0.007 | $1.20 |

- **Discrepancy:** mistral.ai/pricing lists "Mistral Large" at $0.5 / $1.5. The docs list Large 4 at $0.7 / $2.1. Verify before budgeting. Batch processing is 50% cheaper, and EU/global regional inference costs +10%.
- Custom structured outputs use `response_format` with `type: json_schema` and `strict: true`. The page also says the schema is prepended to the system prompt, so enforcement strength is unclear (docs.mistral.ai/inference/conversations/structured-output/custom). Per search snippets, the FAQ says all models except codestral-mamba are supported, and support was released for all models in January 2025.

**Open-weight via hosted API** (together.ai/pricing, serverless, per 1M tokens): GLM-5.3 $1.26 / $3.96; GLM-5.3-Flash $0.15 / $0.50; DeepSeek V4.1 Flash $0.30 / $1.20; Kimi K3.1 Pro $2 / $10; Qwen3.5 9B $0.17 / $0.25. US geo-pinned endpoints cost about 25% more. No serverless Llama or gpt-oss pricing is listed. Together structured outputs use `response_format` with the schema, and supported models are listed in the catalogs (search snippet only, docs.together.ai/docs/inference/chat/structured-outputs).

[inference] Recommended pairing: one strong primary verifier (`gpt-6.2-sol` or `gemini-4-neon`), both with strict JSON-schema support and 1M context. An optional cheap second opinion (Mistral Large 4 or GLM-5.3) can be run only on claims the primary marks "unsupported/unclear". Two families from outside Anthropic also hedge against shared blind spots.

### A2. Evidence that cross-family judges reduce self-preference

- **Panickssery, Bowman, Feng, "LLM Evaluators Recognize and Favor Their Own Generations"** (arXiv 2404.13076, 2024-04-15; NeurIPS 2024). GPT-4 and Llama 2 can recognise their own outputs. Fine-tuning showed a linear correlation between self-recognition and self-preference, and controlled experiments indicate the link is causal.
- **Wataoka, Takahashi, Ri, "Self-Preference Bias in LLM-as-a-Judge"** (arXiv 2410.21819; v2 2025-06-21). GPT-4 shows significant self-preference. LLMs rate lower-perplexity (more familiar) text higher regardless of who wrote it. [inference] This implies a judge from the same family as the writer is the worst case, since the writer's text has the lowest perplexity for that family.
- **Awuni et al., "Who Judges Matters"** (arXiv 2609.17857, 2026-09-15). This used 9,312 pairwise judgments across Llama, Qwen, Gemma and Yi. Every family showed a same-family preference of 3.4–8.4 percentage points (FPS 0.067, p=0.0002) after quality controls. Swapping the AB/BA order reversed 55.4% of pairs. Panel composition changed 18.5% of outcomes.
- **Yang et al., "Quantifying and Mitigating Self-Preference Bias of LLM Judges"** (arXiv 2604.22891, v4 2026-06-02). Across 20 LLMs, stronger capability was often uncorrelated with low bias, and sometimes negatively correlated. Structured multi-dimensional evaluation cut the bias 31.5% on average.
- **Soumik, "Judging the Judges"** (arXiv 2604.23178, TMLR 2026). This compared 9 debiasing strategies across 4 provider families. Style (markdown) bias was the largest. A mid-tier judge with debiasing (Gemini 2.5 Flash, 71.0% agreement at about $0.001 per evaluation) beat a frontier judge (Claude Sonnet 4, 69.5% at about $0.015).
- [inference] Implications for the design: (1) cross-provider removes self-recognition and family lift but not style or position bias; (2) give the judge a binary, per-claim, source-anchored task instead of a holistic "is this script good"; (3) strip formatting before judging and randomise source order.

### A3. Claim-level verification methods

- **FActScore** (Min et al., arXiv 2305.14251, EMNLP 2023). Splits text into atomic facts and scores the fraction supported by a knowledge source. The automated estimator has an error rate below 2%.
- **SAFE** (Wei et al., Google DeepMind, arXiv 2403.18802, NeurIPS 2024). An LLM splits a response into facts and checks each with Google Search. It agreed with crowd annotators 72% of the time and won 76% of disagreements. It is more than 20 times cheaper than humans. [inference] For this project, checking should be against the *fixed source list*, not open search. SAFE is useful only as an optional second step for claims the sources do not cover.
- **MiniCheck** (Tang, Laban, Durrett, arXiv 2404.10774, EMNLP 2024). Small fact-checkers check claims against grounding documents. They reach GPT-4-level accuracy at about 400 times lower cost. The paper introduces the LLM-AggreFact benchmark.
- **LLM-AggreFact leaderboard** (llm-aggrefact.github.io, no date shown). Top average about 79.5 (GauntletScore, nimble-v4-max). Bespoke-MiniCheck-7B scores 77.4, close to Claude-3.5 Sonnet at 77.2 and gpt-4o at 75.9. Current frontier models are not listed.
- **Claimify** (Metropolitansky & Larson, Microsoft, arXiv 2502.10855, ACL 2025). An LLM claim extractor that outputs a claim only when it can interpret the sentence with confidence. It comes with an evaluation framework for coverage and decontextualisation.
- [inference] Pipeline:
  1. Extract atomic, decontextualised claims from the script, Claimify-style.
  2. For each claim, the verifier returns JSON: `{claim_id, verdict: supported|contradicted|not_in_sources, source_ids[], quote, confidence}`.
  3. A deterministic check confirms that each quote actually appears in the cited source text (string match), which catches fabricated evidence.
  4. Optionally, run a MiniCheck-class small model as a cheap tie-breaker.
  5. Block publication on any `contradicted` claim, and require human review of `not_in_sources` claims.

### A4. Daily cost estimate [inference]

Assumptions: about 1.33 tokens per English word. Script: 1,000 words ≈ 1.4k tokens. 20 sources at about 1,000 words each ≈ 27k tokens. Prompt and schema: about 2k tokens. Input per pass: about 30k tokens. Output: about 40 claims × about 100 tokens of JSON = 4k tokens, plus about 10k reasoning tokens, so about 15k output tokens. Claim extraction adds about 3.5k input and 2k output. Daily total: about **35k input and 17k output tokens**.

| Model | Input cost | Output cost | Per day | Per 30 days |
|---|---|---|---|---|
| gpt-6.3-astra | 35k × $8/M = $0.28 | 17k × $40/M = $0.68 | **$0.96** | $28.80 |
| gpt-6.2-sol | 35k × $2/M = $0.07 | 17k × $10/M = $0.17 | **$0.24** | $7.20 |
| gpt-6-luna | $0.0035 | $0.0085 | **$0.012** | $0.36 |
| gemini-4-neon | 35k × $3/M = $0.105 | 17k × $15/M = $0.255 | **$0.36** | $10.80 |
| gemini-helium | $0.0525 | $0.1275 | **$0.18** | $5.40 |
| gemini-3.8-flash (2027 price) | 35k × $1.5/M = $0.0525 | 17k × $7.5/M = $0.1275 | **$0.18** | $5.40 |
| Mistral Large 4 | 35k × $0.7/M = $0.0245 | 17k × $2.1/M = $0.0357 | **$0.06** | $1.80 |
| GLM-5.3 (Together) | 35k × $1.26/M = $0.044 | 17k × $3.96/M = $0.067 | **$0.11** | $3.30 |

Variant: one call per claim, each with all sources (40 calls × 30k tokens = 1.2M input tokens). On gpt-6.2-sol that is $2.40 a day uncached. With cached input at $0.10/M after the first call it falls to about $0.12 + $0.06 = $0.18 of input. Use a single batched call or prompt caching. Even a two-model panel (gpt-6.2-sol + Mistral Large 4) stays at about **$0.30 a day**.

---

## B. Human review in the first weeks

### B1. Newsroom policies

- **AP** (Nieman Lab, 2023-08-16): AI output is "unvetted source material". Staff must apply their own judgment and AP sourcing standards before publishing, and "do not use it to create publishable content". Snippets describe later AP updates requiring disclosure "where generative AI plays a material role". The primary page at ap.org could not be fetched.
- **Reuters** (memo from Galloni and Freedman, 2023-05-14, via Talking Biz News): "A Reuters story is a Reuters story, regardless of who produces it or how it's generated". It commits to "robust disclosures" and says "Be skeptical and verify." Per the fetch summary, **fully automated publication happens only after Reuters journalists judge the technology reliable enough**. This is a direct precedent for a time-limited human gate. Nieman Lab (2026-07-29) says Reuters "requires its journalists to verify any AI-generated claims before publication".
- **BBC** (Nieman Lab 2026-07-29): "No AI-assisted story is published until a journalist reviews and approves it." It uses a "How we used AI" label. The official bbc.co.uk guidance page was blocked. Snippets of a mirror say "active human editorial oversight and approval" and "must not knowingly and materially mislead audiences through any use of AI" (updated 2025-06-23, unverified).
- **Guardian** (same Nieman piece): permitted AI uses must be "subject to human oversight, and receive explicit permission from a senior editor".

### B2. Mechanisms for the approval gate

- **Approval in Slack or Telegram.** n8n Slack "Send and Wait for Response" with Response Type "Approval" gives one-click approve or decline. It records the responder, `approved` and `respondedAt`. It can restrict who may approve. It needs public HTTPS and Slack's signing secret (docs.n8n.io, read). Per snippets, n8n's tool-approval feature supports Telegram, a February 2025 GitHub issue reported Telegram send-and-wait hanging, and a community thread advises an explicit timeout branch. [inference] Approve or reject in Telegram should link to a private review page that shows the script, claim verdicts and an audio player. On timeout the default is **do not publish**.
- **Listening on a phone through a private or unlisted feed.** Transistor (support pages, updated 2026-11-02 and 2026-11-20) offers two options:
  - *Unlisted*: a single random-URL feed that directories are told not to list, which cannot be submitted to Spotify. Available on all plans.
  - *Private*: a unique feed per subscriber that can be revoked individually. Subscriber quotas are Starter 200 and Professional 1,500.
  - The Transistor API manages private subscribers (developers.transistor.fm).
  - [inference] The operator subscribes to the unlisted or private feed in Pocket Casts or Overcast. Episodes reach it before any public feed exists.
- **What to log per episode** [inference; no practitioner source found specifically for podcasts]:
  - the inputs: source list with hashes and fetched text;
  - the script version;
  - per-claim verdict JSON from each verifier model, with model ID and prompt version;
  - the human decision, reviewer and timestamp;
  - the human edits, as a diff between the AI script and the approved script;
  - a TTS check: transcribe the rendered audio with Whisper or another speech-to-text model and diff it against the approved script (word error rate, plus flagged numbers and names);
  - the time from generation to approval.

  The NIST AI RMF Playbook "Measure" guidance recommends tracking oversight, reported errors and overrides (search snippet only; not fetched).
- **Practitioner pattern: shadow mode.** Run the automated gate so it only labels while humans keep reviewing, log disagreements, and send it back to shadow mode after any model or prompt change. These come from blog-quality sources (search snippets: editorialge.com, dev.to). Treat as informal.

### B3. When it is safe to remove the human [inference built on cited statistics]

- **Rule of three** (Statology, 2025-07-29). With zero events in n independent trials, the 95% upper bound on the rate is about 3/n. It requires independent trials with constant probability and n > 30. It is not valid when events cluster. The exact form is 1 − 0.05^(1/n).
- Worked numbers:
  - 14 clean episodes (2 weeks) give an upper bound of only about 21%.
  - 30 clean episodes give 10%.
  - Counting per claim (about 40 claims per episode), 30 episodes ≈ 1,200 claims. Zero material human corrections then bound the per-claim error rate at about 0.25%.
- Proposed exit criteria:
  1. N consecutive episodes, where N ≥ 30 (about one month of daily shows), with zero "material" human corrections. A material correction is a factual change, not a style edit.
  2. The verifier caught every error that a human seeded into a test script, a red-team set of about 20 planted errors.
  3. Zero audio–script mismatches above threshold.
  4. After the gate is removed, keep sampled human review (for example 1 in 7 episodes) and a kill switch. Restore full review after any model, prompt or source-list change. This matches Reuters' "only when reliable enough" stance.

---

## C. Distribution held until review ends

### C1. Spotify

- **Claiming an RSS feed hosted elsewhere** (support.spotify.com, claiming article, read). Go to creators.spotify.com, choose "Find an existing show" → "Somewhere else", and enter the RSS URL. An 8-digit code is emailed to the address in the feed. A show can be claimed only once. **Review time is not stated** on the page, and none was found.
- **AI policy.** There is no AI-disclosure mandate in what I read.
  - The 2026-05-19 newsroom post bans shows that "impersonate another creator or host's likeness without permission", including AI voice cloning, and adds "Verified by Spotify" badges.
  - The 2023-08-18 creators guide says AI output "still need[s] careful human supervision" and points to Platform Rules against "content that is meant to deceive".
  - RSS.com's guide also says Spotify has no mandatory AI disclosure.
  - [inference] Use a clearly synthetic, non-impersonating voice and disclose voluntarily anyway.
- **Partner Program** (support page, no date; newsroom 2026-01-07). Requirements: host on Spotify for Creators (Megaphone users ask their representative, other hosts ask their provider), at least 3 episodes, 2,000 consumption hours and 1,000 audience in 30 days, an eligible market, and a content review. Video is not required, but Premium video revenue needs ad breaks. The January 2026 announcement lowered the thresholds from 12 episodes / 10k hours.
- **Video from third-party hosts.** The Spotify Distribution API was announced 2026-01-07 with Acast, Audioboom, Libsyn, Omny and Podigee. As of 2026-05-14 the live hosts are **Libsyn, Podigee, Audioboom, Audiomeans, Podspace**. Transistor, Buzzsprout, RSS.com and Captivate are not mentioned (creators.spotify.com resource page). Per snippets, Spotify plans to adopt Apple HLS video later in 2026. [inference] For an audio-first show with a static image, video on Spotify brings little. If Spotify monetisation matters later, the host choice matters (Spotify for Creators or a Distribution API host).

### C2. YouTube

- **RSS ingestion** (support.google.com/youtube/answer/13525207, read):
  - Only audio-first RSS podcasts qualify. Ownership is verified by a code sent to the feed email. It is available only in select countries.
  - Titles and descriptions may contain no HTML and no `<` or `>`.
  - Each episode becomes a static-image video made from the show art.
  - **Podcast content cannot contain advertisements.**
  - Episodes upload as private first, and YouTube recommends going public only after all have uploaded. A default visibility can be set.
  - Back-catalogue uploads do not notify subscribers.
  - Ingested audio cannot be updated. "Re-upload from RSS feed" creates a new video.
  - Deleting a video on YouTube does not stop re-ingestion unless the episode is removed from the feed.
  - The playlist is sorted by feed date.
  - Altered or synthetic disclosure is not mentioned.
- **Data API upload instead** (developers.google.com/youtube/v3/docs/videos and /videos/insert, read 2026-12-27):
  - `status.containsSyntheticMedia` "allows the channel owner to disclose that a video contains realistic Altered or Synthetic (A/S) content". It is set on insert or update and is not returned by list.
  - videos.insert uses a "dedicated Video Uploads quota bucket", 1 unit per call, defaulting to 100 uploads a day per project.
  - The page states "Videos uploaded from unverified API projects are not restricted to private viewing mode."
  - Privacy defaults to public if not set.
  - These quota and audit details differ from older documentation. Re-check in the Cloud console before building.
  - [inference] The API path gives control over the synthetic flag, chapters and custom thumbnails, and over a waveform or visual track. RSS ingestion gives none of these.
- **Synthetic disclosure policy** (support.google.com/youtube/answer/14328491, no date). Disclosure is required for *realistic* content: a real person saying something they didn't, altered real events, realistic fake scenes. It is **not required** for "production help like scripts". AI narration with a non-real voice is not explicitly addressed. The flag is set in Studio under "AI use" or via the API. Consistent non-disclosure can mean suspension from the Partner Program. [inference] A synthetic narrator reading real news is probably not "realistic depiction of a real person", but set the flag to be safe. It does not limit reach or monetisation.
- **YPP inauthentic content:**
  - The policy page (answer/1311392) dates the rename from "repetitious" to "inauthentic content" to 2025-07-15. Examples include "AI-generated content made with generic or unoriginal templates giving the impression of mass production" and "image slideshows… or scrolling text with minimal or no narrative, commentary, or educational value".
  - Reused content covers "content that exclusively features readings of other materials you did not originally create".
  - The July 2026 clarification (TechCrunch 2026-07-20; Tubefilter 2026-07-13) defines three demonetisable categories: generic or repetitive (incl. "mass-produced AI content without the creator's own perspective"), unsatisfying or off-putting content, and AI personas presenting as experts on health, legal, financial or **political** topics. An "AI podcast host giving financial tips" is an example.
  - A PCWorld opinion piece (2025-07-10) argued that AI-narrated "podcast" videos run afoul of the policy.
  - [inference] Risk for this show: high on templated news reading with static images. Mitigations: original analysis and commentary in each script (not reading sources aloud), editorial perspective, visual variety, and a disclosed AI host that never presents itself as a human expert. Policy and regulation stories touch "political" topics.

### C3. Apple Podcasts (brief)

The guidelines page (podcasters.apple.com/support/891, no date) says:
- **1.11:** creators "using AI to generate audio or video content", including "synthetic voices", must "prominently disclose this to audiences in the content and metadata for each episode and show".
- **1.12:** no AI "to mislead or deceptively portray real-life events", for example fabricating news stories.

RSS.com's guide notes that Apple does not read RSS.com's AI tag, and suggests a spoken line such as "This episode was created with AI."

### C4. Backlog, and private → public

- **Backlog.** Daniel J. Lewis (The Audacity to Podcast, 2017-10-31) says one episode is enough to be listed. More episodes don't affect Apple's New & Noteworthy, which is editorial. For news shows a multi-episode launch is "almost pointless". Other guides suggest 3–5 for evergreen shows (snippets). [inference] Don't publish weeks of stale daily episodes. Launch with the current day, optionally plus 2–3 recent ones, and an evergreen trailer that explains the AI process and the human review.
- **Private → public (Transistor):**
  - An unlisted show is made public by unchecking a box, and only Owner or Admin can do it. The unlisted feed URL is random and the "old public URL stops working". [inference] Going public changes the feed URL, so subscribe directories only after going public.
  - A private (per-subscriber) show must be switched by Transistor staff.
  - Neither page says whether episodes are preserved. [inference] Nothing indicates deletion, but confirm with support@transistor.fm.
  - On YouTube, back-catalogue ingestion can include all existing episodes or only those after a date.

### C5. Hosts: AI policies and publishing APIs

| Host | AI-content policy found | Publishing API |
|---|---|---|
| Transistor | None found (searched) | Yes: `POST /v1/episodes` (draft), `authorize_upload` + PUT (≤5GB), `PATCH /publish` with status published, scheduled or draft; private-subscriber endpoints; 10 requests / 10 s (developers.transistor.fm) |
| Buzzsprout | No formal policy found. Its blog recommends human checking and notes disclosure rules (snippet) | Yes: create episode (`private: true` by default), multipart upload, PATCH `private: false` to publish; token or OAuth (github.com/buzzsprout/buzzsprout-api) |
| RSS.com | Permits AI-assisted and fully AI-generated shows. Asks "Does this episode include AI content?" and writes an AI label to the feed (help.rss.com) | Yes on the Max plan (or legacy Networks): episodes, audio upload, transcripts, chapters; no analytics (help.rss.com API Access). Snippets say beta |
| Captivate | No formal policy found. Assistant page philosophy only (snippet) | API exists (POST /shows/{id}/media, POST /episodes) per third-party transcriptions and an npm client; official docs not read |

Also from snippets: Podbean's terms require creators to review and approve AI output before publishing. Acast requires disclosure of AI voice replication.

---

## Source list

| # | URL | Title | Publisher | Date | Read | Claim |
|---|---|---|---|---|---|---|
| 1 | https://developers.openai.com/api/docs/pricing | API Pricing | OpenAI | ≥2026-07-30 | Full | gpt-6.x IDs and prices |
| 2 | https://developers.openai.com/api/docs/models | Models | OpenAI | n.d. | Full | 1.05M context, 128K output; Astra recommended |
| 3 | https://developers.openai.com/api/docs/guides/structured-outputs | Structured Outputs | OpenAI | n.d. | Partial (100k/156k) | Strict JSON schema, refusals excepted |
| 4 | https://openai.com/api/pricing/ | Pricing | OpenAI | 2026 | Full | Now shows seats only |
| 5 | https://aistudio.google.com/docs/pricing | Gemini API pricing | Google | n.d. | Partial (100k/124k) | Gemini 4 prices; 3.8 Flash doubles 2027-01-01 |
| 6 | https://aistudio.google.com/docs/models | Models | Google | n.d. | Full | 1M context for 4-carbon, neon, helium |
| 7 | https://aistudio.google.com/docs/structured-output | Structured outputs | Google | API rev 2026-05-20 | Full | response_format schema, subset of JSON Schema |
| 8 | https://docs.mistral.ai/inference/pricing | Pricing | Mistral | n.d. | Full | Large 4 $0.7/$2.1; hosted GLM and DeepSeek |
| 9 | https://mistral.ai/pricing | Pricing | Mistral | 2026 | Full | "Mistral Large" $0.5/$1.5 (conflicts with #8) |
| 10 | https://docs.mistral.ai/inference/conversations/structured-output/custom | Custom Structured Outputs | Mistral | n.d. | Full | json_schema, strict |
| 11 | https://www.together.ai/pricing | Pricing | Together AI | n.d. | Full | Open-weight serverless prices |
| 12 | https://arxiv.org/abs/2404.13076 | LLM Evaluators Recognize and Favor Their Own Generations | arXiv / NeurIPS | 2024-04-15 | Abstract | Self-recognition causes self-preference |
| 13 | https://arxiv.org/abs/2410.21819 | Self-Preference Bias in LLM-as-a-Judge | arXiv | 2024-10-29 / 2025-06-21 | Abstract | Bias tied to low perplexity |
| 14 | https://arxiv.org/abs/2609.17857 | Who Judges Matters | arXiv | 2026-09-15 | Abstract | Same-family lift 3.4–8.4 pp |
| 15 | https://arxiv.org/abs/2604.22891 | Quantifying and Mitigating SPB of LLM Judges | arXiv | 2026-06-02 (v4) | Abstract | Capability does not mean low bias; −31.5% with mitigation |
| 16 | https://arxiv.org/abs/2604.23178 | Judging the Judges | arXiv / TMLR | 2026-06-24 (v2) | Abstract | Debiased mid-tier judge beats frontier judge |
| 17 | https://arxiv.org/abs/2305.14251 | FActScore | arXiv / EMNLP | 2023 | Abstract | Atomic facts, <2% estimator error |
| 18 | https://arxiv.org/abs/2403.18802 | Long-form factuality (SAFE) | arXiv / NeurIPS | 2024-11-07 (v4) | Abstract | 72% human agreement, >20× cheaper |
| 19 | https://arxiv.org/abs/2404.10774 | MiniCheck | arXiv / EMNLP | 2024-10-01 (v2) | Abstract | GPT-4-level at 400× lower cost |
| 20 | https://llm-aggrefact.github.io/ | LLM-AggreFact leaderboard | UT Austin | n.d. | Full | Bespoke-MiniCheck-7B 77.4, near frontier |
| 21 | https://arxiv.org/abs/2502.10855 | Towards Effective Extraction and Evaluation of Factual Claims (Claimify) | arXiv / ACL | 2025-06-06 (v2) | Abstract | Ambiguity-aware claim extraction |
| 22 | https://www.niemanlab.org/2023/08/not-a-replacement-of-journalists-in-any-way-ap-clarifies-standards-around-generative-ai/ | AP clarifies standards | Nieman Lab | 2023-08-16 | Full | AI output is unvetted source material |
| 23 | https://talkingbiznews.com/media-news/what-reuters-is-telling-its-journalists-about-using-artificial-intelligence/ | What Reuters is telling its journalists about AI | Talking Biz News | 2023-05-14 | Full | Verify; automation only once reliable |
| 24 | https://niemanlab.org/2026/07/how-three-newsrooms-are-charting-different-paths-for-ai-use | How three newsrooms are charting different paths for AI use | Nieman Lab | 2026-07-29 | Full | BBC, Reuters and Guardian human approval |
| 25 | https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.slack/approvals | Slack approvals | n8n | n.d. | Full | One-click approve, responder logged |
| 26 | https://support.transistor.fm/en/article/whats-the-difference-between-unlisted-podcasts-and-private-podcasts-1x6pegc/ | Unlisted vs private | Transistor | 2026-11-20 | Full | Private feeds, quotas, switching |
| 27 | https://support.transistor.fm/en/article/how-to-use-the-unlisted-podcasts-feature-5kax2i | Unlisted podcasts | Transistor | 2026-11-02 | Full | Can't submit unlisted to Spotify; uncheck to go public |
| 28 | https://developers.transistor.fm/ | Transistor API | Transistor | n.d. | Full | Create, upload, publish, subscribers |
| 29 | https://www.statology.org/a-concise-guide-to-the-statistical-rule-of-three/ | Rule of three | Statology | 2025-07-29 | Full | 3/n upper bound |
| 30 | https://support.spotify.com/us/creators/article/claiming-your-podcast-on-spotify-for-creators/ | Claiming your podcast | Spotify | n.d. | Full | RSS claim with 8-digit code |
| 31 | https://newsroom.spotify.com/2026-05-19/podcast-verification-trust-creators-listeners/ | Podcast verification | Spotify | 2026-05-19 | Full | Impersonation ban; no AI label rule |
| 32 | https://creators.spotify.com/resources/create/ai-in-podcasting | AI in podcasting | Spotify | 2023-08-18 | Full | Human supervision advised |
| 33 | https://support.spotify.com/us/creators/article/spotify-partner-program/ | Spotify Partner Program | Spotify | n.d. | Full | Must host on Spotify for Creators; thresholds |
| 34 | https://newsroom.spotify.com/2026-01-07/spotify-partner-program-updates | Partner Program updates | Spotify | 2026-01-07 | Full | Lower thresholds; Distribution API announced |
| 35 | https://creators.spotify.com/resources/expanding-video-partners-and-platforms | Expanding video partners | Spotify | 2026-05-14 | Full | 5 hosts live on Distribution API |
| 36 | https://support.google.com/youtube/answer/13525207?hl=en | Deliver podcasts using an RSS feed | YouTube | n.d. | Full | Static image, no ads, upload rules |
| 37 | https://developers.google.com/youtube/v3/docs/videos | Videos resource | Google | n.d. | Full | containsSyntheticMedia |
| 38 | https://developers.google.com/youtube/v3/docs/videos/insert | Videos: insert | Google | n.d. | Full | Uploads quota bucket, 100/day |
| 39 | https://support.google.com/youtube/answer/14328491?hl=en | Disclosing altered or synthetic content | YouTube | n.d. | Full | When disclosure is required; Studio "AI use" |
| 40 | https://support.google.com/youtube/answer/1311392?hl=en | YPP policies | YouTube | 2025-07-15 update | Full | Inauthentic and reused content |
| 41 | https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/ | YouTube clarifies AI slop policies | TechCrunch | 2026-07-20 | Full | Three categories, effective 2026-07-16 |
| 42 | https://www.tubefilter.com/2026/07/13/youtube-inauthentic-content-monetization-policy-update/ | Inauthentic content update | Tubefilter | 2026-07-13 | Full | AI podcast host example |
| 43 | https://www.pcworld.com/article/2845159/youtube-cracks-down-on-ai-slop-while-enabling-ai-slop.html | YouTube cracks down on AI slop | PCWorld (opinion) | 2025-07-10 | Full | AI-narrated podcasts violate the policy |
| 44 | https://podcasters.apple.com/support/891-content-and-subscription-guidelines | Content requirements | Apple | n.d. | Full | 1.11 disclosure, 1.12 no fabrication |
| 45 | https://help.rss.com/en/support/solutions/articles/44002518955-ai-generated-content-in-podcasting | AI-generated content | RSS.com | Oct (year not shown) | Full | AI allowed; per-episode flag |
| 46 | https://help.rss.com/en/support/solutions/articles/44002773969 | Guidelines for labeling AI content | RSS.com | Oct 23 (year not shown) | Full | Platform requirements summary |
| 47 | https://help.rss.com/en/support/solutions/articles/44002648949-api-access | API Access | RSS.com | Nov 6 (year not shown) | Full | API on Max plan |
| 48 | https://github.com/buzzsprout/buzzsprout-api | Buzzsprout API | Buzzsprout | n.d. | Full | Create, upload, publish flow |
| 49 | https://theaudacitytopodcast.com/?p=14564 | Should you launch with multiple episodes? | Daniel J. Lewis | 2017-10-31 | Full | Backlog pointless for news shows |

## Unread / snippet-only

- https://www.bbc.co.uk/editorialguidelines/guidance/use-of-artificial-intelligence: fetch tool blocked ("unable to fetch"). Its content is known only from snippets of a pages.dev mirror (not trusted).
- https://www.ap.org/the-definitive-source/behind-the-news/standards-around-generative-ai/: fetch tool blocked.
- https://support.spotify.com/us/creators/article/getting-started-with-spotify-for-creators/: 404.
- https://transistor.fm/private-podcasts/: 404.
- https://www.cio.com/article/4235497/human-in-the-loop-is-an-engineering-problem.html: 404.
- https://dev.to/tm_gunderson_9cff63a7ba/... (n8n approval-gate post): 404.
- The Together structured-outputs docs, n8n Telegram/HITL docs, NIST AI RMF Playbook, Captivate official API docs (docs.captivate.fm) and RSS.com API docs (api.rss.com/v4/docs) were snippet-only, not fetched.
- AP's later standards update and the Reuters current handbook were seen only as secondary snippets.
- Not found: Spotify claim review time; whether YouTube RSS ingestion can set the AI flag (the page is silent); whether Transistor keeps episodes when switching private to public; Apple or Spotify private-feed support for externally hosted shows; any practitioner source on diffing a Whisper transcript against the script.
- Page dates: many official pages show no "last updated" date, so prices are as of the 2026-12-27 fetch.

## Red flags

- No fetched page contained instructions aimed at an AI reader.
- The BBC guidance appeared in search on a `bbcbreakingnews.pages.dev` mirror, an unofficial domain. It was not used as a primary source.
- Conflicting data:
  - Mistral Large price: $0.5/$1.5 on mistral.ai vs $0.7/$2.1 for Large 4 on the docs.
  - YouTube API quota and audit statements differ from older documentation; verify in the console.
  - The YPP update date: the policy page says 2025-07-15, and the 2026 coverage describes a further clarification on 2026-07-16.
- Some search summaries cited figures (for example "35.4% of new podcast feeds AI-generated"; YouTube terminating 16 channels in January 2026) that I did not verify on a primary page. They are excluded from the findings.
