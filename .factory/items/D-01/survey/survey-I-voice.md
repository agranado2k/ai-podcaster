# Survey I — Open-source TTS to replace or back up Kokoro-82M (read 2026-12-27)

Scope: a daily 5–10 minute AI news podcast with one narrator, British English, UK/EU audience, commercial use, on Spotify and YouTube. Sources are web search and web fetch only. Every claim cites a page I read on 2026-12-27. **[inference]** marks my own reasoning. Nothing was downloaded or run, so no audio was listened to.

## Summary

- **The ranked shortlist:**
  1. **Gradium Phonon 31M (English)**: Apache-2.0 weights and voices, runs on CPU, has 15 en-GB preset voices, released October 2026.
  2. **inclusionAI Ming-3.0-tts 0.5B**: MIT, highest-ranked open model that allows commercial use on Artificial Analysis, has a UK_George preset, but needs a GPU.
  3. **Kokoro-82M**: keep it as the fallback and baseline. It is Apache-2.0 and has 8 en-GB voices, but has had no release since January 2025.
- **Phonon 31M is the most direct upgrade.** It is ranked 5–8 among open-weights models on the Artificial Analysis Speech Arena (Elo 1105 against Kokoro's 1060). It runs at 11.6× real time on one MacBook Air M5 core and ships 15 British voices. Its weaknesses:
  - no lexicon, IPA or SSML control: the runtime "reads raw text, with no phoneme conversion or pronunciation dictionary";
  - long input is split into sentences, so prosody does not carry across a paragraph;
  - no watermark;
  - one vendor controls it, and its other sizes are CC BY-NC.
- **Ming-3.0-tts is the quality leader among models we may use commercially.**
  - Its README claims a Pronunciation Robustness score of 93.2% (1st overall) and 1st place among open-weights models in the Controlled Voice arena.
  - It is MIT for code and weights and has a UK_George preset.
  - Against it: it was tested on H800/H20 GPUs with no CPU path, the code is new (13 commits), and it has no watermark.
- **Chatterbox (MIT, Perth watermark) is out as a main pick.** Its README says that "as of August 2026, Chatterbox is retired research and is no longer maintained." It also clones from a reference clip and has no presets.
- **Most models above Phonon or Ming on the leaderboards fail our licence test:**
  - Fish Audio Drama 3 and S2 Pro, Breeze TTS 2, Voxtral TTS, Higgs Audio V3, IndexTTS-2.5 and F5-TTS weights are non-commercial, research-only, or capped by revenue.
  - Microsoft has disabled the VibeVoice TTS models.
- **None of the shortlisted models has built-in watermarking.** To meet EU AI Act marking we would add a separate watermark or metadata step after synthesis [inference]. Among the models checked, Chatterbox (retired) is the only one whose page I read that confirms a built-in Perth watermark. Search snippets also attribute Perth to NeuTTS-Air, but the neuTTS README I fetched says nothing about watermarks.
- **Running cost:**
  - Phonon and Kokoro cost almost nothing on the existing CPU.
  - A GPU model such as Ming on Modal's L4 costs $0.000206/s (about $0.74/h). An episode needing about 3–5 GPU minutes would cost roughly 3–6 cents [inference: the RTF has not been measured].
- **Next step:** run a local bake-off of the same 1,200-word script through Phonon 31M, Kokoro, Ming 0.5B, and optionally Qwen3-TTS 0.6B or Magpie, scored blind by the operator (plan below).

## Comparison table

| Model | Licence weights / code | Commercial OK? | Leaderboard evidence | CPU / GPU | RTF / speed | Long-form notes | Watermark | British voice | Last release |
|---|---|---|---|---|---|---|---|---|---|
| **Phonon 31M en** (Gradium) | Apache-2.0 (weights, tokenizer, voices) / MIT OR Apache-2.0 runtime | **Yes** (31M only; 4.5m/6.8m/13m/40m are CC BY-NC) | AA open-weights ranks 5–8, Elo 1105; vendor blind test Elo 2098 vs Kokoro 2043 | CPU (Rust, no PyTorch), browser WASM, Pi 5 | 11.6× real time on 1 M5 core; 3.7× on Pi 5 | Splits long text into sentences; prosody doesn't carry across. No lexicon or SSML | None mentioned | **15 en-GB presets** (8 female, 7 male) | Released 2026-10-20 |
| **Ming-3.0-tts 0.5B** (inclusionAI / Ant) | MIT / MIT | **Yes** | AA open-weights #4, Elo 1175 (Provider Voice). README: Controlled Voice 1st open (Elo 1069), Pronunciation Robustness 93.2% 1st overall | GPU (tested H800-80GB / H20). No CPU path stated | Not given | No limit stated. FST text normalisation (pynini) | None (disclaimer asks users to label output) | **UK_George** preset (male) | 2026-10 |
| **Kokoro-82M** v1.0 (hexgrad) | Apache-2.0 | Yes | AA open-weights 9–10, Elo 1060 | CPU | ~1.5× real time on our host (operator figure); 13.8× on M4 GPU (yaps) | Known 510-phoneme truncation and fade (operator); README splits on newlines | None | 8 en-GB voices, graded B- (bf_emma) down to D | v1.0, 2025-01-27; 196 open issues |
| Qwen3-TTS 0.6B / 1.7B CustomVoice | Apache-2.0 | Yes | Not on AA list read | GPU (FlashAttention 2 recommended); 0.2× real time on M4 (yaps) | 97 ms latency claim | Long-speech WER reported; max_new_tokens 2048 | None | No (9 presets; none described as British) | Paper 2026-01-22 |
| Magpie-TTS Multilingual 357M (NVIDIA) | NVIDIA Open Model License | Yes ("ready for commercial use"); full licence text not read | AA open-weights 9–10, Elo 1060 | NVIDIA GPU | Not given | 20 s per call in standard mode; sliding-window long-form mode | None | **No** (EN-US only) | v2607, 2026-07-21 |
| VoxCPM2 2B (OpenBMB) | Apache-2.0 | Yes | Not on AA list read | ~8 GB VRAM | 0.30 RTF on RTX 4090 (0.13 with Nano-vLLM) | 8,192-token limit; "occasional instability with very long inputs" | None | No presets; voice design or cloning only | 2026 (exact date not stated) |
| Pocket TTS (Kyutai) | CC-BY-4.0 weights, gated, prohibited-use terms | Yes with attribution [inference from CC-BY] | Not on AA list read | CPU, 2 cores | ~6× real time on M4 CPU | "Can handle infinitely long text"; no pause control | None | Not stated | Tech report 2026-01-13 |
| Kitten TTS 2 Mini | Apache-2.0 | Yes (full 1.7B model has revenue caps) | Not on AA list read | CPU (ONNX int8 82.7 MB) | Not given | Not stated | None | Not stated (118 voices listed by language only) | ~2026-11 (secondary source) |
| NeuTTS-2E / Air (Neuphonic) | Apache-2.0 (Mini 1, Nano and code: NeuTTS Open License 1.1) | Air and 2E yes | README cites a 2026-12-22 leaderboard (not read) | CPU (AVX2) | Not given | **~30 s per call**; longer text refused | None stated in README read | No (en-GB only changes number reading) | 2.0.0 (undated) |
| Orpheus 3B (Canopy) | Apache-2.0 tag + Llama 3.2 terms ("Built with Llama") | Yes, under Llama terms | Not on AA list read | GPU (vLLM); llama.cpp option | ~200 ms streaming | 2,048 max_model_len in example | None | Not stated (8 voices) | Last dated update May 2025; 120 open issues |
| Dia2 1B/2B (Nari) | Apache-2.0 | Yes | Not on AA list read | CUDA 12.8 (CPU fallback) | Not given | **Max 2 minutes**; "voices vary per generation" | None | No fixed voices | 2025-11-19 |
| Chatterbox / Turbo / Nano / ML V3 | MIT | Yes, but **retired Aug 2026** | AA 13–14, Elo 1021; Controlled Voice 930 | GPU; Nano on CPU at 3× real time | — | Turbo requires a reference clip | **Perth, every file** | Clone only | Unmaintained; 302 open issues |
| Piper (OHF piper1-gpl) | GPL-3.0 engine; licence varies per voice | Engine OK under GPL; check each voice | — | CPU | 33.5× real time on M4 (yaps) | — | None | Not checked | Seeking maintainers |
| Fish Audio Drama 3 / S2 Pro | Community Licence (revenue < $500k, "Built with Fish Audio") / Research Licence | **No or conditional**; licence tag disputed | AA #1 Elo 1281 (Drama 3); S2 Pro 1101 | Server-class GPU | — | — | — | — | 2026-10 / 2026-03 |
| Breeze TTS 2 | Research and non-commercial (code Apache-2.0) | **No** | AA 2–3, Elo 1234 | — | — | — | — | — | 2026-08-25 |
| Voxtral 4B TTS (Mistral) | CC BY-NC 4.0 (weights and voices) | **No** | AA 5–8, Elo 1095 | ≥16 GB GPU | — | — | — | — | 2026-03-26 |
| Higgs Audio V3 / Higgs TTS 3 (Boson) | Research and non-commercial + **Creator Use Grant** | Podcasts allowed **only with visible credit**; "embedding in a product" excluded | AA 12–14, Elo 1031 | ~5B, H100 | — | 8,192 context | — | — | 2026 |
| VibeVoice TTS (Microsoft) | — | **Disabled** by Microsoft | AA 16–17, Elo 957 | — | — | — | — | — | Code removed 2025-09 |
| IndexTTS-2.5 | bilibili Model Use License | **No** without contacting bilibili | — | GPU | 0.1× real time (IndexTTS-2, M4) | — | — | — | — |
| F5-TTS | CC BY-NC weights / MIT code | **No** | — | GPU | — | — | — | — | — |
| XTTS-v2 | CPML non-commercial | **No** | AA Elo 915 | — | — | — | — | — | Coqui closed 2024 |
| Step Audio EditX | Apache-2.0 code; weights licence not confirmed | Unclear | AA 5–8, Elo 1098 | 12 GB minimum | — | — | — | — | 2026-02 |
| Kyutai TTS 1.6B en/fr | CC-BY 4.0 weights (search snippet only) | Probably yes, with attribution [inference] | — | GPU | — | — | — | — | 2025 |
| Fun-CosyVoice 3 0.5B | Apache-2.0 (secondary source) | Yes (secondary) | — | Not stated | ~150 ms streaming | — | — | — | 2025-12 |

Not assessed from a page I read, so no claim is made about them: Sesame CSM, Spark-TTS, Zonos (AA Elo 1000 only), StyleTTS2 (AA Elo 885 only), MeloTTS, OpenVoice v2 (AA Elo 955 only), MaskGCT, Parler-TTS, Marvis, Kyutai Unmute, Maya1 (AA Elo 1048 only), Supertonic 3 (yaps.ai says the repo was archived in September 2026 and the weights are OpenRAIL-M; I did not verify this).

## Notes on the shortlisted models

### 1. Phonon 31M (English), by Gradium

**Why it ranks first:**
- It is the only model I found that meets every hard requirement at once: commercial use under Apache-2.0, runs on CPU, has fixed British presets, and ranks above Kokoro on Artificial Analysis.
- The vendor's hard-sentence test reports 1.70% WER against Kokoro's 3.50%. Gradium says a text tokenizer rather than a phonemizer makes it "more resilient to out-of-distribution text", which may help with names like "1.8T" and "GitHub" [unverified: these are vendor claims].

**Known issues and risks:**
- **No pronunciation control.** There is no lexicon, IPA or SSML. To fix a word we would rewrite it in the script, for example "one point eight T" [inference].
- **Sentence-by-sentence synthesis.** Long input is split into sentences, so prosody does not carry across a paragraph. This could sound choppy or, if Kokoro's fade comes from long sentences, it could remove that problem [inference: needs the bake-off].
- **Voice origin unknown.** The voice page does not say whether presets come from identifiable real people. It says the presets are embeddings used "with no cloning" and that the character voices were "made with Gradium Voice Design". We should ask Gradium before going live [inference].
- **Single vendor.** The runtime repo has 11 open issues and 14 open PRs (1,129 commits). Its larger siblings are NC-licensed, and future sizes could follow that licence [inference].
- **No watermark.**

### 2. Ming-3.0-tts 0.5B, by inclusionAI (Ant Group)

**Why it ranks second:**
- It has the strongest leaderboard evidence among models with a clean licence: Artificial Analysis open-weights #4, Elo 1175, in the table read today.
- Its README claims 1st among open-weights models on Controlled Voice and a 93.2% Pronunciation Robustness score (1st overall). This matters most for numbers, acronyms and tech names.
- It is MIT throughout, has a UK_George preset, and includes FST text normalisation.

**Known issues and risks:**
- **GPU only as documented** (H800/H20). There is no CPU or RTF data, so we would need serverless hosting.
- **Young repo:** 13 commits, 15 open issues, 9 open PRs.
- **Unreadable model card:** the Hugging Face card returned HTTP 401, so the licence was read from the GitHub README only.
- **Only one British preset seen** (male). The full voice catalogue was not read.
- **No watermark.**
- **Voice design and cloning are available.** Policy must forbid cloning anyone.

### 3. Kokoro-82M, kept as the baseline and fallback

- It ranks 9–10 among open-weights models on Artificial Analysis (Elo 1060), level with Magpie and below Phonon and Ming.
- The British voices are graded weak by their own author. The best is bf_emma at B-; bm_george and bm_fable are C.
- There has been no release since v1.0 (2025-01-27). The repo has 196 open issues and no successor was found; the only newer item seen was hexgrad/Kokoro-82M-v1.1-zh in a search result.
- Keep it because it is a known quantity and a free CPU fallback [inference].

### Alternates if the bake-off rejects the shortlist [inference]

- **Qwen3-TTS 0.6B** (Apache-2.0, GPU) and **VoxCPM2** (Apache-2.0, ~8 GB VRAM): both have strong licences and no British presets. We would design a voice once, save the embedding or reference, and reuse it. That is fine legally only if the voice is synthetic and not modelled on a real person.
- **Magpie** (NVIDIA Open Model License): EN-US only, 20 s per call.
- **Higgs TTS 3 Creator Use Grant:** this would allow a monetised podcast, but requires a clearly visible credit and is research-licensed otherwise. It is a legal risk for an automated pipeline [inference].

## Suggested local bake-off test plan [inference]

1. **Fixed test script.** Write a 1,300-word, two-segment script from a real TLDR-style issue. Include:
   - numbers ("1.8T", "$100 million", "26B", "4.8 GB", "2026-12-25");
   - acronyms ("LLM", "MCP", "RSI", "EU AI Act");
   - names ("GitHub", "Anthropic", "Tencent Hy4.1", "Grok 4.8");
   - one 60-word sentence, three one-word lines ("Next.", "Right."), and a quoted passage.
2. **Candidates:**
   - Phonon 31M (CPU: `pip install ptts`), voices Hugh, Edwin, Imogen and Freya;
   - Kokoro bm_george and bf_emma;
   - Ming 0.5B with UK_George, on a rented GPU (Modal L4 at $0.74/h, or an HF Endpoint L4 at $0.70–0.80/h);
   - optionally Qwen3-TTS 0.6B with a designed voice.
3. **Automated checks:**
   - ASR round-trip WER on the full output, to detect truncation or dropped words;
   - comparison of output duration with expected words-per-minute;
   - loudness of the last 500 ms of each long sentence (the fade check);
   - wall-clock RTF on the production host.
4. **Blind human check:** the operator rates randomised clips on naturalness, paragraph prosody, pronunciation and the short lines. Repeat on 3 different days' scripts to check that the voice stays the same.
5. **Pronunciation workflow:** for each model, record how a mispronounced word is fixed (lexicon, IPA, or respelling in the script) and how much effort it takes.
6. **Compliance:** for the winner, confirm the licence file on the weights repo, ask the vendor in writing where the voices came from, and choose a watermark or metadata step.

## Sources (all read 2026-12-27)

| URL | Title | Publisher | Date | How fully read | One-line claim |
|---|---|---|---|---|---|
| https://artificialanalysis.ai/text-to-speech/leaderboard/open-weights | Speech Arena Leaderboard (open weights) | Artificial Analysis | Live; © 2026 | Full table via fetch | Ranks: Fish Drama 3 1281 … Ming 1175, Phonon 1105, Kokoro 1060, Chatterbox 1021 |
| https://alphasignal.ai/news/artificial-analysis-fixes-the-benchmark-that-let-bad-tts-models-win.md | AA fixes the benchmark… | AlphaSignal | 2026-07-08 | Full | New Controlled Voice arena with 8 cloned voices (2 UK male, 2 UK female); open top: Fish S2 Pro, Voxtral, Chatterbox |
| https://huggingface.co/spaces/TTS-AGI/TTS-Arena-V2 | TTS Arena V2 | TTS-AGI / HF | Live | Page rendered no rankings | No data extracted |
| https://www.offlinetts.com/blog/tts-arena-leaderboard-2026/ | TTS Arena Leaderboard 2026 | offlinetts | 2026-05-06, upd. 2026-09-30 | Full | Removed its numeric tables; points to AA |
| https://huggingface.co/gradium/phonon-31m-en | phonon-31m-en | Gradium / HF | Undated | Full | Apache-2.0 weights and voices; sentence splitting for long text |
| https://gradium.ai/blog/release-phonon-open-weight | Introducing Phonon | Gradium | 2026-10-20 | Full | 11.6× real time on 1 core; 37 voices on 31m; WER 1.70% vs Kokoro 3.50% |
| https://huggingface.co/gradium/phonon-voices | phonon-voices | Gradium / HF | Undated | Full | 15 en-GB voices; Apache-2.0; "no cloning" |
| https://gradium.ai/blog/phonon-update-may-2026 | Phonon update | Gradium | 2026-05-26 (+ Oct note) | Full | Text tokenizer, not phonemizer; fixed-voice WER 0.83% |
| https://github.com/gradium-ai/xn-ptts | xn-ptts | Gradium | Undated | Full README | No phoneme or pronunciation dictionary; 11 issues; other sizes CC BY-NC |
| https://github.com/inclusionAI/Ming-3.0-tts | Ming-3.0-tts | inclusionAI | 2026-10 | Full README | MIT; UK_George; tested on H800; AA claims |
| https://github.com/resemble-ai/chatterbox | chatterbox | Resemble AI | Undated | Full README | Retired as of August 2026; Perth watermark; MIT |
| https://huggingface.co/hexgrad/Kokoro-82M | Kokoro-82M | hexgrad | v1.0 2025-01-27 | Full | Apache-2.0; no successor named |
| https://huggingface.co/hexgrad/Kokoro-82M/blob/main/VOICES.md | VOICES.md | hexgrad | Undated | Full (British section) | 8 en-GB voices, grades B- to D |
| https://github.com/hexgrad/kokoro | kokoro | hexgrad | Undated | README view | 196 open issues; no releases listed |
| https://huggingface.co/mistralai/Voxtral-4B-TTS-2603 | Voxtral-4B-TTS-2603 | Mistral | Paper 2026-03-26 | Full | CC BY-NC 4.0 weights and voices; ≥16 GB GPU |
| https://huggingface.co/bosonai/higgs-audio-v3-tts-4b | Higgs TTS 3 | Boson AI | 2026 | Full card (LICENSE file not opened) | Research/NC licence + Creator Use Grant requiring a visible credit |
| https://huggingface.co/nvidia/magpie_tts_multilingual_357m | Magpie TTS Multilingual | NVIDIA | v2607 2026-07-21 | Full | NVIDIA Open Model License, "ready for commercial use"; 20 s per call |
| https://docs.nvidia.com/nim/speech/26.07.0/tts/voices.html | Voices and Emotional Styles | NVIDIA | 26.07 | Full | Magpie English voices are EN-US only |
| https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice | Qwen3-TTS CustomVoice | Qwen | Paper 2026-01-22 | Full | Apache-2.0; 9 presets, none British |
| https://huggingface.co/openbmb/VoxCPM2 | VoxCPM2 | OpenBMB | 2026 | Full | Apache-2.0; ~8 GB VRAM; RTF 0.30 on 4090 |
| https://huggingface.co/kyutai/pocket-tts | pocket-tts | Kyutai | Report 2026-01-13 | Full | CC-BY-4.0, gated; ~6× real time on CPU; unlimited length |
| https://huggingface.co/KittenML/kitten-tts-2-mini | kitten-tts-2-mini | KittenML | Undated | Full | Apache-2.0; 118 voices; no accent info |
| https://github.com/neuphonic/neuTTS | neuTTS | Neuphonic | Undated (cites Dec 2026) | Full README | Air and 2E Apache-2.0; 30 s per call; no British accent |
| https://raw.githubusercontent.com/nari-labs/dia2/HEAD/README.md | Dia2 README | Nari Labs | Undated | Full | Apache-2.0; 2-minute cap; voices vary per generation |
| https://github.com/canopyai/Orpheus-TTS | Orpheus-TTS | Canopy Labs | Last dated update May 2025 | README | Apache-2.0; 120 open issues |
| https://github.com/OHF-Voice/piper1-gpl | piper1-gpl | Open Home Foundation | Undated | README | GPL-3.0; seeking maintainers |
| https://www.yaps.ai/blog/best-local-tts-models | Best Local TTS Models in 2026 | Yaps | 2026-10-10 | Full | Licence roundup; IndexTTS-2.5 is bilibili-licensed; F5 weights are NC |
| https://llmconfigurator.com/en/blog/local-voice-models-2026 | Local Voice AI in 2026 | llmconfigurator | 2026-10-25 | Full | Licence table; Fish Drama 3 conditional; Breeze NC |
| https://quantacloud.net/guides/open-source-tts-models | Open-Source TTS Models Compared | QuantaCloud | Undated | Full | Fun-CosyVoice 3 Apache-2.0; Orpheus needs "Built with Llama" |
| https://modal.com/pricing | Pricing | Modal | Live | Full | L4 $0.000206/s; CPU $0.0000131/core/s; $30/month free credits |
| https://replicate.com/pricing | Pricing | Replicate | Live | Full | CPU $0.36/h; T4 $0.81/h; L40S $3.51/h |
| https://huggingface.co/docs/inference-endpoints/pricing | Inference Endpoints pricing | Hugging Face | Live | Full | T4 $0.5/h; L4 $0.7–0.8/h; billed per minute |
| Search snippets only (not fetched): Breeze licence (wavespeed, mindstudio), Fish Drama 3 licence (marktechpost, magica), VibeVoice disabled (microsoft/VibeVoice README via search), Kyutai TTS 1.6B CC-BY, Step Audio EditX Apache code | — | — | — | Snippet only | Treat as secondary |

## Unread sources

- https://huggingface.co/inclusionAI/Ming-3.0-tts: HTTP 401.
- https://www.bentoml.com/blog/exploring-the-world-of-open-source-text-to-speech-models: DNS failure (ENOTFOUND).
- TTS Arena V2 rankings: the Space page rendered no table, so there is no data.
- Licence files not opened:
  - BreezeBlue/Breeze-TTS-2, fishaudio/drama-3 and Higgs LICENSE files (not opened; not commercial candidates anyway);
  - NVIDIA Open Model License full text (should be read before any Magpie use);
  - Piper docs/LICENSING.md and VOICES.md.
- https://gradium.ai/llm-info: not followed (see Red flags).
- Not researched for lack of time or budget: Sesame CSM, Spark-TTS, Zonos, StyleTTS2, MeloTTS, OpenVoice, MaskGCT, Parler-TTS, Marvis, Kyutai Unmute, Maya1, MOSS-TTS, KaniTTS2, Supertonic 3 repo status.
- runpod.io: excluded by the operator, not fetched.

## Red flags

- **gradium.ai/blog/phonon-update-may-2026** contains a navigation link labelled "Hey AI, look over here", pointing to /llm-info. It targets AI readers. I did not follow it, and nothing from it is used here.
- **Hugging Face cards** (Phonon, Pocket TTS, Kitten, Higgs, Magpie) include "Paste one of these prompts into your coding agent" deploy blocks. These are aimed at users; I ignored them and did not act on them.
- **Conflicting leaderboard figures between pages and dates.** For example, yaps.ai lists Kokoro as "1478, #29, Retired" on an unnamed arena, while AA shows Elo 1060. AA numbers also move between snapshots (Fish S2 Pro was 1121, then 1123, now 1101). Only today's AA table is used for positions.
- **Fish Drama 3 licence is labelled inconsistently** (Community licence vs research licence tag), according to secondary sources.
