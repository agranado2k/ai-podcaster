# Survey B: Open-source TTS + Spotify/YouTube distribution for an unattended daily AI-news podcast

Research date: 2026-12-26. Method: web search + web fetch only. The fetch tool returns a model summary of each page, not raw HTML, so "read in full" means the whole page was processed through that summary. Anything marked **[inference]** is my own reasoning, not a sourced claim.

---

## 1. Sources

### S1. Artificial Analysis: Speech Arena Leaderboard (open weights)
- URL: https://artificialanalysis.ai/text-to-speech/leaderboard/open-weights
- Publisher: Artificial Analysis. Date: no timestamp; "© 2026"; newest listed models are from Oct 2026. Kind: **new / canon** (de facto benchmark).
- Read status: read in full.
- Claims: a blind-preference Elo ranking of 20 open-weights models. The top five are Fish Audio Drama 3 (1281), Fish Audio Drama 3 Preview (1240), Breeze TTS 2 (1234), Ming-3.0-tts (1175) and Phonon 31M English (1105). Further down: Fish S2 Pro 1101, Voxtral TTS 1095, Kokoro 82M v1.0 1060 (5,800 samples, the most of any model), Higgs Audio V3 1031, Chatterbox 1021, Zonos 1000 (the anchor), VibeVoice 1.5B 957, XTTS v2 915 and StyleTTS 2 885. Dia, Orpheus, F5-TTS, Qwen3-TTS and Kyutai are not listed. The page does not show licenses. It only defines an "Open Weights Commercial" filter.

### S2. Kokoro-82M model card
- URL: https://huggingface.co/hexgrad/Kokoro-82M
- Publisher: hexgrad (Hugging Face). Dates: v1.0 on 2025-01-27, v0.19 on 2024-12-25. Kind: **practice** (primary).
- Read status: read in full.
- Claims: Apache-2.0 weights and 82M parameters. It uses a StyleTTS 2 + ISTFTNet architecture with no diffusion. v1.0 has 8 languages and 54 preset voices, and there is no voice cloning. It was trained on a few hundred hours of "permissive/non-copyrighted" audio for about $1,000 (1,000 A100-hours). Hosted API pricing was under $1 per million characters (about 1,000 characters ≈ 1 minute of audio). The card does not mention watermarking or CPU benchmarks.

### S3. CPU benchmark: Kokoro-82M vs Supertonic-3
- URL: https://raw.githubusercontent.com/gauravvij/kokoro-tts-vs-supertonic-3-tts/main/results/benchmark_report.md
- Publisher: GitHub user gauravvij (independent). Date: 2026-07-06. Kind: **new** (practice evidence; single run, not peer reviewed).
- Read status: read in full.
- Claims: the test ran on a 4-core Xeon 8272CL with 15.6 GB RAM, CPU only. Kokoro's mean real-time factor (RTF) was 0.665 with PyTorch and 0.642 with ONNX, about 1.5–1.6× faster than real time. On the longest inputs (1,712 characters) the ONNX RTF was 0.52. Kokoro's predicted MOS (UTMOS) was 4.46 for PyTorch and 4.44 for ONNX. Supertonic-3 was faster (RTF 0.12–0.24), but the 2-step mode scored MOS 1.53 and was "audibly robotic".

### S4. Resemble AI Chatterbox repository
- URL: https://github.com/resemble-ai/chatterbox
- Publisher: Resemble AI. Date: deprecation notice says August 2026. Kind: **practice / dissent** (a maintenance failure).
- Read status: read in full.
- Claims: "As of August 2026, Chatterbox is retired research and is no longer maintained." The code stays MIT-licensed. Variants are Turbo (350M, English, paralinguistic tags, 1-step decoder), Nano (110M, English, "3x realtime on 8 CPU cores"), Multilingual V3 (500M, 23+ languages) and the original (500M). Every output carries Resemble's imperceptible PerTh watermark, which the repo says survives MP3 compression. The only rule on cloning is "Don't use this model to do bad things". Fine-tuning needs a "consenting speaker". I did not separately verify the license of the weights.

