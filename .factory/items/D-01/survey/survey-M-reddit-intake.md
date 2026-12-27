# Survey M — Reddit access for AI agents, and TLDR AI intake

Research date: 2026-12-27. Tools: WebSearch and WebFetch only. My own reasoning is marked [inference]. "Search summary" means the claim comes from a WebSearch result summary and I did not fetch the page. Claims marked that way are weaker.

## Summary

- **Reddit is shut to this agent at two levels, and from 2026 also at a third.** (1) Claude Code's WebFetch refuses reddit.com before any request goes out. Anthropic's search refuses reddit.com as "not accessible to our user agent". Anthropic says its bots honour robots.txt, and Reddit's robots.txt has blocked crawlers without an agreement since July 2024. (2) Reddit is suing Anthropic over scraping. The case was sent back to SF Superior Court in March 2026, and most claims survived the dismissal bid in September 2026. (3) Reddit has also turned off its open routes for everyone: RSS (announced for 13 Nov 2026; feeds returned "Not Found" from 17 Nov), the anonymous `.json` pages (now "blocked by network security"), anonymous old.reddit, and new API sign-ups (closed 31 Oct 2026). The public API ends in March 2027, and approved developers must register by 12 Jan 2027.
- **We can't fix this on our side.** It isn't a setting. The only legitimate routes left are an approved Data API app under the Responsible Builder Policy, which is manual review and was closed to new requests from 31 Oct 2026, or a commercial or licensed data deal. [inference] For a small UK news podcast, Reddit should come off the source list for now.
- **TLDR AI is easy and doesn't need email.** tldr.tech publishes every issue at `https://tldr.tech/ai/YYYY-MM-DD`, with an archive at `/ai/archives`. It also has a working **RSS 2.0 feed at `https://tldr.tech/api/rss/ai`**: one item per issue, a link to the web issue, and pubDate at 00:00 GMT on the issue date. The feed has no body text. robots.txt allows `/` and only disallows subscribe and manage paths.
- **TLDR's Terms say nothing about scraping, automated access, reuse or AI.** They have no personal-use-only clause and no governing-law clause, and they say TLDR "respects the copyrights … of third party content creators". [inference] Using TLDR only as a pointer (follow the link, summarise the original) is the low-risk pattern. Don't republish TLDR's own blurbs.
- **Email is the fallback, not the main route.** If it's needed, a dedicated Gmail account read through the Gmail API with `from:` filtering is the simplest. Cloudflare Email Routing plus an Email Worker suits a pipeline better: it checks SPF, DKIM and DMARC and stamps `Authentication-Results` from `mx.cloudflare.net`. SES receiving is $0.10 per 1,000 emails. Postmark inbound needs the Pro plan at $16.50 a month. SendGrid Inbound Parse posts `spf` and `dkim` fields.
- **Treat newsletter content as untrusted.** Whether it arrives by RSS, web or email, follow OWASP LLM01:2025: keep external content separate and clearly marked, give the model the least privilege it needs, check the output format, and have a human approve. The operator already reviews every day.
- **Recommendation [inference]:** read the RSS feed once a day, fetch the issue page, extract the outbound links (strip `utm_source=tldrai`), and summarise the original articles. Fallback: a dedicated mailbox subscribed to TLDR AI, read through the Gmail API, with DKIM/DMARC checked before parsing.

---

## Part A — Reddit and AI agents

### A1. Fetch results today (2026-12-27), one try each

| # | Attempt | Tool | Exact result |
|---|---|---|---|
| 1 | https://www.reddit.com/robots.txt | WebFetch | `Claude Code is unable to fetch from www.reddit.com` (refused before any request; no HTTP status) |
| 2 | https://old.reddit.com/r/podcasting/ | WebFetch | `Claude Code is unable to fetch from old.reddit.com` |
| 3 | https://www.reddit.com/r/podcasting/.json | WebFetch | `Claude Code is unable to fetch from www.reddit.com` |
| 4 | Search "podcasting AI news podcast", allowed_domains=["reddit.com"] | WebSearch | `API Error: 400 The following domains are not accessible to our user agent: ['reddit.com']. Read more: https://support.anthropic.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler` |

