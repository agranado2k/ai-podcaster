# Survey E: what forums and communities say about running AI-generated and automated podcasts

Researcher: subagent, 2026-12-27. Tools used: WebSearch and WebFetch only. All fetched content was treated as untrusted.

## Summary

- **Reddit was unreachable.** WebFetch refused both old.reddit.com and www.reddit.com ("Claude Code is unable to fetch from …"). WebSearch with `allowed_domains: reddit.com` returned "API Error: 400 … domains are not accessible to our user agent: ['reddit.com']". Lobsters returned an Anubis bot-block page. Hacker News, GitHub, dev.to, Podnews and the HF forums all worked.
- **Distribution risk has changed sharply in 2026 and is now the biggest practitioner-facing threat.**
  - The Podcast Index publishes a `/recent/problematic` list of "spam, phishing or low-effort AI" feeds, and it is produced by an AI classifier (Podnews, 2026-04-15).
  - Overcast blocks feeds the Index lists as AI-generated (Podnews directory, item dated Dec 3). Castro de-indexed Inception Point AI (HN, 2025-12-15).
  - YouTube demonetizes "generic or repetitive content … made with a template" (Tubefilter, 2026-07-13).
  - A daily templated AI show is exactly the profile these filters target. [inference]
- **The most common audible failures are not exotic hallucinations. They are pipeline plumbing errors:**
  - speaker tags and markup read aloud (podcastfy #218, #174);
  - the same point repeated across long-form chunks (podcastfy #202);
  - silent truncation and tail-fade in Kokoro above roughly 400–510 phonemes per chunk (kokoro #367, #249);
  - odd prosody on short lines and titles (kokoro #228);
  - mispronounced brand names ("GitHub like git hoob", HN 2023).
- **Factual error rates without human review are high, even for well-resourced teams.** In the Washington Post's own tests of its AI podcast, 68–84% of scripts failed its publishability bar across three rounds. Staff then found fabricated and misattributed quotes after launch (Semafor via Yahoo, 2025-12-15). HN listeners called HackerFM "full of factual errors" (2023-03-02).
- **Listeners dislike fake two-host banter more than they dislike synthetic voices.** The most-upvoted critiques on HackerFM asked for a plain summary "without pretending to be a conversation". Other complaints were slow pace, no critical stance and no personality. Voice realism itself was often praised (HN 2023, 2024, 2025).
- **Copyright and plagiarism exposure is real for news rewrites.** Indicator showed the Daily News Now network re-voicing local and tech outlets (The Verge, TechCrunch, Duke Chronicle) about 15 minutes after publication, and a journalism professor called it "plagiarism" (2026-02-25). No platform takedown was visible in the unpaywalled text.
- **Audience growth is mostly undocumented.** Solo builders' Show HN posts typically get 1–7 points and few or no listener comments. The one documented "growing audience" anecdote (Startup Daily, Podnews Extra 2024-07-26) pivoted into an app. The best-known daily AI show, Hacker News Recap, has 49 ratings (4.4). No first-person post-mortem with download numbers was found.
- **Cost is not the problem.** Builders report about £0.02–0.03 per episode with a cheap LLM plus local Kokoro (HackerNoon, 2026-12-01). Gemini-TTS users recommend a monthly spend cap (flaviocopes, 2026-12-10). The cost surprises reported are quota and 429 errors on long-form runs (podcastfy #237, #276).

## Findings by theme

### 1. Listener reactions to AI voices and formats

- On HackerFM (HN, 351 points, 156 comments, 2023-03-02), reactions split.
  - Praise for the voices: "The quality of the voices here is striking" (breakpointalpha).
  - Objections to the format:
    - SequoiaHope wanted a summary "without pretending to be a conversation between two people";
    - zmmmmm found it "very lacking in expression and no humor";
    - saurik asked why the voices were so slow;
    - drcode noted the hosts never question announcements, and blamed ChatGPT being "trained to avoid confrontational language";
    - lobocinza: "I want a virtual assistant not a virtual friend".
  - Feature requests: per-story timestamps or chapters, and an RSS feed.
  - Source: https://news.ycombinator.com/item?id=34990229
- Simply News (HN, 2024-03-08), a four-agent pipeline (Sorter, Pitcher, Judge, Scripter):
  - Audio was praised as "very natural".
  - crtasm challenged the claim that removing humans makes the pipeline auditable: "How can you audit what's going on inside your LLM?"
  - unraveller argued that bias from the LLM and from the source publishers persists.
  - One user asked for a text version.
  - Source: https://news.ycombinator.com/item?id=39642855
- HN thread on AI podcasts flooding the industry (2025-12-15):
  - AI shows "lack any sense of personality" (jajuuka);
  - automated summaries "should reside in their own place" (simojo);
  - build a direct audience relationship because "platforms haven't figured out filtering yet" (alexgotoi).
  - Source: https://news.ycombinator.com/item?id=46276851
- Inception Point "Quiet Please" shows: Telegraph-reported glitches included garbled loops ("That. That sees some. You're.") and a stray unexplained voice. Hosts have the same monotone rhythm whatever their accent (Futurism, 2025-10-21). Listeners on Rephonic identified the show *Knitting* as AI and called it "AI slop" (Podnews, 2025-09-10).
  - Sources: https://futurism.com/artificial-intelligence/ai-podcast-glitches ; https://podnews.net/update/ai-slop
- Startup Daily (Podnews Extra, 2024-07-26): the automated show "gained a growing audience who enjoyed the unique non-human voices". A later challenge was making the voices sound natural. https://extra.podnews.net/2105583/episodes/15465580

### 2. Delisting, blocking and platform policy (what can get a show buried)

- **Podcast Index:** In a 24-hour snapshot, 45.7% of new shows were "potentially AI-produced". The new `/recent/problematic` API lists "low-effort AI" feeds, flagged by an AI classifier (Podnews, 2026-04-15). https://podnews.net/update/ai-slop-overtakes-humans
- **Overcast:** "Overcast blocks podcasts that are listed in the Podcast Index as being AI-generated". Marco Arment called it "the only way to keep Overcast's search usable". The item is dated Dec 3 and the year is not shown; [inference] it is most likely 2026. https://podnews.net/directory/company/podcast-index
- **Castro:** de-indexed Inception Point AI shows from search for SEO-flooding (reported in the HN comments, 2025-12-15). https://news.ycombinator.com/item?id=46276851
- **YouTube:** the inauthentic-content policy, as clarified on 2026-07-13, demonetizes:
  - "Generic or Repetitive Content", meaning content that "looks like it's made with a template" or is "AI-generated … from generic or unoriginal templates … without the creator's original insight";
  - "AI personas" giving expert advice on health, legal, financial or political topics.
  - Adding a "transformative perspective" keeps a channel in good standing.
  - Source: https://www.tubefilter.com/2026/07/13/youtube-inauthentic-content-monetization-policy-update/
- **Spotify** (newsroom, 2026-05-19):
  - It will remove shows that impersonate a creator's likeness, including through AI voice cloning.
  - A new "Verified" badge requires sustained listening, good standing and authentic audiences.
  - There is no AI-specific podcast rule and no disclosure rule.
  - Source: https://newsroom.spotify.com/2026-05-19/podcast-verification-trust-creators-listeners/
- **Disclosure norms:** RSS.com built shouldidisclose.ai, where disclosure is "based on substance, rather than merely tools". Steven Goldstein: "The issue is whether the audience is intentionally misled" (Podnews, 2026-03-09). https://podnews.net/update/ai-disclosures
  - The RSS.com help page says to answer "Yes" to the AI-content flag "when AI does the creative work your listeners came for". https://help.rss.com/en/support/solutions/articles/44002518955-ai-generated-content-in-podcasting
- **Listen Notes** maintains a growing Kaggle dataset of flagged "AI-generated fake podcasts": 15k (HN, 2025-07-17), 37k (2026-04-04), 50k (2026-10-27).
  - HN commenter sram1337 argued the real issue is low quality and that better shows wouldn't be flagged.
  - Sources: https://news.ycombinator.com/item?id=44595898 ; HN Algolia listing.
- [inference] Several directories and apps now filter on "AI-generated" in general, not only on impersonation or spam. A legitimate daily AI news show with honest disclosure could still be classified and hidden in Overcast and other Podcast-Index-backed apps. This should be treated as a launch risk. Mitigations would be human editorial review, distinctive and accurate metadata, a non-template format, and possibly contacting the Podcast Index about classification.

### 3. Fact errors and hallucinations that went out

- **Washington Post "Your Personal Podcast"** (Semafor via Yahoo, 2025-12-15):
  - 68–84% of scripts failed across three internal test rounds, yet the product launched as a beta.
  - Staff then found pronunciation errors, misattributed and fabricated quotes, and a source's quote presented as the Post's own position.
  - The internal review said further prompt tweaks were unlikely to help "without introducing more risk".
  - Source: https://www.yahoo.com/news/articles/iterate-why-washington-post-launched-020042644.html
- **HackerFM** (2023-03-02): jacobsenscott said it was "full of factual errors". rezonant heard the stage text "Laura reads the article." spoken aloud. ilaksh's suggested mitigation was temperature 0 with the source text in the prompt. https://news.ycombinator.com/item?id=34990229
- **Pacific Content** (2025-08-20): chatbots invent biographical details and URLs. Given a 400-name list, ChatGPT began inventing entries after about 40. The advice is to fact-check against primary sources. https://pacific-content.com/ai-failures-in-podcasting-working-out-the-weak-points/
- **Inception Point** (Podnews, 2026-04-15): one Spanish-language episode contained the model refusal text "I'm sorry, I can't assist with that." This was despite the CEO's 2025 claim that humans review content. https://podnews.net/update/ai-slop-overtakes-humans
- **KAVANA engineering on dev.to** (2026-06-08; vendor post, partly marketing) runs three tiers of review:
  1. a human listens to the audio, not just the transcript, against a checklist;
  2. an automated scan of levels, silences and naturalness dips;
  3. a final authorization step.
  - They name voice-model updates and slow drift as known gaps. https://dev.to/qua_lekuch_8b2a126c50c656/when-ai-hosts-hallucinate-failure-modes-weve-seen-and-how-three-tier-review-catches-them-ndp

### 4. TTS failures on long scripts (Kokoro and others)

- **kokoro #367** (opened 2026-08-30, open): above 510 phonemes, text without newline splits is cut short.
  - The `Truncating … > 510` warning is invisible because `kokoro/__init__.py` calls `logger.disable("kokoro")`.
  - Workaround: `logger.enable("kokoro")` and split text on newlines.
  - Source: https://github.com/hexgrad/kokoro/issues/367
- **kokoro #249** (2025-08-07, open): the voice fades near the end of long sentences, and syllables are sometimes skipped mid-sentence.
  - A commenter (2026-10-04) measured the final word keeping a median 86% of its RMS at 452 phonemes versus 126, and 75% for the worst voice.
  - Splitting at punctuation with a ceiling of about 400 phonemes restored the level.
  - Source: https://github.com/hexgrad/kokoro/issues/249
- **kokoro #228** (2025-06-30, open): titles and short lines are slow and distorted, numbers on short lines get a breath-like artifact, and lines of only punctuation make noises. A generic fix was rejected. Workarounds are to pick a voice per word, or to synthesize the word inside a sentence and cut it out with a forced aligner. https://github.com/hexgrad/kokoro/issues/228
- **Other kokoro issues** on the search page, all open: #392 long pauses (2026-11-06), #380 "ge"/"ch" endings (2026-10-21), #325 kokoro-onnx deadlock at the 510-phoneme limit (2026-05-26), #217 "*" read as "asterisk" (2025-06-04). No issue specifically covers how numbers or acronyms are read aloud. https://github.com/hexgrad/kokoro/issues?q=is%3Aissue+long
- **podcastfy #202** (2024-11-30): long-form mode repeats the same idea three or more times because chunks are generated separately and deduplication is only a prompt instruction. The fix proposed was an LLM reduction pass (PR #205). https://github.com/souzatharsis/podcastfy/issues/202
- **podcastfy #218** (2024-12-28): the narrator says "person 1 greater than", which is a `<Person1>` tag read aloud when speaker turns don't alternate. The issue list also shows #174 "Gemini podcast is reading markup verbosely". https://github.com/souzatharsis/podcastfy/issues/218 ; https://issues.ecosyste.ms/hosts/GitHub/repositories/souzatharsis%2Fpodcastfy/issues
- **Pronunciation in the HN threads:**
  - "she pronounced GitHub like git hoob" (fogleman, 2023-03-02);
  - "80/20 was mispronounced" (a3w, 2025-04-24, Algolia comment 43788051).
- **KAVANA** (2026-06-08): after a voice-model update, years were read wrongly about one time in three. Also reported: abbreviations read as letter strings, unit order wrong, rising intonation on statements, and quality degrading over long segments.
- **Builder writing rules:**
  - "Kokoro narrates exactly what it receives", so put no stage directions in the script (HackerNoon, 2026-12-01).
  - Never read raw paths, flags or URLs aloud; cap segment length at 400–460 words; normalize loudness to EBU R128 −16 LUFS with TP −1.5 (flaviocopes, 2026-12-10).
  - Sources: https://hackernoon.com/how-i-built-an-automated-ai-podcast-generator-for-pound003-per-episode ; https://flaviocopes.com/private-podcast.md

### 5. Cost

- Claude Haiku script plus local Kokoro plus ffmpeg comes to about £0.02–0.03 per episode (HackerNoon, 2026-12-01).
- Inception Point: about $1 per episode, and programmatic ads can be profitable at about 20 listeners (Podnews, 2025-09-10). By 2026-09-29 the company was "no longer trying to monetize" and had about 300 active shows, rebranded as Liquid Studios (https://podnews.net/update/inception-point-pr-stunt).
- AI Gude (GitHub): Firecrawl bills per page, and a crawl cache cuts the cost. https://github.com/alex0ptr/aigude
- podcastfy #237 "longform generation hitting quotas" and #276 "429 … for short transcript".

### 6. Copyright and publisher complaints

- **Indicator, 2026-02-25 (partly paywalled):** Daily News Now publishes about 11,000 episodes a day across 433 or more shows. Its episodes reused facts, order and phrasing from the Duke Chronicle, Fox and NBC affiliates, TechCrunch, the Toronto Star, The Verge and WRAL, often minutes after publication.
  - Bill Adair: "I consider that plagiarism."
  - The operator said the examples were "errors".
  - Source: https://indicator.media/p/this-ai-generated-podcast-network-publishes-11-000-episodes-a-day-it-s-also-ripping-off-media-outlet
  - [inference] The project's own pipeline (trusted sources, LLM rewrite) has the same shape, so attribution, aggregation across several sources, and transformation beyond paraphrase matter.
- The 2023 HackerFM thread raised no copyright concerns.

### 7. Audience growth, abandonment, and what builders would do differently

- Show HN launches of daily AI news podcasts get very little engagement, for example:
  - Digest.fm (2024-08-13, 1 point; the author claims daily publishing to Spotify, Apple and YouTube);
  - AI Gude (2026-11-04, 7 points);
  - Srmed (2026-09-01, 3 points);
  - Daily AI Digest (2025-04-03, 1 point).
  - Sources: https://news.ycombinator.com/item?id=41234550 and the Algolia list at https://hn.algolia.com/api/v1/search_by_date?query=AI%20podcast%20news%20daily&tags=story
- admtal on HN (2023-05-27), the maker of several AI podcasts, asked whether anyone listens "beyond the novelty". The thread got 2 points and no answer. https://news.ycombinator.com/item?id=36097357
- Hacker News Recap (Wondercraft) is still running with 49 ratings at 4.4. Its 2023 "opens up its numbers" post now returns 404. jamescridland advised using op3.dev because Spotify data "is a bit of a black box" (HN, 2023-06-14). https://news.ycombinator.com/item?id=36317084 ; https://podnews.net/podcast/iafw8
- The Automated Daily (Product Hunt, 2023-11-02) shows 2 upvotes and no comments. https://www.producthunt.com/products/the-automated-daily/launches
- Startup Daily pivoted from a show to a personalization app, Quickie (2024-07-26).
- The Portia AI dev.to build (2025-08-01) covers no lessons on TTS, hallucination or cost; reader comments were "awesome" and similar. https://dev.to/portia-ai/how-i-built-an-ai-agent-that-turns-daily-ai-news-into-a-commute-sized-podcast-44pg
- [inference] The pattern across sources is that differentiation comes from curation and editorial judgment ("why rely on your selection"), not from automation. That matches the operator's plan to review scripts and audio by hand in the first weeks.

## Source list

| # | URL | Title | Site | Date | How fully read | One-line claim |
|---|---|---|---|---|---|---|
| 1 | https://news.ycombinator.com/item?id=34990229 | HackerFM – AI Generated HN Podcast | HN | 2023-03-02 | Full thread via summarizer | Voices praised; banter, slowness, factual errors and "git hoob" criticized |
| 2 | https://news.ycombinator.com/item?id=39642855 | Show HN: Simply News | HN | 2024-03-08 | Full (6 comments) | Natural audio; auditability and bias claims challenged |
| 3 | https://news.ycombinator.com/item?id=41234550 | Show HN: Digest.fm | HN | 2024-08-13 | Full | Auto-publishes to Spotify, Apple and YouTube; little engagement |
| 4 | https://news.ycombinator.com/item?id=37900775 | GPT daily 5-minute AI news podcast | HN | 2023-10-16 | Full | Positive comments, no lessons; possible astroturf [inference] |
| 5 | https://discuss.huggingface.co/t/i-used-gpt-to-build-a-daily-5-minute-ai-news-podcast-for-me/58690 | Same project | HF Forums | 2023-10-16 | Full | Same; replies within minutes, similar usernames |
| 6 | https://news.ycombinator.com/item?id=36097357 | Is anybody listening to AI generated podcasts | HN | 2023-05-27 | Full | Maker unsure anyone listens beyond the novelty |
| 7 | https://news.ycombinator.com/item?id=36317084 | HN Recap opens up its numbers | HN | 2023-06-13 | Full; linked article 404 | Use OP3; Spotify data is a black box |
| 8 | https://news.ycombinator.com/item?id=44595898 | 15,000+ AI-generated fake podcasts | HN | 2025-07-17 | Full | Listen Notes flags AI podcasts as spam |
| 9 | https://news.ycombinator.com/item?id=46276851 | Podcast industry under siege as AI bots flood airways | HN | 2025-12-15 | Full | Castro de-indexed Inception Point; AI shows lack personality |
| 10 | https://news.ycombinator.com/item?id=48997941 | Show HN: Orate (Kokoro on-device) | HN | ~2026-07-21 | Full | Kokoro "mostly-natural"; Chatterbox more expressive |
| 11 | https://hn.algolia.com/api/v1/search?query=AI%20generated%20podcast&tags=story | Algolia listing | HN Algolia | Query 2026-12-27 | 40 of 197 hits | Inventory of AI podcast posts, 2021–2026 |
| 12 | https://hn.algolia.com/api/v1/search_by_date?query=AI%20podcast%20news%20daily&tags=story | Algolia listing | HN Algolia | Query 2026-12-27 | First 100k characters | Many daily AI news Show HNs with low engagement |
| 13 | https://github.com/hexgrad/kokoro/issues/367 | Truncation warning muted | GitHub | 2026-08-30 | Full | Silent truncation above 510 phonemes |
| 14 | https://github.com/hexgrad/kokoro/issues/249 | Voice fading at end of long sentences | GitHub | 2025-08-07 / 2026-10-04 | Full | Tail fade near the phoneme limit; ~400-phoneme chunking fixes it |
| 15 | https://github.com/hexgrad/kokoro/issues/228 | Titles and short lines sound weird | GitHub | 2025-06-30 | Full | Short-line prosody artifacts, no generic fix |
| 16 | https://github.com/hexgrad/kokoro/issues?q=is%3Aissue+long | Kokoro issue search | GitHub | Query 2026-12-27 | Page 1 of 2 | Inventory of long-text and pronunciation issues |
| 17 | https://github.com/souzatharsis/podcastfy/issues/202 | Duplicate content on long form | GitHub | 2024-11-30 | Full | Chunked generation repeats content |
| 18 | https://github.com/souzatharsis/podcastfy/issues/218 | Narrator saying "person 1 greater than" | GitHub | 2024-12-28 | Full | Speaker tags read aloud |
| 19 | https://issues.ecosyste.ms/hosts/GitHub/repositories/souzatharsis%2Fpodcastfy/issues | podcastfy issue mirror | ecosyste.ms | Relative dates | Page 1 | Empty audio, quota, markup-reading issues |
| 20 | https://github.com/alex0ptr/aigude | AI Gude README | GitHub | 2025–2026 | Full README | RSS → Firecrawl → Gemini script and TTS → ffmpeg; per-page crawl cost |
| 21 | https://dev.to/portia-ai/how-i-built-an-ai-agent-that-turns-daily-ai-news-into-a-commute-sized-podcast-44pg | Portia daily AI news podcast | dev.to | 2025-08-01 | Full | Podcastfy-based; no lessons on errors |
| 22 | https://dev.to/qua_lekuch_8b2a126c50c656/when-ai-hosts-hallucinate-failure-modes-weve-seen-and-how-three-tier-review-catches-them-ndp | When AI hosts hallucinate | dev.to (vendor) | 2026-06-08 | Full | Phonetic, prosodic and factual failure taxonomy; three-tier review |
| 23 | https://hackernoon.com/how-i-built-an-automated-ai-podcast-generator-for-pound003-per-episode | £0.03 per episode AI podcast | HackerNoon | 2026-12-01 | Full | Claude + Kokoro + ffmpeg; no stage directions |
| 24 | https://flaviocopes.com/private-podcast.md | Private AI morning podcast | Blog | 2026-12-10 | Full | Filter inputs; −16 LUFS; idempotent runs; spend cap |
| 25 | https://www.yahoo.com/news/articles/iterate-why-washington-post-launched-020042644.html | Why WaPo launched an error-ridden AI product | Semafor/Yahoo | 2025-12-15 | Full | 68–84% of scripts failed; fabricated quotes shipped |
| 26 | https://indicator.media/p/this-ai-generated-podcast-network-publishes-11-000-episodes-a-day-it-s-also-ripping-off-media-outlet | AI podcast network ripping off outlets | Indicator | 2026-02-25 | Partial (paywall) | News re-voiced minutes after publication; called plagiarism |
| 27 | https://podnews.net/update/ai-slop-overtakes-humans | More new AI podcasts than human ones | Podnews | 2026-04-15 | Full | 45.7% of new feeds AI; `/recent/problematic` "low-effort AI" |
| 28 | https://podnews.net/directory/company/podcast-index | Podcast Index directory items | Podnews | Dec 3 (year not shown) | Full | Overcast blocks feeds the Index lists as AI |
| 29 | https://podnews.net/update/ai-disclosures | AI disclosure site | Podnews | 2026-03-09 | Full | Disclosure based on substance, not tools |
| 30 | https://podnews.net/update/ai-slop | AI slop | Podnews | 2025-09-10 | Full | $1 per episode; profit at 20 listeners; no disclosure |
| 31 | https://podnews.net/update/inception-point-pr-stunt | Inception Point PR stunt | Podnews | 2026-09-29 | Full | About 300 shows left; stopped monetizing |
| 32 | https://extra.podnews.net/2105583/episodes/15465580 | Startup Daily / Quickie | Podnews Extra | 2024-07-26 | Episode notes | Automated show grew; pivoted to an app |
| 33 | https://podnews.net/podcast/iafw8 | Hacker News Recap | Podnews | Undated | Full | 4.4 from 49 ratings; AI disclosed |
| 34 | https://www.tubefilter.com/2026/07/13/youtube-inauthentic-content-monetization-policy-update/ | YouTube inauthentic content update | Tubefilter | 2026-07-13 | Full | Templated or repetitive AI content demonetized |
| 35 | https://newsroom.spotify.com/2026-05-19/podcast-verification-trust-creators-listeners/ | Podcast verification | Spotify | 2026-05-19 | Full | Impersonation removed; verified badge; no AI disclosure rule |
| 36 | https://pacific-content.com/ai-failures-in-podcasting-working-out-the-weak-points/ | AI failures in podcasting | Pacific Content | 2025-08-20 | Full | Invented facts and URLs; fact-check against primary sources |
| 37 | https://futurism.com/artificial-intelligence/ai-podcast-glitches | AI podcast glitches | Futurism | 2025-10-21 | Full | Garbled loops and monotone delivery in Quiet Please shows |
| 38 | https://www.producthunt.com/products/the-automated-daily/launches | The Automated Daily | Product Hunt | 2023-11-02 | Full | 2 upvotes, no comments |
| 39 | https://help.rss.com/en/support/solutions/articles/44002518955-ai-generated-content-in-podcasting | AI content in podcasting | RSS.com help | "Oct 20" (year not shown) | Full | Flag AI content when AI does the creative work |

## Unread or blocked sources

- old.reddit.com/r/podcasting/search: WebFetch refused ("unable to fetch from old.reddit.com").
- www.reddit.com/r/ChatGPTCoding/comments/13t77nr/: WebFetch refused ("unable to fetch from www.reddit.com").
- WebSearch with `allowed_domains: reddit.com`: "API Error: 400 … not accessible to our user agent". No subreddit (r/podcasting, r/podcasts, r/LocalLLaMA, r/SideProject, r/selfhosted, r/MachineLearning, r/TextToSpeech) could be read.
- lobste.rs search: Anubis bot-protection "Access Denied".
- https://www.wondercraft.ai/post/hacker-news-recap-ai-podcast-metrics: HTTP 404.
- https://www.webpronews.com/ai-generated-podcasts-flood-market-with-glitches-erode-trust: HTTP 403.
- https://www.indiehackers.com/post/i-built-a-tool-that-turns-any-topic-into-your-own-daily-podcast-looking-for-feedback-37184a9e94: HTTP 403.
- Indicator article: the paywalled remainder (platform responses) was not read.
- Not attempted for lack of time: OP3 download stats for Hacker News Recap, HF Kokoro-82M discussion #120 ("Skipping over some words"), open-notebooklm issues, Hashnode and Medium posts, Bloomberg and Quartz pieces on "podslop".
- Seen only in search snippets, not fetched (do not rely on them): Castos' 2.3% counter-figure, the Apple disclosure requirement claim from an aggregator, Goodpods rolling back AI descriptions, the Leadpages experiment.

## Red flags

- No fetched page contained instructions aimed at AI readers.
- The dev.to KAVANA post has an HTML comment `<!-- forem-agent-page: ... -->` containing only a URL and no directives. The post says it was drafted with Codex/DeepSeek, and it promotes the vendor's product; it is weighted as a vendor source.
- Possible astroturfing [inference]: on the ai-dailynews HN post (2023-10-16) and its HF forum twin, several brand-new-looking accounts with similar names ("xl6312", "xlxlxlxlxl") posted generic praise within minutes. This launch feedback is treated as unreliable.
- Search-result summaries made claims that did not hold up when the pages were fetched:
  - one summary said Apple "requires prominent disclosure", which was not verified;
  - RSS.com and Podnews pages did not contain the platform rules the snippets suggested.
- Only fetched text is cited above.