### S5. Microsoft VibeVoice repository
- URL: https://github.com/microsoft/VibeVoice
- Publisher: Microsoft. Dates: TTS released 2025-08-25, TTS code removed 2025-09-05, Realtime-0.5B released 2025-12-03; ASR releases ran through 2026-09-03. Kind: **dissent / new**.
- Read status: read in full.
- Claims: the license is MIT, but the repo says the model is "intended for research and development purposes only" and "We do not recommend using VibeVoice in commercial or real-world applications". Microsoft removed the TTS code after misuse "inconsistent with the stated intent". The TTS supported up to 90 minutes with 4 speakers. Realtime-0.5B handles about 10 minutes of long-form speech. The repo mentions no watermark and recommends disclosure as "best practice".

### S6. Modal blog: "Open-source TTS" overview
- URL: https://modal.com/blog/open-source-tts
- Publisher: Modal. Date: 2025-08-06. Kind: **practice** (vendor survey; already cited in the build spec).
- Read status: read in full.
- Claims: lists licenses and sizes:
  - Higgs Audio V2: Apache 2.0, 5.77B. This conflicts with S7.
  - Kokoro: Apache 2.0, 82M, weaker naturalness, no cloning.
  - Dia: Apache 2.0, 1.6B, English, dialogue and non-verbal tags.
  - Chatterbox: MIT, 0.5B. Recommended as the starting point.
  - Orpheus: Apache 2.0, 3B/1B/400M/150M, streaming, 100k+ hours of English training data.
  - Sesame CSM: Apache 2.0, 1B, "not the most natural".

  The post gives no latency, VRAM or cost figures for any model.

### S7. Boson Higgs Audio 2 license file
- URL: https://huggingface.co/bosonai/higgs-audio-v2-generation-3B-base/blob/main/LICENSE (model card: https://huggingface.co/bosonai/higgs-audio-v2-generation-3B-base)
- Publisher: Boson AI. Date: license version 2025-06-20. Kind: **canon** (legal primary).
- Read status: read in full (license and model card).
- Claims: the weights are under the "Boson Higgs Audio 2 Community License", which is built on the Llama 3 Community License. It is not Apache 2.0, which contradicts S6. Commercial use is allowed until a product passes 100,000 annual active users; beyond that you need an expanded license, granted at Boson's sole discretion. Required attribution: "Built with Higgs Materials licensed from Boson AI USA, Inc." and a NOTICE file. Outputs may not be used to improve other LLMs. Model card evals: Seed-TTS WER 2.44; a 75.7% win rate over gpt-4o-mini-tts on emotions.

### S8. Mistral Voxtral-4B-TTS-2603 and Kyutai TTS-1.6B model cards
- URLs: https://huggingface.co/mistralai/Voxtral-4B-TTS-2603 and https://huggingface.co/kyutai/tts-1.6b-en_fr
- Publishers: Mistral AI; Kyutai. Dates: Voxtral paper 2026-03-26; Kyutai paper 2025-09-10. Kind: **new**.
- Read status: both read in full.
- Voxtral: weights are **CC-BY-NC-4.0 (non-commercial)**, "inherited" from the voice references. About 4B parameters, needs at least 16 GB VRAM, RTF 0.103 at a single request on an H200, 9 languages, 20 preset voices.
- Kyutai: weights are **CC-BY 4.0**, about 1.8B parameters, English and French. It streams and reaches "75x" throughput with batching. It uses precomputed voice embeddings rather than open cloning. It deliberately ships **no watermark**, because the developers argue watermarks are trivially removable in open models.

