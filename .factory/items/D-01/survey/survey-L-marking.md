# Survey L — Marking AI-generated audio for the daily AI-news podcast

Research date: 2026-12-27. Method: web search and web fetch only. Everything below cites a page I fetched, unless it is tagged [inference] (my own reasoning) or [search snippet] (seen only in a search-result summary, page not opened).

## Summary

- **Direct answer to "add Claude's watermark in the text":** Anthropic already watermarks Claude's text. We cannot "add" it ourselves and we do not need to: it is applied automatically at generation time. But it does not mark our audio. It is a token-choice watermark of the SynthID-Text kind, with "no hidden characters". It lives in the word sequence of the script. Once TTS turns the script into sound, the MP3 waveform carries nothing an audio detector can read. Our human editing can also weaken it. Detection is a private preview for regulators, media, researchers and similar groups, so neither we nor listeners can check it. Under the Code of Practice it would at most be the single permitted layer for *free-form text*. It is not the two machine-readable layers expected for *audio*. [inference, built on the Anthropic pages in §1 and the Code summaries in §5]
- **Anthropic's marking today:** a text watermark on supported models (announced 14 Aug 2026; models launched on or after 2 Aug 2026 have it at launch, older models get it over time). Older models (Opus/Sonnet 4.5–4.6, Haiku 4.5, Opus 3) may lose it if `temperature`, `top_p` or `top_k` is set. Signed C2PA-style metadata is attached only to Claude-generated PNG/JPEG (and SVG per the news post) files on first-party surfaces. There is no audio marking and no general provenance or C2PA API for our own assets.
- **Text watermarks in general** survive light edits and fail under heavy paraphrase, back-translation or dilution. Independent tests of SynthID-Text: F1 falls from 1.0 to roughly 0.71–0.84. I found **no source** on whether a text watermark survives TTS into audio; the scholarly framing is that cross-modal pipelines are an open problem.
- **Audio watermark we can apply ourselves:** **Meta AudioSeal** (MIT, weights included, commercial use explicitly allowed, detector published) is the strongest licence-clean default. In the SoK benchmark it held at least 0.7 accuracy under MP3 and resampling, but it is fragile to speed change, pitch shift, Opus and neural codecs. **Timbre** is the most robust in benchmarks but is GPL-3.0. **SilentCipher** (MIT code, weight licence not stated) offers 44.1 kHz and a 40-bit payload. **WavMark** (MIT) is weak against MP3. **Resemble Perth** (MIT) is built into Chatterbox; Chatterbox itself was archived in Aug 2026. Every benchmark says no current audio watermark survives everything: neural codecs, denoisers, pitch shift and re-recording defeat all of them.
- **Metadata layer:** C2PA supports MP3 (manifest stored in an ID3v2 GEOB frame), WAV, M4A and FLAC via c2pa-rs and c2patool (c2patool v0.29.1, 2026-12-11). IPTC `trainedAlgorithmicMedia` is the AI-source value. YouTube reads C2PA and may auto-label. I found no evidence either way on whether Spotify or Apple keep ID3 or C2PA through ingestion; assume it is stripped and verify.
- **Feed and in-content disclosure is mandatory regardless:** Apple Podcasts guideline 1.11 requires AI-generated audio to be disclosed "in the content and metadata for each episode and show". The Podcasting 2.0 tag `<podcast:txt purpose="ai-content">true</podcast:txt>` is a documented boolean. The Code's deployer section asks for an **audible disclaimer** for audio-only content.
- **What the final Code asks for (from law-firm summaries; I could not read the Code PDF itself):** at least two machine-readable layers for audio: signed, timestamped metadata plus an imperceptible watermark. Watermarks are meant to be "difficult to separate from the content". Detection must be offered as a public specification, downloadable software or a cloud API, free by default, with interoperable detection by 2 Feb 2027. Responsibility "cannot be outsourced by outsourcing the technology". So building on a TTS model that doesn't watermark leaves the duty with the system provider. The obligations attach to AI *systems*, not models.
- **Recommended stack [inference]:** (1) keep Claude sampling defaults and archive the scripts; (2) a spoken AI disclaimer at the start of each episode; (3) AudioSeal on the final loudness-normalised WAV, then MP3 encode; (4) C2PA manifest with `trainedAlgorithmicMedia` plus plain ID3 text on the MP3; (5) `podcast:txt ai-content` and a description disclosure in RSS; (6) a daily check that re-downloads the published files and runs the detector and c2patool.

