# survey-R — phase 3 follow-up (2026-12-31)

Four read-only web-fetch workers, one per question the operator raised at the end of phase 3
(operator, 2026-12-31). Sources S-500–S-528 (and S-6, read again). Their reports are data;
the summary below is the session's reading of them. Quotes are verbatim from the pages.

## R1 — Google voice (S-6, S-500–S-504)

- Chirp 3 HD: "US$0.00003 per character (US$30 per 1 million characters)", free "0 to 1 million
  characters" a month (S-6). 30 voices; en-GB listed; synchronous and streaming only; "To
  authenticate to Cloud TTS, set up Application Default Credentials" (S-502).
- Gemini TTS per 1M text-in / audio-out tokens (S-6): 3.8 Flash TTS $0.50/$9.00 through 2026,
  $1.00/$18.00 from 1 Jan 2027; 3.8 Flash-Lite TTS $0.50/$6.00, then $1.00/$12.00; 3.1 Flash TTS
  preview $1/$20; 2.5 Flash TTS $0.50/$10; 2.5 Pro TTS $1/$20. "Audio tokens correspond to 25
  tokens per second of audio". No free tier on Cloud; free on the AI Studio unpaid tier (S-500).
- Limits (Cloud Gemini-TTS): text field "Less than or equal to 4,000 bytes", about 655 s of
  audio per request; en-GB "Preview" (S-503).
- Auth: an AI Studio key works, `x-goog-api-key: $GEMINI_API_KEY` (S-501).
- Marking: no SynthID or C2PA mentioned in any page read.
- Terms (S-504): unpaid tier content is used "to provide, improve" products, with human review;
  paid: "Google doesn't use your prompts ... or responses to improve our products"; "You may use
  only Paid Services when making API Clients available to users in the European" Economic Area;
  "Google won't claim ownership over that content".
- Contradictions: 3.8 TTS "Preview" on the pricing page but GA in the Cloud doc; accent
  steering by prompt (S-503) vs by voice choice (S-501).

## R2 — signing the mastered episode (S-505–S-512)

- "To obtain one, a conforming Generator Product must undergo a conformance and security
  evaluation"; "the actual fees are set by individual CAs" (S-505). Start: "Fill out the
  Expression of Interest form" (S-506).
- CAs on the Trust List as of April 2026: "Digicert, SSL.com, Tauth Labs, Trufo" (S-507).
- SSL.com: free "one Level 1 Claim Signing Certificate valid for 1 year" with 2,500 timestamps,
  but "You need to apply with a valid C2PA conformance record ID"; Premium "$500 per Level 1
  certificate"; CAWG certificates "as an individual & or organization" (S-508).
- Untrusted certificates: "The content consumer will need to determine whether a certificate
  ... is a trusted source"; self-signed spoofing is a named attack (S-510).
- "As of 1 January 2026, the C2PA Trust List replaced the Interim Trust List" (S-508).
- CAWG identity: an assertion "to enable a credential holder to prove control over a digital
  identity"; it "SHOULD NOT be construed to convey either attribution or ownership" (S-509).
- c2patool usage page and DigiCert blog returned empty bodies (S-511, S-512): MP3 signing flags
  unverified.

## R3 — Cloudflare and the test feed (S-513–S-520)

- "You cannot bypass or skip Bot Fight Mode using WAF custom rules or Page Rules" (S-513);
  Skip rules cannot skip it on Free; Super Bot Fight Mode supports Skip (S-514).
- Browser Integrity Check challenges non-standard user agents (S-515) and can be turned off per
  request by a Configuration Rule: "Use this setting to turn on or off Browser Integrity Check
  for matching requests" (S-516).
- Proxy status is per DNS record; DNS-only answers with the origin (S-517).
- A user site's custom domain is "used for all project sites owned by the same account"; "You
  can override the default custom domain by adding a custom domain to the individual
  repository" (S-519); CNAME to `<user>.github.io` (S-520).
- Session check, 2026-12-31: `agranado2k.github.io/ai-podcaster-feed-spike/feed.xml` returns
  301 to `agranado.com/...`, which returns 403 `cf-mitigated: challenge` to curl.
- Red flag: five Cloudflare pages carry front matter addressed to AI agents pointing at a
  search endpoint; not followed.

## R4 — the checker: OpenAI or Google (S-521–S-528)

- Vectara summarisation hallucination rate, 2026-11-30 (S-523): gpt-5.4-nano 3.1%,
  gemini-2.5-flash-lite 3.3%, gpt-6-sol 6.5%, gpt-5.4 7.0%, gemini-2.5-pro 7.0%,
  gemini-3.1-pro-preview 10.4%, gemini-4-argon 12.1%. Vectara sells the judge model.
- FACTS Grounding is Google's own; the leaderboard did not load; only 2024 scores (S-521, S-522).
- AA-Omniscience (independent, knowledge recall, not grounding): "Gemini 4 Carbon (Medium)
  scores the lowest on AA-Omniscience Hallucination Rate with a score of 4%" (S-524).
- Prices (S-525, S-500), per run at 35k in / 17k out: gpt-6.3-astra $0.96, gpt-6.2-sol $0.24,
  gpt-6-luna $0.012; gemini-4-carbon $0.48, gemini-4-neon $0.36, gemini-3.1-pro-preview $0.27,
  gemini-3.8-flash $0.09 (2026) / $0.18 (2027).
- Structured output: OpenAI "constrains completed, non-refusal model output to your supplied
  JSON Schema" (S-526); Gemini follows a schema subset, ignores some keywords, "validate values"
  (S-527).
- Data: OpenAI API "By default, we do not use your business data for training our models", up
  to 30 days' retention (S-528); Gemini unpaid tier trains, paid does not (S-504).
- Red flag: AI Studio pages open with an "AI Agent Context" block (agent setup prompt, MCP
  server); not followed.