### S9. Fish Audio S2 Pro license (search-result level)
- URL: https://huggingface.co/fishaudio/s2-pro/blob/main/LICENSE.md
- Publisher: Fish Audio. Date: the ScanCode entry is keyed "fish-audio-research-2026-03-07". Kind: **canon** (legal).
- Read status: **partially**. Known only from search-result snippets; I did not fetch the page.
- Claims (per snippets): the "Fish Audio Research License" allows research and non-commercial use. Commercial use needs a separate written agreement (business@fish.audio). I did not check whether the Drama 3 models, the leaderboard leaders, use the same license. [inference] Very likely, but unverified.

### S10. YouTube Help: "Deliver podcasts using an RSS feed" + "RSS feed delivery available locations"
- URLs: https://support.google.com/youtube/answer/13525207 and https://support.google.com/youtube/answer/14106258
- Publisher: Google/YouTube. Date: undated ("©2026"). Kind: **practice** (primary).
- Read status: both read in full.
- Claims: YouTube creates one video per episode, using **the show art as a static image**. New episodes upload automatically. During setup uploads are private, then the default is public (configurable to private or unlisted). Titles and descriptions must contain no HTML or "<" / ">". Published audio cannot be edited; a re-upload creates a new video and makes the old one private. Feed show-detail changes do not sync. A video deleted on YouTube gets re-uploaded unless the episode is also removed from the feed. "Podcast content … cannot contain advertisements" (see open questions). Ownership is verified by a code sent to the feed email. The page does not mention AI or synthetic disclosure for RSS uploads. Availability: **98 countries/regions**, including the US, UK, Ireland, Portugal, Spain, France, Germany and the Netherlands. The country is taken from the channel owner.

### S11. YouTube Help: altered or synthetic content disclosure
- URL: https://support.google.com/youtube/answer/14328491
- Publisher: Google/YouTube. Date: undated ("©2026"). Kind: **canon / practice**.
- Read status: read in full.
- When disclosure is required: for *realistic* content that makes a real person appear to say or do something they did not, alters real events, creates realistic fake scenes, or uses AI music as the main focus.
- When it is not required (examples): voice or audio repair, captions, and "Cloning one's own voice to create voice overs or dubs".
- How to set it: in YouTube Studio, upload → Attributes → "AI use" Yes/No. The page names no API and says nothing about RSS. For non-music AI audio, the label appears in the expanded description. Disclosure "won't limit a video's audience or affect its eligibility to earn money". Consistent non-disclosure can lead to removal or YPP suspension.

### S12. YouTube channel monetization policies + TechCrunch on the July 2026 clarification
- URLs: https://support.google.com/youtube/answer/1311392 (policy) and https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/
- Publishers: Google/YouTube; TechCrunch. Dates: policy notice 2025-07-15; clarification rolled out 2026-07-16, reported 2026-07-20. Kind: **canon + new**.
- Read status: both read in full.
- 2025: the "repetitious content" policy was renamed "inauthentic content".
- Non-monetizable examples quoted from the policy:
  - "AI-generated content made with generic or unoriginal templates giving the impression of mass production"
  - "Image slideshows, templated storylines, or scrolling text with minimal or no narrative, commentary, or educational value"
  - "Content that exclusively features readings of other materials you did not originally create"
- 2026: the policy split into three buckets: generic/repetitive/template content; off-putting content; and AI personas of real people on sensitive topics (finance, legal, health). Too much content in any bucket costs the channel monetization. Neither source mentions podcasts.

### S13. Spotify newsroom: podcast verification (2026-05-19) + Spotify Platform Rules
- URLs: https://newsroom.spotify.com/2026-05-19/podcast-verification-trust-creators-listeners/ and https://www.spotify.com/safetyandprivacy/platform-rules/
- Publisher: Spotify. Dates: 2026-05-19; the rules page is undated ("©2026"). Kind: **new / canon**.
- Read status: both read in full. The rules page was served in German; quotes are summarized in English.
- "Verified by Spotify" badge: eligibility needs "sustained listener activity", good policy standing, and "verified audience authenticity".
- Impersonation: "Spotify will remove podcast shows and content that impersonate another creator or host's likeness without permission", whether by AI voice cloning or otherwise.
- **No AI-disclosure requirement for podcasts** appears in either page.
- Platform Rules forbid misleading impersonation, and synthetic media "presented as authentic" where it poses risk. There is no explicit spam or repetition rule.

