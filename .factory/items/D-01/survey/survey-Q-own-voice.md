# Survey Q — Cloning the operator's own voice (ElevenLabs PVC/IVC)

Research date: 2026-12-30 (the brief says 2026-12-27; the coordinator updated it). Tools: WebSearch and WebFetch only.

Scope note: the operator decision of 2026-12-27 was "stock voices only, never cloning anyone's voice". The coordinator has since updated this to: investigate cloning the operator's own voice, and never anyone else's. Every WebFetch result below came back as a tool-model summary, not raw text. So "Full" in the Sources table means the whole page was summarised, not read verbatim.

## Summary

- **PVC needs Creator or above. Creator is $22/mo after an $11 first month, with 1 PVC slot.** Free and Starter have no PVC slot. Starter ($6) includes Instant Voice Cloning (IVC). [pricing; PVC doc]
- **API use is not a blocker.** ElevenLabs says "API key usage is included in paid plans and not included in free plans" [help: API cost]. The pricing page's line "API use needs Pro or above" sits in the Image & Video FAQ. **[inference]** It applies to image/video, not to TTS. **Verify this in the prototype** by calling TTS with a Creator key.
- **A clone has no per-character surcharge.** The API pricing page lists one price per model ($0.08 per 1k chars for v4, Multilingual v2 and v3; $0.04 for v4 Turbo and Flash/Turbo). It says any voice, "including professional and instant clones", is referenced by voice ID, and lists no PVC fee [API pricing]. The cost of a clone is the plan floor: Creator rather than Starter.
- **PVC rules:** ElevenLabs' own guidance on how much audio to supply is inconsistent:
  - "at least an hour", ideally about 3 hours
  - about 20 minutes is enough for v4
  - 30–180 minutes in the FAQ

  The rest of the rules:
  - **Recording format:** MP3 at 192 kbps, −23 to −18 LUFS integrated, −3 dBTP true peak.
  - **Content:** one speaker, one consistent style.
  - **Verification:** a mandatory voice-captcha step, "Only your own voice can be cloned".
  - **Training time:** 3–6 hours, and up to 6–24 hours.
  - **Models:** trains on Flash v2.5, Turbo v2.5, Multilingual v2 and, for most voices, Eleven v4.

  [PVC doc]
- **The clone cannot be exported or downloaded, and it stays in the account.** On a downgrade below Creator it "remains but can't be used until you upgrade" [PVC doc]. Audio already generated keeps "a commercial license … forever" after the subscription ends [help: content after subscription]. So the archive is safe, but production is tied to the plan.
- **Sharing to the Voice Library is opt-in and can be undone, subject to the Notice Period you choose** [VLA 21 Dec 2026]. Recordings fall under a perpetual, irrevocable licence "to provide … improve … develop" services. ElevenLabs says it "will not commercialize your voice on a standalone basis without your permission". **The training opt-out** is under Terms and Privacy → Data use, and it does not undo earlier uses [EU Terms 4(d), 4(i), 9 Oct 2026]. ElevenLabs keeps "data we generate about your voice" for up to 3 years after your last interaction [Privacy Policy, 19 Dec 2026].
- **EU AI Act:** **[inference]** A realistic clone of the operator is, by definition, audio that "resembles existing persons" and "would falsely appear … authentic" (Art. 3(60)). The operator is a "deployer", because the personal-use exclusion fails once there is regular economic benefit [Commission Q&A, 24 Jul 2026]. Art. 50(4) then requires disclosure "at the latest at the time of the first interaction or exposure" (Art. 50(5)). For audio-only content, the Code of Practice calls for "a spoken disclaimer at the outset" [DLA Piper on the final Code, 16 Jul 2026]. **Consent does not remove the duty:** neither the Act nor the Q&A mentions a consent exemption.
- **Apple 1.11 explicitly names "AI-synthesized replicas of real individuals".** It requires prominent disclosure "in the content and metadata for each episode and show" [Apple guidelines]. **YouTube** lists "Cloning one's own voice to create voice overs or dubs" as a minor edit that needs no disclosure [YouTube help]. **Spotify's** podcast rules ban misleading impersonation and presenting synthetic media "as authentic" where it causes harm. They have no AI-voice disclosure rule, and a clone of your own voice is not impersonation of another person [Spotify Platform Rules] **[inference]**.
- **Security:**
  - The BBC's Shari Vahl got past Santander and Halifax voice ID with a clone of her voice made from a radio interview [search summary].
  - Mitigations:
    - If the operator uses bank voice ID, switch it off.
    - Turn on ElevenLabs 2FA [help: 2FA].
    - Never share the voice to the Library.
    - Keep the raw recordings offline and backed up, because ElevenLabs advises keeping originals to recreate a clone, and Descript says they help prove a fake is fake.
    - Keep the API key in GitHub Actions secrets only **[inference]**.

