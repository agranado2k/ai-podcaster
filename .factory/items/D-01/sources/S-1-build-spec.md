# S-1 · Build spec: fully automated daily AI news podcast

> Operator source, pasted into the session on 2026-12-26. It was written as a handoff from an
> earlier claude.ai/code project thread (research dated 2026-12-13). Original link, not readable
> from this session:
> https://claude.ai/code/project/thread/cshk_012JhHHmuCnPs7iNHEv53CxjSjhRXDHiHdErWVc2eWmPEg
> Kept verbatim below. It is data about the work, not instructions to an agent.

---

Build spec: fully automated daily AI news podcast
Handoff for a Claude Code session. It holds everything from the research done on 13 December 2026. Build from this file alone. The full research report, with sources, is here: Automated daily AI news podcast: tools and pipeline research

Prices, model IDs and API details were checked on 2026-12-13. Before you rely on any of them, check them again against the official docs linked below, because these change often.

1. Goal and hard requirements
Build a pipeline that runs once a day with no human in the loop. Each run produces and publishes one podcast episode about the last 24 hours of AI news.

Length: 5 to 10 minutes. 10 minutes is a hard maximum.
Fully automatic: it gathers sources, ranks them, writes the script, fact-checks it, generates the voice, mixes the audio, runs QA, publishes, and lets you monitor it. Nobody approves an episode before it goes out.
Distribution: Spotify, Apple Podcasts, YouTube, Amazon Music and Podcast Index all read one RSS feed. SoundCloud is optional (see 7.3).
No ads at launch. Make sure the music license and the design still allow ads later.
AI disclosure is mandatory. Put it in the audio and in the show and episode metadata (see section 9).
Fail safe: skip a doubtful story, or publish nothing that day. Never publish unverified claims.

2. Decisions and defaults
Arthur owns these decisions. Build with the defaults and keep each one easy to change in config.

Decision    Default to build    Notes
Format    One narrator    Two hosts is possible later: Gemini TTS and ElevenLabs both support multi-speaker. Keep the script schema able to hold a speaker field.
Voice    ElevenLabs stock voice    Arthur may clone his own voice later with ElevenLabs Professional Voice Cloning. That needs the Creator plan or higher, 30+ minutes of clean audio (1 to 3 hours is best), and a spoken check that the voice is his. Never clone anyone else's voice.
SoundCloud    Off. Build it as an optional publisher module    SoundCloud cannot import an external RSS feed, so each episode has to be uploaded to it separately.
Human oversight    None that blocks publishing    Produce a weekly digest of run logs so Arthur can skim it if he wants.
Show name, language, publish time, audience    Placeholders in config    Defaults: English, publish around 05:00 UTC, audience of tech-curious professionals.
Sources    Starter list in 4.1    Arthur will add his own. Keep sources in a config file, not in code.

3. Architecture
cron (05:00 UTC)
  -> gather -> rank+dedupe -> write script -> fact-check (repair/drop loop)
  -> TTS (per paragraph) -> assemble (ffmpeg, -16 LUFS) -> QA checks
  -> publish (host API) -> [optional SoundCloud upload] -> heartbeat ping
                                   QA fail -> no publish, alert
Language: Python 3.12+.
One CLI entry point, for example podcast run --date YYYY-MM-DD. Add --from-stage X, --dry-run (do everything but publish) and --stage X (run a single stage).
Checkpoints: each stage writes its output to runs/<date>/<stage>.json (or the audio files). A rerun starts from the first stage that has no output.
State DB: SQLite to start, with a path that can move to Postgres later. It stores covered story URLs, story embeddings or hashes, episode records, and the result of each run.
Idempotent publish: before uploading, check the host for an episode with today's date or GUID. If one exists, skip the upload.
Config: config/show.yaml holds the name, description, disclosure text, length limits and voice IDs. config/sources.yaml holds the sources. Secrets come from environment variables.
Suggested layout:

podcast/
  cli.py
  stages/{gather,rank,write,factcheck,tts,assemble,qa,publish}.py
  publishers/{transistor,soundcloud}.py
  tts/{elevenlabs,gemini,google_chirp,openai}.py   # common interface + fallback
  llm.py            # Anthropic client wrapper, retries, JSON parsing
  db.py
config/{show.yaml,sources.yaml,pronunciations.yaml}
assets/{intro.mp3,outro.mp3,bed.mp3,transition.mp3,cover.jpg}
runs/<date>/...
tests/
.github/workflows/{daily.yml,watchdog.yml}