Other refusals during the research (useful context):
- redditinc.com/policies/data-api-terms: `Claude Code is unable to fetch from redditinc.com`
- developers.reddit.com/docs/: `Claude Code is unable to fetch from developers.reddit.com`
- support.reddithelp.com (Public Content Policy): HTTP 403 Forbidden
- So none of Reddit's own policy pages could be read. Reddit policy text below comes from secondary sources.

### A2. Why Reddit is blocked for AI agents

**1. Anthropic's side: robots.txt and a domain check.**
- Anthropic's crawler article (support.claude.com, last updated 4 Nov 2026) says its three bots (ClaudeBot for training, Claude-User for user-directed fetches, Claude-SearchBot for search indexing) "respect 'do not crawl' signals by honoring industry standard directives in robots.txt" and "respect anti-circumvention technologies", and that they won't bypass CAPTCHAs. Blocking Claude-User or Claude-SearchBot can reduce a site's visibility in Claude's search and fetch results. The search error in row 4 above links to this article.
- The Claude API web fetch docs list error `url_not_allowed`: "URL blocked by domain filtering rules (including your organization's settings) or by Anthropic-side restrictions, such as private addresses, `robots.txt`, and URLs that appear to contain a credential you did not provide."
- Claude Code's message "unable to fetch from <domain>" comes from a domain safety check that runs before the fetch. A third-party write-up and GitHub issues say Claude Code asks an Anthropic endpoint whether a domain can be fetched, and that user permission settings don't override a block (search summary of github.com/anthropics/claude-code issues and claudeissues.com; no official doc found). [inference] Reddit is on that refused list because its robots.txt disallows crawlers without an agreement, and possibly also because of the litigation. Anthropic doesn't publish the list, so I can't confirm the exact reason.

**2. Reddit's side: robots.txt and the Public Content Policy (2024).**
- 25 Jun 2024: Reddit announced a robots.txt update. Unknown bots that don't follow its Public Content Policy and have no agreement with Reddit would be rate-limited or blocked. Reddit's statement: "Anyone accessing Reddit content must abide by our policies, including those in place to protect redditors… We are selective about who we work with and trust with large-scale access to Reddit content." Researchers and the Internet Archive were said to be unaffected (TechCrunch, 25 Jun 2024, fetched).
- July 2024: robots.txt was changed to block crawlers broadly, Bing included, while Google could still index Reddit (search summary of 9to5google and 9to5mac, 25 Jul 2024; not fetched).

