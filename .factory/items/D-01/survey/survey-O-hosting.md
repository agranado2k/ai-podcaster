# Survey O — Hosting and distribution (S-9 to S-13, S-18, GitHub hosting, Spotify API)

Research date: 2026-12-27. Tools: WebSearch and WebFetch only.

Note on how pages were read: WebFetch returns a model-written extraction of each page, not the raw page. Every "Full" below means the whole page was given to that extraction with a request for all of it; quotes are as the extraction returned them. Nothing was tested live: the brief forbids a shell, so the HTTP behaviour of GitHub URLs (Content-Type, byte ranges) is **unverified** and marked so.

## Summary

- **Spotify has no public upload or publish API.** Spotify's help pages describe only web and mobile upload [Spotify "Publishing audio episodes", search summary]. A reply on the Spotify developer forum says "Spotify does not offer a public API or endpoint that supports direct podcast uploads" and "there are no plans to provide such functionality via a partner or private API" [Spotify Community thread, undated]. For production, "the Spotify API" in practice means an RSS feed that Spotify ingests (S-11). **[inference]** A pipeline on GitHub Actions cannot publish to Spotify for Creators without driving its web UI. That would be fragile, and it would probably break the terms.
- **Transistor has a real, small, scriptable API.** It uses an `x-api-key` header and is limited to 10 requests per 10 seconds. Publishing takes three steps: `authorize_upload`, then a PUT to `upload_url`, then `POST /v1/episodes` with `audio_url`. `PATCH /v1/episodes/:id/publish` takes `draft`, `scheduled` or `published`. The API also covers analytics, webhooks (`episode_published`) and private-podcast subscribers (S-9). The Starter plan is $19 a month for 40,000 downloads and unlimited shows, with the API included and no automatic shut-off on overage (S-10).
- **Apple requires an AI disclosure on every episode and on the show.** Guideline 1.11: creators using AI "including synthetic voices, AI-generated hosts" "must prominently disclose this to audiences in the content and metadata for each episode and show." Guideline 1.12 forbids using AI "to fabricate news stories" (S-18). **[inference]** That means a spoken disclosure in every episode plus a disclosure in each `<description>` and in the channel description. It lines up with EU AI Act Art. 50 and should be one rule in the pipeline, enforced by QA.
- **GitHub Pages works for a test feed, with limits.** The published site may be at most 1 GB, bandwidth has a soft limit of 100 GB a month, and there is a 10-minute deploy timeout. The 10 builds an hour limit does not apply to custom Actions workflows. "Not intended for … free web-hosting service to run your online business" [GitHub Pages limits]. On GitHub Free, Pages works only from public repositories. Private Pages needs Enterprise Cloud [GitHub plans]. **[inference]** At roughly 10–20 MB per daily episode, the 1 GB cap is reached in about 2–3 months, so the test archive needs pruning or moving audio to Releases.
- **GitHub Releases has no bandwidth cap, but its URLs are untested as enclosures.** Each file must be under 2 GiB, a release can hold up to 1,000 assets, and "There is no limit on the total size of a release, nor bandwidth usage" [GitHub About releases]. Downloads 302-redirect to a time-limited signed URL on `objects.githubusercontent.com`, reportedly with `response-content-type=application/octet-stream` [search summary, Pants report]. **Unverified:** whether podcast apps accept that redirect and type, and whether byte ranges work. A `/prototype` spike should curl it before relying on it.
- **Git LFS and raw.githubusercontent.com are poor fits.** Free and Pro plans get 10 GiB of LFS bandwidth a month [GitHub LFS billing]. raw.githubusercontent.com serves files as `text/plain` with `nosniff` [GitHub blog 2013, search summary].
- **GitHub Pages is the first place the test feed would need to move away from.** **[inference]** Pages is static and cannot send an HTTP 301. Apple's documented move needs both a 301 and `<itunes:new-feed-url>`, kept for at least four weeks [Apple "Change the RSS feed URL"]. So **do not submit the GitHub test feed to Apple or Spotify.** Keep it unlisted, add `<itunes:block>Yes</itunes:block>` (**[inference]**: standard tag, not checked in this survey), and start production on Transistor under a fresh feed URL. Alternatively, put the test feed on a custom domain from day one so a later redirect is possible.
- **YouTube can ingest the RSS feed and turn episodes into static-image videos.** It "will use your podcast's show art to create a static-image video". Uploads cannot contain ads, ownership is verified by the feed email, and audio "cannot be updated once published" (S-12). **[inference]** That last point matters for a daily news show that may need corrections: a fix means a new video.
- **Spotify for Creators is free hosting but weaker for this pipeline.** It has no API and the terms say it is "for use at our discretion" [search summary of terms]. Spotify does not require AI labelling for podcasts, but it bans cloning a real creator's likeness, voice included (May 2026) [Spotify newsroom, search summary]. Our stock-voice-only decision complies.