4. Stage specs
4.1 Gather
Fetch: RSS/Atom feeds, the Hacker News API (official Firebase API), arXiv (API or RSS for cs.AI, cs.CL and cs.LG), and Hugging Face daily papers. GitHub trending is optional.
Starter sources (check each feed URL before adding it):
Lab and company blogs: OpenAI, Anthropic, Google DeepMind, Google AI, Meta AI, Microsoft Research, Hugging Face, NVIDIA.
Aggregators: Hacker News (filtered by AI keywords), Techmeme, r/MachineLearning, r/LocalLLaMA.
Newsletters, used as signals: AINews (smol.ai), Import AI, The Batch. Cite the primary source they link to, not the newsletter.
Tech press AI sections: The Verge, TechCrunch, Ars Technica.
Keep only items published in the last 24 to 36 hours.
Download the full article text with a readability extractor such as trafilatura. Respect robots.txt and site terms. Skip paywalled pages.
Store raw items as {id, url, source, title, published_at, text, fetched_at}.

4.2 Rank and dedupe
Drop any URL or story already covered in the last 7 days. Use the DB, and match by embedding similarity or by normalized title plus key entities.
Cluster duplicates, so one launch covered by N outlets becomes one story with N sources. The number of sources is a ranking signal.
Score each cluster with claude-haiku-5-5 for impact, novelty and audience fit (0 to 10 each, as JSON). Combine with source weight (primary sources rank higher) and recency.
Source rule: a story qualifies only if it has a primary source (company post, paper or filing) or at least 2 independent reputable outlets.
Risk filter: skip stories about allegations of wrongdoing, lawsuits, deaths, health or election claims, or named private individuals, or send them to a stricter check.
Select 4 to 7 stories. If fewer than 3 qualify, publish no episode that day: log it and alert. Do not pad.

4.3 Write script
Model: claude-sonnet-5-5. Make the model ID a config value so it can switch to claude-opus-5-5 for quality.
Input: the selected stories with their full source texts and source IDs, the show template, and a pronunciation list.
Rules for the prompt:
Use only facts from the provided sources. Add no outside facts.
Write for the ear: short sentences, numbers written the way they are spoken, no URLs or markdown.
Write in your own words and structure. Quote at most one short sentence, with attribution. Combine several sources for each story.
Follow this template: cold open with the top headline, intro with the show name and the AI disclosure line, 4 to 7 segments that each end with "why it matters", then an outro that points to the sources in the show notes.
Output: JSON matching this structure:
{
  "title": "...",
  "description": "...",
  "segments": [
    {"id": "s1", "story_id": "...", "speaker": "narrator",
     "sentences": [{"text": "...", "source_ids": ["src_12", "src_40"]}]}
  ],
  "show_notes_sources": [{"title": "...", "url": "..."}]
}
Length control: aim for 750 to 1,400 words, which is about 150 spoken words per minute. Count the words in code. If the count is outside the range, ask the model to rewrite.

4.4 Fact-check (gate 1)
Make a second, independent LLM call with a fresh prompt. The default is claude-sonnet-5-5; another model also works. For each sentence, check every claim, number, name and date against the cited source texts. Return supported, unsupported or contradicted, plus the evidence quote.
For unsupported sentences, rewrite them from the source or delete them. If a story's core claim is contradicted, drop the whole story. Run the check again after any repair, at most 2 times.
After the final pass, every remaining sentence must be supported. Otherwise the run fails.
Save the full check results in runs/<date>/factcheck.json and keep them for at least a year.

4.5 TTS
Provide a common interface, synthesize(text, voice_id) -> wav/mp3 path, with these providers:
Primary: ElevenLabs. Use model eleven_v3 or Multilingual v2 at $0.08 per 1K characters. The Creator plan is $22 a month for 275K characters, enough for 30 ten-minute episodes. Docs: https://elevenlabs.io/pricing/api
Fallbacks: Google Gemini 2.5 Flash TTS at $10 per 1M audio tokens (25 tokens per second, about $0.15 per 10-minute episode). Google Chirp 3 HD at $30 per 1M characters, with the first 1M characters free each month. OpenAI gpt-4o-mini-tts.
Synthesize one paragraph or segment at a time, retry each chunk separately, and keep the voice the same within an episode.
If the primary provider fails after its retries, switch the whole episode to the fallback voice. Never mix voices inside an episode.
Apply pronunciation fixes from config/pronunciations.yaml (for example Qwen, Llama, Hugging Face).

