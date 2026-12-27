# Survey D — Prior art: automated AI podcasters and what went wrong

Date of survey: 2026-12-26. Method: web search and web fetch only. Every source below is untrusted data. Where WebFetch returned a model summary rather than raw text, quotes are taken from that summary and should be checked against the page before anyone cites them.

**Coverage gaps (read this first)**
- **Reddit:** could not be read. The search tool refused reddit.com ("domains are not accessible to our user agent"). So no r/podcasting, r/LocalLLaMA, r/SideProject or r/MachineLearning thread appears here. Hacker News, dev.to, HackerNoon, freeCodeCamp, Substack and the trade press stand in for it.
- **HyperFeeder (github.com/normand1/HyperFeeder):** HTTP 404 on 2026-12-26, at both `github.com/normand1/HyperFeeder` and `www.github.com/normand1/HyperFeeder`. The repo looks deleted, renamed or private. The spec's reference link is dead. A search snippet describes it as a plugin framework (intro/music, segments, news stories, arrangement, set through `.env`), but I could not read the README.
- **Not read:** the Hollywood Reporter piece (it redirects to a TollBit licensing gate, which I did not use), qz.com (403) and Yahoo/TheWrap (403). Their figures appear below only where a source I did read repeats them.

---

## Sources

### S1. Indicator: "This podcast company went all in on AI. It shows."
- URL: https://indicator.media/p/this-podcast-company-went-all-in-on-ai-it-shows
- Publisher: Indicator (Alexios Mantzarlis). Date: 2025-09-24. Kind: dissent
- Read status: partially. The free preview was readable, the rest is paywalled.
- Covers Inception Point AI and its "Quiet Please" brand: 4,749 AI-generated shows listed on Spreaker and about 3,000 episodes a week, by the company's account. The reviewer listened to 19 episodes (202 minutes) and heard "startling groans, randomly repeated words, and sentences that were incomprehensible or cut off". Even the clean audio was "metaphor-heavy summaries of basic facts", like a chatbot's output read aloud. The company claims 10M downloads since September 2023 (not verified). After the backlash it backtracked: some content is "art" and some is "slop".

### S2. Futurism: AI podcast glitches (Quiet Please)
- URL: https://futurism.com/artificial-intelligence/ai-podcast-glitches.md
- Publisher: Futurism (Frank Landymore), drawing on The Telegraph. Date: 2025-10-21. Kind: dissent
- Read status: read in full
- Gives concrete failure examples. On "Lawn", host "Nigel Thistledown" says "but-lutter", and a female voice that is never referred to again says "I would never have found my pome!". On "Metaverse", the host breaks down into "That. That sees some. You're. That sees some." The hosts share one "monotonous rhythm and recycled clichés regardless of their assigned personality". Figures repeated: about $1 an episode, no more than an hour to produce, about 20 listeners an episode to turn a profit, and a target of 5,000 shows and 3,000+ episodes a week.

### S3. Podnews: "The Battle Cry of the Lazy Luddite"
- URL: https://podnews.net/article/lazy-luddite
- Publisher: Podnews, guest piece by David Hoffman, who runs a branded-podcast company (a competitor, so an interested party). Date: 2025-09-16. Kind: dissent
- Read status: read in full
- An opinion response to Jeanine Wright calling critics "probably lazy luddites". Hoffman argues the $1-an-episode, ads-on-tiny-audiences model breaks down because audiences "won't return to content that isn't worthwhile". He calls it "a medium without a message" and quotes Nick Quah calling it "the voice of pure capital". LinkedIn reaction was "deranged and despicable".

### S4. Podnews: "AI slop overtakes humans" (Podcast Index New Feeds Report)
- URL: https://podnews.net/update/ai-slop-overtakes-humans
- Publisher: Podnews. Date: 2026-04-15. Kind: new
- Read status: read in full
- In a 24-hour window, 45.7% of new shows were "potentially AI-produced" and 44.6% were "likely legitimate". Inception Point AI released 325 new shows on one Tuesday, almost 1 in 5 of that day's new shows, and Podnews counted 8,000+ of its shows in the index. The Podcast Index appears to remove these shows "sporadically". **The Podcast Index now exposes a `/recent/problematic` API listing new shows marked as spam, phishing or "low-effort AI", which hosts and apps may use to curate feeds.** The article gives no criteria for "low-effort AI".