## S-9 Transistor API — developers.transistor.fm

Read: Full (extraction). Page date: none shown; analytics examples carry `"end_date": "12-24-2026"`.

**Claims (with evidence)**
- Base URL `https://api.transistor.fm/v1`. Auth is the `x-api-key` header, with keys issued in the Account Area. Access matches the key holder's dashboard role.
- Rate limit: "10 requests per 10 seconds". Going over returns HTTP 429 and blocks access for 10 seconds. The docs advise caching and say the API is not meant to be a website's primary content source.
- JSON:API format. It supports `fields[type][]` and `include[]`.
- Shows: `GET /v1/shows` (filters `private`, `query`), `GET/PATCH /v1/shows/:id`.
- Episodes: `GET /v1/episodes` (filters `show_id`, `status`, `query`, `order`), `POST /v1/episodes` (creates a **draft**, `episode[show_id]` required; fields `title`, `audio_url`, `video_url`, `season`, `number`, `increment_number`, `type`), `PATCH /v1/episodes/:id`.
- Upload flow: `GET /v1/episodes/authorize_upload?filename=…` returns `upload_url`, `content_type`, `expires_in` (600 s) and `audio_url`. PUT the file to `upload_url` with a matching Content-Type. On 200, set `episode[audio_url]`. The limit is 5 GB. An existing public media URL can be passed instead.
- Publishing: `PATCH /v1/episodes/:id/publish` with `episode[status]` set to `draft`, `scheduled` or `published`, and an optional `episode[published_at]` in the show's time zone. Setting `draft` unpublishes.
- Analytics: `GET /v1/analytics/:id` (show, default 14 days), `/v1/analytics/:id/episodes` (default 7 days), `/v1/analytics/episodes/:id` (default 14 days). Optional `start_date` and `end_date` must be given together. Requests use `dd-mm-yyyy`, while responses show `mm-dd-yyyy`, so the docs are inconsistent.
- Private podcasts: a show-level `private` boolean. The subscriber endpoints work only on private shows: list, get, add, batch add (`emails[]`, `skip_welcome_email`), update and delete.
- Webhooks: `episode_created`, `episode_published`, `subscriber_created`, `subscriber_deleted`. Limit of 50 per user account.

**Techniques we could reuse, and how**
- Publish step in GitHub Actions: authorize, PUT, create draft, then publish. That is 4 API calls per episode, well inside the rate limit. Store the API key as an Actions secret.
- **[inference]** The draft state is a natural home for the daily human review gate. CI uploads and creates a draft, the operator approves, and a second job (`workflow_dispatch` or environment approval) calls `/publish`. Alternatively, use `scheduled` with `published_at` so publishing is automatic unless the operator reverts to `draft`.
- A private Transistor show can serve as a staging feed for production-like testing on a real host. Starter allows 200 subscribers.
- The `episode_published` webhook could trigger post-publish checks, such as fetching the feed and validating the enclosure.

**What it leaves out**
- No transcript or chapters fields appear in the extraction. **[inference]** Check whether they exist before relying on transcripts for accessibility.
- No API to set the feed's 301 redirect, and no AI-disclosure field. Disclosure goes in the description text.
- Nothing on idempotency. A retried POST could create duplicate drafts, so search by title or `query` first.

## S-10 Transistor pricing — transistor.fm/pricing

Read: Full (extraction). Page date: none, "© 2026 Transistor Inc."

**Claims (with evidence)**
- Starter $19/mo: 40,000 audio downloads a month, 200 GB video storage, 200 private subscribers.
- Professional $49/mo: 200,000 downloads, 500 GB, 1,500 private subscribers.
- Business $99/mo: 400,000 downloads, 1 TB, 5,000 private subscribers.
- All plans include unlimited shows, unlimited team members, unlimited audio storage and the API. There is a 14-day free trial.
- Yearly billing is labelled "Save 17%", but the yearly figures were not in the captured text. Enterprise is "available" with no figures.
- Dynamic ads are Professional and above. Removing Transistor branding is Business only.
- Overage: no "automatic shut off". Transistor contacts you to upgrade and keeps serving audio meanwhile.

