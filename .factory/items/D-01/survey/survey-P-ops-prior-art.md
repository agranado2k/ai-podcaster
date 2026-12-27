# Survey P — Operations and prior art (S-14 to S-17, GitHub Actions)

Research date: 2026-12-27. Tools: WebSearch and WebFetch only.

Note on method: every WebFetch result is a model-written summary of the page, so every "Full" read below is a summary of the whole page, not a verbatim copy. Quotes are the ones the summary returned.

## Summary

- **Loudness target:** export at **-16 LUFS integrated, true peak no higher than -1 dBTP**. Apple sets ±1 dB tolerance and measures per ITU-R BS.1770-5 (S-14, plus Apple's audio requirements page). Spotify publishes no official spec for podcast episodes that I could find. Its podcast **ad** spec is -16 LUFS ±1.5 with a **-2.0 dBTP** ceiling (search summary). **[inference]** A -2 dBTP ceiling meets every published number.
- **ffmpeg `loudnorm`:** the filter defaults to I=-24, LRA=7 and TP=-2, so every target must be set explicitly. Linear mode needs all four `measured_*` values from a first pass, which means **two passes**. Without them it falls back to dynamic mode. Dynamic mode upsamples to 192 kHz, so set `-ar` explicitly. `dual_mono=true` compensates for mono files (ffmpeg filter docs). A worked example: `loudnorm=I=-16:TP=-1.5:LRA=11`, then 128 kbps mono MP3 (flaviocopes.com, 2026-12-10).
- **ffmpeg is NOT preinstalled** on the current `ubuntu-latest` image (Ubuntu 24.04, image 20261129.29.1, per the runner-images readme). The workflow must install it, with `apt` or a setup action.
- **Scheduled runs are best-effort.** GitHub's own docs say scheduled runs "can be delayed during periods of high loads" and that "some queued jobs may be dropped". A community thread from July 2026 reports a daily cron on a new public repo running **8–14.5 h late**, with whole days dropped (discussion #201738). S-15 recommends an odd minute, `workflow_dispatch`, a concurrency group, a watchdog workflow and an external heartbeat. Its principle is to alert on the absence of success.
- **60-day auto-disable applies to public repositories only** (GitHub docs). Schedules run only from the default branch. The shortest interval is every 5 minutes. The default time zone is UTC, and an IANA `timezone` can now be set (GitHub docs).
- **Cost on a private repo, Free plan:** the included allowance is now expressed as **$12/month of compute**. Standard Linux 2-core costs $0.006/min, so $12 is about 2,000 minutes (my arithmetic). Standard runners are **free on public repos**. A job may run for at most 6 h. Private-repo runners have 2 CPU, 8 GB RAM and 14 GB SSD; public-repo runners have 4 CPU, 16 GB and 14 GB (GitHub docs). **[inference]** A daily ~15-minute run uses about 450 min/month, which fits the allowance.
- **The approval-gate catch:** environment **required reviewers** and **wait timers** are "only available for public repositories" on Free, Pro and Team. On Free, **environment secrets are also public-repo only** (GitHub deployments docs). A private repo on Free therefore cannot use the environment approval gate. **[inference]** Gate the publish step a different way: a pull request with the episode that the operator merges, or a manual `workflow_dispatch` publish job. Alternatively, make the repo public.
- **GPU runners** exist: 4 vCPU, 1× Tesla T4 16 GB, 28 GB RAM, at **$0.052/min**. Larger runners need the **Team or Enterprise Cloud** plan and are billed even on public repos (GitHub docs). This doesn't matter while the voice is ElevenLabs.
- **Hosting on GitHub during testing:** GitHub blocks files over 100 MiB and recommends repos under 1 GB. Pages sites are capped at 1 GB, with a soft limit of 100 GB/month bandwidth. Git LFS on Free includes 10 GiB storage and 10 GiB bandwidth, and LFS is disabled until next month when the quota runs out (GitHub docs). One builder found Apple Podcasts needed HTTP byte-range support for seeking (flaviocopes). **I did not verify whether GitHub Pages serves byte ranges.**
- **Prior art:** S-16 HyperFeeder **could not be read**. The repo page, raw README and API all return 404, so it has probably been deleted or made private. S-17 (n8n) is a Telegram digest rather than a podcast: it has no RSS feed and no QA. The closest live analogue is **dynamicdevices/audionews**. It runs as a GitHub Actions daily cron at 05:00 UTC, uses Claude, ElevenLabs and Edge TTS, keeps MP3s in Git LFS, and publishes RSS and MP3 through GitHub Pages from `/docs`. Its code is GPL-3.0 and its output CC BY-NC 4.0.

## S-14 How to do loudness: the LUFS and LKFS FAQ for podcasters (Podnews)

Page: James Cridland, Podnews. First published 2018-10-09; dateModified 2026-10-09. Read fully (summary).

**Claims (with evidence)**
- Apple Podcasts wants about -16 LUFS integrated, ±1 dB, with true peak "not exceeding -1 dB FS" (S-14). Apple's own page confirms this: "the overall loudness remains around -16 dB LKFS", ±1 dB, true peak ≤ -1 dBFS, measured per ITU-R BS.1770-5, with "preconditioning before encoding" (podcasters.apple.com).
- Spotify and YouTube "ask for -14 LUFS", but most podcasters still produce -16 (S-14). **Disagreement:** I found no official Spotify spec for podcast episodes. Spotify's ads spec says -16 LUFS ±1.5 and TP ≤ -2.0 dBTP. Its music normalisation pages say about -14 LUFS, with TP advice that varies between -1 and -2 dB (search summary only).
- Broadcast standards are -23 LUFS in Europe and -24 LUFS in the US. Mix to the broadcast level and export at -16 (S-14).
- A mono file at -19 LUFS should sound as loud as a stereo file at -16. The article advises setting -16 for everything, and notes Auphonic does not compensate. ffmpeg has a `dualmono` option (S-14).
- Tools named: loudness.app, Hindenburg, Adobe Audition, Audacity (change its default from -23 to -16), Auphonic (-16 by default), Buzzsprout Magic Mastering, and Leveler (S-14).
- S-14 itself gives no ffmpeg commands.

**Techniques we could reuse, and how**
- **QA gate:** measure integrated loudness and true peak after encoding. Fail the episode if integrated loudness falls outside -16 ±1 or true peak exceeds -1 dBTP. **[inference]** Use -2 dBTP as the target, which leaves headroom for MP3 encoding overshoot and meets Spotify's ad ceiling.
- **ffmpeg (one hop: ffmpeg-filters `loudnorm`, read via offset 200000, summary):**
  - Pass 1: `loudnorm=I=-16:TP=-2:LRA=11:print_format=json` produces the measured values.
  - Pass 2: feed `measured_I`, `measured_LRA`, `measured_TP`, `measured_thresh` and `offset` back with `linear=true`.
  - Defaults are I=-24, LRA=7, TP=-2. Linear mode falls back to dynamic if the target LRA is below the source LRA or if the gain would push the peak above TP.
  - Dynamic mode upsamples to 192 kHz, so add `-ar 44100` or `-ar 48000`.
  - For a mono output, `dual_mono=true` compensates for mono files meant for stereo playback.
- **Format:** Apple recommends MP3 96–128 kbps mono at 44.1/48 kHz for feeds, with AAC preferred for RSS (Apple page).

**What it leaves out**
- Any ffmpeg commands or two-pass method, and any automated measurement for CI.
- Amazon and YouTube Music specifics, and an official Spotify podcast spec.
- MP3 encoder true-peak overshoot.

## S-15 Your GitHub Actions Cron Job Can Disappear Without Failing (HackerNoon)

Page: Malek Damiri, 2026-11-04. Read fully (summary). Its example is a daily Slack report, not a podcast.

**Claims (with evidence)**
- Seven failure modes: delays under load, especially at the top of the hour; dropped runs that fail silently; UTC by default, so DST drift; nonexistent local times on spring-forward day; default branch only; the 60-day shutoff on public repos; a 5-minute minimum interval (S-15).
- Each matches GitHub's docs on the `schedule` event: "can be delayed during periods of high loads", "some queued jobs may be dropped", "once every 5 minutes", "only run on the default branch", 60-day disable "in a public repository", and IANA `timezone` support (GitHub events docs).
- S-15 proposes no keepalive fix for the 60-day rule.

**Techniques we could reuse, and how**
- **Off-peak minute.** For example `17 4 * * *` with `timezone: Europe/London`. **[inference]** Schedule well before the operator's review time, so that a delay of several hours still leaves a review window.
- **`workflow_dispatch`** for manual retries and runs.
- **Concurrency group** with `cancel-in-progress: false`, so a manual and a scheduled run never overlap. GitHub's concurrency docs: at most one running and one pending run per group by default (`queue: single`). `queue: max` allows up to 100 pending runs and cannot be combined with `cancel-in-progress: true`.
- **Unit-tested QA rules before publishing.** If a rule fails, the output goes to the owner instead of the public channel. **[inference]** This maps directly onto "the episode goes to review, not to the feed."
- **Idempotent publish marker:** check whether today's item has already been published before posting. **[inference]** Check whether today's episode GUID is already in the feed.
- **Watchdog workflow** later in the day that alerts if no successful run exists today.
- **External heartbeat** on success, plus the option of an external scheduler.

**Agrees / disagrees with the survey so far**
- It agrees with GitHub's docs on every failure mode.
- The community thread (#201738, 2026-07-13) shows delays can be far larger than S-15 implies: 8–14.5 h on a new public repo, with days dropped. Moving the cron minute from :00 to :07 did not help. No GitHub staff replied there. A community claim about "trust score" throttling of new accounts is unsourced.

**What it leaves out**
- The 60-day fix. Per the GitHub docs, changing the cron or re-enabling the workflow reactivates it.
- Artifact handling, secrets, and commit-back conflicts.
- Magnitudes of real delays.

## S-16 HyperFeeder (normand1)

**Unread.** `https://www.github.com/normand1/HyperFeeder`, `https://github.com/normand1/HyperFeeder`, the raw README on `master` and on `main`, and `https://api.github.com/repos/normand1/HyperFeeder` all returned **HTTP 404** on 2026-12-27. web.archive.org is not fetchable with this tool.

The owner's public repo list (GitHub API, first 100 k characters only) does not show HyperFeeder in the visible part. His "HeyJamie, The Autonomous Podcast Producer" repo is a different thing: a macOS app for live research and diagrams during recording, with no TTS or publishing. **[inference]** HyperFeeder has probably been deleted or made private.

**Claims (search summary only, not verified)**
- A "configurable, extensible framework" for automated personalised podcasts.
- A plugin per stage: intro and music, segments and news stories, arrangement.
- Data-source plugins for Hacker News, Reddit, podcasts whose RSS feeds carry transcripts, and Substack-style newsletters.
- Plugin types configured in `.env`: data source, intro, scraper, summary.
- Runs via `./generatePodcast.sh`. A retry reuses an existing output folder by passing its name.

**Techniques we could reuse, and how**
- **Stage-per-plugin pipeline** and **resumable runs keyed on an output folder.** **[inference]** The same idea fits Actions: each stage writes its output to a dated folder, so a rerun skips finished stages and does not pay twice for LLM or TTS calls.
- No code reuse is possible. The licence, last activity date and code are unknown.

**What it leaves out (unknown):** licence, TTS providers, publishing method, and last activity.

## S-17 n8n template 6945: Convert RSS feeds into a podcast with Google Gemini, Kokoro TTS and FFmpeg

Page: by Jonas (jony-cornelio), "last updated 10 months" before capture. **[inference]** That is roughly February 2026. Read fully (summary). Free template.

**Claims (with evidence)**
1. A daily trigger fetches the chosen RSS feeds and keeps recent items.
2. Gemini writes a digest.
3. A second agent turns the digest into a **two-person script**.
4. The script is split into dialogue lines and looped.
5. Each line goes to a TTS API call that saves an MP3 chunk.
6. A file list is built and ffmpeg makes a "lossless merge".
7. Temporary files are cleaned up.
8. The result is sent to **Telegram** with a dated filename.
- Node types shown: Execute Command, HTTP Request, If, plus 12 more. It credits an earlier template, 6523 (GPT-4o-mini and ElevenLabs).
- The page does not say how Kokoro is hosted, gives no ffmpeg commands, and has no RSS publishing (S-17).

**Techniques we could reuse, and how**
- **TTS per line, then concat.** **[inference]**
  - Per-line chunks let a failed line be retried alone and allow a different voice per speaker.
  - ffmpeg's concat demuxer with `-c copy` is lossless only if every chunk has the same codec parameters.
  - Run loudnorm **after** the concat, on the whole episode, not per chunk.
- **Separation of digest and script** (two LLM passes), which matches our gather → write split.

**What it leaves out**
- Fact-check, QA, loudness normalisation, RSS feed, hosting, retries, and monitoring.
- Source attribution.

## GitHub Actions scheduled workflows today

- **Delay and drop:** documented as above (GitHub events docs). There have been real incidents:
  - 2026-02-23: 1.8% of runs delayed, 15 min on average (githubstatus, search summary only).
  - A March 2026 thread (#185355) reports schedules that silently stopped (search summary only).
  - A dev.to author saw a midnight-UTC cron run about 3.5 h late. Even with an off-minute cron and random jitter, runs still landed about 3 h late. A 5-minute `timeout-minutes` was eaten by the start jitter, and the cancellation looked like a non-failure. Concurrent pushes to main were rejected; the fix was rebase-and-retry 3× (dev.to/morinaga, 2026-07-10, updated 2026-08-27).
- **60-day inactivity:** public repos only. Forks of public repos have schedules disabled by default. Re-enable in the UI or with `gh workflow enable` (GitHub docs). **[inference]** A daily commit of the episode or feed counts as repository activity, so a running pipeline keeps itself alive. A pipeline stalled for 60 days would be disabled.
- **Minimum interval** is 5 minutes. **Time zone** defaults to UTC, and `timezone` takes an IANA string.
- **Actor and notifications:** notifications go to whoever last modified the cron syntax (GitHub docs).
- **`workflow_dispatch`:**
  - The Run button appears only if the workflow file is on the default branch.
  - It can be dispatched via API or `gh` once the workflow has run at least once.
  - Up to 25 inputs. `github.event.inputs` values are strings; the `inputs` context keeps booleans as booleans.
  - An external scheduler, such as cron-job.org, can call the dispatch API as a backup trigger (community thread #201738). That requires a token with workflow rights held outside GitHub. **[inference]** Treat it as a secret-exposure trade-off.

## Limits and costs

- **Allowance:** the GitHub billing docs (undated) now state the included allowance as money: Free **$12/month**, Pro $18, Team $18, Enterprise Cloud $300.
  - Artifact storage: Free 500 MB, Pro 1 GB, Team 2 GB, Enterprise 50 GB.
  - Cache: 10 GB per repo.
  - A search summary dates the switch to dollars at 2026-10-28, from secondary blogs only. **Unverified.**
- **Price change:** GitHub's 2026 pricing page (2025-12-15) cut hosted-runner prices by up to 39% from 2026-01-01. The $0.002/min charge on self-hosted runners is postponed with no new date. It states that individual Free and Pro users are "entitled to over 33 hours" of included compute.
- **Per-minute prices** (GitHub runner pricing docs): Linux 1-core $0.002; Linux 2-core $0.006; Linux arm64 2-core $0.005; Windows $0.010; macOS $0.062; Linux 4-core $0.012; 8-core $0.022; 16-core $0.042; **Linux 4-core GPU $0.052**. Minutes round up per job.
- **Public repos:** standard runners and self-hosted runners are free. Larger runners are billed (GitHub docs).
- **Job and run limits** (GitHub limits docs): job time **6 h**, after which the job fails; workflow run 35 days, including approval waits; Free plan 20 concurrent jobs; 50 re-runs per run; `GITHUB_TOKEN` 1,000 API requests/h per repo.
- **Runner hardware:** private repos get 2 CPU, 8 GB RAM, 14 GB SSD; public repos get 4 CPU, 16 GB, 14 GB SSD. `ubuntu-latest` is Ubuntu 24.04 (GitHub-hosted runners docs).
- **Image contents:** image 20261129.29.1 has Python 3.12.3, Node 22.23.5 and MediaInfo 24.01, but **no ffmpeg** (runner-images readme).
  - Installing it: `sudo apt-get install ffmpeg` gives Ubuntu's version, which may lag. FedericoCarboni/setup-ffmpeg and AnimMouse/setup-ffmpeg (BtbN builds) offer newer versions (search summary only).
  - **[inference]** Pin the version and record `ffmpeg -version` in the run log, because loudnorm behaviour can change between versions.
- **Larger and GPU runners:** larger runners are available only to organisations and enterprises on Team or Enterprise Cloud. The GPU runner is 4 vCPU, 1× T4 16 GB, 28 GB RAM, 176 GB SSD, on Ubuntu and Windows (GitHub docs).
- **Artifacts and cache:**
  - Logs and artifacts are kept for 90 days by default; retention is configurable per repo and per artifact via `upload-artifact` (GitHub docs).
  - Caches unused for 7 days are evicted. The cache can be raised beyond 10 GB, billed at $0.07/GB-month. Artifact storage beyond the allowance is $0.25/GB-month (GitHub docs).
  - **[inference]** Do not treat artifacts as the episode archive. Keep the archive in the repo, LFS or release assets.
- **Hosting files on GitHub:**
  - GitHub blocks files over 100 MiB and warns at 50 MiB. Repos should stay under 1 GB, and under 5 GB "strongly recommended".
  - Release assets have no total-size or bandwidth cap; each file must be under the plan's LFS max.
  - LFS on Free: 10 GiB storage and 10 GiB bandwidth. When exceeded without payment, LFS is disabled until next month (GitHub docs).
  - Pages: 1 GB site, 100 GB/month soft bandwidth. The 10 builds/h limit doesn't apply to custom Actions deploys. Pages is not for running a business (GitHub Pages limits).
  - **[inference]** A 15-minute mono MP3 at 96–128 kbps is about 11–14 MB. A daily show adds about 0.4 GB a month, so a Pages site reaches 1 GB in about 2–3 months. That is fine for the testing phase, but plan pruning or release assets. Audionews stores MP3s in Git LFS. **[inference]** LFS bandwidth (10 GiB) could run out quickly if listeners download from LFS-backed Pages. The docs don't say whether Pages traffic counts toward LFS bandwidth.

## Secrets, environments and OIDC

- **Secrets:** limited to 48 KB each. They are not passed to workflows triggered from forks. `::add-mask::` redacts values (GitHub secrets docs). Repository secrets work on private repos.
- **Environments** (GitHub deployments docs):
  - Up to 6 required reviewers, and one approval is enough. Self-review can be prevented.
  - Wait timer from 1 to 43,200 minutes, not billed.
  - Environment secrets are released only after approval.
  - Plan limits:
    - Required reviewers and wait timers are **public repos only on Free, Pro and Team**.
    - On Free, **environment secrets are also public repos only**.
    - Deployment-branch rules cover private repos on Pro and Team.
  - **[inference]** Two options follow:
    - Make the repo **public**. The approval gate, free runners and 4 CPU are gained. The cost is that scripts, unpublished drafts and the workflow become visible, and the 60-day rule applies.
    - Keep it private and gate with a **pull request the operator merges**: the pipeline opens a PR with script, audio link and QA report, and a push-to-main workflow publishes. This works because a human merge triggers workflows. Commits pushed with `GITHUB_TOKEN` "will not create a new workflow run", except `workflow_dispatch` and `repository_dispatch` (GITHUB_TOKEN docs).
  - Approval waits count toward the 35-day workflow-run limit.
- **OIDC:** each job gets a short-lived token that a cloud provider exchanges for short-lived credentials, removing the need for long-lived cloud secrets. Examples given are AWS, Azure, GCP and Vault (GitHub OIDC docs; the page did not mention `id-token: write`). **[inference]** OIDC doesn't help with ElevenLabs, Anthropic or the fact-check provider, which use API keys stored as secrets. It matters only if production hosting moves to a cloud bucket.
- **Token lifetime:** `GITHUB_TOKEN` lasts at most 6 h on hosted runners (GITHUB_TOKEN docs).

## Reliability patterns

- **Heartbeat:** healthchecks.io's free Hobbyist plan covers 20 checks with 100 log entries each. Supporter is $5/month; Business is $20/month for 100 checks plus SMS (pricing page).
  - Checks can use a cron schedule plus grace time.
  - A "start" ping followed by no "success" within grace time marks the check failed and alerts (healthchecks docs).
  - **[inference]** Ping `/start` at the beginning of the job and success at the end, with a grace time of several hours given the delays above.
- **Concurrency:** see S-15 and the concurrency docs.
- **Retries:** `workflow_dispatch` for a manual retry; up to 50 re-runs per run.
  - **[inference]** Make stages idempotent: skip if today's output already exists, in the style of HyperFeeder and flaviocopes' state file.
  - Set a generous `timeout-minutes`, sized well above any jitter (dev.to/morinaga).
- **Committing generated files back:** needs `permissions: contents: write` on the job.
  - **[inference]** This is from my own knowledge of the workflow-syntax `permissions` key. The GITHUB_TOKEN page I read only points to that reference and did not state it.
  - Concurrent workflows pushing to main get rejected; use rebase-and-retry, never force-push (dev.to/morinaga).
  - Commits made with `GITHUB_TOKEN` do not trigger further workflows.
- **Watchdog plus external alert:** see S-15.

## Write-ups of daily content pipelines on GitHub Actions

- **dynamicdevices/audionews** (GitHub README, read via summary): a daily AI news digest in several languages.
  - Claude ("4.5 Sonnet") for analysis and writing. ElevenLabs for en_GB and Edge TTS for Polish.
  - The Actions cron runs at 05:00 UTC. Only three feeds are generated by default "to limit API costs."
  - GitHub Pages serves `/docs` on `main` at a custom domain, with one RSS 2.0 feed per language. MP3s are in Git LFS.
  - Code GPL-3.0; generated content CC BY-NC 4.0. 619 commits.
  - The README contradicts itself on TTS: a pending "Phonon" migration versus ElevenLabs. It lists no known-issues section and doesn't say how files are committed back.
  - **[inference]** GPL-3.0 means copying code would impose GPL on our repo. Read it for patterns, don't copy.
- **pixelnated digg-daily-rss** (2026-02-14): Actions builds a feed daily and Pages hosts it, at "zero hosting costs". No audio generation, and no problems reported.
- **flaviocopes.com private podcast** (2026-12-10): runs on a Mac, not Actions.
  - Problems it hit: Apple needed byte-range requests; a sleeping machine missed cron windows; reruns risked duplicates, fixed with state-file idempotency; a weaker model was too cautious on editorial choices; a single shared token is hard to rotate.
  - Uses loudnorm `I=-16:TP=-1.5:LRA=11` and embeds ID3 CHAP and CTOC chapters.
- Others seen only in search results, not read: morning-signal (Claude, Polly, S3; notes that laptop cron is unreliable), TotemoTech, rss2podcast, BytePods, gpt-reviews.

## Red flags

- flaviocopes.com/private-podcast: the closing "starter prompt" is written as a direct instruction to coding agents (Claude Code, Codex, Antigravity) to build the full system. Not followed. Its model names, such as "gemini-4-neon", could not be verified.
- n8n.io template 6945: "See llms.txt for all machine-readable content". A pointer to a machine-readable index. Not followed or fetched.
- dev.to/morinaga: a footer says the article is AI-assisted and part of an experiment with AI-curated sites. That is a disclosure, not an instruction, but it lowers the article's weight as evidence.
- GitHub discussion #201738: the accepted answer's "trust score" and throttled-queue claims are unsourced. Another commenter disputed them.

## Unread

- https://www.github.com/normand1/HyperFeeder — HTTP 404
- https://github.com/normand1/HyperFeeder — HTTP 404
- https://raw.githubusercontent.com/normand1/HyperFeeder/master/README.md — HTTP 404
- https://raw.githubusercontent.com/normand1/HyperFeeder/main/README.md — HTTP 404
- https://api.github.com/repos/normand1/HyperFeeder — HTTP 404
- https://web.archive.org/web/2025/https://github.com/normand1/HyperFeeder — "Claude Code is unable to fetch from web.archive.org"
- https://api.github.com/users/normand1/repos — partial: only the first 100k of 538k characters were read.
- No official Spotify podcast-episode loudness spec was found; the evidence is a search summary only.

## Sources

| # | URL | Title | Publisher | Date | How read | Claim |
|---|---|---|---|---|---|---|
| 1 | https://podcasters.apple.com/support/audio-requirements | Audio requirements | Apple | undated (© 2026) | Full (summary) | Apple wants about -16 LKFS ±1 dB, true peak ≤ -1 dBFS per BS.1770-5, and MP3 96–128 kbps mono for feeds. |
| 2 | https://ffmpeg.org/ffmpeg-filters.html | FFmpeg Filters Documentation, loudnorm 8.97 | FFmpeg | undated | Partial (summary of loudnorm section) | loudnorm defaults are I -24, LRA 7, TP -2; linear mode needs measured values from a first pass; dynamic mode upsamples to 192 kHz. |
| 3 | https://api.github.com/users/normand1/repos?per_page=100&sort=updated | normand1 repositories | GitHub API | 2026-12-27 | Partial | The visible repo list does not include HyperFeeder. |
| 4 | https://github.com/normand1/HeyJamie | HeyJamie | GitHub (normand1) | undated | Full (summary) | A macOS live-research app, not a podcast generator. |
| 5 | https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows | Events that trigger workflows | GitHub Docs | undated | Partial (schedule and workflow_dispatch sections) | Schedules can be delayed or dropped, run only on the default branch, every 5 min at most, in UTC unless timezone is set. |
| 6 | https://docs.github.com/en/actions/how-tos/manage-workflow-runs/disable-and-enable-workflows | Disabling and enabling a workflow | GitHub Docs | undated | Full (summary) | Scheduled workflows auto-disable after 60 days of inactivity in public repositories. |
| 7 | https://docs.github.com/en/billing/concepts/product-billing/github-actions | How use of GitHub Actions is measured | GitHub Docs | undated | Full (summary) | The Free plan includes $12/month of compute and 500 MB of artifact storage; standard runners are free on public repos. |
| 8 | https://docs.github.com/en/billing/reference/actions-runner-pricing | Actions runner pricing | GitHub Docs | undated | Full (summary) | Linux 2-core is $0.006/min and the Linux 4-core GPU is $0.052/min; larger runners need Team or Enterprise. |
| 9 | https://github.com/resources/insights/2026-pricing-changes-for-github-actions | 2026 pricing changes for GitHub Actions | GitHub | 2025-12-15 | Full (summary) | Hosted-runner prices fell by up to 39% from 2026-01-01 and the self-hosted charge is postponed. |
| 10 | https://docs.github.com/en/actions/reference/runners/github-hosted-runners | GitHub-hosted runners | GitHub Docs | undated | Partial | Private-repo Linux runners have 2 CPU, 8 GB, 14 GB SSD; public ones have 4 CPU, 16 GB; ubuntu-latest is 24.04. |
| 11 | https://github.com/actions/runner-images/blob/main/images/ubuntu/Ubuntu2404-Readme.md | Ubuntu 24.04 image readme | GitHub actions/runner-images | 2026-11-29 (image version) | Full (summary) | ffmpeg is not listed among the preinstalled software. |
| 12 | https://docs.github.com/en/actions/reference/runners/larger-runners | Larger runners | GitHub Docs | undated | Full (summary) | The GPU runner is 4 vCPU, 1× Tesla T4 16 GB, 28 GB RAM, 176 GB SSD. |
| 13 | https://docs.github.com/en/actions/reference/limits | Actions limits | GitHub Docs | undated | Full (summary) | A job on a hosted runner is limited to 6 h and a workflow run to 35 days. |
| 14 | https://docs.github.com/en/actions/how-tos/manage-workflow-runs/remove-workflow-artifacts | Removing workflow artifacts | GitHub Docs | undated | Full (summary) | Logs and artifacts are kept 90 days by default, configurable. |
| 15 | https://docs.github.com/en/actions/reference/workflows-and-actions/dependency-caching | Dependency caching | GitHub Docs | undated | Full (summary) | The cache is 10 GB per repo, and entries unused for 7 days are evicted. |
| 16 | https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments | Deployments and environments | GitHub Docs | undated | Full (summary) | Required reviewers, wait timers and (on Free) environment secrets are public-repo only on Free, Pro and Team. |
| 17 | https://docs.github.com/en/actions/concepts/security/openid-connect | OpenID Connect | GitHub Docs | undated | Full (summary) | OIDC swaps a per-job token for short-lived cloud credentials instead of long-lived secrets. |
| 18 | https://docs.github.com/en/actions/concepts/security/github_token | GITHUB_TOKEN | GitHub Docs | undated | Full (summary) | Events caused by GITHUB_TOKEN don't start new workflow runs, except dispatch events. |
| 19 | https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets | Using secrets | GitHub Docs | undated | Full (summary) | Secrets are limited to 48 KB and are not passed to fork-triggered workflows. |
| 20 | https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/control-workflow-concurrency | Control workflow concurrency | GitHub Docs | undated | Full (summary) | One running and one pending run per group by default; queue: max allows 100 pending. |
| 21 | https://healthchecks.io/pricing/ | Pricing | Healthchecks.io | undated | Full (summary) | The free Hobbyist plan includes 20 checks; Business is $20/month. |
| 22 | https://healthchecks.io/docs/configuring_checks/ | Configuring checks | Healthchecks.io | undated (© 2015-2026) | Full (summary) | Cron schedules plus grace time alert on a missing ping, and a start without a success fails the check. |
| 23 | https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits | GitHub Pages limits | GitHub Docs | undated | Full (summary) | Pages sites are capped at 1 GB with a 100 GB/month soft bandwidth limit. |
| 24 | https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github | About large files on GitHub | GitHub Docs | undated | Full (summary) | GitHub blocks files over 100 MiB and recommends repos under 1 GB. |
| 25 | https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-storage-and-bandwidth-usage | About storage and bandwidth usage | GitHub Docs | undated | Full (summary) | Git LFS on Free includes 10 GiB storage and 10 GiB bandwidth, and is disabled when exceeded without payment. |
| 26 | https://github.com/orgs/community/discussions/201738 | Scheduled workflow consistently delayed 8-14 hours | GitHub Community | 2026-07-13 | Full (summary) | A daily cron on a new public repo ran 8–14.5 h late and dropped days. |
| 27 | https://dev.to/morinaga/four-github-actions-cron-timing-bugs-that-silently-broke-my-daily-pipelines-4935 | Four GitHub Actions cron timing bugs | DEV Community | 2026-07-10 (updated 2026-08-27) | Full (summary) | Top-of-hour drift, a push-trigger gap, a too-short timeout and concurrent push rejections broke daily pipelines. |
| 28 | https://github.com/dynamicdevices/audionews | AudioNews | GitHub (DynamicDevices) | undated (© 2025–2026) | Full (summary) | A daily Claude and ElevenLabs news digest built on an Actions cron, with MP3s in Git LFS and RSS on GitHub Pages; GPL-3.0. |
| 29 | https://pixelnated.github.io/2026/02/14/digg-daily-rss.html | Digg daily RSS | pixelnated (Jeremiah Hester) | 2026-02-14 | Full (summary) | Actions builds a podcast feed daily and Pages hosts it at zero cost. |
| 30 | https://flaviocopes.com/private-podcast/ | How I built a private AI podcast that briefs me every morning | flaviocopes.com | 2026-12-10 | Full (summary) | A private AI podcast using loudnorm I=-16 TP=-1.5, idempotent state checks and byte-range hosting for Apple. |
| 31 | https://www.github.com/normand1/HyperFeeder (search result) | HyperFeeder | GitHub (search index) | undated | Search summary | A plugin-per-stage podcast framework with HN, Reddit and RSS sources, configured in .env. |
| 32 | https://ads.spotify.com/en-GB/ad-specs/podcast-ad-specs/ | Podcast ad specs | Spotify Advertising | undated | Search summary | Spotify podcast ads target -16 LUFS ±1.5 with true peak ≤ -2.0 dBTP. |
| 33 | https://github.com/FedericoCarboni/setup-ffmpeg | setup-ffmpeg | GitHub | undated | Search summary | An Action that installs and caches a chosen ffmpeg version. |
| 34 | https://dev.to/kalemi/github-actions-pricing-changes-in-2026-4g0j | GitHub Actions pricing changes in 2026 | DEV Community | 2026 | Search summary | Says the included allowance became a dollar pool on 2026-10-28; unverified. |
| 35 | https://www.githubstatus.com/incidents/fw294tth5m8y | GitHub status incident | GitHub Status | 2026-02-23 | Search summary | 1.8% of Actions runs had delayed starts averaging 15 minutes. |