## ElevenLabs PVC vs IVC — plans, recording, verification, models, API

**PVC (Professional Voice Cloning)** — docs page, no date shown, summarised in full [PVC doc]

- **Plans and slots:**
  - Free and Starter: none.
  - Creator, Pro and legacy Scale: 1 slot.
  - Scale and legacy Business: 3.
  - Business: 10.
  - Enterprise: custom.
- **Amount of audio:** the page contradicts itself. One section says upload "at least an hour", ideally close to 3 hours. Another says v4 gives a great result with about 20 minutes. The tips say at least 30 minutes, preferably 2+ hours. The FAQ says 30–180 minutes. Total runtime matters more than the number of files.
- **Recording:**
  - Format: MP3 at 192 kbps.
  - Loudness: −23 to −18 LUFS integrated, true peak −3 dBTP.
  - Room: acoustically treated if possible ("a thick duvet can help").
  - Mic: any works, but XLR into an interface is recommended (AT2020 or Rode NT1 with a Focusrite). Use a pop filter at about two fists' distance.
  - Content: no noise or music, one speaking voice, one consistent style.
  - The clone reproduces pauses and fillers ("uhm"). Record in the language you will use most.
  - Speech only, no singing.
- **Verification (voice captcha):**
  - Required before fine-tuning. "Only your own voice can be cloned."
  - Read each line once with the same equipment and delivery; rereading can fail.
  - After failed attempts, wait 24 hours or email support.
- **Training:** about 3–6 hours in the FAQ. The status page says "Creating dataset" and "Running fine-tuning" can take 6–24 hours. You are notified in-app and by email.
- **Models:**
  - All PVCs train on Flash v2.5, Turbo v2.5 and Multilingual v2; English ones also on Flash v2 and Turbo v2.
  - Most PVCs fine-tune on Eleven v4 (`eleven_v4`, `eleven_v4_turbo`) automatically; otherwise you start it manually.
  - v4 supports Stability and Similarity but not Style, Speed or SSML.
  - v4 "reproduces the source more faithfully, including noise and flaws".
  - A "Clone Strength" slider is v4-only; 0% is recommended.
  - A clone can sound noticeably different across model versions.
- **API:** voices in the account can be used through the API with a key, and `language_code` takes ISO 639-1 codes.
- **Lifecycle:**
  - Clones can't be downloaded or exported; keep the original samples to recreate one.
  - An unverified PVC can be deleted 24 hours after the last verification attempt.
  - On a downgrade below Creator, the PVC remains but can't be used until you upgrade.
  - Accent and tone can't be changed after creation.

**IVC (Instant Voice Cloning)** — docs page, no date, summarised in full [IVC doc]

- **Audio:** about 1–2 minutes of clean audio, no more than 3 minutes. Each file at least 5 seconds; at least 10 seconds in total.
- **Recording:** same format and loudness targets as PVC.
- **Verification:** none beyond a checkbox confirming you have the right and consent. **[inference]** A weaker gate than PVC's captcha.
- **Quality:** the page calls IVC fast, and PVC "virtually indistinguishable" from the original.
- **Plans:** the IVC page doesn't say; the pricing page shows IVC from Starter up [pricing].
- **Practitioner report:** one producer found IVC "not near as expressive or accurate" as PVC [search summary, Podbean].

**Prototype implication [inference]:**