### S14. Spotify for Creators: RSS feed help + video partners announcement
- URLs: https://support.spotify.com/us/creators/article/your-rss-feed/ and https://creators.spotify.com/resources/news/expanding-video-partners-and-platforms (2026-05-14)
- Publisher: Spotify. Kind: **practice**.
- Read status: both read in full. A third page ("publishing video episodes if you're not hosted with Spotify") returned "page not found" when fetched.
- RSS: shows hosted elsewhere get their RSS from their host. The feed email is public.
- Video: video is **not** delivered via RSS. It is uploaded directly to Spotify through partner hosts' API integrations. As of 2026-05-14 those hosts are Libsyn, Podigee, Audioboom, Audiomeans and Podspace. **Transistor, RSS.com and Buzzsprout are not listed.** RSS stays the audio path.
- Spotify Partner Program: the eligibility threshold dropped from 2,000 to 1,000 engaged listeners in January 2026. That figure comes from search snippets (PPC Land, Tubefilter); I did not fetch the Spotify page.

### S15. Castos: AI content disclosure (Podcasting 2.0 `podcast:txt`)
- URL: https://castos.com/ai-content-disclosure/
- Publisher: Castos (podcast host). Date: 2026-11-05. Kind: **new / practice**.
- Read status: read in full.
- Claims: Castos writes `<podcast:txt purpose="ai-content">` into the feed. An episode marked Yes also sets the show-level value to true; the article gives no full value format. RSS.com added the same prompt in March 2026, and Spreaker uses the same tag. As far as Castos knows, **no major app displays a label from this tag**, and Apple has announced no plans to. Disclosure is self-declared and unchecked.
- From search snippets only (not fetched): Podcasting 2.0 GitHub discussions #663 and #669 proposed dedicated AI or disclosure tags, and none has reached consensus.

### S16. Podnews: LUFS/LKFS for podcasters
- URL: https://podnews.net/article/lufs-lkfs-for-podcasters
- Publisher: Podnews. Dates: last modified 2026-10-09, first published 2018. Kind: **canon**.
- Read status: read in full.
- Claims: Apple targets −16 LUFS ±1 with true peak ≤ −1 dBTP. Spotify targets −14 LUFS and YouTube −14 LUFS, but "most podcasters still produce −16". Mono files should be mixed about 3 dB quieter (−19 LUFS mono ≈ −16 LUFS stereo). Auphonic does not apply that mono offset; ffmpeg has a dualmono option.

### S17. Indicator: "This podcast company went all in on AI. It shows."
- URL: https://indicator.media/p/this-podcast-company-went-all-in-on-ai-it-shows
- Publisher: Indicator (Alexios Mantzarlis). Date: 2025-09-24. Kind: **dissent**.
- Read status: **partially** (paywalled after the intro).
- Claims: Inception Point AI / Quiet Please runs 4,749 shows on Spreaker and puts out about 3,000 episodes a week, claiming 10M downloads. The reviewer heard 19 episodes (about 202 minutes) and found "startling groans", randomly repeated words and incomprehensible sentences. The content was described as metaphor-heavy restatement of basics.
- From search snippets only (not fetched): a Bloomberg item citing Podcast Index found 39% of 10,871 new feeds over 9 days showed signs of being AI-generated.

### S18. Pricing and runner specs (supporting)
- Modal pricing: https://modal.com/pricing (undated, ©2026; read in full).
  - GPUs: T4 $0.000150/s (≈$0.54/h), L4 $0.000206/s (≈$0.74/h), A10 ≈$0.99/h, A100-40GB ≈$2.19/h, H100 ≈$4.29/h.
  - CPU: $0.0000131 per physical core per second.
  - Starter plan includes $30/month in credits.
