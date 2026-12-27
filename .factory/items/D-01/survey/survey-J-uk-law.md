# Survey J: UK (and extraterritorial EU) law for a UK-run, AI-assisted daily AI-news podcast

Research date: 2026-12-27. This is research, not legal advice. Every claim cites a page I fetched. My own reasoning is marked **[inference]**.

**How quotes were obtained:** pages were read through a fetch tool that summarises and caps each verbatim quote at about 125 characters. Long provisions are therefore quoted in consecutive fragments, or summarised. Check every quote against the official text before relying on it.

---

## Summary

- **Data protection (UK GDPR/DPA 2018).** Naming researchers and executives in news is processing of personal data. For "day-to-day journalism" the ICO says legitimate interests "is likely to be the most appropriate basis". The DPA 2018 Sch 2 Part 5 para 26 "special purposes" exemption is not limited to media organisations: the ICO says journalism "is not limited to professional journalists and media organisations". It turns on two things: (1) a *reasonable belief* that publication is in the public interest, and (2) a reasonable belief that complying with a given provision is incompatible with journalism. In forming that belief the controller must have regard to the listed codes (Editors' Code, Ofcom Broadcasting Code, BBC Editorial Guidelines). A documented, human, daily editorial review is exactly what the ICO suggests ("a clear policy or process explaining who can make the decision and how" plus a record). **[inference]** The operator, as the human controller, can plausibly rely on it. The AI tooling does not change who the controller is. The ICO's journalism code (in force 22 Feb 2024) is "under review" because of the Data (Use and Access) Act 2025 (DUAA).
- **DUAA 2025.** All provisions were in force by 19 June 2026. The change that bites on an individual controller is the new duty to have a **data-protection complaints procedure** (acknowledge within 30 days), in force from 19 June 2026. Para 26 itself received only consequential amendments to cross-references, and Art 17(3)(a) (the freedom-of-expression exception to erasure) is unchanged.
- **Defamation (England and Wales).** The claimant must show serious harm (s.1). The defences are truth (s.2), honest opinion (s.3) and public interest (s.4), where the defendant must have "reasonably believed that publishing the statement complained of was in the public interest". Courts look at "all the circumstances" with "latitude for editorial judgement", and the Reynolds factors stay relevant (Economou CA). The s.5 website-operator defence **does not help**: it covers statements posted by *others*. The limitation period is **1 year** (Limitation Act 1980 s.4A), with a single publication rule (s.8) that matters for an indefinite archive. Scotland has its own 2021 Act, also with a 1-year limit and a single publication rule. **No UK judgment on AI-generated defamation was found.** The UK Jurisdiction Taskforce (July 2026) treats AI as "another source of words that the user adopts". The operator who reviews and publishes is the publisher.
- **Copyright (CDPA 1988).** s.30(2) fair dealing for reporting current events covers any work "other than a photograph" and needs a "sufficient acknowledgement". s.29A TDM is only for "research for a non-commercial purpose". The government's 18 March 2026 s.136 DUAA report dropped the TDM-with-opt-out plan and announced **no legislation**. **[inference]** Retelling facts in fresh words is low risk. Reading out TLDR's own blurbs, or long extracts from articles, copies their expression and may act as a market substitute.
- **AI labelling (UK).** No UK statute requires labelling AI-generated content (Reed Smith, Feb 2026, citing the Commons Library). **[inference]** The Online Safety Act is unlikely to apply to a publisher's own content: comments on "provider content" fall under the Sch 1 para 4 exemption. Ofcom's on-demand regime (CA 2003 Part 4A) applies to "programmes … which consist of moving or still images or of legible text", so it likely does not apply to audio-only podcasts. The YouTube version needs checking. There was **no AI bill** in the May 2026 King's Speech.
- **EU AI Act.** Art 2(1)(c) applies to third-country "providers and deployers … where the output produced by the AI system is used in the Union". On a literal reading a UK deployer whose podcast is heard in the EU is in scope. Art 50 has applied since **2 Aug 2026**. Art 50(4) (disclosing AI-generated public-interest text) does **not** apply where "the AI-generated content has undergone a process of human review or editorial control" *and* a person "holds editorial responsibility". The operator's set-up fits that wording. A synthetic, non-cloned voice is probably not a "deep fake" (defined as content "that resembles existing persons"). Authorised representatives (Art 22, Art 54) are needed only by *providers* of high-risk systems or GPAI models, not by deployers.
- **EU GDPR.** Art 3(2) needs "offering of goods or services … to such data subjects in the Union" or "monitoring of their behaviour". The people named in stories are not being offered anything. EDPB-derived commentary says processing data about someone in the EU "alone is not sufficient" and targeting must be present. **[inference]** Plain publishing probably falls outside EU GDPR. Listener analytics, cookies or an EU-targeted website could change that, and an Art 27 representative would then be needed unless the "occasional" exception applies.

---

## Q1. UK GDPR and DPA 2018

### Lawful basis
- ICO journalism code, "Use personal information lawfully": "In most day-to-day journalism, the legitimate interests lawful basis is likely to be the most appropriate basis." Consent is "often impractical". [S6]
- Special category data needs a separate condition. The relevant ones are explicit consent, information "manifestly made public", and substantial public interest. Criminal offence data needs a Sch 1 DPA condition, including "journalism relating to unlawful acts and dishonesty". [S6]
- DPA 2018 Sch 1 para 13 (journalism etc. in connection with unlawful acts and dishonesty). The conditions include: "(c) it is necessary for reasons of substantial public interest", "(d) it is carried out with a view to the publication of the personal data by any person", and "(e) the controller reasonably believes that publication of the personal data would be in the public interest". Under para 13(3) it applies "even if … the controller does not have an appropriate policy document in place". [S7]
- **[inference]** The typical story (a researcher publishes a paper, an executive announces a model) involves no special category or criminal data. Allegations such as fraud, harassment or lawsuits trigger the criminal-offence-data analysis and the higher defamation risk. Flag them for extra review.

### The special purposes exemption: DPA 2018 Sch 2 Part 5 para 26 [S1]
- (1) "The special purposes" means journalism and academic, artistic and literary purposes.
- (2) Sub-para (3) applies where processing is carried out with a view to publication and the controller reasonably believes publication would be in the public interest.
- (3) The listed UK GDPR provisions "do not apply to the extent that the controller reasonably believes" that applying them would be incompatible with the special purposes.
- (4) In deciding public interest, the controller must take into account the special importance of the public interest in freedom of expression and information.
- (5)–(6) In forming the reasonable belief, the controller must have regard to any relevant listed code: **BBC Editorial Guidelines, Ofcom Broadcasting Code, Editors' Code of Practice**.
- (9) The listed provisions cover most of the UK GDPR principles, lawfulness, consent, special category data, data subject rights and so on. Annotations: consequential DUAA amendments to cross-references (S.I. 2026/82 from 5.2.2026; S.I. 2026/386 and S.I. 2026/1015 from 30.9.2026). No substantive change to para 26 is shown. [S1]

### ICO Data Protection and Journalism Code of Practice
- Statutory code under the DPA 2018. Issued 1 Feb 2024 under s.125 and in force **22 Feb 2024**. Applies to "anyone using personal information for journalism". A banner says that because of DUAA "this guidance is under review and may be subject to change". [S3][S4]
- Who can rely on it: journalism "is not limited to professional journalists and media organisations". Members of the public may do journalism, typically online (citizen journalism). [S5]
- Reasonable belief: you must form, and be able to demonstrate, a reasonable belief that (a) publication is in the public interest and (b) compliance would be incompatible with the journalistic purpose. The test has a subjective and an objective element, and different reasonable views can both be valid. [S5]
- Documentation: the ICO suggests "a clear policy or process explaining who can make the decision and how" and a record of decisions, scaled to risk. Case law says a formal record is not mandatory, but having no record makes the belief hard to demonstrate. [S5]
- The exemption must be applied provision by provision ("avoid a blanket approach"). It does not cover rights about automated decision-making. [S9]
- Accuracy: the code requires information that is "correct or not misleading as to any matter of fact". The more potential harm, the more checking. Archive material stays accurate if clearly labelled as archive. Keep records of sources and research. "Take particular care with online material." [S8]
- **The ICO pages read do not mention AI.** [S5][S8]
- **[inference]** The operator's pipeline maps well onto the code: a fixed trusted-source list, a second-model fact-check, and named-human review with a daily log of decisions. Keep (a) the source list per episode, (b) the fact-check output, and (c) a short note of public-interest reasoning for any story naming someone in a negative light. The AI is a tool. The individual operator is the controller and the person whose "reasonable belief" counts.

### DUAA 2025 changes relevant here
- All outstanding DUAA provisions were in force by 19 June 2026 (ICO news item, per search result) [S10]. From 19 June 2026 every controller must provide a way for data subjects to complain directly, acknowledge within 30 days and respond "without undue delay" (CMS; ICO news, per search results) [S10]. **[inference]** The operator needs a published contact or complaints route in the show notes or website.
- Art 17(3)(a) UK GDPR (erasure does not apply where processing is necessary "for exercising the right of freedom of expression and information;") is **not amended**. DUAA amended Art 17(3)(d) to refer to Art 84B (commenced 5.2.2026). [S2]

### Rectification and erasure against published episodes and archives [S9]
- Erasure does not apply where it is "necessary for you to use the information to exercise the right to freedom of expression and information" (code para 12.17). Factors: contribution to public debate, how well known the person is, their prior conduct, and how the information was obtained and verified.
- There is a "strong general public interest in preserving news archives".
- Rectification: archived information does not become inaccurate because of later facts. If it was inaccurate *when published*, correct or complete it. Clearly expressed opinions are unlikely to need correction.
- If refusing a request without relying on the exemption, give reasons and tell the requester they can complain to the ICO or a court.
- **[inference]** Practical design: make episodes, transcripts and show notes correctable. Add a corrections line to show notes and transcript, and re-render the audio for material errors. Keep a corrections log.

---

## Q2. Defamation

### England and Wales: Defamation Act 2013
- **s.1 serious harm:** "A statement is not defamatory unless its publication has caused or is likely to cause serious harm" "to the reputation of the claimant." For bodies trading for profit, harm is not serious "unless it has caused or is likely to cause the body serious financial loss." [S11]
- **s.2 truth:** a defence if "the imputation conveyed by the statement" "complained of is substantially true". s.2(3) adds that the defence does not fail if the imputations not shown to be true "do not seriously harm the claimant's reputation" given those that are. [S12]
- **s.3 honest opinion:** "The first condition is that the statement complained of was a statement of opinion". Second, the statement "indicated, whether in general or specific terms, the basis of the opinion". Third, "an honest person could have held the opinion on the basis of" a fact existing at the time or a privileged statement. [S13]
- **s.4 public interest:** "It is a defence to an action for defamation for the defendant to show that—" "(a) the statement complained of was, or formed part of, a statement on a matter of public interest" and "(b) the defendant reasonably believed that publishing the statement complained of was in the public interest." Under s.4(2) "the court must have regard to all the circumstances of the case." Under s.4(4) the court must allow an appropriate degree of latitude for editorial judgement. Under s.4(3), for an accurate and impartial account of a dispute, failure to verify is disregarded. Under s.4(6) Reynolds is abolished. [S14]
- **What "reasonably believed" needs.** In *Economou v de Freitas* [2018] EWCA Civ 2591 (Inforrm case note) the court keeps close regard to the Reynolds factors (verification, seeking comment, and so on) as a flexible guide, not a checklist. A defendant's role is relevant. The court rejected both "contributor immunity" and shifting responsibility for checks onto others. Non-journalists can use the defence but must still act reasonably. [S15] *Serafin v Malkiewicz* [2020] UKSC 23 endorsed the Economou approach (search-result summary only; the judgment was not readable, see Unread). **[inference]** A documented, consistent editorial review process is the best evidence of reasonable belief. That means trusted sources, an independent fact-check, human sign-off and a right of reply for serious allegations. A fact-check by another LLM is helpful but is not "verification" in the Reynolds sense if both models rely on the same source.
- **s.5 operators of websites:** the defence is to "show that it was not the operator who posted the statement on the website." **[inference]** It does not help a publisher of its own AI-assisted script. It would only cover third-party comments on the site. [S16]
- **s.8 single publication rule:** for limitation purposes, a claim over a republication "is to be treated as having accrued on the date of the first publication". This does not apply where the "manner of that publication is materially different". Relevant factors include "the level of prominence" and "the extent of the subsequent publication". The court keeps its s.32A discretion to disapply the time limit. [S17]
- **Limitation:** Limitation Act 1980 s.4A: "no such action shall be brought after the expiration of one year from the date on which the cause of action accrued." [S18] **[inference]** An indefinitely archived episode is covered by s.8 if unchanged. Re-promoting old episodes (for example "best of" compilations) could be a "materially different" manner.
- **s.10:** the court has no jurisdiction against someone "who was not the author, editor or publisher" unless suing them "is not reasonably practicable". [S19] **s.13:** after judgment the court may order a website operator to remove the statement, or a non-author/editor/publisher to stop distributing it. [S20] **[inference]** Spotify, YouTube and Apple are secondary. The operator is the primary target.

### Scotland: Defamation and Malicious Publication (Scotland) Act 2021
- s.1(2)(b): actionable only if "the publication of the statement has caused (or is likely to cause) serious harm to the reputation of B". Contents list includes s.5 truth, s.6 "Defence of publication on a matter of public interest", s.7 honest opinion, and s.3 restriction on proceedings against secondary publishers. [S21][S22]
- s.32 amends s.18A of the Prescription and Limitation (Scotland) Act 1973. The period changes from 3 years to **one year**, with a single publication rule (s.18A(1A)) and a "materially different" exception. In force 8 Aug 2022. [S23]

### AI-generated defamation: UK position 2023–2026
- **No UK judgment found.** Inforrm/UK Human Rights Blog (Nov 2025): "no UK court has yet issued a judgment" on AI-generated defamation. A group action by a Belfast lawyer was only "reportedly" being prepared. [S24]
- UK Jurisdiction Taskforce, *Legal Statement on Liability for AI Harms* (July 2026; CMS note, 21 Sept 2026). A publisher is someone who "participated or authorised its publication". Manual review before publication makes an actor more likely to be a publisher. The AI tool is "another source of words that the user adopts as the author, editor or publisher". Where a user incorporates AI output into their own writing there are "no special difficulties" with the user's liability. [S25]
- **[inference]** Legally, the operator is the publisher of every episode, exactly as if they had written the script themselves. "The AI said it" is no defence. Labelling content as AI-generated may affect meaning at the margins, but should not be relied on.

---

## Q3. Copyright (UK)

- **s.30(2) CDPA:** "Fair dealing with a work (other than a photograph) for the purpose of reporting current events" does not infringe, provided "it is accompanied by a sufficient acknowledgement". Under s.30(3), "No acknowledgement is required in connection with the reporting of current events" "by means of a sound recording, film or broadcast where this would be impossible for reasons of practicality or otherwise." [S26]
- **s.178 sufficient acknowledgement:** "an acknowledgement identifying the work in question by its title or other description" "and identifying the author unless—" the work was published anonymously, and so on. [S27] **[inference]** For a podcast, naming the publication and article (and author where named) in the audio and/or the show notes is practical, so the s.30(3) dispensation is unlikely to apply. Do it every time.
- **Photograph exclusion:** news reporting fair dealing is "allowed for any type of copyright work other than a photograph". [S28] **[inference]** This is relevant to YouTube thumbnails or video frames and to show-notes images. Do not reuse article photos.
- **Fairness factors (IPO guidance, last updated 4 Jan 2021):** "no statutory definition of fair dealing - it will always be a matter of fact, degree and impression". The test asks "how would a fair-minded and honest person have dealt with the work?" Market impact: if a use "acts as a substitute for it, causing the owner to lose revenue, then it is not likely to be fair". On amount: "Usually only part of a work may be used." [S28]
- **s.29A TDM:** copies by "a person who has lawful access to the work" for "computational analysis … for the sole purpose of research for a non-commercial purpose". Under s.29A(5) contract terms restricting this are "unenforceable". [S29] **[inference]** A podcast that may carry ads is not "non-commercial research", so s.29A should not be relied on. Feeding a newsletter you lawfully receive into an LLM to draft an original script is better analysed under ordinary infringement (is a substantial part of the *expression* reproduced in the output?) plus s.30.
- **Facts vs expression; headlines.** In *NLA v Meltwater* [2011] EWCA Civ 890, headlines "may be literary works", and extracts may be a substantial part. On appeal "there may be some cases in which neither the headline nor the 'scrapings' constitute a copyright work". [S30] **[inference]** Copyright protects expression, not facts. Summarise in original wording and avoid reading TLDR blurbs or headlines verbatim. TLDR's own summaries are copyright expression, so treat them as tip-offs and write from the linked primary article.
- **Government policy and legislation.** Report on Copyright and AI under DUAA 2025 s.136, published **18 March 2026** with the s.135 impact assessment: "a broad copyright exception with opt-out is no longer the government's preferred way forward". "We will not introduce reforms to copyright law until we are confident…". Next steps: gather further evidence and consider "other potential policy approaches". Section E (output transparency) notes the UK does not currently regulate labelling and proposes working with industry on best practice for labelling AI-generated content. It also says an exception not extending to general-purpose uses is "unlikely to extend to summaries of online content, including news and similar content". [S31] Search results show a s.137 progress statement in Dec 2025 [S32, not fully read]. **No 2026 copyright/TDM legislation was found.**

---

## Q4. UK rules on labelling AI-generated content

- **No statutory duty.** Reed Smith (23 Feb 2026, citing the House of Commons Library briefing of 20 Jan 2026): "There is currently no UK legislation specifically requiring AI-generated content to be labelled." The briefing "does not create binding UK obligations". [S33] The government's March 2026 copyright report confirms the UK does not currently regulate labelling. [S31]
- **Online Safety Act 2023.** A "user-to-user service" is "an internet service by means of which content" "content that is generated directly on the service by a user of the service" may be encountered by other users (s.3(1)). A "search service" is one that "is, or includes, a search engine" (s.3(4)). [S34] Sch 1 para 4 exempts services where users can only post "comments or reviews relating to provider content" and react. "Provider content" includes material published by automated tools. [S35] **[inference]** The operator's own episodes, transcripts and show notes are provider content and outside the OSA. A site with only comments on episodes is exempt. Spotify and YouTube carry the OSA duties for their platforms.
- **Ofcom on-demand regime (CA 2003 Part 4A, as amended by the Media Act 2024).** s.368A(1): "its principal purpose is the provision of programmes", "access to it is on-demand;" "there is a person who has editorial responsibility for it;" plus UK head office and editorial decisions. [S36] s.368ZA ("Audiovisual programmes"): the Part applies to "programmes with or without sounds which consist of moving or still images" or "legible text". [S37] **[inference]** An audio-only RSS podcast is not an ODPS. A YouTube upload with a still image or waveform is a grey area, needing a lawyer or Ofcom's ODPS guidance (Ofcom pages returned 403). The Media Act's radio provisions concern designated "radio selection services" (voice assistants), not podcasters (search results only [S38]).
- **Ofcom AI guidance.** The 2023 "Note to Broadcasters: Synthetic media" says the existing Broadcasting Code rules protect audiences. It applies to licensees and was not fetched (search result only). Ofcom's 2026/27 strategic approach to AI and its June 2026 media-literacy recommendations exist but returned 403 [unread].
- **UK AI regulation approach, late 2026.** There was no AI bill in the 13 May 2026 King's Speech. A September 2026 analysis says a comprehensive AI bill is not expected before late 2027 (search-result summaries of IAPP, SCL and Lewis Silkin; not fetched individually) [S39]. **[inference]** UK labelling is currently voluntary. The editors' codes the operator must "have regard to" under para 26 (Editors' Code, Ofcom Code) stress accuracy and not misleading audiences, which supports a voluntary AI disclosure.

---

## Q5. Extraterritorial EU law for a UK operator

### EU AI Act
- **Art 2(1)(c)** (Commission AI Act Service Desk, consolidated text as at 27 July 2026, not marked amended): "providers and deployers of AI systems that have their place of establishment or are located in a third country," "where the output produced by the AI system is used in the Union;" [S40]
- **Art 2(10):** "This Regulation does not apply to obligations of deployers who are natural persons" "using AI systems in the course of a purely personal non-professional activity." [S40] **[inference]** A public podcast distributed on Spotify, YouTube and Apple, with possible ads, is unlikely to count as purely personal.
- Commentary: White & Case reads 2(1)(c) as having no intent requirement on a literal reading, but argues a narrowing interpretation could be made. Recital 22 speaks of output "intended to be used in the Union" (search-result summary [S41]). William Fry calls it "output-based jurisdiction" (2024). [S42]
- **Definitions (Art 3):** a deployer is "a natural or legal person … using an AI system under its authority". A deep fake is "AI-generated or manipulated image, audio or video content that resembles existing persons" (continuing: objects, places, events, and falsely appearing authentic). [S43] **[inference]** A generic open-source TTS voice that does not imitate a real person is not a deep fake. A cloned real voice would be.
- **Art 50 (applies from 2 Aug 2026)** [S44]:
  - 50(2) is a *provider* duty: outputs must be "marked in a machine-readable format and detectable as artificially generated or manipulated". It does not apply to "an assistive function for standard editing". **[inference]** This falls on Anthropic, the TTS model's provider and so on, not on the podcaster as deployer. Self-hosting an open-source TTS model and building it into your own published product raises a question about whether the operator becomes a "provider" (lawyer item).
  - 50(4) is a *deployer* duty: disclose AI-generated text published to inform the public on matters of public interest. It does not apply where "the AI-generated content has undergone a process of human review or editorial control" and "where a natural or legal person holds editorial responsibility for the publication of the content". [S44] **[inference]** The operator's daily human review plus named editorial responsibility appears to satisfy the exception for the *script text*. Whether TTS audio of that text counts as "text" or as audio content (deep-fake limb) is open. Voluntary disclosure removes the question.
  - Digital Omnibus (Reg (EU) 2026/1744, in force 27 July 2026): a transitional period to **2 Dec 2026** for 50(2) marking by providers of systems placed on the market before 2 Aug 2026. 50(1), (3) and (4) were not delayed (search-result summaries [S45]; Commission page [S46]).
  - Commission Guidelines on Art 50 transparency obligations: published 20 July 2026, updated 5 Nov 2026 [S47]. Code of Practice on Transparency of AI-Generated Content: 10 June 2026, voluntary, covering 50(2) and (4) (search result [S45]). The guidelines PDF was downloaded but **could not be read** (binary). The landing pages do not address territorial scope or the 50(4) exception. [S46][S47][S48]
- **Authorised representatives.** Art 22 applies to providers of *high-risk* systems established in third countries. Art 54 applies to providers of *GPAI models*. Both are provider duties, and none is placed on deployers (William Fry [S42]). **[inference]** The operator does not need an AI Act authorised representative.

### EU GDPR
- **Art 3(2):** applies where processing relates to "(a) the offering of goods or services, irrespective of whether a payment of the data subject is required," "to such data subjects in the Union; or" "(b) the monitoring of their behaviour as far as their behaviour takes place within the Union." [S49]
- EDPB Guidelines 3/2018 v2.0 (via search-result commentary; the official PDF returned 404): "The processing of personal data of an individual in the EU alone is not sufficient… The element of 'targeting'… must always be present." Factors include naming EU member states and using EU languages or currencies. Not all online collection counts as monitoring. [S50]
- **Art 27(1):** "Where Article 3(2) applies, the controller or the processor shall designate in writing a representative in the Union." Exception 27(2)(a): processing "which is occasional, does not include, on a large scale," special category data and is unlikely to result in risk. [S51]
- **Art 85:** "Member States shall by law reconcile the right to the protection of personal data" with freedom of expression, including journalism. Member State law may provide exemptions. [S52]
- **[inference]** Named researchers in the EU are not "data subjects to whom services are offered". The listeners are, but the operator processes little or no listener data if hosting and analytics sit with the platforms. Plain publishing therefore probably falls outside EU GDPR, and no Art 27 representative is needed. Risks that change this: an own website with tracking or analytics, an email list, or EU-targeted marketing. If EU GDPR did apply, the journalism derogations would come from the Art 85 law of each Member State, which is fragmented.

---

## Needs a lawyer

1. Whether an individual's AI-assisted podcast meets para 26 "journalism" and "reasonable belief" in practice, and what minimum written editorial policy and decision record to keep (UK media/data lawyer).
2. A defamation review protocol: which story types (allegations of wrongdoing, litigation, misconduct, layoffs attributed to individuals) need a right of reply or pre-publication legal check. Whether a second-LLM fact-check counts towards s.4 "reasonable belief". Scotland exposure.
3. Copyright: whether summarising the TLDR newsletter daily (a curated compilation) could be a "substantial part" or unfair dealing as a market substitute. Using TLDR's headlines and blurbs. Newsletter terms of service and their interaction with s.29A(5) and s.30.
4. Whether the YouTube version (still image plus audio) is an ODPS needing Ofcom notification.
5. EU AI Act: whether the operator becomes a "provider" by integrating a self-hosted open-source TTS model and publishing outputs (50(2) marking duty). Whether TTS audio of human-reviewed text falls under the 50(4) text exception. Whether Art 2(1)(c) reaches a UK podcast with incidental EU listeners. Read the Commission guidelines PDF (20 July 2026).
6. EU GDPR Art 3(2) and Art 27 once a website, analytics, newsletter or ads are added.
7. Ads later: the CAP Code/ASA and consumer-protection labelling of sponsored content (not researched here).
8. Watermarking text with a "Claude watermark": the operator raised it. Not researched here, and there is no UK legal duty (see Q4).
9. Insurance: media liability or E&O cover for an individual publisher.

---

## Sources (read)

| # | URL | Title | Publisher | Date | Read | Claim |
|---|---|---|---|---|---|---|
| S1 | https://www.legislation.gov.uk/ukpga/2018/12/schedule/2/part/5 | DPA 2018 Sch 2 Pt 5 | legislation.gov.uk | current to 2026 | full (summarised, short quotes) | Para 26 text and codes, DUAA consequential amendments |
| S2 | https://www.legislation.gov.uk/eur/2016/679/article/17 | UK GDPR Art 17 | legislation.gov.uk | current | full | 17(3)(a) unchanged by DUAA |
| S3 | https://cy.ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/data-protection-and-journalism-code-of-practice/journalism-code/ | Journalism code (index) | ICO | in force 22 Feb 2024 | full | Status and dates, under DUAA review |
| S4 | https://cy.ico.org.uk/.../journalism-code/about-this-code/ | About this code | ICO | — | full | Statutory code, applies to anyone doing journalism |
| S5 | https://cy.ico.org.uk/.../journalism-code/apply-the-journalism-exemption | Apply the journalism exemption | ICO | — | full | Citizen journalism included, reasonable belief, records |
| S6 | https://cy.ico.org.uk/.../journalism-code/use-personal-information-lawfully/ | Use personal information lawfully | ICO | — | full | Legitimate interests, SCD/criminal data conditions |
| S7 | https://www.legislation.gov.uk/ukpga/2018/12/schedule/1/part/2/crossheading/journalism-etc-in-connection-with-unlawful-acts-and-dishonesty-etc | DPA Sch 1 para 13 | legislation.gov.uk | current | full | Journalism condition for SCD/criminal data |
| S8 | https://cy.ico.org.uk/.../journalism-code/use-accurate-personal-information/ | Use accurate personal information | ICO | — | full | Accuracy, sources, online material |
| S9 | https://cy.ico.org.uk/.../journalism-code/help-people-to-use-their-rights/ | Help people to use their rights | ICO | — | full | Erasure, archives, rectification |
| S10 | (search results) https://cms.law/en/gbr/legal-updates/data-use-and-access-act-2025-new-statutory-rules-on-handling-data-protection-complaints-from-19th-june-2026 ; https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/2026/06/new-data-protection-complaints-law-now-in-force/ | DUAA complaints duty | CMS / ICO | June 2026 | search snippets only | Complaints procedure from 19 June 2026 |
| S11 | https://www.legislation.gov.uk/ukpga/2013/26/section/1 | Defamation Act 2013 s.1 | legislation.gov.uk | — | full | Serious harm |
| S12 | https://www.legislation.gov.uk/ukpga/2013/26/section/2 | s.2 | legislation.gov.uk | — | full | Truth |
| S13 | https://www.legislation.gov.uk/ukpga/2013/26/section/3 | s.3 | legislation.gov.uk | — | full | Honest opinion |
| S14 | https://www.legislation.gov.uk/ukpga/2013/26/section/4 | s.4 | legislation.gov.uk | — | full | Public interest |
| S15 | https://inforrm.org/2018/12/05/case-law-economou-v-de-freitas-court-of-appeal-guidance-on-public-interest-defence-dominic-garner/ | Economou CA case note | Inforrm | 5 Dec 2018 | full | Reynolds factors relevant, role-sensitive |
| S16 | https://www.legislation.gov.uk/ukpga/2013/26/section/5 | s.5 | legislation.gov.uk | — | full | Covers others' posts only |
| S17 | https://www.legislation.gov.uk/ukpga/2013/26/section/8 | s.8 | legislation.gov.uk | — | full | Single publication rule |
| S18 | https://www.legislation.gov.uk/ukpga/1980/58/section/4A | Limitation Act 1980 s.4A | legislation.gov.uk | — | full | 1-year limit |
| S19 | https://www.legislation.gov.uk/ukpga/2013/26/section/10 | s.10 | legislation.gov.uk | — | full | Secondary parties |
| S20 | https://www.legislation.gov.uk/ukpga/2013/26/section/13 | s.13 | legislation.gov.uk | — | full | Removal orders |
| S21 | https://www.legislation.gov.uk/asp/2021/10/contents | Defamation (Scotland) Act 2021 contents | legislation.gov.uk | — | full | Structure |
| S22 | https://www.legislation.gov.uk/asp/2021/10/section/1 | s.1 | legislation.gov.uk | — | full | Serious harm (Scotland) |
| S23 | https://www.legislation.gov.uk/asp/2021/10/section/32 | s.32 | legislation.gov.uk | — | full | 1 year, single publication |
| S24 | https://inforrm.org/2025/11/21/ai-liability-in-defamation-part-2-the-uk-rosalind-english/ | AI liability in defamation pt 2 | Inforrm | 21 Nov 2025 | full | No UK judgment yet |
| S25 | https://cms.law/en/gbr/legal-updates/ukjt-comments-on-ai-and-defamation | UKJT comments on AI and defamation | CMS | 21 Sep 2026 | full | Adopting AI output means you are the publisher |
| S26 | https://www.legislation.gov.uk/ukpga/1988/48/section/30 | CDPA s.30 | legislation.gov.uk | — | full | News reporting fair dealing |
| S27 | https://www.legislation.gov.uk/ukpga/1988/48/section/178 | CDPA s.178 | legislation.gov.uk | — | partial | Sufficient acknowledgement |
| S28 | https://www.gov.uk/guidance/exceptions-to-copyright | Exceptions to copyright | IPO/gov.uk | 4 Jan 2021 | full | Fairness factors, photo exclusion |
| S29 | https://www.legislation.gov.uk/ukpga/1988/48/section/29A | CDPA s.29A | legislation.gov.uk | — | full | Non-commercial TDM only |
| S30 | https://www.scl.org/2175-nla-v-meltwater-court-of-appeal-judgment-handed-down/ | NLA v Meltwater CA | SCL | 2011 | full | Headlines and extracts can be protected |
| S31 | https://www.gov.uk/government/publications/report-and-impact-assessment-on-copyright-and-artificial-intelligence/report-on-copyright-and-artificial-intelligence | Report on Copyright and AI | DSIT/IPO | 18 Mar 2026 | chars 0–200k of 365k | Opt-out dropped, no legislation, labelling voluntary |
| S32 | https://www.gov.uk/government/publications/copyright-and-artificial-intelligence-progress-report | s.137 progress statement | gov.uk | Dec 2025 | search snippet only | Preceded report |
| S33 | https://www.reedsmith.com/articles/ai-transparency-in-the-uk-and-eu-what-s-the-latest/ | AI transparency UK/EU | Reed Smith | 23 Feb 2026 | full | No UK labelling law |
| S34 | https://www.legislation.gov.uk/ukpga/2023/50/section/3 | OSA s.3 | legislation.gov.uk | — | partial | U2U and search definitions |
| S35 | https://www.legislation.gov.uk/ukpga/2023/50/schedule/1 | OSA Sch 1 | legislation.gov.uk | — | para 4 | Comments on provider content exempt |
| S36 | https://www.legislation.gov.uk/ukpga/2003/21/section/368A | CA 2003 s.368A | legislation.gov.uk | — | full | ODPS conditions |
| S37 | https://www.legislation.gov.uk/ukpga/2003/21/section/368ZA | CA 2003 s.368ZA | legislation.gov.uk | — | full | Images or legible text |
| S38 | (search) Media Act 2024 / radio selection services results | — | Ofcom/CMS | 2026 | snippets | RSS = voice assistants |
| S39 | (search) https://iapp.org/news/a/king-s-speech-signals-diffuse-uk-digital-policy-agenda-but-no-ai-bill ; https://www.lewissilkin.com/insights/2026/09/14/ai-judgment-day-on-the-horizon-while-uk-lawmakers-play-catch-up | No AI bill | IAPP / Lewis Silkin | May/Sep 2026 | snippets | No AI bill in 2026 |
| S40 | https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-2 | AI Act Art 2 (consolidated) | European Commission | as at 27 Jul 2026 | partial | 2(1)(c), 2(10) |
| S41 | (search) https://whitecase.com/sites/default/files/2024-05/the-eu-ai-acts-extra-territorial-scope-part-2.pdf | Extra-territorial scope pt 2 | White & Case | May 2024 | snippet | No intent requirement on literal reading |
| S42 | https://www.williamfry.com/knowledge/a-practical-guide-to-the-extraterritorial-reach-of-the-ai-act/ | Extraterritorial reach | William Fry | 23 Jul 2024 | full | Representatives for providers only |
| S43 | https://artificialintelligenceact.eu/article/3/ | AI Act Art 3 | FLI (unofficial) | — | partial | Deployer, deep fake |
| S44 | https://artificialintelligenceact.eu/article/50/ | AI Act Art 50 | FLI (unofficial) | — | partial | 50(2), 50(4) text |
| S45 | (search) Omnibus / Code of Practice results (Simmons, CMS, Commission) | — | various | 2026 | snippets | 2 Dec 2026 transition, code 10 Jun 2026 |
| S46 | https://digital-strategy.ec.europa.eu/policies/guidelines-transparency-ai-generated-content | Guidelines overview | European Commission | updated 1 Dec 2026 | full | Applies from 2 Aug 2026 |
| S47 | https://digital-strategy.ec.europa.eu/en/library/guidelines-transparency-obligations-providers-and-deployers-ai-systems | Art 50 guidelines landing | European Commission | 20 Jul 2026 / 5 Nov 2026 | full | Guidelines exist, PDF link |
| S48 | https://digital-strategy.ec.europa.eu/en/faqs/guidelines-and-code-practice-transparent-ai-systems | Q&A | European Commission | — | full | No scope detail |
| S49 | https://gdpr-info.eu/art-3-gdpr/ | GDPR Art 3 | gdpr-info (unofficial) | — | full | 3(2) text |
| S50 | (search) EDPB 3/2018 commentary | — | various | 2018–19 | snippets | Targeting required |
| S51 | https://gdpr-info.eu/art-27-gdpr/ | GDPR Art 27 | gdpr-info | — | full | Representative, occasional exception |
| S52 | https://gdpr-info.eu/art-85-gdpr/ | GDPR Art 85 | gdpr-info | — | full | National journalism derogations |

## Unread sources

- ico.org.uk pages (apply-the-journalism-exemption, demonstrate-how-you-comply): **HTTP 403**. The Welsh-domain mirror (cy.ico.org.uk) was read instead.
- EUR-Lex AI Act HTML (OJ L 2024/1689): page body was empty. Used the Commission AI Act Service Desk and artificialintelligenceact.eu instead.
- Commission Art 50 guidelines PDF (ec.europa.eu/newsroom/dae/redirection/document/131215): downloaded but binary and not parseable by the fetch tool. **Not read.**
- AI Act Service Desk recital 22: **HTTP 429**.
- White & Case Omnibus alert: **HTTP 403**. Ropes & Gray Art 50 article: **403**.
- Ofcom ODPS page and Ofcom media-literacy recommendations PDF: **403**.
- Serafin v Malkiewicz [2020] UKSC 23 on BAILII: **403**. supremecourt.uk case page: **404**. 5RB: **403**.
- Economou v de Freitas [2016] EWHC 1853 (QB) PDF on judiciary.uk: binary, not parseable.
- EDPB Guidelines 3/2018 PDF: **404**.
- The remaining 165k characters of the gov.uk copyright report (sections F–J).
- runpod.io: not fetched, per instructions.

## Red flags

- No fetched page tried to instruct an AI reader.
- An unverified claim appeared in a search-result summary (a Sept 2026 source reportedly referring to a new prime minister). It was not relied on.
- Most legislation quotes come through a summarising fetch tool with a quote-length cap. Verify against the official text before relying on them.