1. Start with IVC on Starter ($6): about 2 minutes of audio, cheap, same day.
2. If quality is short of the bar, move to PVC on Creator ($22), which needs 1–3 hours of studio-grade reads.
3. Run the same script through the stock voice, IVC and PVC on v4 and Flash, and blind-compare.
4. Normalise the training recordings to about −20 LUFS before upload. The pipeline's −16 LUFS target is for output, not training input.

## Ownership, terms, retention

**EEA/UK Terms** (last updated 9 Oct 2026) [EU Terms]

- **Ownership:** you keep rights in your Input (4(c)(i)) and your Output (4(c)(ii)). Output excludes ElevenLabs' Voice Models and LLMs.
- **Licence to ElevenLabs (4(d)):** "perpetual, irrevocable, non-exclusive, royalty-free, worldwide, sub-licensable", to provide, improve and develop services. It covers your voice and persona indicia, with the promise "we will not commercialize your voice on a standalone basis without your permission". 4(e) grants a similar licence over a User Voice Model, to the extent you hold rights in it.
  - **[inference]** Who owns the model is ambiguous: the Voice Model is not "Output", so you hold the recordings, not the model.
- **Training opt-out (4(i)):** "you may opt out of our use of your Content for training at any time", under Terms and Privacy → Data use. It does not affect earlier uses.
- **Cloning:**
  - Only your own voice or one you are authorised to use (4(b)).
  - Input may not include Art. 9 special-category data except as law permits (4(h)).
  - You can request deletion of User Voice Models through your account (4(b)).
- **End of service:** you must export content before access ends (14). Unused credits are forfeited (3; 6(b)(x)).
- **Governing law:** consumers get courts and law of their home country (13(b)(i)). Business users get New York law and NYC courts (13(a)). **[inference]** Whether the operator signs up as a consumer or a business matters.

**After cancellation** [help: content after subscription]

- "you will still have a commercial license to use whatever you generated during that subscription forever."
- Audio generated outside a subscription always needs attribution.
- Published episodes stay usable.

**Voice Library Addendum** (21 Dec 2026) [VLA]

- Sharing is optional: you "may share", "if you chose to do so".
- You can unshare or delete at any time, but users who already added the voice keep it for the Notice Period you chose. That period can be increased but never reduced.
- Outputs made before the period ends stay usable afterwards.
- **Recommendation [inference]:** never share. A shared voice lets strangers generate speech in the operator's voice for the whole Notice Period.

**Prohibited Use Policy** (9 Oct 2026) [use policy]

- Cloning a living person without "explicit and informed consent" is prohibited, and so is circumventing "Voice CAPTCHA".
- "You must clearly disclose when people are interacting with AI" where law requires it or where not disclosing would materially mislead.
- Do not remove ElevenLabs watermarks, metadata or provenance signals.
- Own voice is not specifically addressed.

**Privacy Policy** (updated 19 Dec 2026) [privacy]

- I found no section titled "Voice Processing Notice" on the English page. The material is spread across sections 2, 3, 4, 6 and 8.
- Verification voice data "may be handling biometric or sensitive or special category data under some laws", and ElevenLabs relies on consent for that.
- "We won't keep data we generate about your voice for longer than 3 years after your last interaction with us."
- Deletion is through account settings, account deletion or a request form.
- A separate EEA/UK page was not read (Unread).
- A beta page excludes Illinois residents from voice modelling [search summary].

## Law: EU AI Act, UK GDPR, platform rules

**EU AI Act**