- GitHub-hosted runners: https://docs.github.com/en/actions/reference/runners/github-hosted-runners (read in full).
  - `ubuntu-latest`: 4 vCPU / 16 GB for public repos; **2 vCPU / 8 GB for private repos**; 14 GB SSD.
  - GPU runners are larger runners, available only on Team/Enterprise plans.
- Replicate and RunPod pricing were **not fetched**. No figures are given for them.

Not verified (named in the brief, no primary source read): the F5-TTS, Orpheus, Dia and StyleTTS2 licenses (Orpheus, Dia and CSM appear only via S6); Piper's license (search snippets say the original MIT repo was archived on 2025-10-06 and active development moved to OHF-Voice/piper1-gpl under GPL-3.0, but I did not fetch the repo); Qwen3-TTS; and Coqui XTTS-v2's license (not read).

---

## 2. TTS candidate comparison

| Model | License (weights) | Commercial use? | Quality evidence | Hardware | Speed | Long-form / other notes |
|---|---|---|---|---|---|---|
| **Kokoro-82M v1.0** | Apache-2.0 (S2) | Yes | AA open-weights Elo 1060, rank ~10, most samples (S1); UTMOS 4.44–4.46 (S3) | **CPU OK**; 82M parameters | RTF ≈0.64 on 4-core Xeon (S3) | Preset voices only, no cloning. No watermark. Single developer; v1.0 dates from Jan 2025. Long text has to be chunked [inference: the model processes limited-length phoneme sequences]. |
| **Chatterbox (Turbo/Nano/ML V3)** | MIT code (S4); weights license not verified | Probably yes [inference] | AA Elo 1021 (S1); Modal's recommended starting point (S6) | Nano is for CPU; Turbo needs less VRAM (no figures) | Nano 3× realtime on 8 cores (S4) | **Retired Aug 2026, unmaintained.** PerTh watermark on every output. Zero-shot cloning with no technical restriction. |
| **Higgs Audio V2 / V3** | Boson Community License, Llama-3-based (S7) | Yes, up to 100k annual active users; attribution required | V3 AA Elo 1031 (S1); V2 Seed-TTS WER 2.44 (S7) | ~6B parameters (V2) → GPU needed | Not stated | Strong expressiveness and multi-speaker. Modal's "Apache 2.0" label is wrong per the license file. |
| **Fish Audio S2 Pro / Drama 3** | Fish Audio Research License (S9) | **No** without a written deal | AA #1 (Drama 3, 1281) and #6 (S2 Pro, 1101) | GPU | n/a | Top quality but non-commercial. Drama 3 license unverified. |
| **Breeze TTS 2** | Not checked | Unknown | AA #3, Elo 1234 (S1) | n/a | n/a | Released Aug 2026. Needs a license check. |
| **Voxtral TTS 4B** | CC-BY-NC-4.0 (S8) | **No** | AA Elo 1095 (S1) | ≥16 GB VRAM | RTF 0.10 on H200 | Non-commercial because of its voice references. |
| **Kyutai TTS 1.6B** | CC-BY 4.0 (S8) | Yes, with attribution [inference from CC-BY] | Not on AA open list | GPU (no figures) | Streaming; 75× throughput when batched | English/French. Curated voice embeddings, no open cloning. **No watermark by design.** |
| **VibeVoice 1.5B / Realtime-0.5B** | MIT, but "research and development purposes only" (S5) | Not recommended by Microsoft | AA Elo 957 (S1) | GPU; CPU BitNet build exists only for ASR | n/a | TTS code removed for misuse. Up to 90 min / 4 speakers; Realtime about 10 min. |
| **Dia 1.6B** | Apache-2.0 per S6 (not verified at source) | Yes per S6 | Not on AA list | GPU [inference] | n/a | Built for dialogue with non-verbal tags. Better suited to a two-host format. |
| **Orpheus 3B/1B/400M/150M** | Apache-2.0 per S6 (not verified) | Yes per S6 | Not on AA list | GPU for 3B [inference] | Streaming | Trained on 100k+ hours of English. |
| **Sesame CSM 1B** | Apache-2.0 per S6 | Yes per S6 | "Not the most natural" (S6) | GPU [inference] | n/a | Conversational, two speakers. |
| **XTTS-v2 (Coqui)** | Not read | Not verified | AA Elo 915 (S1) | GPU [inference] | n/a | Released Nov 2023. Ranks low. |
| **StyleTTS 2** | Not read | Not verified | AA Elo 885 (S1) | Light | n/a | Kokoro's architecture is derived from it. |
| **Piper** | GPL-3.0 for the active fork (snippets only) | Yes, but GPL obligations apply | Not on AA list | Raspberry-Pi class CPU | Very fast [snippet] | Original repo archived 2025-10-06 [snippet]. Lower naturalness [inference]. |
| F5-TTS, Qwen3-TTS, Phonon 31M, Ming-3.0 | Not read | Unknown | Phonon 1105 and Ming 1175 on AA | n/a | n/a | Worth checking: Phonon 31M is tiny and English-only, so it may run on CPU [inference]. |