**Techniques we could reuse, and how**
- Starter covers launch. **[inference]** 40k downloads a month is about 1,300 a day, ample for a new daily show. Unlimited shows also lets us run a staging show and a public show on one plan.

**What it leaves out**
- Exact annual prices, and VAT treatment for a UK buyer.

## S-11 Spotify "Finding and enabling your RSS feed"

Read: Full (extraction). Page date: none, "© 2026 Spotify AB."

**Claims (with evidence)**
- Shows hosted on Spotify for Creators get a feed after the first episode, under Settings, then Availability, then RSS Distribution. They are "automatically published to Spotify". Other platforms need the feed enabled and a manual submission: "we don't distribute automatically."
- "Your email address becomes public" in the feed, and some platforms use it to verify ownership.
- "Some platforms may scrape your feed without your knowledge". Spotify cannot remove scraped listings.
- Shows hosted elsewhere get their feed from that host.

**Techniques we could reuse, and how**
- **[inference]** The scraping warning applies to our GitHub test feed too. A public URL can be picked up by directories (Podcast Index and others) without being submitted. Use `<itunes:block>`, a non-obvious path, and no links to it. Accept that an unlisted feed is not private.
- Use a dedicated role mailbox for `<itunes:owner><itunes:email>`, never a personal address. That also helps the UK GDPR posture.

**What it leaves out**
- Ingest refresh rate, artwork specs, how Spotify fetches or caches audio from external hosts, and any API. It links to separate articles.

## S-12 YouTube "Deliver podcasts using an RSS feed"

Read: Full (extraction). Page date: none, "©2026 Google."

**Claims (with evidence)**
- YouTube creates a video per chosen episode, using show art as a "static-image video". New feed episodes upload automatically. Available only in "select countries/regions", with the list in a separate article.
- Initial episodes upload as private. Default visibility can be set to Private, Unlisted or Public.
- "podcast content you upload to YouTube cannot contain advertisements". Branded content must be disclosed.
- Ownership is verified by a code sent to the feed's email.
- Titles and descriptions cannot contain "<", ">" or any HTML. Audio "cannot be updated once published"; "Re-upload from RSS feed" makes a new video and sets the old one to private.
- Deleting a video does not remove the episode from the feed, and "we will never change your RSS feed."

**Techniques we could reuse, and how**
- **[inference]** Generate plain-text episode descriptions with no HTML so one feed serves Apple, Spotify and YouTube. Or emit `<description>` as plain text and keep any HTML in `content:encoded`, which needs checking.
- **[inference]** Use YouTube's Unlisted default for a soft launch.
- **[inference]** A static-image video may engage YouTube's own altered/synthetic content disclosure setting. This page does not cover it, so it needs its own lookup. Earlier survey work called YouTube a "grey area" for Ofcom; this page adds nothing on that.

**What it leaves out**
- AI or synthetic content disclosure, the country list, and how to disconnect a feed (separate article).

## S-13 SoundCloud "Transfer Podcast Host Ownership to SoundCloud"

Read: **Unread directly.** HTTP 403. Content below is a search summary only.

**Claims (with evidence)**
- Search summary: to move a podcast onto SoundCloud, add a 301 redirect or an `itunes:new-feed-url` tag to the old feed, pointing at the new SoundCloud feed from Content Settings. SoundCloud has no RSS import, so episodes must be uploaded by hand ("start fresh").
- Search summary (sister article 115003564088): to leave SoundCloud, enter the new URL in the "Subscriber redirect" field. SoundCloud keeps the 301 "indefinitely for zero cost".

**What it means for us**
- **[inference]** "Transferring host ownership" means telling every directory that the canonical feed URL has moved. The old host answers with HTTP 301 (and/or the old feed carries `<itunes:new-feed-url>`), so apps update their stored URL and subscribers follow. SoundCloud is not a candidate for us: it has no import and no API in the sources read. The page matters only because it shows that **a move depends on the old host being able to send a 301**, which GitHub Pages cannot.

**What it leaves out**
- Unverifiable here because the page was blocked.

## S-18 Apple Podcasts Content Guidelines

Read: Full (extraction), with a second pass for verbatim 1.8, 1.11, 1.12 and 2.1. Page date: none, "© 2026 Apple Inc."