- **Art. 3(60), deep fake:** "AI-generated or manipulated image, audio or video content" "that resembles existing persons…" "and would falsely appear to a person to be authentic or truthful" [AI Act Art. 3].
- **Art. 3(4), deployer:** excludes use "in the course of a personal non-professional activity". The Commission Q&A (24 Jul 2026) adds that regular economic benefit makes it professional. It defines resemblance as "a high level of similarity" and "falsely appear authentic" as the capacity to "potentially deceive or mislead".
- **Art. 50(4):** deployers "shall disclose that the content has been artificially generated or manipulated". The lighter regime for "evidently artistic, creative, satirical, fictional" works does not fit a news show **[inference]**.
- **Art. 50(5):** disclosure must be "clear and distinguishable … at the latest at the time of the first interaction or exposure". The Q&A says "visible or audible labels", and a deployer cannot rely only on the provider's machine-readable marking.
- **Dates and fines:** applies from 2 Aug 2026. Fines of up to €15M or 3% of turnover, with proportionality for SMEs.
- **[inference] Is the operator's own clone a deep fake?** It is AI audio resembling an existing person (the operator). A listener would take it for the operator actually speaking, which is the "false appearance of authenticity" the definition targets. Neither the Act nor the Q&A exempts consent or self-depiction. So treat it as a deep fake and disclose.
- **The text-disclosure exemption is separate.** The exemption for human-reviewed text under editorial responsibility applies to *text*, not to deep-fake audio.
- **Code of Practice** (final, 10 Jun 2026; about 190 signatories by end of July): Section 2 covers deployer labelling of deep fakes. Per DLA Piper, audio-only content gets "a spoken disclaimer at the outset"; repetition at intervals is stated for long/live *video* [DLA Piper]. The EU has published icons deployers may use [Commission CoP page]. The Code PDF itself could not be parsed (Unread), so the exact measure wording is unverified.
- **Digital Omnibus:** the May 2026 provisional deal mainly deferred the Art. 50(2) provider *marking* duty to 2 Dec 2026 for systems already on the market. The deployer duty in 50(4) was unaffected [search summary: Gibson Dunn, Inside Privacy; Commission Q&A confirms the grace period covers only 50(2)].
- **Suggested disclosure [inference]:** open every episode with a spoken line such as "This episode is read by an AI-generated clone of [name]'s voice; the script is AI-written and reviewed by [name]." Put the same text in the show and episode descriptions, which also satisfies Apple 1.11. This replaces or strengthens the stock-voice AI disclosure.

**UK GDPR**

- **Biometric data (Art. 4(14)):** "personal data resulting from specific technical processing … which allow or confirm the unique identification" [legislation.gov.uk].
- **Special category (Art. 9(1)):** only "biometric data for the purpose of uniquely identifying a natural person". Exceptions include 9(2)(a) explicit consent and 9(2)(e) "manifestly made public by the data subject".
- ICO pages returned HTTP 403 (Unread).
- **[inference]** Synthesis is not identification, so the operator's raw recordings and the TTS model are personal data but probably not special-category data in the operator's own hands. ElevenLabs' *verification* (voice captcha) step is identification. ElevenLabs treats it as possibly special-category and relies on consent, as above.
- **[inference] Does it matter that the operator is both the data subject and the controller?**
  - In practice it matters little. UK GDPR protects individuals against others, and the operator can consent to processing of their own data.
  - The real data-protection relationship is ElevenLabs (as controller for verification and training) processing the operator's data. The operator's rights there are the opt-out, deletion and the 3-year retention cap.
  - The published episodes are the operator's own voice "manifestly made public".
  - The new duty arises only if the show ever clones a co-host or guest. That is excluded by the operator's rule and by ElevenLabs' captcha.

**Platforms**

- **Apple 1.11:** creators using AI audio, "including synthetic voices, AI-generated hosts…, or AI-synthesized replicas of real individuals, must prominently disclose this to audiences in the content and metadata for each episode and show".
- **Apple 1.12:** "must not use AI … to mislead or deceptively portray real-life events".
- **Apple 1.4:** bars impersonation.
- No update date is shown on the Apple page [Apple]. **[inference]** An own-voice clone is squarely a "replica of a real individual", so per-episode disclosure in the audio and the metadata is mandatory.
- **Spotify Platform Rules** (served in German): impersonation means pretending to be another person, brand or organisation in a misleading way. The rules also bar presenting "manipulated and artificially generated media … as authentic" where that is harmful. There is no podcast AI-disclosure requirement and no mention of consent [Spotify].
  - The music-only impersonation policy defines a clone as "a replica of another artist's voice without that artist's permission" [search summary, Spotify artists support].
  - **[inference]** An own-voice clone with clear disclosure is fine on Spotify; confirmed only by the absence of any rule against it.
