# Development diary

> Living history of the ai-podcaster build. The **Current state** block at the
> top is the agent re-orientation summary — read it first when picking up the
> project. Below it: forward-chronological entries, newest at the bottom.

---

## Current state — 2026-12-27

<!--
Update this block IN PLACE. It is the only part of this file that is edited
rather than appended to: it answers "where is this project right now?" for an
agent (or a human) opening a fresh session, and a stale answer here poisons
every session that reads it. Entries below are append-only.

Keep it to facts an agent cannot cheaply derive: the phase, what is live, what
is in flight. Do not restate the README.
-->

| Field | Value |
| --- | --- |
| **Phase** | Just bootstrapped from the agentic-sdlc kit. Nothing built yet. |
| **Repo** | `<path on disk>` (`main`). Feature work happens in `worktree/<slug>` on a `<type>/<slug>` branch. |
| **Remote** | `<git remote URL>` |
| **Last commit on `main`** | `<sha>` — `<what it landed>` |
| **Deployed / live** | Nothing yet. |
| **Active worktrees** | `worktree/prd-tracer-bullet` (`docs/prd-tracer-bullet`): PRD 1 of D-01. |
| **Spec status** | No spec yet. |
| **Last housekeeping** | 2026-12-27 — bootstrapped; nothing to audit yet. The docs gate nudges once this date is older than its housekeeping window (`housekeepingDue.windowDays` in the gate config). |

### Open questions / unresolved decisions

<!--
Things that are genuinely undecided, one bullet each, with enough context that
future-you can decide without re-deriving the problem. Strike a line through or
mark **RESOLVED <date>:** in place when it is settled — deleting it loses the
record that it was ever open.
-->

- _None yet._

### Memory pointers for future-me

<!--
The half-dozen facts you keep re-learning. Not documentation — pointers at it.
-->

- **The diary is the orientation document.** Read this `Current state` block at
  session start; everything below it is history.
- **The spec wins** in disputes. When the diary and the spec disagree, the spec
  is the contract and the diary is the log.
- **Decisions live in `docs/adr/`**, not here. A diary entry may *announce* a
  decision, but the ADR is the record.
- **Terms live in `docs/domain-glossary.md`.** One name per concept, everywhere.

### Update protocol

<!--
Shared invariant §8: a rule nothing checks decays into a lie. This protocol is
the cheapest honest form of "when does the diary get written?" — keep it short
enough that it is actually followed, and make the triggers observable events
rather than feelings.
-->

- **Phase milestone reached** → append a new dated entry below.
- **ADR added, decision reversed, or vendor changed** → append a new dated
  entry; do **not** edit old entries.
- **Worktree created for a non-trivial feature** → note it in the next entry;
  remove it from the active list when it merges.
- **Infrastructure changed** → append an entry naming the environment, the size
  of the change, and what moved.
- **Anything above happened** → also refresh the `Current state` block in place.

---

## Entries