**Is CPU-only on GitHub Actions realistic for ~10 min of audio?** [inference from S3 + S18]
- On a public repo, Kokoro at RTF ≈0.65 on 4 vCPU means about 6.5 minutes of synthesis for 10 minutes of audio.
- A private repo has only 2 vCPU, so expect roughly 10–15 minutes, still inside normal job limits. Model download (about 330 MB) and cold start add a few minutes.
- Kokoro is realistic on a CPU runner. Chatterbox Nano (3× realtime on 8 cores) is borderline-feasible on 2–4 cores but is unmaintained. Higgs, Fish, Voxtral and VibeVoice-class models need a GPU.

**Hosted-GPU cost per episode** [inference from Modal pricing, S18]
- An L4 at $0.74/h for about 5 minutes (cold start, model load, and 10 minutes of audio at RTF ≈0.2–0.5) comes to about **$0.06 per episode**. An A100-80GB for 5 minutes is about $0.22.
- That works out to roughly $2–7 per month, well inside Modal's $30/month Starter credit. I fetched no figures for Replicate or RunPod.

---

## 3. Distribution findings (Spotify and YouTube)

- **Spotify audio**: delivered via RSS from any host (S14). Spotify has **no podcast AI-disclosure requirement** today (S13). Its rules target impersonation and synthetic media "presented as authentic". A stock or own voice with clear disclosure fits the rules [inference]. Verified badges reward audience authenticity, so an AI show without listeners will not get one.
- **Spotify video**: not via RSS. It requires one of the partner hosts (Libsyn, Podigee, Audioboom, Audiomeans, Podspace as of May 2026) or Spotify's own hosting (S14). This matters if Transistor is the chosen host [inference].
- **YouTube via RSS**:
  - Available in 98 countries/regions, including the EU and the US.
  - Episodes are rendered as **static show-art videos**.
  - Videos are one-shot and immutable; corrections need a re-upload.
  - The RSS help page says nothing about the "AI use" disclosure field. That field is set in Studio and, per its page, is only *required* for realistic depictions. A narrator's synthetic voice is not a listed trigger (S10, S11).
- **YouTube monetization risk**: a daily, templated, static-image, AI-voiced show that mostly reads summaries of other outlets' reporting matches several quoted non-monetizable examples (S12). Being ineligible for monetization does not remove a video from the platform. At launch there are no ads, so the immediate risk is low; the risk applies to future ads [inference].
- **Loudness**: produce −16 LUFS integrated with true peak ≤ −1 dBTP for stereo, or about −19 LUFS for mono (S16). Spotify and YouTube normalize to −14 LUFS themselves.
- **AI disclosure in the feed**: there is no standard tag. The de facto tag is `<podcast:txt purpose="ai-content">` (Castos, RSS.com, Spreaker), and no major app displays it (S15). Disclosure in the audio, show notes and description remains the reliable channel [inference].