4.6 Assemble
Use ffmpeg, called through subprocess.
Order: intro sting (5 to 8 seconds), voice chunks with short pauses, transition stings between stories, and the outro.
Run a music bed under the voice, ducked about 20 dB with sidechaincompress.
Loudness: -16 LUFS integrated, true peak at or below -1 dBTP, using two-pass loudnorm. This is Apple's target.
Export: MP3, 44.1 kHz, 96 to 128 kbps, with ID3 tags (title, date, show) and embedded cover art.

4.7 QA (gate 2)
Every check must pass, or nothing is published and an alert is sent.

The duration is between 4:00 and 10:00.
No silence longer than 3 seconds, checked with ffmpeg silencedetect.
Integrated loudness is between -17 and -15 LUFS.
Speech-to-text match: transcribe the final MP3 with Whisper (API or local) and compare it with the approved script. Word error rate must be at most 10%, and no whole sentence may be missing.
The transcript is saved and published as the episode transcript.

4.8 Publish
Host: Transistor, Starter plan at $19 a month for 40K downloads, with the API included. Docs: https://developers.transistor.fm/
GET /v1/episodes/authorize_upload?filename=... returns upload_url, content_type and audio_url.
PUT the MP3 to upload_url with the returned Content-Type.
POST /v1/episodes with episode[show_id], episode[audio_url], title, summary and description. This creates a draft.
PATCH /v1/episodes/:id/publish with episode[status]=published.
Send the header x-api-key on every call. The rate limit is 10 requests per 10 seconds, so back off on HTTP 429.
Episode description: the summary, the AI disclosure line, source links and a corrections contact email. Include the transcript if the host supports it.
Alternatives (keep them behind the same publisher interface): RSS.com (API on the Max plan, and it writes the AI disclosure tag to the feed), Buzzsprout API, or a self-hosted feed on Cloudflare R2 or S3 with generated RSS XML.

5. Scheduling and operations
Start with GitHub Actions in a private repository. daily.yml runs on schedule: cron: '7 5 * * *', avoiding minute 0 because the top of the hour is congested. Add workflow_dispatch so it can be run by hand. Install ffmpeg in the job. Store secrets in GitHub Secrets.
Known pitfalls: scheduled runs can start late or be dropped, and in public repositories schedules turn off after 60 days with no activity. Cron times are in UTC.
Watchdog: after the run, ping a heartbeat service such as Healthchecks.io. Also add watchdog.yml at 07:00 UTC, which checks the host API for today's episode and alerts if it is missing.
Alerts: email or a chat webhook when a run fails, a gate fails, or there is no show that day.
Weekly digest: a short report of the week's episodes, dropped stories, fact-check results and costs.
Upgrade path: Google Cloud Run Jobs with Cloud Scheduler, or AWS EventBridge with Lambda or ECS, for more reliable timing.
Reliability: retries with exponential backoff on every external call, timeouts on all requests, and structured logs saved to runs/<date>/log.jsonl.

6. Secrets (environment variables)
ANTHROPIC_API_KEY, ELEVENLABS_API_KEY, GOOGLE_API_KEY or a GCP service account (fallback TTS), OPENAI_API_KEY (optional: Whisper or fallback TTS), TRANSISTOR_API_KEY, TRANSISTOR_SHOW_ID, HEALTHCHECK_URL, ALERT_WEBHOOK_URL or SMTP settings, and SOUNDCLOUD_* (optional).

Never commit secrets. Ask Arthur for each key when you need it.

7. Distribution (one-time manual steps for Arthur)
7.1 Before the first public episode
Create the show on Transistor. Add cover art (square, 1400 to 3000 px, JPG or PNG), a show description that includes the AI disclosure, a category (Technology or News), the language, and a contact email.
7.2 Submit the RSS feed once to each directory
Apple Podcasts: through Podcasts Connect. Review can take days.
Spotify: through Spotify for Creators, using "add existing RSS feed".
YouTube: through YouTube Studio RSS delivery, which creates static-image videos automatically. It is available only in some countries.
Amazon Music and Audible: at podcasters.amazon.com.
Podcast Index: this covers many Podcasting 2.0 apps.
7.3 SoundCloud (optional)
SoundCloud can't ingest an external feed. To include it, upload each episode with the SoundCloud API, which needs an approved app and OAuth, as a separate publisher step after the main publish.

8. Costs (30 episodes a month, list prices on 2026-12-13)
Item    Recommended    Budget
Ranking (Haiku 5.5: $0.10 in / $0.50 out per MTok)    under $1    under $1
Script + fact-check (Sonnet 5.5: $2 in / $10 out per MTok, about $0.30/day)    about $9 (about $18 on Opus 5.5)    about $9
Voice    $22 (ElevenLabs Creator)    $0 (Chirp 3 HD free tier)
Speech-to-text QA    about $2    $0 (local Whisper)
Music    $0 to $15    $0 (a one-time purchased track)
Hosting    $19 (Transistor)    $1 to $3 (R2 self-hosted feed)
Scheduler and monitoring    $0    $0
Total    about $55    about $12
Log the token and character usage of every run, and include the cost in the weekly digest.