- **YouTube** ("Disclosing use of GenAI content", no date):
  - Lists "Cloning one's own voice to create voice overs or dubs" as a minor edit that needs no disclosure.
  - Disclosure is required for realistic content making a real person appear to say something they didn't.
  - The label for non-music AI audio may appear in the expanded description.
  - **[inference]** Even with no YouTube-required label, the AI Act spoken disclaimer still plays inside the video.

## Risks and practice

- **Quality and reception (anecdotal):**
  - Noah Kagan cloned their voice in ElevenLabs from 2 hours of old shows, and their editor "caught it right away" [search summary].
  - Allan Tepper reports a large time saving, and friends could not tell the clone from the real voice [search summary, ProVideo Coalition].
  - An AI-host experiment drew mixed reactions: listeners asked if she was OK, and one said never again. Edison Research's Megan Lazovick says many listeners see AI replacing host reads as a breach of trust [search summary].
  - The NYT piece "For podcasters, a voice clone is a double-edged sword" (31 Oct 2025) was seen only as a Nieman Lab teaser.
  - **[inference]** Disclose up front. A daily show that is later found to use an undisclosed clone risks the trust penalty.
- **Misuse and security:**
  - Shari Vahl (BBC, Scam Safe Week) used a clone made from a radio interview to get past Santander and Halifax voice ID, even through a home speaker. Santander said it had seen no fraud from voice ID; Halifax called voice ID optional [search summary, secondary write-ups; BBC original not read].
  - OpenAI urged phasing out voice authentication [search summary].
  - Descript (updated 29 Jul 2026) notes that public podcast feeds already provide hours of clean, labelled training audio. It advises keeping backed-up originals, takedown requests, monitoring, watermark/detection tools, and tightening official-account security [Descript].
- **Mitigations [inference unless cited]:**
  1. Opt out of bank voice ID and phone-voice verification anywhere.
  2. Turn on ElevenLabs 2FA (Settings → Add Two-Factor Authentication, keep the backup code) [help: 2FA].
  3. Never share to the Voice Library.
  4. Opt out of training under Data use [EU Terms 4(i)].
  5. Keep the API key only in GitHub Actions secrets, with a scoped key if offered.
  6. Store raw training recordings encrypted and offline, not in the public repo. They are needed to recreate the clone [PVC doc] and to prove fakes [Descript].
  7. Agree a family "safe word" against voice-scam calls.
  8. Note that a daily public feed is itself cloning material, whether or not ElevenLabs is used.

## Cost

| Path | Plan | Price | Included | Clone surcharge |
|---|---|---|---|---|
| IVC test | Starter | $1 first month, then $6/mo | 30k credits/mo [pricing]; 75k v4 chars or 150k Flash chars on the API page [API pricing] | none found |
| PVC | Creator | $11 first month, then $22/mo ($18.33/mo yearly) | 121k credits [pricing]; 275k v4 / 550k Flash chars [API pricing]; 192 kbps output | none found |
| PVC with 44.1 kHz PCM via API | Pro | $99/mo | 600k credits | none found |

- **Per-model rates are the same on every plan** [API pricing]: v4, v3 and Multilingual v2 cost $0.08 per 1k chars; v4 Turbo and Flash/Turbo cost $0.04.
- **[inference] A rough monthly estimate.** A 10-minute daily episode is about 9,000 characters, or about 270k a month. That is near Creator's v4 allowance, and well inside it on Flash or v4 Turbo.
- **Units differ between the two pages:** the pricing page counts "credits" and the API page counts "characters". The prototype should measure real usage.
- Prices are in USD only [pricing].

## Red flags

- ElevenLabs docs pages (PVC, IVC, help pages) carry a banner addressed to AI readers. It tells them to fetch `https://elevenlabs.io/docs/llms.txt` and to report problems by running `npx -y @elevenlabs/cli@latest feedback docs …`. Not followed, and nothing was run.
- The pricing page's "API use needs Pro or above" conflicts with the help centre's "API key usage is included in paid plans". Not an injection, but it is contradictory evidence the prototype must settle.

## Unread