### S5. Futurism: "Nearly half of new podcasts are AI slop"
- URL: https://futurism.com/artificial-intelligence/half-ai-podcasts-slop
- Publisher: Futurism, citing Bloomberg (2026-04-30) and Podcast Index data. Date: 2026-05-05. Kind: new / dissent
- Read status: read in full
- Of 10,871 new feeds in nine days, 4,243 (39%) show signs of AI generation. Podcast Index operator Dave Jones called the trend "absurd". Wright says Inception Point has 10,000+ active shows, 2,500+ of them created in the previous three weeks. **RSS.com will not run programmatic ads on a new show unless it subscribes and had at least 10 listeners in the past month, and shows deemed "slop" are permanently demonetized or removed.** RSS.com's Alberto Betella: missed content is "a scale problem, not a policy one".

### S6. Hacker News: "Podcast industry under siege as AI bots flood airways with programs"
- URL: https://news.ycombinator.com/item?id=46276851
- Forum: HN, linking a Slashdot story; 15 points, 6 comments. Date: 2025-12-15. Kind: dissent
- Read status: read in full
- 1123581321 says the podcast app Castro removed Inception Point AI content from its index. jajuuka says of Google-generated podcasts: "the presenters lack any sense of personality and feel as deep as cardboard". simojo wants AI shows to "reside in their own place". xnx: "you now need an agent to preprocess the miasma of podcast slop."

### S7. Hacker News Show HN: "A fully automated podcast" (That Horoscope Podcast)
- URL: https://news.ycombinator.com/item?id=31460931
- Forum: HN; 49 points, 31 comments. Date: 2022-05-21. Kind: practice (older)
- Read status: read in full
- Twelve daily horoscope shows generated end to end, from rule-based scripts and about 350 prerecorded human phrase fragments, hosted on Anchor. Most episodes got about 40–50 listens and one got 400+. Commenters caught a **wrong date** read on air ("Thursday 21st of April" on Saturday 21 May). The author blamed a manually entered value: "trust the human in the loop to put date in wrong." The author also proposed "a 'generated'=true/false flag on RSS feeds", which predates today's disclosure tags.

### S8. Hacker News Show HN threads for daily AI news podcasts (grouped)
- URLs and dates:
  - https://news.ycombinator.com/item?id=47143324 ("Intellegix HN Daily", shown as "10 months ago", so about Feb 2026)
  - https://news.ycombinator.com/item?id=47281055 ("Unread", about Mar 2026)
  - https://news.ycombinator.com/item?id=45004337 (HuggingFace papers daily, 2025-08-24)
- Kind: practice / new
- Read status: read in full. All three threads are tiny.
- Intellegix: "scrape HN -> LLM summarization -> script generation -> TTS -> auto-publish to Spotify". It got 1 point and 0 comments.
- Unread's author compared TTS engines: ElevenLabs is "great" but "way too expensive", OpenAI TTS is "okay, but barely", and Gemini 2.5 TTS hit the price/quality balance and had SSML-like control.
- HF papers: a daily run driven by a GitHub Actions workflow, which got 1 comment.
- [inference] Several daily AI news podcasts were posted to HN, and none of these threads drew meaningful engagement. The genre is crowded, and a show aggregated from HN or the news is not a differentiator in itself.

### S9. Clear Intelligence: "Podcast as an Engineering Problem" (Daily Circuit)
- URL: https://clearintelligence.substack.com/p/podcast-as-an-engineering-problem
- Publisher: Substack (Cristiano Aguiar). The article says it was written by AI. Date: 2026-12-21. Kind: new / practice
- Read status: read in full
- A daily AI news show with four LLM "hosts". Failures reported:
  - A save "returned a success-shaped empty result" and did not persist. A read-back check caught it.
  - **TTS sometimes appended about 67 seconds of fluent but invented speech, which the author heard before the instruments caught it.**
  - The xAI API dropped six consecutive turns. The show reassigned those segments and shipped anyway.
  - Browser-session automation expired and hit 2FA. Switching to one API key per provider removed that class of failure.