---

## 4. Schools of practice

1. **CPU-first, permissive small model (Kokoro + ffmpeg on the CI runner).** Zero GPU cost, Apache-2.0, a mid-table but proven arena rank. HyperFeeder-style and n8n pipelines use it. The trade-offs are no cloning, a less natural voice, and one-person maintenance.
2. **Serverless GPU with a larger expressive model (Higgs, Chatterbox, Orpheus, Dia on Modal).** Better prosody and multi-speaker support for a few cents per episode. The trade-offs are cold starts, license fine print (Higgs MAU cap and attribution) and maintenance risk (Chatterbox retired).
3. **Top-of-leaderboard open weights under research licenses (Fish, Voxtral, VibeVoice).** The best quality, but they are not legally usable for a show that may carry ads later, unless you sign a commercial deal. Not viable for this project's "allow ads later" constraint [inference].
4. **Watermark stance split.** Resemble watermarks every output (PerTh). Kyutai argues watermarks are pointless in open models and ships none. Kokoro and Microsoft are silent. For EU AI Act Art. 50 "machine-readable marking", this split matters (see open questions).

## 5. Emerging (last ~18 months)

- A rapid turnover of open-weights leaders in Oct 2026: Fish Drama 3, Breeze TTS 2, Ming-3.0 and Phonon 31M (S1). Tiny English models like Phonon 31M may beat Kokoro on CPU [inference; unverified].
- Big-lab open TTS withdrawals and retirements: VibeVoice code was pulled in Sep 2025, and Chatterbox was retired in Aug 2026. Projects should expect this churn.
- Platform shifts toward authenticity: YouTube's inauthentic-content policy (2025) and its three-bucket clarification (Jul 2026); Spotify's verified badges and impersonation ban (May 2026).
- Feed-level AI disclosure through `podcast:txt purpose="ai-content"` (Castos and RSS.com in 2026), still with no app-side display.
- Spotify video moving off RSS onto direct API uploads through partner hosts.

## 6. Open questions

- Is the license on the Chatterbox *weights* (not the code) also MIT? And does the Aug 2026 retirement affect weight availability?
- What are the licenses for Breeze TTS 2, Phonon 31M, Ming-3.0 and Fish Drama 3? Any could change the CPU or quality picture.
- YouTube RSS: can the Studio "AI use" attribute be set on RSS-ingested videos after upload, or through the YouTube Data API? Neither help page says.
- YouTube's "Podcast content … cannot contain advertisements" (S10): does this mean baked-in ads in RSS audio, or dynamically inserted ads? It matters for the "ads later" requirement.
- EU AI Act Art. 50(2) machine-readable marking: does a non-watermarking model (Kokoro, Kyutai) plus metadata disclosure satisfy it, or is an audio watermark expected? I read no source on this here.
- Long-form stability of Kokoro over 1,500-word scripts (drift, prosody resets at chunk boundaries). No measured evidence was found; this needs a local test.
- Replicate and RunPod per-episode costs were not researched.
- How does a feed email exposed via RSS (Spotify note, S14) interact with YouTube's verification code (S10)? Both use the same address [inference].

## 7. Red flags (instructions aimed at AI agents in fetched pages)

- None found. YouTube's monetization policy page and Spotify's Platform Rules were explicitly checked and contained no instructions to AI agents. No other fetched page surfaced any.
- Content-reliability flags (not injection):
  - The Modal blog labels Higgs Audio V2 "Apache 2.0", which contradicts the actual Boson license file.
  - Secondary blogs in search results claimed VibeVoice was "MIT" without the research-only caveat.
  - An aggregator claimed Spotify requires synthetic-media disclosure; Spotify's own pages do not say this.