<!--
Forward-chronological, newest at the BOTTOM (so reading top-to-bottom reads the
project's history in order). One `###` heading per entry:

    ### YYYY-MM-DD — <headline: what changed, not what you did>

Write what was decided and why, not a commit log — `git log` already exists.
Never edit a past entry; correct it with a new one that references it.
-->

### 2026-12-27 — Bootstrapped from the agentic-sdlc kit

A fully automated daily AI news podcast, gathered, written, fact-checked, voiced and published with no human in the loop.

The repo was created from the `agentic-sdlc` template and personalized by
`bootstrap.sh`: the root `AGENTS.md` agent manual, the portable
`constitution/shared-invariants.md` rulebook, the `scripts/check.sh` docs gate
wired to `.githooks/pre-push`, and this documentation set (diary, ADR index +
MADR template, domain glossary, PR template).

The shared layer taken is recorded in `VERSION`; `UPDATING.md` is the recipe for
moving it forward when the kit does.

First real decisions go in `docs/adr/`; first real progress goes below this
line.

### 2026-12-30 — D-01 spikes: TLDR intake, Kokoro, loudness and Whisper QA all work

Throwaway `/prototype` spikes for discovery D-01 (plan in
`.factory/items/D-01/research.md` §4, "Prototype plan"). Code lived outside the repo and is
deleted; the findings are below. Test text: a 1,150-word, 6,610-character practice script
written for the spike, not news and never published. Machine: 2 CPU cores, 3.8 GB RAM.

- **P6, TLDR AI intake — true.** `https://tldr.tech/api/rss/ai` returned 200 (`text/xml`, 20
  items, the newest `tldr.tech/ai/2026-12-30` at 00:00 GMT). The issue page returned 200 with 27
  outbound links; the 18 carrying `utm_source=tldrai` are the stories, the rest are tracking,
  sign-up, job and social links. Rule for the gatherer: keep `utm_source=tldrai` links, strip
  `utm_*`, then apply the source allowlist (some stories point at x.com or threadreaderapp.com).
- **P4, Kokoro on CPU — true, but slow here.** kokoro 0.9.4, misaki 0.9.4, torch 2.16.0+cpu,
  voice `bm_george`, British (`lang_code="b"`). 426 s of audio in 858 s (0.5× real time), plus
  31 s to load; the first paragraphs ran 5–10× slower than the last, a sign of memory pressure
  on this machine. 162 words a minute. No truncation: P5 found every sentence. Setup snags:
  Python 3.14 is too new (use 3.12); misaki needs spaCy's `en_core_web_sm` installed up front;
  torch 2.16 removed `torch.jit.script`, which breaks the `spacy-curated-transformers` plugin,
  so leave that plugin out or pin torch.
- **P3, loudness — true.** ffmpeg n9.0.2. Kokoro's raw output measured -25.2 LUFS, -7.0 dBTP.
  Two-pass `loudnorm=I=-16:TP=-2:LRA=11` fell back to dynamic mode (+9 dB of gain would break
  the peak ceiling) and gave -16.4 LUFS, -2.3 dBTP. A limiter before the two passes kept linear
  mode and gave -16.4 LUFS, -3.7 dBTP. 128 kbps mono MP3, 426 s, no silence over 3 s. Both meet
  S-1's -17 to -15 LUFS gate.
- **P5, Whisper QA — true.** faster-whisper 1.2.1, `small.en`, int8, 2 threads: 86 s for 426 s.
  WER 2.9% against the script (24 substitutions, 9 deletions), no sentence missing. Almost all
  differences are digits for spoken numbers and US against UK spelling, so the QA gate needs a
  text normaliser before scoring. Real errors: four common words, and "Qwen" heard as "kuwin"
  (add it to `pronunciations.yaml`). PyAV 16 rejects faster-whisper's `metadata_errors`
  argument; decoding with ffmpeg sidesteps it.

Still open: P1/P2 (ElevenLabs key and plan), P7/P8 (a throwaway public GitHub repo), P9–P11.

### 2026-12-30 — D-01 spikes P7 and P8: GitHub serves seekable audio; Cloudflare blocks the feed

Throwaway public repo `agranado2k/ai-podcaster-feed-spike` (the operator's OK, 2026-12-30), with a
49-second neutral AI-voiced test clip (no news), a two-item RSS feed marked `itunes:block`, and one
workflow. To be deleted when the cron data is in.

- **P7, enclosures — true on the server side.** A release asset (`releases/download/...`) answers
  302 to a signed `release-assets.githubusercontent.com` URL, then 200 `application/octet-stream`
  with `accept-ranges: bytes`; a range request gives 206. The Pages copy gives 200 `audio/mp3`,
  `max-age=14400`, and 206 on a range. **Surprise:** the account has a custom Pages domain
  (`agranado.com`) behind Cloudflare, and Cloudflare answers `feed.xml` with a 403 bot challenge
  (`cf-mitigated: challenge`) to curl's user agent, while an Apple podcast user agent gets 200.
  Podcast directory crawlers would likely be challenged too. Options: a Cloudflare rule letting
  `*.xml` and `*.mp3` through, a Pages-free host for the feed, or Transistor. Still open: phone
  playback and seeking, which the operator checks in a podcast app.
- **P8, Actions — true for the job.** A manual run took 67 s from queue to finish: 25 s waiting for
  a runner, ffmpeg 8.0.1 from apt in 33 s, the loudness pass in 1 s on the 49 s clip. An hourly cron
  at :07 records `delay_seconds` in each run's summary; read it after a few days.

### 2026-12-30 — D-01 spikes P1 (half) and P2: ElevenLabs prices and its C2PA mark

The operator installed the ElevenLabs Claude Code plugin and signed in to its MCP server (OAuth,
`https://api.us.elevenlabs.io/v1/mcp`). The account is **Starter**: 40,000 credits a month, ten
voice slots, no professional (PVC) slot.

- **P1, cost — half answered.** Price estimates are free. Through the MCP connector every model
  (`eleven_multilingual_v2`, `eleven_v4`, `eleven_flash_v2_5`) costs 0.5 credits a character,
  which includes a 50% "MCP launch discount". The 6,610-character practice script estimates at
  3,304.5 credits, quoted at $0.66, and the server asks for the user's confirmation at that size.
  Two real clips of one 744-character paragraph (Daniel, the stock British "broadcaster" voice)
  cost 372 credits each. `account_get_usage` still read 0 characters used afterwards. Still
  open: the API rate. The pipeline will run in GitHub Actions with an API key, not through the
  interactive connector, so the discount may not apply. `eleven_v4` read the paragraph in 49.7 s,
  `eleven_multilingual_v2` in 54.1 s.
- **P2, C2PA — false.** Each MP3 carries a signed C2PA manifest in an ID3 `GEOB` frame (17 KB,
  `c2pa.created` with `digitalSourceType` `trainedAlgorithmicMedia`, signed by ElevenLabs,
  c2pa-rs 0.89.0). ffmpeg drops the frame on the loudness pass and even on `-c copy`. Since an
  episode is many clips joined and mastered, the provider's mark can never cover it: we have to
  sign the mastered file ourselves, and keep the raw clips with their manifests.

The clips are in `~/.cache/ai-podcaster-spike/p2-dl/`, outside the repo.

### 2026-12-31 — D-01 spikes P1, P9, P12, P13 and P14

The operator added API keys for ElevenLabs, Google AI Studio and OpenAI, and a DNS-only
Cloudflare record for `podcast.agranado.com`.

- **P1, ElevenLabs API cost — measured.** The key is restricted (no `user_read`), so cost came
  from the `character-cost` response header and the connector's `account_get_usage`. The whole
  6,609-character practice script on `eleven_multilingual_v2` (Daniel) cost **2,644 credits,
  0.40 a character** (counter 744 → 3,388), in one 23 s request, 8 min 18 s of audio. That is
  about $0.40 at Starter's $6 for 40,000 credits; the API page's $0.08 per 1,000 characters
  (S-4) would be $0.53. Starter covers about 15 such episodes a month; a daily show needs about
  79,000 credits, so Creator.
- **P12, Gemini TTS — true, but on the free tier.** `gemini-3.8-flash-tts`, voice Charon, a
  British newsreader prompt: the whole script in **one** request (1,350 text tokens in, 9,804
  audio tokens out, 25 a second), 46 s, 6 min 32 s of 24 kHz WAV. At paid rates that is $0.089
  today and $0.177 from 1 Jan 2027 (S-6). The key turned out to be on the **unpaid tier**, where
  Google may train on and read the content (S-504); the script was invented, so nothing private
  went out. The operator's listening verdict is pending.
- **P9, checker — half done.** A source pack of nine invented articles and the practice script
  with 11 planted errors (numbers, dates, counts, a reversed caveat, two unsupported
  additions). `gemini-3.8-flash` with a strict JSON schema caught **11 of 11**, with source
  quotes, plus one false flag: it called "in force for almost five months" contradicted because
  it was not told the episode's date. The checker must get the date. 39 s, 2,220 tokens in,
  5,376 out. The OpenAI runs failed (`credit_balance_exhausted`), and the Gemini Pro and Carbon
  runs failed on free-tier quota (limit 0), so the OpenAI-vs-Google comparison is still open.
- **P13, signing — true.** `c2patool` 0.27.23 (official `contentauth/c2pa-rs` release,
  SHA-256 checked) signed the loudness-normalised ElevenLabs clip with the original as
  `--parent`: the output carries our manifest and ElevenLabs' as a `parentOf` ingredient,
  "ingredient hash matched", with a DigiCert timestamp. With the bundled test certificate and
  with a CA and signer we made with openssl (EKU emailProtection plus C2PA claim signing), the
  state is **Valid, `signingCredential.untrusted`**; with our root loaded as an anchor it is
  **Trusted**. Checked against the official C2PA Trust List (38 roots, from
  `c2pa-org/conformance-public`), **ElevenLabs' own manifest is also untrusted**: ElevenLabs signs
  with its own "Eleven Labs Inc." CA. So a self-issued signature puts us where our voice
  provider already is.
- **P14, feed past Cloudflare — server side true over HTTP.** The repo's Pages custom domain is
  `podcast.agranado.com` (GitHub added a `CNAME` commit); the feed now uses that host. Over plain
  HTTP, curl gets 200 for `feed.xml` and 206 for a ranged MP3 request, straight from GitHub with
  no challenge. HTTPS waits for GitHub's certificate.

Spike code and outputs are in the session scratchpad and `~/.cache/ai-podcaster-spike/`.

### 2026-12-31 — D-01 spike P9, OpenAI runs

The operator added OpenAI credits; the same source pack and 11 planted errors were run on three
OpenAI models with a strict JSON schema.

| Model | Planted errors caught | Other flags | Time | Cost |
| --- | --- | --- | --- | --- |
| gpt-6.3-astra | 11/11 | 24 | 93 s | $0.35 |
| gpt-6.2-sol | 11/11 | 23 | 133 s | $0.12 |
| gpt-6-luna | 11/11 | 9 | 23 s | $0.004 |
| gemini-3.8-flash | 11/11 | 1 | 39 s | cents |
| gemini-3.1-pro-preview | 11/11 | 5 | 95 s | $0.24 |
| gemini-4-carbon | 11/11 | 6 | 51 s | $0.16 |

Every model caught every planted error, so recall does not separate them on this set; strictness
does. Many of the OpenAI models' extra flags are real overreach by the writer: "money" where the
source says payment, "a contract" for contract terms, a "hidden" mark the source only calls
machine-readable, "European" for EU, "match" for within two points, "several" model families
where the source names two. Others are noise: whether vLLM is open source or arXiv popular, and
the show's own framing. All of them stumbled on the missing episode date. Gemini Pro and Carbon
ran once the operator turned on Google's paid tier: 11 of 11 each, with 5 and 6 other flags ("this week", "popular", "large online", the hidden mark), stricter than Flash, looser than OpenAI.

### 2026-12-31 — P14 done over HTTPS; phase 4 opened

GitHub had not requested a certificate for `podcast.agranado.com` (`https_certificate` null,
CAA allows Let's Encrypt). Removing and re-adding the repo's custom domain started it; the
certificate was approved at once (expires 2027-03-31) and Enforce HTTPS is on. Over HTTPS the
feed returns 200, the MP3 200 and a ranged request 206; HTTP redirects with 301. The phone
test is the operator's. The operator heard both full-length voices and found both fine, and
turned on Google's paid tier. Phase 4 opened with three options in
`.factory/items/D-01/proposals.md`.

### 2026-12-31 — D-01 spike P15: AudioSeal survives re-encoding

AudioSeal 0.2.0 (MIT, PyPI) in the spike venv; torch 2.16 has dropped `torch.jit.script`, so the
spike shimmed it, and a whole 8-minute pass ran out of memory on this 3.8 GB machine, so it
works in 10-second chunks. On the full ElevenLabs episode the watermark sits 27.6 dB below the
speech. Detection over 10-second chunks: 100% with the 16-bit message intact on the
watermarked WAV, MP3 128 kbps, MP3 64 kbps mono and AAC 96 kbps; 0% after a 1.25× speed change
in the file; 0% on the unwatermarked control. Embedding took 38 min and detection about 22 min
for six files here, memory-bound; the Actions runner's time is to be measured in the build.

### 2027-01-01 — D-01 shaped; PRD-01 to PRD-07 written

Phase 5 grilled option 2 in nine questions (D-01 decisions.md) and moved D-01 to `shaped`; the
branch was merged to `main` by the operator. The reviewer tier now runs on OpenAI gpt-6-luna
through the Codex CLI (`scripts/agents.config.sh`). `/worktree-cleanup` removed the merged D-01
worktree; the Current state's "Active worktrees" row had read "None." while that worktree existed,
so it was stale before this run. On `docs/prd-tracer-bullet`, PRD-01 to PRD-07 were written as
drafts: tracer bullet, fact gates, law check, full episode, daily running, watermark, review record.
The operator confirmed PRD-01's test seams; the others' are proposed in each PRD's Open Issues.

### 2027-01-01 — spike P15b: AudioSeal on a GitHub runner

In the throwaway spike repo, on `ubuntu-latest` (4 cores, 16 GB): installing CPU torch and AudioSeal
took 31 s; embedding the 8.3-minute ElevenLabs practice episode took 44 s in 10-second chunks (1 GB
peak) and 95 s in one pass (5.2 GB); detecting five files took 57 s. The detection results matched
P15: 1.00 with the message intact after MP3 128k, MP3 64k mono and AAC 96k, 0.115 after 1.25× speed,
and 0.044 on the clean control. The first run's detection crashed on an unfixed print from the
local spike; the rerun fixed it. PRD-06's open issue is closed, with a 5-minute budget. The blog check for PRD-04 found
seven RSS feeds; Anthropic, Meta AI and DeepSeek can be read only through their index pages; xAI
returns 403 to automated reads.