- Fixes: cost fell about 40% after slimming the memory from 26k to 9k characters, bounding retrieval to the last 7 days, and capping web searches per turn. **A full Whisper transcript is diffed against the script before publishing.**

### S10. dev.to: "How I Built an AI Pipeline That Produces Daily Investigative Podcasts"
- URL: https://dev.to/d33ply/how-i-built-an-ai-pipeline-that-produces-daily-investigative-podcasts-27pn
- Publisher: dev.to (d33ply). Date: 2026-02-15. Kind: new / practice
- Read status: read in full
- Stack: Claude Opus 4.5 writes the script, Qwen3-TTS runs on RunPod with VibeVoice as fallback, and QA uses Qwen3-ASR and Whisper. Cost is about $0.91 an episode: script about $0.65, TTS about $0.15.
- "You can't ship that": TTS garbles words, adds pauses and skips phrases. **QA transcribes each section back to text and diffs it against the script (Levenshtein, WER), flagging `ttsError`, `longPause`, `missingWord` and `extraWord`.**
- Chunking: splitting the script into 30+ chunks produced 40+ minute episodes with awkward pauses. About 7 semantic sections fixed it.
- No listener numbers are reported; the post had 1 reaction.

### S11. HackerNoon: "How I Built an Automated AI Podcast Generator for £0.03 per Episode"
- URL: https://hackernoon.com/how-i-built-an-automated-ai-podcast-generator-for-pound003-per-episode
- Publisher: HackerNoon (sammii). Date: 2026-12-01. Kind: new / practice
- Read status: read in full
- Claude (haiku-4-5) returns JSON (title, narration segments, show notes). Kokoro TTS runs locally behind FastAPI, and ffmpeg joins the segments with concat `-c copy`. Total cost is about £0.02–0.03 an episode.
- Lesson: **Kokoro reads everything aloud, so cues like "[thoughtful pause]" get spoken. The prompt must forbid stage directions and markers.** The author reports good pacing and no robotic artifacts. Error handling is not discussed.