**Claims (with evidence)**
- **1.11 AI-Generated Content (verbatim):** "Creators using AI to generate audio or video content — including synthetic voices, AI-generated hosts or on-screen personas, or AI-synthesized replicas of real individuals — must prominently disclose this to audiences in the content and metadata for each episode and show."
- **1.12 Misleading Use of AI (verbatim):** "Creators must not use AI in violation of these guidelines, including to mislead or deceptively portray real-life events in their content (e.g., using AI to fabricate news stories or manipulate audio or video clips to present false narratives)."
- **1.8:** "Content that requires a password is prohibited from the Apple Podcasts directory."
- **2.1:** content "must comply with applicable law and regulations for the countries or regions where the content is distributed."
- Other rules: 1.1 metadata must accurately represent content; 1.4 no impersonation or claimed affiliation; 1.5 no manipulation of follows, ratings or search; 1.7 no rights infringement; 1.9 duplicates may be removed, so fix an episode by replacing it rather than reposting; 2.2 no defamatory content; 5.1 transcripts must match the audio; 6.1 static-image "video" should be distributed as audio.
- There is no section specifically on news or automated shows. 1.12 is the closest.

**Techniques we could reuse, and how**
- **[inference]** Add a QA assertion that every episode has (a) a spoken AI disclosure in the intro, (b) disclosure text in the item `<description>`, and (c) disclosure in the channel `<description>`/`<itunes:summary>`. One check covers Apple 1.11 and EU AI Act Art. 50. It belongs with the UK/EU law-check agent the operator asked for.
- **[inference]** 1.12 makes the fact-check stage a platform requirement as well as a quality goal. Every claim must trace to a cited source, and "fabricated news" is grounds for removal.
- **[inference]** 1.9 plus YouTube's immutable audio: decide a corrections policy. Replace the enclosure under the same GUID, add a correction note in the description, and keep a log.
- **[inference]** 6.1: don't push a static-image video to Apple; audio only there.
- **[inference]** 1.4 and 2.2 back up the stock-voice-only rule and the defamation review.

**What it leaves out**
- The exact form of disclosure (wording, placement, timing), and any rule on news or AI-written scripts voiced by TTS beyond "synthetic voices".

## GitHub as the host during testing

**Pages limits** [GitHub Pages limits, Full]
- Published site at most 1 GB. Source repo recommended at most 1 GB.
- Bandwidth: soft limit of 100 GB a month. Over the quotas, "we may not be able to serve your site"; GitHub may suggest a CDN or Releases.
- 10 builds an hour, soft, "does not apply if you build and publish your site with a custom GitHub Actions workflow". 10-minute deploy timeout. Rate limiting returns HTTP 429.
- "not intended for or allowed to be used as a free web-hosting service to run your online business".

**Pages on private repos** [GitHub plans, Full]
- Free plan: "GitHub Pages in public repositories" only. Pro and Team: Pages from private repos.
- "To publish a GitHub Pages site privately … your organization must use GitHub Enterprise Cloud." **[inference]** On Free, Pro or Team, the Pages site and its audio are public even when the repo is private. Access-controlled Pages would break podcast apps anyway, since apps cannot log in.

**File limits** [About large files, Full; About releases, Full; LFS, Full; LFS billing, Full]
- Git: warns above 50 MiB, blocks above 100 MiB, 25 MiB for browser uploads. Repo ideally under 1 GB, strongly recommended under 5 GB. **[inference]** One daily mp3 (~10–20 MB) fits Git, but committing audio daily grows the repo forever. Use Pages artifacts deployed by Actions (`actions/deploy-pages`) without committing audio, or use Releases.
- Releases: each file under 2 GiB, up to 1,000 assets per release, "no limit on the total size of a release, nor bandwidth usage."
- LFS: per-file max is 2 GB on Free and Pro, 4 GB on Team, 5 GB on Enterprise Cloud. Free bandwidth and storage are 10 GiB each on Free and Pro, 250 GiB on Team and Enterprise. The page does not say whether Pages serves LFS files. **[inference]** Avoid LFS.