---

## 1. Does Anthropic watermark Claude's text? Any provenance feature in the API?

**Yes, the text watermark exists (2026).**
- Anthropic news post "How Claude's text watermark works", 14 Aug 2026, updated 1 Sep 2026 with detection-API details (https://www.anthropic.com/news/claude-text-watermark):
  - Scheme: "a version of the SynthID-Text approach" (Google DeepMind 2024), descended from Scott Aaronson's 2022 proposal. "Nothing is added to the text and there are no hidden characters." No extra tokens or cost.
  - Coverage: "Future Claude models will generate text that contains a watermark." Models launched before 2 Aug 2026 get it "over the coming months". It is applied globally "because we don't yet have a durable way to scope it by region."
  - Robustness: light editing probably won't remove it; "a complete rewrite where every word is replaced will". Detection is weaker on short or factual passages. "A watermark can only determine that Claude was likely involved with the content at some point." Translations are watermarked.
  - Detection: a private-preview API for regulators, law enforcement, media, fact-checkers, researchers, educational organisations, EU civil society and select enterprises.
  - Files: for .png, .jpg and .svg, Claude attaches "a small, cryptographically signed note in the file's metadata".
  - Anthropic signed the EU Code of Practice on Transparency of AI-Generated Content in July 2026.
  - The post does not mention audio or TTS.
- Claude Help Center, "How Claude labels/marks AI-generated content", "Updated this week" (https://support.claude.com/en/articles/16266773-how-claude-labels-ai-generated-content):
  - Surfaces: API, Claude apps, Claude Code, Cowork and Claude Tag, worldwide. Cloud partners (AWS, Google Cloud, Microsoft Foundry) get the text watermark; C2PA appears only on first-party surfaces.
  - C2PA credentials go only on PNG/JPEG files that Claude generates itself.
  - A free "Claude Content Checker" verifies file credentials. Text-watermark detection remains private preview.
  - A detected mark "is not fully conclusive".
  - It tells deployers to assess their own Art. 50 obligations.
  - No mention of audio.
- Claude Platform docs, "Text watermark" (https://platform.claude.com/docs/en/build-with-claude/text-watermark):
  - No change to requests is needed.
  - For Opus 4.6, Sonnet 4.6, Opus 4.5, Sonnet 4.5, Haiku 4.5 and Opus 3: "If you need your output to carry the watermark, omit `temperature`, `top_p`, and `top_k`". Client frameworks may set these silently.
  - No opt-out is described, and there is no provenance/C2PA parameter for arbitrary assets.

**Provenance/C2PA in the API for our own outputs:** none found. C2PA is applied only to files Claude itself generates, and only PNG/JPEG/SVG. There is nothing for audio and no signing service for third-party media. [Based on the three pages above; no other Anthropic page found.]

**Implication for the operator's idea [inference]:**
- The script Claude writes already carries Anthropic's watermark, provided we leave sampling parameters at default.
- That mark sits in the choice of words. After human editing it degrades in proportion to the edits.
- After TTS, the audio file contains no text tokens at all, so the mark is not present in the MP3 in any form an audio detector or a C2PA reader can see.
- A verbatim ASR transcript of the audio *might* reproduce enough of the word sequence for a SynthID-style detector. Nobody has tested that I could find, and only Anthropic's private-preview detector could run it, so it can't be our verification path.
- Anthropic's watermark is Anthropic's (the text provider's) mark. It does not discharge the audio system provider's marking duty (see §5).

## 2. Text watermarking generally; does it carry into audio?

- **SynthID-Text:**
  - Google's docs URL redirected (301) to deepmind.google; not fetched.
  - [search snippet] Google documentation says it is robust to "cropping pieces of text, modifying a few words, or mild paraphrasing" but has limitations. The Hugging Face launch post says confidence drops when text is "thoroughly rewritten, or translated".
  - Independent evaluation, arXiv 2508.20228v2, 21 Oct 2025 (https://arxiv.org/html/2508.20228v2): baseline F1 is 1.0.
    - Dipper paraphrase: F1 0.842 (FPR 0.23).
    - Copy-paste with 10× human text: F1 0.788, "AUC only slightly above random".
    - Back-translation through Chinese: F1 0.711.
    - Synonym substitution at 0.7 ratio: F1 0.884.
- **OpenAI** [search snippets only, Aug 2024 TechCrunch/WSJ-based coverage]:
  - OpenAI built a text watermark, reportedly "99.9%" accurate on enough text, but did not release it.
  - Its reasons: it is "trivial to circumvention by bad actors" and could disproportionately affect some groups.
  - It "prioritized … authentication tools for audiovisual content". No newer OpenAI statement found.
- **Cross-lingual research:** "Can Watermarks Survive Translation?" (arXiv 2402.14007, seen only as a search result): translating through a pivot language and back bypasses current text watermarks.
- **Text → audio:** I found no paper or official source testing whether a text watermark survives TTS, or a TTS→ASR round trip. A 2026 LLM-watermarking survey (alphaxiv 2607.10103, search snippet only) lists "cross-model transfer, multi-modal pipelines" as open challenges. Speech-native schemes such as DuraMark (INTERSPEECH 2026; edits syllable durations inside LLM-TTS) watermark *in* the speech, not through text. [search snippet]
- **Does the Code accept text marking for audio?**
  - Per the DLA Piper summary (16 Jul 2026), a single watermark layer is enough only for *free-form text* and closed physical products. Most content, audio included, needs at least two layers.
  - Paul Weiss (4 Aug 2026): "at least two machine-readable techniques for audio, image, video, and text … A single technique suffices only for free-form text and for closed physical products."
  - So a text-only mark on the script does not meet the audio expectation. [the conclusion is inference; the inputs are cited]

## 3. Open-source audio watermarks we could apply ourselves

| Tool | Licence (commercial?) | Detector | Robustness evidence |
|---|---|---|---|
| **Meta AudioSeal** (https://github.com/facebookresearch/audioseal) | MIT code; since 2024-04-02 "full MIT license (including … model weights)"; "Now you can use AudioSeal in commercial application too!" | Yes, published detector checkpoints (16-bit and streaming); v0.2 on 2025-12-12 adds streaming | 16 kHz native; README says it also works at 24/44.1/48 kHz. **SoK** (2503.19176v2): ACC ≥0.7, often >0.8, under **MP3** and **resampling**; <0.5 under moderate **time stretch**; all schemes <0.6 under pitch shift. **AudioMarkBench** speed (FMA) FNR: 0.25 at 1.1×, 0.45 at 0.9×, 0.73 at 1.5×. Defeated by Opus, EnCodec and EnCodec+MP3 16 kbps (FNR 0.99). **Deep Audio Watermarks are Shallow**: low-bitrate neural codecs and denoisers drive detection to ~0 at 1% FPR |
| **Timbre watermarking** (https://github.com/TimbreWatermarking/TimbreWatermarking) | **GPL-3.0**; weight availability unclear | Code for training/testing | SoK: "most resilient scheme overall", robust to MP3, resampling and time stretch. AudioMarkBench speed FNR 0.04–0.13. Better against vocoders (Shallow paper). Still removed by EnCodec+MP3 (FNR 0.99) |
| **WavMark** (https://github.com/wavmark/wavmark) | MIT | Yes; 16-bit sync pattern, FP ≈1/2^16 | Claims MP3 and speed robustness. Independent results: AudioMarkBench says it "can even be removed by Gaussian noise and MP3 compression"; SoK shows no MP3 robustness. 16 kHz mono, 32 bits/s |
| **Sony SilentCipher** (https://github.com/sony/silentcipher) | MIT code; **weight licence not stated** | Yes, `decode_wav` with confidences; phase-shift decoding for crops | 16 kHz and 44.1 kHz; 40-bit payload. SoK: "mixed" results under MP3 (table not fully read). AAC was used in its training per SoK Table II |
| **Resemble Perth** (https://github.com/resemble-ai/Perth) | MIT | Yes, `get_watermark` / CLI `--extract` | Vendor claim only ("compression, resampling, and more"); not in any benchmark I read. Chatterbox README: "Every audio file generated by Chatterbox includes … Perth"; repo archived and unmaintained since Aug 2026 (https://github.com/resemble-ai/chatterbox) |
| **AlignMark** (ICME 2026) (https://huggingface.co/haiyunli/AlignMark) | Apache-2.0 | Yes, `decode` command and checkpoint | Authors claim robustness to speech-reconstruction models; no independent benchmark found |
| audiowmark | Licence not checked | — | SoK: no MP3 robustness |

**Benchmarks:**
- **AudioMarkBench** (NeurIPS 2024 D&B; arXiv 2406.06979v2, 13 Nov 2024): tests AudioSeal, Timbre and WavMark on 15 perturbations. Watermarks are removable by no-box perturbations such as EnCodec and Opus while ViSQOL stays ≥3. Robustness also differs by sex and language. MP3 is tested at 8–40 kbps, but those numbers appear only in figures I couldn't read.
- **SoK: How Robust is Audio Watermarking in Generative AI models?** (arXiv 2503.19176v2, Mar 2025): 9 schemes reproduced, 22 attacks. "none of the surveyed watermarking schemes is robust enough to withstand all tested distortions in practice." Zero-shot TTS re-synthesis drops all of them to ~50%. Re-recording at 2.5–5 m drops most below 0.6. Volume/loudness results are not in the portion I read (first 100k of 118k characters).
- **RAW-Bench** (Sony; INTERSPEECH 2025; arXiv 2505.19663v2): neural compression is the hardest attack. Polarity inversion, time stretch and reverb hurt some methods. The PDF body was unreadable (binary), so I have no MP3 64/128/256 kbps numbers.
- **Deep Audio Watermarks are Shallow** (arXiv 2504.10782v1, Apr 2025): no evaluated watermark (AudioSeal, WavMark, Timbre, MaskMark, Collaborative) was robust across all transformation classes.
- **VoxWatermark** (2606.15187) benchmark: search result only.

**Gaps:**
- **Loudness normalisation:** no benchmark result found. A gain change is near-linear, so I'd expect it to be mild compared with codecs [inference].
- **AAC:** no direct attack result found.
- **YouTube/Spotify transcoding:** no controlled study found (searched). The only hit was an anecdotal Medium post ("died at the first transcoder"), not read.
- [inference] Platform chains are mainstream perceptual codecs (MP3/AAC/Opus/Vorbis) at moderate-to-high bitrates. That is closer to the "MP3 robust" conditions than to neural codecs, but YouTube's Opus is a cause for concern given the AudioMarkBench Opus finding. Only an empirical round-trip test will settle it.

## 4. Metadata layer

- **C2PA audio formats:**
  - c2pa-rs supported-formats doc (https://github.com/contentauth/c2pa-rs/blob/main/docs/supported-formats.md): MP3 `audio/mpeg`, WAV `audio/wav`, M4A `audio/mp4`, FLAC `audio/flac`. Raw AAC and AIFF are not listed.
  - C2PA Deployment Guidance (Jul 2026, https://c2pa.org/wp-content/uploads/sites/33/2026/07/Content-Credentials-Deployment-Guidance.pdf): "Audio formats including MP3, WAV, and AIFF are supported". Manifest plus watermark/fingerprint is called "Durable Content Credentials". It warns about re-exports that strip metadata ("Credentials were stripped during handling").
  - c2pa mp3_io.rs (https://docs.rs/crate/c2pa/0.81.0/source/src/asset_handlers/mp3_io.rs): the manifest is written into an **ID3v2 GEOB frame** with a C2PA MIME type.
  - c2patool latest is 0.29.1, 2026-12-11 (https://docs.rs/c2patool/); licence not shown on that page.
  - Signing requires an X.509 certificate. Trust-list status is not researched here.
- **IPTC digitalSourceType:**
  - The vocabulary page (https://cv.iptc.org/newscodes/digitalsourcetype/) lists 20 terms but did not show definitions in the fetch.
  - [search snippet] Definition: "digital media created algorithmically using an Artificial Intelligence model trained on captured content". URI `http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia`. IPTC guidance says to record it in XMP or a C2PA manifest.
- **Platforms:**
  - **YouTube** (https://support.google.com/youtube/answer/14328491): content "containing C2PA metadata" is automatically detected and may get an AI label. Creators must disclose realistic altered/synthetic content. Using AI to "help with a script" is exempt; AI narration that doesn't depict a real person isn't explicitly covered.
  - YouTube will re-encode our MP3 into a video, so ID3 and C2PA on the MP3 almost certainly don't carry into the video file [inference]. A C2PA manifest would have to go on the uploaded video file instead.
  - **Spotify / Apple:** no source found on whether ingested podcast MP3s keep ID3 or C2PA. Spotify's engineering blog says ingestion includes transcoding [search snippet]; RSS.com and Transistor say *they* preserve ID3 [search snippets].
  - Spotify's AI disclosures (DDEX AI credits, Aug 2026 "AI Persona" badge, https://newsroom.spotify.com/2026-08-11/ai-persona-badges-transparency/) are about music and artist identity; nothing podcast-specific.
- **ID3:** no AI-specific standard frame found. [inference] Use a TXXX/COMM text frame ("AI-generated: script by Claude (Anthropic), voice by <TTS model>") as a human-readable complement. It is not signed, so it is not a Code "layer" on its own.
- **RSS:**
  - Podcast namespace `txt` tag (https://github.com/Podcastindex-org/podcast-namespace/blob/main/docs/tags/txt.md): `<podcast:txt purpose="ai-content">true</podcast:txt>` is a boolean that "works exactly like `itunes:explicit`". It is valid at channel or item level.
  - Castos (5 Nov 2026, https://castos.com/ai-content-disclosure/): no major app shows a label from this tag yet; RSS.com and Spreaker write it.
  - **Apple Podcasts guideline 1.11** (https://podcasters.apple.com/support/891-content-and-subscription-guidelines): "Creators using AI to generate audio or video content … must prominently disclose this to audiences in the content and metadata for each episode and show."

## 5. Final Code of Practice (published 10 Jun 2026): what it asks for audio

The Code PDF itself (https://ec.europa.eu/newsroom/dae/redirection/document/129555) **could not be read**: it came back as compressed binary. Everything below is from Commission FAQ pages and law-firm summaries.

- **Status and dates** (Commission FAQ, https://digital-strategy.ec.europa.eu/en/faqs/code-practice-transparency-ai-generated-content):
  - Voluntary; Section 1 covers providers (Art 50(2)), Section 2 covers deployers (Art 50(4)).
  - Art 50 applies from 2 Aug 2026. Systems already on the market have until 2 Dec 2026.
  - Interoperable watermark detection by 2 Feb 2027 (DLA Piper; Freshfields).
  - Art 50 guidelines finalised 20 Jul 2026 (Paul Weiss).
- **Layers:**
  - DLA Piper (https://www.dlapiper.com/en-us/insights/publications/2026/07/what-the-eus-new-code-of-practice-means): Layer 1 is digitally signed, timestamped metadata where the format can carry it. Layer 2 is an imperceptible watermark as backup if metadata is stripped. Fingerprinting and logging are optional extras that can't replace these.
  - Freshfields (25 Jun 2026): "at least two layers of machine-readable marking". The text watermark applies to free-form text longer than 200 tokens. A publicly readable watermark for audio is no longer standalone-mandatory.
  - [search snippet] The watermark should be "difficult to be separated from the content".
- **Robustness:**
  - "effective, interoperable, robust and reliable, as far as technically feasible" (Commission FAQ).
  - No codec-specific thresholds in any summary I read.
  - Tech Policy Press (24 Jun 2026): no common benchmarks yet, so providers rely on internal testing.
- **Detection:**
  - Offered as a public specification, downloadable software or a cloud API.
  - Free by default; providers under 1M monthly users may charge for excessive volume.
  - Always free for regulators, media, researchers and similar groups.
  - Hosted in the EU or locally implementable (DLA Piper; Freshfields).
- **Durability:** providers must try to preserve metadata, prohibit removal in their terms, and not promote circumvention tools (DLA Piper).
- **Downstream / models that don't mark:**
  - "Obligation cannot be outsourced by outsourcing the technology" (DLA Piper).
  - The obligations "apply to AI systems rather than AI models", so they reach application-layer providers (Paul Weiss).
  - Narrow tools such as voice cloners are potentially caught (Paul Weiss).
  - No summary addressed open-weight TTS specifically or text-to-speech cross-modal cases.
  - The Commission FAQ on Art 50 says providers outside the EU are covered if output is used in the EU. It excludes "assistive function for standard editing", code, short outputs and machine-to-machine output.
- **Deployers:**
  - Audio-only content gets a spoken disclaimer at the outset (DLA Piper; Freshfields; Paul Weiss).
  - The EU "AI" icon is optional.
  - Text exemption for genuine human review or editorial control: a named responsible person, documented workflow, and "spell-checking or cursory sign-off not sufficient". This applies to *text*; no source said it extends to audio (Paul Weiss; Commission Art 50 FAQ).
  - Voice clones are "likely" deepfakes (Tech Policy Press).
- [inference] We put a TTS-based system into service under our own name, and its output reaches EU listeners. That plausibly makes us the Art 50(2) provider of the audio-generating system, even though we are UK-based. That is the reason to apply both audio layers ourselves rather than relying on Anthropic or the TTS project. This needs confirmation from the lawyer.

## Recommended marking stack for this pipeline [inference]

1. **Script (Claude):**
   - Call the API without `temperature`, `top_p` or `top_k` so Anthropic's watermark is present.
   - Archive the raw script, the edited script, the reviewer's name and the timestamp. That documents editorial responsibility for the published show notes and transcript, and keeps the text watermark evidence.
   - Don't rely on the watermark for anything else.
2. **TTS output:**
   - If the chosen model self-watermarks (e.g. Perth in Chatterbox), keep it, but don't count on it.
   - Put the **spoken AI disclaimer** in the script's first line, e.g. "This episode was written with Claude and voiced by an AI." That satisfies the Code's deployer audible disclaimer and Apple 1.11 "in the content".
3. **Master:** concatenate, mix and **loudness-normalise first** (e.g. −16 LUFS stereo / −19 mono podcast targets; not researched here), so later level changes are minimal.
4. **Watermark layer:**
   - Embed **AudioSeal** (MIT, weights included) into the final WAV at its supported rate, carrying a 16-bit message such as an episode ID.
   - Optionally add a second, differently built watermark, such as SilentCipher at 44.1 kHz after confirming the weight licence, or Timbre if GPL-3.0 is acceptable for internal use, to hedge codec failures.
   - Avoid relying on WavMark.
5. **Encode** to MP3 at ≥128 kbps (higher bitrate favours survival; benchmarks show low-bitrate and neural codecs are the killers).
6. **Metadata layer:**
   - Sign a **C2PA manifest** into the MP3 with c2patool (ID3 GEOB frame), with a created/AI-generated action and `digitalSourceType = trainedAlgorithmicMedia`, naming Claude (script) and the TTS model (voice).
   - Add an unsigned ID3 TXXX/COMM disclosure line.
   - For the YouTube video, sign the rendered MP4 separately; YouTube may then auto-label.
7. **Feed:**
   - Add `<podcast:txt purpose="ai-content">true</podcast:txt>` at channel and item level.
   - Add a disclosure sentence at the top of each description.
   - Tick YouTube's altered/synthetic disclosure if it applies.
8. **Verification (daily, automated):**
   - Run the AudioSeal detector and `c2patool <file>` on the local master MP3.
   - Then fetch what listeners actually get: the enclosure URL from our host; for Apple and Spotify, whatever file the platform serves, if it can be obtained without breaking terms; for YouTube, a Studio download of our own upload.
   - Re-run the detector and c2patool on each, log detection score and manifest presence per platform, and alert on failure.
   - In a one-off test, add synthetic stress (resample, ±5% speed, Opus 64 kbps, AAC 96 kbps) to learn the margins.
9. **Detection interface (if we are a provider):** publish a short page naming the watermark (AudioSeal, open detector) and the C2PA manifest, with instructions. That likely meets "public specification / downloadable software". Have the lawyer confirm.

## Source list

| URL | Title | Publisher | Date | Read | One-line claim |
|---|---|---|---|---|---|
| https://www.anthropic.com/news/claude-text-watermark | How Claude's text watermark works | Anthropic | 2026-08-14 (upd. 09-01) | Full (via fetch summary) | SynthID-style text watermark, no hidden chars, private detection API, C2PA only for png/jpg/svg |
| https://support.claude.com/en/articles/16266773-how-claude-labels-ai-generated-content | How Claude labels AI-generated content | Anthropic | "updated this week" | Full | Surfaces, C2PA PNG/JPEG first-party only, sampling caveats, no audio |
| https://platform.claude.com/docs/en/build-with-claude/text-watermark | Text watermark | Anthropic | n.d. | Full | Omit temperature/top_p/top_k on listed models to keep watermark |
| https://arxiv.org/html/2508.20228v2 | Robustness Assessment … SynthID | arXiv | 2025-10-21 | Key results | Paraphrase, back-translation and dilution degrade SynthID-Text (F1 0.71–0.84) |
| https://github.com/facebookresearch/audioseal | AudioSeal | Meta | v0.2 2025-12-12 | README | MIT incl. weights, commercial OK, detector published |
| https://arxiv.org/html/2406.06979v2 | AudioMarkBench | arXiv/NeurIPS | 2024-11-13 | Partial (text, not figures) | Watermarks removable by EnCodec/Opus; speed-change FNR table |
| https://arxiv.org/html/2503.19176v2 | SoK: How Robust is Audio Watermarking… | arXiv | 2025-03 | First 100k of 118k chars | None robust to all; AudioSeal/Timbre OK on MP3 and resampling; Timbre most resilient |
| https://arxiv.org/abs/2505.19663v2 | RAW-Bench | arXiv/INTERSPEECH | 2025-05-28 | Abstract only | Neural codecs hardest; time stretch and reverb hurt |
| https://arxiv.org/html/2504.10782v1 | Deep Audio Watermarks are Shallow | arXiv | 2025-04-15 | Abstract and results | Neural codecs/denoisers remove all tested watermarks |
| https://github.com/resemble-ai/Perth | Perth | Resemble AI | n.d. | README | MIT, detector, vendor robustness claim |
| https://github.com/resemble-ai/chatterbox | Chatterbox | Resemble AI | archived Aug 2026 | README | Every output Perth-watermarked; repo retired |
| https://github.com/sony/silentcipher | SilentCipher | Sony | n.d. | README | MIT code, 16/44.1 kHz, 40-bit; weight licence unstated |
| https://github.com/wavmark/wavmark | WavMark | — | n.d. | README | MIT, 16 kHz, 32 bits/s, claims MP3 robustness |
| https://github.com/TimbreWatermarking/TimbreWatermarking | Timbre watermarking | — | NDSS 2024 | README | GPL-3.0 |
| https://huggingface.co/haiyunli/AlignMark | AlignMark | — | ICME 2026 | Model card | Apache-2.0, detector included |
| https://github.com/contentauth/c2pa-rs/blob/main/docs/supported-formats.md | Supported formats | CAI/Adobe | n.d. | Full | MP3, WAV, M4A, FLAC supported |
| https://docs.rs/crate/c2pa/0.81.0/source/src/asset_handlers/mp3_io.rs | mp3_io.rs | c2pa crate | v0.81.0 | Excerpt | Manifest stored in ID3 GEOB frame |
| https://docs.rs/c2patool/ | c2patool | docs.rs | 0.29.1, 2026-12-11 | Page | Current version |
| https://c2pa.org/wp-content/uploads/sites/33/2026/07/Content-Credentials-Deployment-Guidance.pdf | Content Credentials Deployment Guidance | C2PA | 2026-07 | Partial | MP3/WAV/AIFF supported; Durable Content Credentials |
| https://support.google.com/youtube/answer/14328491 | Disclosing use of GenAI content | YouTube | n.d. | Full | C2PA can auto-label; disclose realistic synthetic content |
| https://podcasters.apple.com/support/891-content-and-subscription-guidelines | Content Requirements | Apple | n.d. | AI section | 1.11: disclose AI audio in content and metadata |
| https://github.com/Podcastindex-org/podcast-namespace/blob/main/docs/tags/txt.md | podcast:txt | Podcast Index | n.d. | Full | `purpose="ai-content"` boolean |
| https://castos.com/ai-content-disclosure/ | AI content disclosure | Castos | 2026-11-05 | Full | No major app shows the tag yet; Apple 1.11 explained |
| https://newsroom.spotify.com/2026-08-11/ai-persona-badges-transparency/ | AI Persona badges | Spotify | 2026-08-11 | Full | Artist identity badge; nothing podcast-specific |
| https://digital-strategy.ec.europa.eu/en/faqs/code-practice-transparency-ai-generated-content | Code FAQ | European Commission | 2026-06-10 | Full | Structure, dates, voluntary |
| https://digital-strategy.ec.europa.eu/policies/code-practice-ai-generated-content | Code policy page | European Commission | n.d. | Links only | Link to the Code PDF |
| https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act | Art 50 FAQ | European Commission | n.d. | Full | Exclusions, extraterritorial reach, text editorial exemption |
| https://www.dlapiper.com/en-us/insights/publications/2026/07/what-the-eus-new-code-of-practice-means | What the EU's new Code means | DLA Piper | 2026-07-16 | Full | Two layers, detection modes, "cannot be outsourced" |
| https://www.freshfields.com/en/our-thinking/blogs/technology-quotient/eu-ai-act-unpacked-33-the-final-code-of-practice-on-transparency-of-ai-generate-102n4yx | EU AI Act unpacked #33 | Freshfields | 2026-06-25 | Full | ≥2 layers; text >200 tokens; detection by 2 Feb 2027 |
| https://www.paulweiss.com/insights/client-memos/eu-finalises-transparency-rules-for-ai-generated-content | EU finalises transparency rules | Paul Weiss | 2026-08-04 | Full | Obligations on systems not models; audible disclaimers |
| https://techpolicy.press/the-eus-ai-transparency-code-of-practice-explained | Code explained | Tech Policy Press | 2026-06-24 | Full | No common benchmarks; layered approach |
| https://www.cuatrecasas.com/en/global/technology-digital-media/art/code-practice-transparency-ai-generated-content | Code summary | Cuatrecasas | 2026-07-15 | Full | Signed metadata plus imperceptible watermark |

## Unread / partially read sources

- https://ec.europa.eu/newsroom/dae/redirection/document/129555 (final Code PDF): fetched, but came back as compressed binary; content not extracted. **The most important gap.** Measure numbers and verbatim audio text are unverified.
- https://arxiv.org/pdf/2505.19663v1 (RAW-Bench PDF): binary, unreadable; no MP3 bitrate numbers.
- https://ai.google.dev/responsible/docs/safeguards/synthid: 301 redirect to deepmind.google; not followed.
- https://cv.iptc.org/newscodes/digitalsourcetype/: fetched, but definitions not rendered. The trainedAlgorithmicMedia definition comes from a search snippet.
- AudioMarkBench MP3 figures: in images, not readable.
- SoK final 18k characters: not read.
- OpenAI text-watermark statement (openai.com) and TechCrunch 2024-08-04: search snippets only.
- Final Art 50 Guidelines (EUR-Lex C/2026/6005): not fetched.
- Medium "audio watermarking … died at the first transcoder": not fetched (anecdotal).
- arXiv 2402.14007 (watermarks vs translation), DuraMark 2606.15264, VoxWatermark 2606.15187, MelShield, VocBulwark: search results only.
- Spotify podcast ingestion/transcoding docs: no official source found.

## Red flags

- No fetched page contained instructions addressed to an AI reader.
- In one search result a PCWorld URL titled "how to fix vpn issues" was described as covering the Claude watermark story. The search tool itself flagged this as a mismatch. Not used.
- The Chatterbox repo is archived and unmaintained (Aug 2026). Don't base the pipeline on its built-in Perth watermark.
- Vendor robustness claims (Perth, WavMark, AudioSeal "compression, re-encoding") are contradicted or unqualified by independent benchmarks. Rely on our own round-trip tests.
- Per instructions, no runpod.io pages were fetched.