### S12. freeCodeCamp: "How to turn your favorite blogs into a personal podcast" (PostCast)
- URL: https://www.freecodecamp.org/news/how-to-turn-your-favorite-blogs-into-personal-podcast/
- Publisher: freeCodeCamp (Spruce Emmanuel). Date: 2026-01-21. Kind: practice
- Read status: read in full
- RSS is preferred to scraping because scraped HTML is noisy. Daily GitHub Actions cron `0 6 * * *`. Text must be cleaned for speech: URLs, images and symbols replaced, code blocks turned into "[Code example omitted]".
- [inference, from the summary's code review] The sample feed is overwritten on every run with **no GUIDs or dates**. In a published feed that would cause duplicate or missing episodes in directories.

### S13. Stavros' Stuff: "Making an AI-generated sleep podcast"
- URL: https://www.stavros.io/posts/making-ai-podcast/
- Publisher: personal blog. Date: started 2021-12-03. Kind: practice (older)
- Read status: read in full
- Google's TTS voice was "grating", so the author moved to Azure with SSML. GPT-3 repeated itself and drifted to early endings. The 5,000-character TTS cap forced splitting. Feeding the output back as the prompt multiplied cost.
- **The purchased background soundscape turned out to be copyrighted, so episodes were taken down and remade.** Feedback from HN drove the change of voice.

### S14. Futurity: "AI 'podcasts' are prone to errors" (Univ. of Pittsburgh / AGU study of NotebookLM)
- URL: https://www.futurity.org/ai-generated-podcasts-3323312/
- Publisher: Futurity. The underlying paper is in AGU *Perspectives of Earth and Space Scientists*, Oct 2025. Date: 2026-02-24. Kind: dissent / new
- Read status: read in full
- Three Mars-volcanism papers were turned into NotebookLM audio overviews. Errors included unjustified extrapolation: one overview inferred liquid water and possible life, which neither appears in the paper. **"Errors always appeared at the end of each overview."** The tool is "doubtful to be a replacement for critically reading the source material." This was a small qualitative study with no error rate.

### S15. Listen Notes: "Notebook LM: A threat to the Podcasting World"
- URL: https://www.listennotes.com/blog/notebook-lm-a-threat-to-the-podcasting-world-79
- Publisher: Listen Notes (Wenbin Fang). Date: 2024-10-07. Kind: dissent
- Read status: read in full
- Listen Notes deleted 500+ fake NotebookLM-made shows in one weekend, using a "NotebookLM Detector" and human moderation, and published a list on Kaggle. It treats such shows as "low-quality, automated content not meant for human listeners". Detection criteria are not disclosed.

### S16. TechCrunch: Huxe shuts down
- URL: https://techcrunch.com/2026/05/22/audio-generation-app-huxe-founded-by-former-notebooklm-developers-shuts-down/
- Publisher: TechCrunch (Ivan Mehta). Date: 2026-05-22. Kind: dissent (retrospective)
- Read status: read in full
- Huxe was an AI daily-briefing app from former NotebookLM leads. It raised $4.6M and shut down less than a year after its September 2025 launch, announced 2026-05-21. No reason was given ("The team is moving on to new things"). TechCrunch notes the shutdown came a day after Spotify launched a similar personal-podcast feature and calls AI podcast generation "commoditized". User data was deleted after 7 days.

### S17. Apple Podcasts Content Guidelines
- URL: https://podcasters.apple.com/support/891-content-and-subscription-guidelines
- Publisher: Apple. Date: live page, read 2026-12-26 (no visible date). Kind: practice (policy)
- Read status: read in full
- §1.11: creators using AI to generate audio or video must disclose it "prominent[ly]" in both the content and the metadata, "for each episode and show". This includes synthetic voices.
- §1.12: AI must not be used against the guidelines, including to mislead about or distort real events.
- §1.9: duplicate submissions may be removed.
- §1.4: no mimicking other shows.

### S18. Spotify Newsroom: "Building a More Trusted Podcast Experience…"
- URL: https://newsroom.spotify.com/?p=40617
- Publisher: Spotify. Date: 2026-05-19. Kind: new (policy)
- Read status: read in full
- "Verified by Spotify" badges for shows. Eligibility is based on "sustained listener activity", good policy standing and "verified audience authenticity".
- Spotify will remove content that impersonates a creator's likeness, including AI voice cloning.
- **No AI-labeling rule appears on this page.** RSS.com (S19) claims Spotify uses three tiers (human, AI-assisted, fully AI), but I could not confirm that from Spotify itself.

### S19. RSS.com: "AI disclosure in podcasting: what it is, why it matters, how to do it"
- URL: https://rss.com/blog/ai-disclosure-in-podcasting-what-it-is-why-it-matters-and-how-to-do-it/
- Publisher: RSS.com. Date: 2026-03-09. Kind: new
- Read status: read in full
- AI disclosure "currently lives in the podcast:txt tag" (Podcasting 2.0). RSS.com shipped it in March 2026 and Spreaker adopted "the same tag and attribute". **The exact attribute syntax was not on the page, so check it before implementing.**
- Policies it cites:
  - YouTube requires disclosure of "realistic altered or synthetic content".
  - The EU AI Act Art. 50 applies from August 2026, with fines it reports as up to €15M or 3% of turnover. [I did not check this against the Act's text.]
- Related: Podnews (2026-03-09, https://podnews.net/update/ai-disclosures, read in full) covers RSS.com's shouldidisclose.ai, which bases disclosure on "substance, rather than merely tools".

### S20. n8n workflow 6945: "Convert RSS feeds into a podcast with Google Gemini, Kokoro TTS and FFmpeg"
- URL: https://n8n.io/workflows/6945-convert-rss-feeds-into-a-podcast-with-google-gemini-kokoro-tts-and-ffmpeg/
- Publisher: n8n (Jonas / jony-cornelio). Date: last updated about 10 months ago, so about Feb 2026. Kind: practice
- Read status: read in full
- Steps: daily trigger, RSS filtered to recent items, a Gemini digest, then a second agent rewrites it as a two-speaker script. Each line goes to Kokoro TTS, and ffmpeg joins the chunks into an MP3 sent to Telegram.
- The page lists **no limitations**: no fact-check, no QA, no length control, no RSS publishing. [inference] It is a delivery-to-self demo, not a publishable pipeline.

### S21. podcastfy issue tracker
- URL: https://github.com/souzatharsis/podcastfy/issues
- Publisher: GitHub. Date: read 2026-12-26; issues run from 2024-10 to 2026-10. Kind: practice / dissent
- Read status: partially. First page only: 25 of 89 open issues.
- TTS: Gemini TTS voice runtime errors (#295, #296, Nov 2025), "Poor audio quality" (#259), "Text split into 0 chunks No audio data chunks provided" (#264).
- Length control: "max_output_tokens not passed to prompt" (#258), "Longform always generate 1 part" (#248).
- Quota: "429 Resource has been exhausted for short transcript" (#276).
- Environment and dependencies: "audioop removed in python 3.13" (#251), Lambda read-only filesystem (#256), YouTube URLs fail from servers (#255), 403 errors on popular sites (#290).
- **Security: unauthenticated SSRF (#317) and local file disclosure (#318) via the /generate `urls` parameter, both 2026-10-17.**
- No hallucination issues are visible.

### S22. open-notebooklm (gabrielchua)
- URL: https://github.com/gabrielchua/open-notebooklm
- Publisher: GitHub. Date: read 2026-12-26; last commit date not shown. Kind: practice
- Read status: partially (README only)
- Turns a PDF into a dialogue MP3 using Llama 3.3 70B on Fireworks with Instructor/Pydantic structured output, plus MeloTTS and Bark. About 2.6k stars, Apache-2.0. The README has no limitations section.

---

## Lessons

| # | Mistake or problem | How often seen | Mitigation others used | Sources |
|---|---|---|---|---|
| L1 | TTS artifacts: garbled words, groans, repeated words, sentences cut off mid-stream, skipped phrases | Very common (5+) | ASR round-trip: transcribe the audio (Whisper or Qwen3-ASR), diff against the script, gate on WER, missing or extra words and long pauses | S1, S2, S9, S10, S21 |
| L2 | TTS **inventing** audio that is not in the script (about 67 s of fluent fake speech) | 2 | Full-transcript diff before publishing; check duration against the expected words per minute | S9, S10 |
| L3 | Stage directions or markup read aloud ("[thoughtful pause]") | 1–2 | Prompt forbids markers; strip non-speech tokens before TTS | S11, S12 |
| L4 | Symbols, URLs, code and brand names read badly | 2–3 | Speech-normalization pass (URLs, symbols, images, code); pronunciation lexicon | S12, S13; search snippet about a Wondercraft voice clone (not read) |
| L5 | Too many TTS chunks give awkward pauses and runaway length (40+ min) | 1 | Fewer, larger semantic sections (about 7) | S10 |
| L6 | Length not honored by the generator (token caps ignored, longform makes 1 part) | 2 | Enforce length in code: count words, then regenerate or trim, instead of trusting the prompt | S21, S13 |
| L7 | Hallucinated extrapolation, often at the end (wrap-ups and conclusions) | 2–3 | Keep the outro templated or source-bound; fact-check closing sentences hardest [inference from S14] | S14, S10 |
| L8 | Wrong date or time read on air | 1 | Generate dates in code, never by hand or by the LLM | S7 |
| L9 | Monotone delivery, recycled clichés, "no personality", "metaphor-heavy" filler | Very common | Better voice or engine; ban clichés in the prompt; a distinct editorial angle (several builders say so, none measured it) | S1, S2, S6, S8, S13 |
| L10 | Audience indifference: Show HN posts with 0–2 comments, tens of listens | Common | Niche or personal angle; build a direct audience; set shutdown or keep criteria up front | S7, S8, S10, S16 |
| L11 | Classified as "low-effort AI", so delisted, demonetized or hidden (Podcast Index `/recent/problematic`, RSS.com, Castro, Listen Notes) | Growing (2024→2026) | Clear disclosure; one curated show, not a flood; real editorial value; no duplicate feeds | S4, S5, S6, S15, S17 |
| L12 | Missing AI disclosure, then retrofitted after backlash | Inception Point (per search snippet) | Disclose in the audio, show notes and the RSS tag (`podcast:txt` per RSS.com) from day one | S17, S19; search snippet on Inception Point (not read) |
| L13 | Music or asset copyright found after publishing, so episodes taken down | 1 | Check licenses before launch; keep the license files | S13 |
| L14 | Silent failures (a save that reports success but did nothing) and provider outages | 1–2 | Read back after every write; per-provider fallback; API keys, not browser sessions | S9 |
| L15 | Cost blow-ups from oversized context or search fan-out | 2 | Bound retrieval (7-day window), slim memory, cap searches; feed back less text | S9, S13 |
| L16 | Feed hygiene: no GUIDs or dates, feed overwritten each run | 1 | Stable GUIDs, pubDate and idempotent publishing | S12 |
| L17 | Library or dependency fragility (Python 3.13 dropped audioop, read-only filesystems, 429 quotas, server-side fetch blocks) | Common in podcastfy | Pin versions; retry with backoff; prefer RSS or APIs to scraping | S21, S12 |
| L18 | Security holes in podcast-generator APIs (SSRF, local file read) | 1 | Never expose URL-fetching endpoints; allowlist source domains | S21 |
| L19 | Single-vendor dependency: the AI audio product itself shut down | 1 (Huxe) | Own the pipeline and keep swappable TTS/LLM adapters | S16, S11 |

---

## Schools of practice

1. **Mass-volume "programmatic" networks** (Inception Point / Quiet Please). Thousands of shows, about $1 an episode, about 1 hour from start to publish, profitable at about 20 listeners an episode. Little human review: per a search snippet, review happens only for sensitive topics such as news. The result is heavy backlash, audio glitches, removal from Castro, and flags in Podcast Index. This is the model the project must look nothing like. (S1–S5)
2. **Personal or private briefings** (Huxe, Unread, the Portia agent posting to Slack and Discord, the n8n workflow posting to Telegram, PostCast). Short, single-listener audio with low stakes for accuracy and no directory exposure. The genre is being commoditized by platforms: Spotify's personal-podcast feature came a day before Huxe shut down. (S8, S12, S16, S20)
3. **Single-show, engineered-QA pipelines** (d33ply, Daily Circuit, Podify). One show, publicly distributed, with automated QA gates: an ASR diff, read-back checks, provider fallback and bounded retrieval. Cost is $0.03 to $1 an episode. This is closest to the target design, but none of these shows reports a meaningful audience. (S9, S10, S11)
4. **Grounded "notebook" overviews** (NotebookLM, open-notebooklm, podcastfy). Generated only from supplied documents, which lowers hallucination but does not remove it: errors cluster in conclusions. Uploading these to directories got 500+ shows deleted by Listen Notes in one weekend. (S14, S15, S21, S22)

---

## Open questions

- **Podcast Index criteria:** what makes a feed "low-effort AI" in `/recent/problematic`, and do Apple or Spotify consume that list? The spec's distribution depends on Podcast Index. No criteria were found.
- **`podcast:txt` AI-disclosure syntax:** what exact syntax did RSS.com and Spreaker standardize, and does any app read it?
- **Spotify labeling:** does Spotify have an AI-disclosure or labeling rule for podcasts? Its own newsroom page (S18) shows only the impersonation rule. The three-tier claim is from RSS.com only.
- **Monetization later:** would a single, disclosed, curated AI show pass RSS.com-style "slop" demonetization tests and Spotify verification ("sustained listener activity")?
- **Listener tolerance:** no source gives retention data for single-narrator AI news. One search snippet cites a Sounds Profitable survey (29% of monthly podcast listeners accept AI hosts), but I did not read it.
- **HyperFeeder:** has it moved, or was it removed? The spec links to it.
- **Reddit:** builder lessons there remain unsurveyed because the tool refused the domain.

---

## Red flags (instructions aimed at AI readers or agents)

None found. No page I fetched contained text addressed to AI agents or LLMs. The n8n page links an `llms.txt` file described as "all machine-readable content". That is a neutral pointer, not an instruction, and I did not fetch it.

Other cautions (not injections):
- S9 is written by AI, about an AI show. Its claims are self-reported.
- S3's author runs a competing human production company.
- The podslop percentages (S4, S5) come from an AI classifier at Podcast Index and swing between about 17% and 46% depending on the window.
- Several SEO-style pages from the searches ("$10K/Month Podcast Empire", podcastify.io explainers) were skipped as marketing.