**3. Data API terms, Responsible Builder Policy, limits, pricing.**
- April 2023: the Data API terms were revised to treat ML training as unapproved use without permission (search summary of The Register, 18 Apr 2023, and The Decoder). The Register page redirected to `tollbit.theregister.com`, a bot licensing gateway, and I did not follow it.
- 11 Nov 2025: the Responsible Builder Policy ended self-service API keys. All developers now need manual approval, with a target turnaround of about 7 days (search summary of an r/redditdev mirror and redditapis.com; not fetched, and the official page couldn't be reached).
- Free tier: about 100 queries a minute with OAuth, non-commercial use only. The commercial rate reported in 2023 was $0.24 per 1,000 calls, and Reddit has published no rate card (search summary of TechTarget, zuplo and redditapis; not fetched; unofficial).
- The archived 2017 Reddit API wiki (fetched) gives the User-Agent format `<platform>:<app ID>:<version string> (by /u/<username>)`, OAuth2 as required, about 60 requests a minute, and the `X-Ratelimit-*` headers. It warns against spoofing browsers. The repo was archived in 2017, so these details may be out of date.
- 2026 change (TechCrunch, 30 Sep 2026, fetched):
  - RSS support ends 13 Nov 2026. Reddit called RSS a "common surface for large-scale scraping and automated abuse".
  - Public API access ends March 2027. "Social listening tools, researchers, and AI assistants" will need commercial deals.
  - Old Reddit is restricted to logged-in users who used it in the last 6 months.
  - Approved apps must register by 12 Jan 2027, or lose access.
- Feeder knowledge base (updated 24 Dec 2026, checked 23 Dec, fetched):
  - Reddit stopped taking new API requests on 31 Oct.
  - Subreddit and user RSS feeds return "Not Found" from 17 Nov. Search feeds have returned "forbidden" since about 10 Nov.
  - `.json` without login returns "blocked by network security", and old.reddit now requires login.
  - Reddit says "If you use RSS for feeds outside of a community you moderate, there is no replacement."

**4. Licensing deals.**
- Google: about $60 million a year for Data API access, reported 22 Feb 2024 (Fortune, fetched).
- OpenAI: partnership announced 16 May 2024. OpenAI can display Reddit content and train on it. Terms not disclosed (Fortune, fetched).
- Total licensing deals were about $203M over 2–3 years (search summary citing Fortune; not verified).

**5. Lawsuits.**
- **Reddit v. Anthropic** (filed June 2025):
  - Claims: breach of contract, interference with contract, unfair competition.
  - 30 Mar 2026: a federal judge (N.D. Cal.) sent the case back to San Francisco Superior Court. The judge said each claim arises from "contractual restrictions on the method and purpose of access" (Bloomberg Law, 31 Mar 2026, fetched).
  - 19 Sep 2026: Anthropic's demurrer was largely overruled. Contract, interference and unfair-competition claims survive. Unjust enrichment and trespass to chattels were dismissed with leave to amend. Reddit alleges Anthropic "continued scraping after being told it lacked permission" (National Law Review / Robinson & Cole, 24 Sep 2026, fetched).
  - Conflict: the NLR piece labels the court as N.D. Cal. No. 3:25-cv-05643, but a demurrer is a state-court motion and Bloomberg reports the March remand. [inference] The September ruling was probably in state court (CGC-25-625892), and NLR has the label wrong.
  - Still pending. No trial date or settlement found.
- **Reddit v. SerpApi, Oxylabs, AWMProxy and Perplexity** (S.D.N.Y. 25-cv-08736, filed 22 Oct 2025):
  - Allegation: the defendants scraped Reddit through Google search results, and Perplexity bought the data.
  - First amended complaint filed 6 Feb 2026 (CourtListener docket document 55, per search summary). No ruling found.
  - Sources: Bloomberg via search summary. The searchengineland.com fetch returned HTTP 403.

### A3. Legitimate ways to read Reddit in 2026

1. **Official Data API with an approved app.** Requires OAuth, a descriptive User-Agent, approval under the Responsible Builder Policy, and registration by 12 Jan 2027. New requests closed 31 Oct 2026, and public API access ends March 2027. [inference] This is effectively closed to a new project now.
2. **Commercial or enterprise licence** with Reddit (the Google and OpenAI model). [inference] Not realistic at our scale.
3. **RSS (`/r/<sub>/.rss`)**: dead since 17 Nov 2026 (Feeder, TechCrunch).
4. **Third-party unofficial feeds** (RedListen, Open RSS, Redlib): unreliable, and they likely breach Reddit's terms [inference]. Don't use them, given Reddit is actively suing intermediaries such as SerpApi.
5. **Google Alerts for `site:reddit.com <keyword>`**: Feeder says this still works, but it's late and keyword-based. [inference] It only points to threads, and reading them still hits the same blocks.
6. **Terms on AI use:** the Data API terms bar ML training on Reddit content without permission (secondary sources only; the official page couldn't be fetched). The User Agreement gives Reddit itself a licence that includes AI training (search summary of redact.dev). [inference] Feeding Reddit content to Claude to write a podcast script is "AI use" that Reddit wants licensed.

### A4. Tests the operator can run on their own machine

Run these yourself. I did not run them. Expected results are based on the sources above.

```bash
UA="linux:ai-podcaster-test:v0.1 (by /u/<your_reddit_username>)"   # format per reddit-archive API wiki

# 1. robots.txt: who is allowed?
curl -sS -A "$UA" -o robots.txt -w "%{http_code}\n" https://www.reddit.com/robots.txt; head -40 robots.txt

# 2. RSS: expected "Not Found"/404 since 17 Nov 2026 (Feeder)
curl -sS -A "$UA" -o /dev/null -w "%{http_code}\n" https://www.reddit.com/r/podcasting/.rss

# 3. Anonymous JSON: expected 403 "blocked by network security" (Feeder)
curl -sS -A "$UA" -w "\n%{http_code}\n" https://www.reddit.com/r/podcasting/.json | tail -5

# 4. old.reddit anonymously: expected login wall/redirect
curl -sS -A "$UA" -o /dev/null -w "%{http_code} %{redirect_url}\n" https://old.reddit.com/r/podcasting/

# 5. Is the fetch block Anthropic's or Reddit's? Same requests from a home connection vs a cloud VM:
#    a home connection that gets 200 on robots.txt while Claude gets "unable to fetch" = Anthropic-side block.
```

6. **API app.** Signed in, go to https://www.reddit.com/prefs/apps and create a "script" app. Under the Responsible Builder Policy you'll probably be sent to a request form instead, and new requests closed 31 Oct 2026. I couldn't read Reddit's own developer pages (blocked), so check the current steps there. Then request a token with `curl -u CLIENT_ID:SECRET -d grant_type=client_credentials -A "$UA" https://www.reddit.com/api/v1/access_token` and call `https://oauth.reddit.com/r/podcasting/hot`. Expect a refusal if the app isn't approved.

---

## Part B — Getting TLDR AI into the pipeline daily

### B1. Web and RSS (works, no email needed)

- **Archive:** https://tldr.tech/ai/archives (fetched 2026-12-27). It lists `/ai/2026-12-25`, `/ai/2026-12-24`, `/ai/2026-12-23`, `/ai/2026-12-22` and `/ai/2026-12-21`. Pattern: `https://tldr.tech/ai/YYYY-MM-DD`. No RSS link on the page.
- **Issue page:** https://tldr.tech/ai/2026-12-24 (fetched).
  - Sections: Headlines & Launches, Deep Dives & Analysis, Engineering & Research, Miscellaneous, Quick Links.
  - Outbound links carry `?utm_source=tldrai`, for example `https://openai.com/index/animating-worlds/?utm_source=tldrai`.
  - The page shows a date only, no time. No item was marked sponsored, though the full email may carry a sponsor block. [inference] Check that the pipeline can tell ads from news.
- **RSS:** https://tldr.tech/api/rss/ai is an RSS 2.0 feed, "TLDR AI RSS Feed" (fetched).
  - Latest item: "Grok 1.8 details 🤖, Anthropic bio collabs 🧬, Pangram 4.2 ✍️", link https://tldr.tech/ai/2026-12-25, pubDate `Fri, 25 Dec 2026 00:00:00 GMT`.
  - There is one item per issue, with no description or body, so the pipeline has to fetch the linked issue page.
  - The feed isn't advertised on tldr.tech. A third-party directory (feeder.co, search summary) lists it.
  - [inference] Note: the operator's pasted email says "Grok 4.8" while the feed title says "Grok 1.8". One of them, or the summariser model, is wrong. Check numbers against the original article.
- **Frequency:** "sends every weekday", free, "no paywall" (signup.tldr.tech/ai, fetched). No send time is stated. [inference] Poll once in the UK morning on weekdays and accept a missing weekend issue.
- **robots.txt** (fetched): `User-Agent: * / Allow: /`. It disallows only `/subscribed`, `/confirmed`, `/manage`, `/info`, `/finish` and some `/brief/*` and `/advertise/api/` paths. Issue pages and `/api/rss/ai` aren't disallowed. It also lists issue sitemaps: https://tldr.tech/issues/sitemap.xml.

### B2. TLDR Terms of Service and copyright

- https://tldr.tech/terms (fetched twice; the fetch tool summarised it and wouldn't reproduce it word for word). Sections: Acceptance (age 13+), Privacy, Financial Disclosures, Your Conduct, Your Submissions, Copyright Infringement Claims, Indemnity, Termination, Warranty Disclaimer.
- Nothing on scraping, bots, automated access, AI/ML, reproduction, redistribution or personal-use-only. No governing-law clause.
- Relevant quotes:
  - Your Conduct: you may not "attack or disrupt the normal flow of work, dialogue, or communications of any system" or "engage in activities that violate the laws of both the United States and the United Kingdom".
  - "TLDR respects the copyrights and intellectual property rights of third party content creators".
- Operator: TLDR Media, LLC. Privacy policy last updated 10 Dec 2026 (tldr.tech/privacy, fetched).
- [inference] Silence isn't a licence. TLDR's summaries are its own copyright work. Using the feed or issue as a pointer list, then reading and summarising the original articles ourselves, avoids reproducing TLDR's text. Attribute "via TLDR AI" if helpful. Ask TLDR (support@tldr.tech, named in the privacy policy, search summary) for written OK before quoting their blurbs on air. Poll politely: once a day, with a descriptive User-Agent.

### B3. If email is used (fallback)

| Option | How it works | Sender auth available | Price (official page) |
|---|---|---|---|
| Dedicated Gmail account + Gmail API | `users.messages.list` with `q` using Gmail search syntax (e.g. `from:<TLDR sender>`). The API doesn't expand aliases (developers.google.com filtering guide, fetched) | Gmail adds `Authentication-Results` (not verified in a fetched doc) | Free account [inference] |
| IMAP on a dedicated mailbox | Poll and parse | Same, from the provider's headers | Varies |
| Cloudflare Email Routing + Email Worker | MX on your own (sub)domain. Worker `email()` handler gets `from`, `to`, `headers`, `raw`. 25 MiB limit | Cloudflare checks SPF, DKIM and DMARC and adds `Authentication-Results`. The docs warn: don't trust `message.headers.get(...)`; parse the **first** `Authentication-Results` in `message.raw` and confirm authserv-id `mx.cloudflare.net` (fetched) | Pricing not on the fetched pages. Free-plan Workers may hit CPU/memory limits (limits page, fetched) |
| AWS SES receiving | Verify domain, MX, receipt rules → S3, SNS or Lambda (fetched) | SES runs spam/virus scanning. Verdicts not detailed on the fetched page | $0.10 per 1,000 emails + $0.09 per 1,000 × 256 KB chunks (fetched) |
| Postmark Inbound | Forward to an inbound hash address, which POSTs JSON to a webhook. 10 retries | `Received-SPF` header, SpamAssassin `X-Spam-Tests` (DKIM_VALID). No explicit DKIM field (fetched) | Pro plan $16.50/mo. The free developer plan has no inbound (fetched) |
| SendGrid Inbound Parse | MX `parse.<domain>` → `mx.sendgrid.net`, POSTs multipart to a URL (fetched) | Posts `spf` and `dkim` fields (e.g. `{@sendgrid.com : pass}`) | Not fetched |
| Mailgun Routes | filter (`match_recipient`, `match_header`) + action (`forward`, `store`) (fetched) | Not covered on the fetched page | Not fetched |

- **Verifying the sender.** Process a mail only if (a) DKIM passes for TLDR's signing domain, (b) DMARC passes with From aligned, and (c) the From address matches the known TLDR sender. I couldn't find the exact sender address in any source. The operator should read it, and the `DKIM-Signature d=` domain, from the headers of a real TLDR email. The `tracking.tldrnewsletter.com` click-tracking domain shows up in a urlscan record (search summary).
- **Operator check:** `dig +short TXT _dmarc.<sender-domain>` and `dig +short TXT <sender-domain>` show the DMARC and SPF policy.
- **Tracking links.** [inference] Email links probably go through a tracking redirect. Resolve them without cookies, or use the web issue's direct links (which carry only `utm_source`), so we don't register clicks as the subscriber.
- **Prompt-injection risk.** OWASP LLM01:2025 (fetched): "Indirect prompt injections occur when an LLM accepts input from external sources, such as websites or files." Mitigations:
  - limit model behaviour
  - check the output format with deterministic code
  - filter input and output
  - give the model least privilege
  - get human approval for high-risk actions
  - "Separate and clearly denote untrusted content"
  - test adversarially
- **Applied to this pipeline [inference]:**
  - Parse links with code, not the LLM.
  - Pass article text to the model as marked data.
  - Give the summarising step no tools that can send or post anything.
  - Keep the operator's daily review as the gate before publishing.
  - Claude API web fetch only fetches URLs that already appeared in the conversation, which limits exfiltration (platform.claude.com web fetch docs, fetched).

### B4. Recommendation [inference]

1. **Primary:** a daily scheduled job, weekdays at about 07:00 UK.
   - GET `https://tldr.tech/api/rss/ai`.
   - Take the newest `<item>` whose date is today or the last weekday.
   - GET the issue page and extract the `<a href>` outbound links with an HTML parser. Strip `utm_*`, drop tldr.tech, sponsor and advertise links, and keep TLDR's section labels.
   - Fetch each original article and summarise it.
   - Store the issue URL and article URLs for provenance.
2. **Fallback 1:** if the feed is missing or empty, build `https://tldr.tech/ai/<YYYY-MM-DD>` directly, or read `/ai/archives`.
3. **Fallback 2:** if web access breaks, use email.
   - A dedicated Gmail account (not personal) subscribed to TLDR AI, read with the Gmail API (`from:<verified sender>`, newest first).
   - Check DKIM/DMARC before parsing.
   - Or use Cloudflare Email Routing on a subdomain into a Worker, which writes the raw mail to storage for the pipeline.
   - The subscription is a human step: the operator signs up and confirms. The agent should not sign up.
4. **Alerting:** alert the operator if no issue arrives by midday on a weekday.

---

## Sources

| URL | Title | Publisher | Date | How read | Claim |
|---|---|---|---|---|---|
| https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler | Does Anthropic crawl data from the web… | Anthropic | upd. 2026-11-04 | Fetched (summary) | Bots honour robots.txt and anti-circumvention; ClaudeBot, Claude-User, Claude-SearchBot |
| https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-fetch-tool | Web fetch tool | Anthropic | current | Fetched in full | `url_not_allowed` covers Anthropic-side restrictions incl. robots.txt; URL-in-context rule |
| https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool | Web search tool | Anthropic | current | Fetched in full | Domain filtering; error codes (no "not accessible" code documented) |
| https://techcrunch.com/2024/06/25/reddits-upcoming-changes-attempt-to-safeguard-the-platform-against-ai-crawlers | Reddit's upcoming changes… | TechCrunch | 2024-06-25 | Fetched (summary) | robots.txt update; Public Content Policy; rate-limit/block unknown bots |
| https://techcrunch.com/2026/09/30/reddit-is-killing-rss-feeds-ending-public-api-access-because-of-ai-bots/ | Reddit is killing RSS feeds… | TechCrunch (S. Perez) | 2026-09-30 | Fetched (summary) | RSS ends 13 Nov; public API ends Mar 2027; register by 12 Jan 2027 |
| https://feeder.co/knowledge-base/rss-feed-creation/reddit-rss-shutdown/ | Reddit RSS shutdown | Feeder (vendor) | upd. 2026-12-24 | Fetched (summary) | Feeds "Not Found" since 17 Nov; .json "blocked by network security"; new API requests closed 31 Oct |
| https://natlawreview.com/article/terms-service-just-got-teeth-reddits-scraping-suit-against-anthropic-survives | Terms of Service Just Got Teeth… | NLR / Robinson & Cole | 2026-09-24 | Fetched (summary) | Demurrer largely overruled 19 Sep 2026 |
| https://news.bloomberglaw.com/litigation/reddit-gets-anthropic-ai-scraping-suit-sent-back-to-state-court | Reddit Gets Anthropic AI Scraping Suit Sent Back… | Bloomberg Law | 2026-03-31 | Fetched (excerpt) | Remanded to SF Superior Court 30 Mar 2026 |
| https://fortune.com/2024/02/23/reddit-ipo-google-api-data-deal/ | Reddit IPO / Google API deal | Fortune | 2024-02-23 | Fetched (summary) | Google about $60M a year for API access |
| https://fortune.com/2024/05/16/sam-altman-openai-reddit-partner/ | OpenAI–Reddit partnership | Fortune | 2024-05-16 | Fetched (summary) | OpenAI may display and train on Reddit content |
| https://github.com/reddit-archive/reddit/wiki/API | API wiki | reddit (archived 2017) | 2017 | Fetched (summary) | UA format, OAuth2, 60 rpm (outdated) |
| https://tldr.tech/ai/archives | TLDR AI archives | TLDR Media | 2026-12-27 | Fetched | `/ai/YYYY-MM-DD` pattern |
| https://tldr.tech/ai/2026-12-24 | TLDR AI 2026-12-24 | TLDR Media | 2026-12-24 | Fetched (partial) | Sections; links with utm_source=tldrai |
| https://tldr.tech/api/rss/ai | TLDR AI RSS Feed | TLDR Media | 2026-12-25 latest | Fetched | RSS 2.0, one item per issue, 00:00 GMT |
| https://tldr.tech/robots.txt | robots.txt | TLDR Media | 2026-12-27 | Fetched verbatim | Allow /, issue pages not disallowed |
| https://tldr.tech/terms | Terms | TLDR Media | undated | Fetched (summary, 2×) | No scraping/AI/reuse clauses |
| https://tldr.tech/privacy | Privacy Policy | TLDR Media | 2026-12-10 | Fetched (summary) | Operator TLDR Media, LLC |
| https://signup.tldr.tech/ai | TLDR AI signup | TLDR Media | current | Fetched (summary) | Every weekday, free |
| https://developers.cloudflare.com/email-routing/email-workers/ | Email Workers | Cloudflare | current | Fetched (summary) | email() handler; trust only first Authentication-Results from mx.cloudflare.net |
| https://developers.cloudflare.com/email-routing/limits/ | Limits | Cloudflare | current | Fetched (summary) | 25 MiB; Free-plan CPU limits |
| https://docs.aws.amazon.com/ses/latest/dg/receiving-email.html | Email receiving with SES | AWS | current | Fetched in full | Receipt rules → S3, SNS, Lambda |
| https://aws.amazon.com/ses/pricing/ | SES pricing | AWS | current | Fetched (summary) | $0.10 per 1,000 inbound + $0.09 per 1,000 chunks |
| https://postmarkapp.com/developer/user-guide/inbound/parse-an-email | Parse an email | Postmark | current | Fetched (summary) | JSON webhook; Received-SPF |
| https://postmarkapp.com/pricing | Pricing | Postmark | current | Fetched (summary) | Inbound on Pro $16.50/mo |
| https://www.twilio.com/docs/sendgrid/for-developers/parsing-email/setting-up-the-inbound-parse-webhook | Inbound Parse setup | Twilio SendGrid | current | Fetched (summary) | MX to mx.sendgrid.net; spf and dkim fields |
| https://documentation.mailgun.com/docs/mailgun/user-manual/receive-forward-store/routes | Routes | Mailgun | current | Fetched (summary) | filter + action |
| https://developers.google.com/workspace/gmail/api/guides/filtering | Filtering messages | Google | current | Fetched (summary) | q search syntax; no alias expansion |
| https://genai.owasp.org/llmrisk/llm01-prompt-injection/ | LLM01:2025 Prompt Injection | OWASP | 2025 | Fetched (summary) | Indirect injection mitigations |

Search-summary only (not fetched; weaker): 9to5google/9to5mac 2024-07-25 (robots.txt blocks Bing); r/redditdev Responsible Builder Policy post 2025-11-11 (via r.datuan.dev mirror); redditapis.com, techtarget, zuplo (free tier about 100 qpm, $0.24 per 1,000); The Decoder / The Register 2023 (Data API ML clause); redact.dev (User Agreement AI licence); Bloomberg 2025-10-22 and CourtListener (SerpApi suit, FAC 2026-02-06); github.com/anthropics/claude-code issues and claudeissues.com (WebFetch domain check); feeder.co directory (TLDR RSS URL); urlscan.io (tracking.tldrnewsletter.com).

## Unread sources

- redditinc.com Data API Terms, Public Content Policy, Responsible Builder Policy: blocked ("unable to fetch from redditinc.com"; support.reddithelp.com HTTP 403).
- developers.reddit.com: blocked. www.reddit.com/prefs/apps, r/modnews announcement, r/redditdev: blocked.
- searchengineland.com SerpApi article: HTTP 403. techrepublic.com: HTTP 403. cpomagazine.com 2026 API article: HTTP 403.
- theregister.com 2023 and 2024 articles: 302 to `tollbit.theregister.com` (bot licensing gateway). Not followed, as a paywall-bypass precaution.
- Cloudflare Email Routing and Workers pricing pages, SendGrid and Mailgun pricing: not fetched.
- The TLDR AI sender address and DKIM domain: not found publicly. Needs a real email header.

## Red flags

- **No fetched page tried to instruct an AI reader.** I checked the TLDR archive, issue, signup page and the Feeder page specifically.
- **TollBit redirect on theregister.com:** a pay-per-crawl gateway for bots. I did not follow it.
- **Reddit-related third-party sources are commercial.** Feeder, redditapis.com and bigideasdb all sell alternatives. Treat their dates as indicative. TechCrunch backs the main timeline.
- **NLR court labelling conflicts with Bloomberg** on which court decided the September 2026 demurrer (see A2.5).
- **"Grok 4.8" vs "Grok 1.8"** mismatch between the pasted sample and the RSS title. Check the facts against the original article.
- RunPod was not checked, as instructed.