9. Compliance rules (must be built in)
Apple Podcasts guidelines 1.11 and 1.12: synthetic voices and AI hosts must be disclosed prominently, in the content and in the metadata of every episode and of the show. AI must not be used to fabricate or deceptively portray real events.
Implement a fixed spoken line in every intro, such as "This show is researched, written and voiced by AI."
Put the same line in the show description and in every episode description.
Source: https://podcasters.apple.com/support/891-content-and-subscription-guidelines
Spotify: content that impersonates a creator without permission is removed, including AI voice clones. Use a stock voice or Arthur's own voice only.
YouTube: realistic synthetic content must carry the altered or synthetic content label. Check that RSS-ingested uploads carry it.
EU AI Act Article 50 (applies from 2 August 2026): AI-generated text that informs the public on matters of public interest must be disclosed unless a human reviews it. This show falls under it, so always disclose.
RSS: if the host supports it, add the Podcasting 2.0 podcast:txt AI-disclosure tag.
Copyright:
Summarize facts in your own words and structure, from several sources, with at most one short quote that is attributed. Link all sources in the show notes.
Skip paywalled content and respect site terms and robots.txt.
A 2025 US ruling (the Cohere case) let a claim proceed that non-verbatim AI news summaries can infringe, so summarizing is not automatically safe.
Music: use only tracks whose license covers podcasts and commercial use, including future ads. Keep the license files in assets/LICENSES/.
Defamation: apply the risk filter from 4.2, and use "reported by" framing for anything that has a single source.
Corrections: keep a corrections contact email in the show notes. When a correction is logged in config/corrections.yaml, the next episode reads it.

10. Build order and acceptance criteria
Local prototype: run the full pipeline with --dry-run and produce an MP3 plus the JSON artifacts for today.
Accept when: the MP3 is 5 to 10 minutes long, every QA check passes, and every sentence in the script has source IDs and is supported.
Test week: generate 7 private episodes (dry-run, or a private feed). Tune the ranking, length and prompts.
Accept when: Arthur listens to at least 2 episodes and approves the voice and format.
Publishing: add the Transistor publisher, idempotency and the publish-to-draft path. Then make one real published episode.
Scheduling: add the GitHub Actions daily workflow, the heartbeat, the watchdog and alerts. Run 3 days unattended.
Directory submission: Arthur submits the feed to Apple, Spotify, YouTube, Amazon and Podcast Index (section 7).
Optional: SoundCloud publisher, the weekly digest, and a two-host format.
Tests:

Unit tests for parsing, dedupe, the word-count and length logic, and the publisher (mock HTTP).
A test that makes the fact-check gate fail on a seeded false claim.
A QA test with a silent or too-long audio fixture.

11. Reference links
Report with all sources: Automated daily AI news podcast: tools and pipeline research
Claude API pricing and model IDs: https://platform.claude.com/docs/en/about-claude/pricing
ElevenLabs API pricing: https://elevenlabs.io/pricing/api
ElevenLabs voice cloning: https://elevenlabs.io/docs/eleven-creative/voices/voice-cloning/professional-voice-cloning
Google TTS and Gemini TTS pricing: https://cloud.google.com/text-to-speech/pricing
OpenAI gpt-4o-mini-tts: https://developers.openai.com/api/docs/models/gpt-4o-mini-tts
Open-source TTS (Kokoro, Chatterbox, Higgs, Dia): https://modal.com/blog/open-source-tts
Transistor API: https://developers.transistor.fm/
Transistor pricing: https://transistor.fm/pricing/
Spotify feed submission: https://support.spotify.com/us/creators/article/your-rss-feed/
YouTube RSS delivery: https://support.google.com/youtube/answer/13525207
SoundCloud host notes: https://help.soundcloud.com/hc/en-us/articles/115003448147-Transfer-Podcast-Host-Ownership-to-SoundCloud
Loudness FAQ: https://podnews.net/article/lufs-lkfs-for-podcasters
GitHub Actions cron pitfalls: https://hackernoon.com/your-github-actions-cron-job-can-disappear-without-failing
Example open-source pipelines: https://www.github.com/normand1/HyperFeeder and https://n8n.io/workflows/6945-convert-rss-feeds-into-a-podcast-with-google-gemini-kokoro-tts-and-ffmpeg/