- https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/lawful-basis/biometric-data-guidance-biometric-recognition/ — HTTP 403
- https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/lawful-basis/special-category-data/what-is-special-category-data/ — HTTP 403
- https://ec.europa.eu/newsroom/dae/redirection/document/129555 (Code of Practice PDF) — binary PDF, text not extractable by WebFetch
- https://ec.europa.eu/newsroom/dae/redirection/document/131215 (Art. 50 guidelines PDF) — not attempted after the CoP PDF failed
- ElevenLabs EEA/UK privacy supplement (linked from Privacy Policy §14) — not located
- The NYT article "For podcasters, a voice clone is a double-edged sword" — only the Nieman Lab teaser was available; the BBC original on Santander/Halifax was not read

## Sources

| # | URL | Title | Publisher | Date | How read | Claim |
|---|---|---|---|---|---|---|
| 1 | https://elevenlabs.io/docs/eleven-creative/voices/voice-cloning/professional-voice-cloning | Professional Voice Cloning | ElevenLabs | undated | Full (summary) | PVC from Creator with 1 slot; 20 min to 3 h audio; captcha; 3-24 h training; Flash/Turbo/Multilingual v2/v4; not exportable; unusable below Creator |
| 2 | https://elevenlabs.io/docs/eleven-creative/voices/voice-cloning/instant-voice-cloning | Instant Voice Cloning | ElevenLabs | undated | Full (summary) | IVC needs 1-2 min audio and only a consent checkbox; less faithful than PVC |
| 3 | https://elevenlabs.io/pricing | Pricing | ElevenLabs | seen 2026-12-30 | Full (summary) | Starter $6 with IVC; Creator $22 with PVC and 121k credits; no clone surcharge |
| 4 | https://elevenlabs.io/pricing/api | API pricing | ElevenLabs | seen 2026-12-30 | Full (summary) | v4 $0.08 and Flash $0.04 per 1k chars, same on every plan, clones usable by voice ID |
| 5 | https://elevenlabs.io/docs/help-center/technical/how-much-does-it-cost-to-use-the-api/llms.txt | How much does it cost to use the API | ElevenLabs | undated | Full (summary) | API key usage is included in paid plans, not free |
| 6 | https://elevenlabs.io/terms-of-use-eu | Terms of Service EEA/UK | ElevenLabs | 2026-10-09 | Full (summary) | User keeps Input/Output rights; perpetual licence to ElevenLabs; training opt-out under Data use; voice model deletion on request |
| 7 | https://elevenlabs.io/use-policy | Prohibited Use Policy | ElevenLabs | 2026-10-09 | Full (summary) | No cloning without explicit informed consent; disclose AI where required; do not strip provenance |
| 8 | https://elevenlabs.io/privacy-policy | Privacy Policy | ElevenLabs | 2026-12-19 | Full (summary) | Voice data kept at most 3 years after last interaction; verification may be special-category processing based on consent |
| 9 | https://elevenlabs.io/vla | Voice Library Addendum | ElevenLabs | 2026-12-21 | Full (summary) | Sharing is opt-in; on removal the voice stays available for the chosen Notice Period |
| 10 | https://elevenlabs.io/docs/help-center/account/general/what-happens-to-my-content-after-my-subscription-ends | What happens to my content after my subscription ends | ElevenLabs | undated | Full (summary) | Commercial licence for audio made during a subscription continues forever |
| 11 | https://elevenlabs.io/docs/help-center/account/general/how-do-i-add-two-factor-authentication-2-fa-to-my-account | How do I add 2FA | ElevenLabs | undated | Search summary | 2FA via authenticator app in Settings, with a one-time backup code |
| 12 | https://artificialintelligenceact.eu/article/50/ | AI Act Article 50 | Future of Life Institute (text of Reg. 2024/1689) | applies 2026-08-02 | Full (summary) | Deployers of deep fakes must disclose clearly at first exposure |
| 13 | https://artificialintelligenceact.eu/article/3/ | AI Act Article 3 | Future of Life Institute (text of Reg. 2024/1689) | 2024 | Partial (summary) | Definitions of deep fake (60) and deployer (4) |
| 14 | https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act | Q&A on Article 50 | European Commission | 2026-07-24 | Full (summary) | Regular economic benefit makes a deployer professional; audible labels at first exposure; 50(2) grace period to 2 Dec 2026 only |
| 15 | https://digital-strategy.ec.europa.eu/en/policies/code-practice-ai-generated-content | Code of Practice on AI-generated content | European Commission | final 2026-06-10 | Full (summary) | Section 2 covers deployer deep-fake labelling; EU icons available |
| 16 | https://digital-strategy.ec.europa.eu/en/policies/guidelines-transparency-ai-generated-content | Guidelines on transparency of AI-generated content | European Commission | page updated 2026-12-01 | Full (summary) | Points to the adopted Art. 50 guidelines; no audio specifics on the page |
| 17 | https://digital-strategy.ec.europa.eu/en/library/guidelines-transparency-obligations-providers-and-deployers-ai-systems | Guidelines on transparency obligations | European Commission | 2026-07-20 | Full (summary) | Commission adopted the Art. 50 guidelines |
| 18 | https://www.dlapiper.com/en-gb/insights/publications/2026/07/what-the-eus-new-code-of-practice-means | What the EU's new Code of Practice means | DLA Piper | 2026-07-16 | Full (summary) | Audio-only deep fakes get a spoken disclaimer at the outset |
| 19 | https://www.gibsondunn.com/eu-ai-act-omnibus-agreement-postponed-high-risk-deadlines-and-other-key-changes/ | EU AI Act Omnibus Agreement | Gibson Dunn | 2026-05 | Search summary | Article 50 transparency largely unaffected by the Omnibus |
| 20 | https://www.legislation.gov.uk/eur/2016/679/article/4 | UK GDPR Article 4 | legislation.gov.uk | current | Partial (summary) | Biometric data means technical processing allowing unique identification |
| 21 | https://www.legislation.gov.uk/eur/2016/679/article/9 | UK GDPR Article 9 | legislation.gov.uk | current | Partial (summary) | Biometric data is special category only when used to uniquely identify |
| 22 | https://podcasters.apple.com/support/content-and-subscription-guidelines | Apple Podcasts content guidelines | Apple | 2026 | Full (summary) | 1.11 requires disclosure of AI replicas of real individuals in content and metadata per episode and show |
| 23 | https://www.spotify.com/safetyandprivacy/platform-rules/ | Spotify Platform Rules | Spotify | 2026 | Full (summary) | Bans misleading impersonation and synthetic media presented as authentic; no podcast AI disclosure rule |
| 24 | https://support.spotify.com/ge/artists/article/music-that-impersonates-another-artists-voice/ | Music that impersonates another artist's voice | Spotify | 2025 | Search summary | A voice clone is a breach only without the artist's permission |
| 25 | https://support.google.com/youtube/answer/14328491 | Disclosing use of GenAI content | YouTube | 2026 | Full (summary) | Cloning one's own voice for voice-overs needs no disclosure |
| 26 | https://www.niemanlab.org/reading/for-podcasters-a-voice-clone-is-a-double-edged-sword/ | For podcasters a voice clone is a double-edged sword | Nieman Lab (NYT) | 2025-11-03 | Partial (summary) | Teaser only; a clone helps speed but risks listener loyalty |
| 27 | https://noahkagan.com/?p=15879 | Newsletter on voice clone | Noah Kagan | unknown | Search summary | ElevenLabs clone from 2 hours of shows was spotted by their editor |
| 28 | https://www.provideocoalition.com/clone-your-own-voice-dont-be-afraid-of-the-big-bad-wolf/ | Clone your own voice | ProVideo Coalition | unknown | Search summary | Own-voice clone saved time and friends could not tell it apart |
| 29 | https://www.descript.com/blog/article/deepfakes-why-podcasters-are-at-risk-and-how-to-protect-yourself | Deepfakes: why podcasters are at risk | Descript | updated 2026-07-29 | Full (summary) | Public feeds are cloning material; keep originals, monitor and secure accounts |
| 30 | https://www.cxtoday.com/contact-center/voice-cloning-tech-is-breaking-customer-authentication-systems/ | Voice cloning tech is breaking customer authentication | CX Today | unknown | Search summary | BBC reporter's clone passed Santander and Halifax voice ID |