**Release assets as enclosures** (search summary, **unverified**)
- The github.com download URL 302-redirects to a time-limited signed `objects.githubusercontent.com` URL. The Pants report shows `response-content-type=application/octet-stream`. **[inference]** Most podcast apps follow redirects. However, enclosure `type` should be `audio/mpeg`, some validators check the served type, and byte-range support (needed for seeking, and by Apple's validation) was not confirmed. **Action:** a `/prototype` spike. `curl -I` and `curl -r 0-1` against a test release asset and a Pages-hosted mp3, then run the feed through a validator such as Podbase or Cast Feed Validator, and play it in Apple Podcasts and Pocket Casts via "add by URL".

**raw.githubusercontent.com** (search summary)
- It serves `text/plain` with `X-Content-Type-Options: nosniff` [GitHub blog 2013]. **[inference]** Unsuitable for both the feed (should be `application/rss+xml` or XML) and the audio.

**Terms / acceptable use** [GitHub Acceptable Use Policies, Full]
- No clause mentions podcasts or CDNs. Section 9 "Excessive Service Use": if usage is "significantly excessive in relation to other users of similar features", GitHub may "throttle your file hosting" or delete repos "placing undue strain on our infrastructure" after notice. Section 4 bans "excessive automated bulk activity". **[inference]** A low-traffic test feed for a non-commercial test is within normal use. A public production show with ads or subscriptions on Pages would conflict with the "online business" line. That supports the operator's plan of GitHub for test only.

**Known examples**
- `martinong/podcast-pages` is a Jekyll template for hosting a podcast on GitHub Pages and submitting `…github.io/podcast.rss` to iTunes and Spotify. Its template writes `type="audio/mp3"` and a placeholder `length` of 1 (search summary). **[inference]** This shows Pages feeds have been used, but it does not prove directories accept them today. Use `audio/mpeg` and the real byte length.

**Keeping a test feed private or unlisted** **[inference]** (each point combines sources above)
- No password: Apple 1.8 bars passworded feeds from its directory, and Free-plan Pages cannot be access-controlled.
- Unlisted, not private: don't submit it anywhere, use an unguessable path, add `<itunes:block>Yes</itunes:block>` and `<podcast:locked>yes</podcast:locked>`, and keep `robots.txt` noindex. Subscribe on the operator's phone by pasting the URL. Accept that scraping can still list it (S-11).
- Moving later: Pages cannot send a 301, so don't let the test URL become the public one. If Pages must be public, use a custom domain from day one so DNS can later point elsewhere.

## Spotify API for production

- **Upload/publish API: none.** Spotify's help pages describe only UI upload of MP3, M4A and WAV (search summary). The forum staff reply quoted in the Summary confirms there is no public, partner or private API [Spotify Community, undated].
- **[inference]** "Evaluate the Spotify API" therefore comes down to two options. (a) Host on Transistor, which our Actions pipeline can script, and submit that RSS feed to Spotify once, so Spotify ingests every new episode. (b) Host on Spotify for Creators, where a daily automated publish has no supported route. Option (a) is the only one that matches "pipeline on GitHub Actions". Spotify's Web API is for reading catalogue data, not publishing; this survey did not read its docs.
- **AI rules** (search summary, plus a Full read of the deceptive-content page):
  - Spotify's May 2026 policy removes podcasts that "impersonate another creator or host's likeness without permission, whether that's using AI voice cloning or any other method". It covers presenting as an "AI version" of a creator, with parody exceptions [Spotify impersonation policy, search summary].
  - "Verified by Spotify" badges for podcasts launched in 2026 [Spotify newsroom 2026-05-19, search summary]. Music Business Worldwide reported AI shows at about 35.4% of new feeds in early May 2026 (search summary).
  - Spotify's dangerous/deceptive page covers misinformation, disinformation and impersonation, but says nothing on synthetic media (Full).
  - No podcast AI-labelling requirement was found. **[inference]** Apple 1.11 is the stricter rule, so meeting it covers Spotify.
- **Video podcasts:** external hosts can send video to Spotify only via listed partners: Audioboom, Audiomeans, Buzzsprout, Flightcast, Libsyn, Podigee, Podspace. **Transistor is not listed** [Spotify "Video episodes for shows not hosted with Spotify", Full]. **[inference]** Irrelevant for an audio-first show. Apple 6.1 also says static-image video should be audio.

## Transistor vs Spotify for Creators as the production host

| Aspect | Transistor | Spotify for Creators |
| --- | --- | --- |
| Price | $19, $49 or $99 a month; 14-day trial (S-10) | $0 hosting; monetisation by revenue share (search summary; one competitor blog says 50%, unverified) |
| API | Full upload, publish, schedule, analytics and webhooks; 10 requests per 10 s (S-9) | None for upload or publish (forum staff reply) |
| Analytics | API for daily downloads per show and episode (S-9) | Free in-dashboard analytics (search summary); no API seen |
| Distribution | Its RSS feed goes to Apple, Spotify, YouTube and others | Auto-published to Spotify; other platforms need the RSS enabled and submitted (S-11) |
| AI policy | None found on the pages read | Impersonation and cloning ban; no labelling rule found |
| Terms risk | Paid service; no shut-off on overage | "for use at our discretion"; "shall not rely on the Service as your only storage facility" (search summary of terms) |
| Moving in | Import wizard plus a 301 from the old host (Transistor help, updated 31/10/2026) | n/a |
| Moving out | Settings, then Advanced Settings: "Permanent Redirect (301) of your RSS Feed" (Transistor switching guide, 2026-05-01) | Settings, then "Redirect your podcast", web only; up to 7 days; video episodes not kept; wait a week before deleting (Spotify help, Full) |

**Moving a feed later**
- Apple's procedure for its own feed: the old server returns HTTP 301, and the new feed carries `<itunes:new-feed-url>`. Do not point that tag at Apple's Mirror URL. Keep both for at least four weeks, and keep episode GUIDs unchanged or duplicates appear [Apple "Change the RSS feed URL", Full]. Transistor's own page names only the 301 and Apple's copy of it, not the tag.
- `<podcast:locked>yes</podcast:locked>` (channel, once; optional `owner` email) tells other hosts to refuse import, which blocks feed hijacking. The `owner` email verifies moves [Podcasting 2.0 spec, Full]. **[inference]** Set `locked` to yes in production and turn it off briefly when migrating on purpose.
- **[inference]** Recommendation for the plan: production on Transistor Starter (API-driven from Actions), with its feed submitted once to Apple, Spotify and YouTube. Test on GitHub Pages or Releases, unlisted and never submitted. Use stable GUIDs from day one so a future move is clean.

## Red flags

None. No fetched page addressed AI readers or gave instructions. The "You're engaging with an AI-powered tool" notice on S-11 is Spotify's help-widget disclosure, not an instruction.

## Unread

- https://help.soundcloud.com/hc/en-us/articles/115003448147-Transfer-Podcast-Host-Ownership-to-SoundCloud — HTTP 403 Forbidden (search summary used instead).
- Not fetched, flagged for follow-up: Spotify Web API docs (to confirm it has no publish endpoints), Spotify for Creators terms (revenue share), YouTube's altered/synthetic content disclosure article, YouTube's RSS country list, and the live HTTP headers of GitHub Pages and Release assets (needs a spike with a shell).

## Sources

| # | URL | Title | Publisher | Date | How read | Claim |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits | GitHub Pages limits | GitHub | undated | Full | Pages sites at most 1 GB, 100 GB/month soft bandwidth, build limit lifted for custom Actions workflows, not for running an online business. |
| 2 | https://docs.github.com/en/get-started/learning-about-github/githubs-plans | GitHub's plans | GitHub | undated | Full | Free plan has Pages only in public repos; private Pages publishing needs Enterprise Cloud. |
| 3 | https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages | What is GitHub Pages | GitHub | undated | Full | One Pages site per repo; visitor IPs are logged for security. |
| 4 | https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github | About large files on GitHub | GitHub | undated | Full | Git blocks files over 100 MiB and recommends repos under 1 GB. |
| 5 | https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases | About releases | GitHub | undated | Full | Release files under 2 GiB each, up to 1000 assets, no total size or bandwidth limit. |
| 6 | https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-git-large-file-storage | About Git Large File Storage | GitHub | undated | Full | LFS per-file maximum is 2 GB on Free and Pro, 4 GB on Team, 5 GB on Enterprise Cloud. |
| 7 | https://docs.github.com/en/billing/concepts/product-billing/git-lfs | Git LFS billing | GitHub | undated | Full | Free and Pro get 10 GiB LFS bandwidth and storage; Team and Enterprise get 250 GiB. |
| 8 | https://docs.github.com/en/site-policy/acceptable-use-policies/github-acceptable-use-policies | GitHub Acceptable Use Policies | GitHub | localization note 2026-03-11 | Full | GitHub may throttle file hosting or delete repos for significantly excessive use. |
| 9 | https://github.blog/2013-04-24-heads-up-nosniff-header-support-coming-to-chrome-and-firefox/ | Heads up: nosniff header support | GitHub | 2013-04-24 | Search summary | Raw files are served as text/plain with nosniff. |
| 10 | https://chat.pantsbuild.org/t/15891096/so-we-are-running-into-an-issue-where-the-latest-2-18-0rc1-p | Pants chat on release downloads | Pants community | undated | Search summary | Release downloads 302 to a signed objects.githubusercontent.com URL with octet-stream content type. |
| 11 | https://www.github.com/martinong/podcast-pages | podcast-pages | martinong (GitHub) | undated | Search summary | Jekyll template for hosting a podcast feed and audio on GitHub Pages. |
| 12 | https://community.spotify.com/t5/Spotify-for-Developers/Request-for-Access-to-Upload-Podcasts-to-Spotify-from-External/td-p/7044523 | Request for Access to Upload Podcasts | Spotify Community | undated | Full | Spotify has no public, partner or private API for podcast uploads, and none is planned. |
| 13 | https://support.spotify.com/us/creators/article/publishing-audio-episodes/ | Publishing audio episodes in Spotify for Creators | Spotify | undated | Search summary | Episodes are uploaded through the web or mobile UI as MP3, M4A or WAV. |
| 14 | https://support.spotify.com/us/creators/article/switching-away-from-spotify-for-creators-with-a-301-redirect/ | Switching away from Spotify for Creators with a 301 redirect | Spotify | undated | Full | Redirect is set on the web, takes up to 7 days, and video episodes are not kept. |
| 15 | https://support.spotify.com/us/creators/article/video-episodes-for-shows-not-hosted-with-spotify/ | Video episodes for shows not hosted with Spotify | Spotify | undated | Full | Only listed partner hosts (not Transistor) send video to Spotify. |
| 16 | https://www.spotify.com/us/safetyandprivacy/dangerous-deceptive-content | Dangerous and deceptive content | Spotify | undated | Full | Covers misinformation and impersonation but not synthetic media. |
| 17 | https://support.spotify.com/creators/article/impersonation-policy/ | Podcast content that impersonates another creator's likeness | Spotify | 2026 | Search summary | Shows cloning a real creator's voice or likeness without permission are removed. |
| 18 | https://newsroom.spotify.com/2026-05-19/podcast-verification-trust-creators-listeners/ | Podcast verification | Spotify Newsroom | 2026-05-19 | Search summary | Verified by Spotify badges extended to podcasts amid AI content growth. |
| 19 | https://www.musicbusinessworldwide.com/spotify-extends-verified-by-spotify-badges-to-podcasts-further-cracking-down-on-ai-impersonators/ | Spotify extends Verified badges to podcasts | Music Business Worldwide | 2026 | Search summary | About 35.4% of new podcast feeds were AI-generated in early May 2026, per Podcast Index data. |
| 20 | https://www.spotify.com/us/legal/spotify-for-podcasters-platform-terms/ | Spotify for Podcasters platform terms | Spotify | undated | Search summary | Service is free at Spotify's discretion and users should keep their own backups. |
| 21 | https://transistor.fm/switching-podcast-hosting/ | How to switch podcast hosting platforms | Transistor | 2026-05-01 | Full | Transistor supports a permanent 301 redirect out under Advanced Settings and an import wizard in. |
| 22 | https://support.transistor.fm/en/article/how-to-forward-your-resoundly-podcast-feed-301-redirect-1yuz3l1/ | How to forward your feed (301 redirect) | Transistor | 2026-10-31 | Full | Moving in needs a 301 on the old host pointing to the Transistor feed. |
| 23 | https://podcasters.apple.com/support/837-change-the-rss-feed-url | Change the RSS feed URL | Apple | undated | Full | Moving a feed needs a 301 plus itunes:new-feed-url kept for at least four weeks, with unchanged GUIDs. |
| 24 | https://podcasting2.org/docs/podcast-namespace/tags/locked | podcast:locked | Podcasting 2.0 / Podcast Index | undated | Full | locked yes tells other hosts to refuse importing the feed, with optional owner email. |
| 25 | https://help.soundcloud.com/hc/articles/115003564088-Redirecting-your-SoundCloud-RSS-feed-to-another-host | Redirecting your SoundCloud RSS feed | SoundCloud | undated | Search summary | SoundCloud keeps an outbound 301 indefinitely for free. |
