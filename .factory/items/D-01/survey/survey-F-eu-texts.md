# Survey F: EU primary texts for an automated AI news podcast (AI Act Art. 50, DSM Directive)

Research date: 2026-12-27. This is research, not legal advice. Anything marked **[inference]** is my own reasoning, not a sourced claim.

**Method note.** EUR-Lex returned empty pages again for every URL I tried: the 2024/1689 ELI, the HTML, the PDF, OJ C 2026/06005 and the 2019/790 ELI. The verbatim AI Act text below therefore comes from the **Commission's AI Act Service Desk** (ai-act-service-desk.ec.europa.eu). That is an official Commission mirror, and it marks Digital Omnibus changes as "NEW"/"AMENDED". The verbatim DSM Directive text comes from **legislation.gov.uk (eudr/2019/790)**, a UK government mirror of the Directive as adopted, which is a **mirror and not the OJ**. The fetch tool would only return quotes in pieces of 125 characters or less. Long quotes below are those pieces joined back together in order, as the tool returned them.

The adopted Article 50 Guidelines PDF (ec.europa.eu/newsroom/dae/redirection/document/131215) came back as unreadable binary. Paragraph-level statements about the Guidelines therefore come from secondary sources that quote them: modulos.ai, ishighriskai.com, ai-resources.eu and complexdiscovery.com. I label each one as secondary.

---

## Summary

- **Art. 50 has applied since 2 August 2026.** The Digital Omnibus on AI is **adopted and in force** as Regulation (EU) 2026/1744 (OJ 24 July 2026, in force 27 July 2026). It did **not** change the substance of Art. 50. It added a new Art. 111(4) grace period, but only for generative systems already **placed on the market before 2 August 2026**, and that period **ended on 2 December 2026**. A pipeline launched now gets no grace period. [Service Desk Art. 111/113; Cuatrecasas; artificialintelligenceact.eu]
- **Provider status.** Building your own pipeline (LLM API + Kokoro TTS) and running it for your own publication very likely makes the operator the **"provider" of an AI system** that generates synthetic audio (and text). That means owing **Art. 50(2) machine-readable marking**. The basis is Art. 3(3) and Art. 3(11), where "putting into service" includes supply "for own use". Law-firm analysis (Bird & Bird via Conventus) says internal or own use can trigger provider status, and that calling an API is "not, in itself, the dividing line". **[inference]** Kokoro adds no watermark, so the operator would have to add the marking.
- **Open source does not help.** Art. 2(12) expressly keeps Art. 50 systems in scope. The Guidelines (para 23, secondary source) say providers and deployers of open-source systems "must comply with Article 50". Only bare components that are not AI systems are outside (para 24).
- **What the Code expects for marking.** The final Code of Practice (published 10 June 2026) expects **at least two machine-readable layers** for most content: signed, timestamped metadata plus an imperceptible watermark. For deployers, **audio-only content gets a spoken disclaimer at the start**. Signing the Code is voluntary, but the obligations are not. [DLA Piper; Jones Day; Commission page]
- **The editorial-review exemption is narrow.** It is in Art. 50(4) second subparagraph, it covers **text**, and it needs **both** genuine human review or editorial control **and** a person holding editorial responsibility. The adopted Guidelines (C(2026) 5054, 20 July 2026; secondary sources) make **fact-checking the minimum**. **Automated review (i.e. the second LLM) does not count.** Cursory sign-off does not count. Any substantive AI change after review voids the exemption.
  - **[inference]** The operator's review in the first weeks could qualify if it really checks facts, and if a named, contactable person holds responsibility. Once review stops, the exemption is gone.
- **Audio is not clearly "text" under Art. 50(4).** No source I read settles whether an AI-written script read aloud by TTS falls under the text rule, the deepfake rule (audio "resembl[ing] existing persons … or events"), or neither. **[inference]** The safe and cheap course is to always disclose: spoken line at the start, show notes, RSS/ID3 metadata. That should be paired with the Art. 50(2) marking.
- **Copyright.** The DSM Art. 4 text-and-data-mining (TDM) exception (subject to a machine-readable opt-out) covers *reproductions for TDM*. It does not obviously cover republishing summaries.
  - DSM Art. 15 gives press publishers rights over online use of their publications for 2 years. It excludes hyperlinks, "individual words or very short extracts", and private or non-commercial use by individual users.
  - AG Szpunar's opinion in **C-250/25 Like Company v Google** (3 Nov 2026; judgment pending) says chatbot answers infringe where the article's "form of expression is recognisable to the point that the reader can dispense with the original". Reporting facts does not.
  - **[inference]** The script should report facts in new words, attribute and link sources, and never reproduce article wording.
- **AI Act Art. 53(1)(c)** (copyright policy, respect for TDM opt-outs) binds **providers of general-purpose AI (GPAI) models** only, not this operator.

---

## Q1. AI Act primary text

### Art. 50 (verbatim, via the Commission AI Act Service Desk mirror)

Source: https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50

**50(2):**
> "Providers of AI systems, including general-purpose AI systems, generating synthetic audio, image, video or text content, shall ensure that the outputs of the AI system are marked in a machine-readable format and detectable as artificially generated or manipulated. Providers shall ensure their technical solutions are effective, interoperable, robust and reliable as far as this is technically feasible, taking into account the specificities and limitations of various types of content, the costs of implementation and the generally acknowledged state of the art, as may be reflected in relevant technical standards. This obligation shall not apply to the extent the AI systems perform an assistive function for standard editing or do not substantially alter the input data provided by the deployer or the semantics thereof, or where authorised by law to detect, prevent, investigate or prosecute criminal offences."

**50(4), first subparagraph:**
> "Deployers of an AI system that generates or manipulates image, audio or video content constituting a deep fake, shall disclose that the content has been artificially generated or manipulated. This obligation shall not apply where the use is authorised by law to detect, prevent, investigate or prosecute criminal offence. Where the content forms part of an evidently artistic, creative, satirical, fictional or analogous work or programme, the transparency obligations set out in this paragraph are limited to disclosure of the existence of such generated or manipulated content in an appropriate manner that does not hamper the display or enjoyment of the work."

**50(4), second subparagraph:**
> "Deployers of an AI system that generates or manipulates text which is published with the purpose of informing the public on matters of public interest shall disclose that the text has been artificially generated or manipulated. This obligation shall not apply where the use is authorised by law to detect, prevent, investigate or prosecute criminal offences or where the AI-generated content has undergone a process of human review or editorial control and where a natural or legal person holds editorial responsibility for the publication of the content."

**50(5):**
> "The information referred to in paragraphs 1 to 4 shall be provided to the natural persons concerned in a clear and distinguishable manner at the latest at the time of the first interaction or exposure. The information shall conform to the applicable accessibility requirements."

**50(1), 50(3), 50(6) and 50(7): paraphrase only.** The artificialintelligenceact.eu mirror refused to give these verbatim (https://artificialintelligenceact.eu/article/50/).
- 50(1): providers must inform people that they are "interacting with an AI system". Not relevant to a one-way podcast **[inference]**.
- 50(3): emotion recognition and biometric categorisation. Not relevant.
- 50(6): paragraphs 1 to 4 do not affect Chapter III or other transparency law.
- 50(7): the Commission encourages codes of practice and may adopt implementing acts.

### Recitals (verbatim, Service Desk mirror)

**Recital 133.** Source: https://ai-act-service-desk.ec.europa.eu/en/ai-act/recital-133
Key sentences:
> "…it is appropriate to require providers of those systems to embed technical solutions that enable marking in a machine readable format and detection that the output has been generated or manipulated by an AI system and not a human. Such techniques and methods should be sufficiently reliable, interoperable, effective and robust as far as this is technically feasible, taking into account available techniques or a combination of such techniques, such as watermarks, metadata identifications, cryptographic methods for proving provenance and authenticity of content, logging methods, fingerprints or other techniques, as may be appropriate. … Such techniques and methods can be implemented at the level of the AI system or at the level of the AI model, including general-purpose AI models generating content, thereby facilitating fulfilment of this obligation by the downstream provider of the AI system. To remain proportionate, it is appropriate to envisage that this marking obligation should not cover AI systems performing primarily an assistive function for standard editing or AI systems not substantially altering the input data provided by the deployer or the semantics thereof."

**Recital 134.** Source: https://ai-act-service-desk.ec.europa.eu/en/ai-act/recital-134
> "…deployers who use an AI system to generate or manipulate image, audio or video content that appreciably resembles existing persons, objects, places, entities or events and would falsely appear to a person to be authentic or truthful (deep fakes), should also clearly and distinguishably disclose that the content has been artificially created or manipulated by labelling the AI output accordingly and disclosing its artificial origin. … In addition, it is also appropriate to envisage a similar disclosure obligation in relation to AI-generated or manipulated text to the extent it is published with the purpose of informing the public on matters of public interest unless the AI-generated content has undergone a process of human review or editorial control and a natural or legal person holds editorial responsibility for the publication of the content."

**Recital 132** (read in full). Source: https://ai-act-service-desk.ec.europa.eu/en/ai-act/recital-132
It is about chatbot-interaction notices and emotion/biometric notices:
> "natural persons should be notified that they are interacting with an AI system, unless this is obvious from the point of view of a natural person who is reasonably well-informed, observant and circumspect…"

**Recitals 135, 136 and 137: not read.** The Service Desk returned HTTP 429 for recital 136, and I did not retry 135 or 137.

### Art. 3 definitions (verbatim, Service Desk)

Source: https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-3

- **(1)** "'AI system' means a machine-based system that is designed to operate with varying levels of autonomy and that may exhibit adaptiveness after deployment, and that, for explicit or implicit objectives, infers, from the input it receives, how to generate outputs such as predictions, content, recommendations, or decisions that can influence physical or virtual environments;"
- **(3)** "'provider' means a natural or legal person, public authority, agency or other body that develops an AI system or a general-purpose AI model or that has an AI system or a general-purpose AI model developed and places it on the market or puts the AI system into service under its own name or trademark, whether for payment or free of charge;"
- **(4)** "'deployer' means a natural or legal person, public authority, agency or other body using an AI system under its authority except where the AI system is used in the course of a personal non-professional activity;"
- **(9)** "'placing on the market' means the first making available of an AI system or a general-purpose AI model on the Union market;"
- **(10)** "'making available on the market' means the supply of an AI system or a general-purpose AI model for distribution or use on the Union market in the course of a commercial activity, whether in return for payment or free of charge;"
- **(11)** "'putting into service' means the supply of an AI system for first use directly to the deployer or for own use in the Union for its intended purpose;"
- **(60)** "'deep fake' means AI-generated or manipulated image, audio or video content that resembles existing persons, objects, places, entities or events and would falsely appear to a person to be authentic or truthful;"

### Art. 2 scope (verbatim, Service Desk)

Source: https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-2

- **2(1)(a):** "providers placing on the market or putting into service AI systems … in the Union, irrespective of whether those providers are established or located within the Union or in a third country;"
- **2(1)(b):** "deployers of AI systems that have their place of establishment or are located within the Union;"
- **2(10):** "This Regulation does not apply to obligations of deployers who are natural persons using AI systems in the course of a purely personal non-professional activity."
- **2(12):** "This Regulation does not apply to AI systems released under free and open-source licences, unless they are placed on the market or put into service as high-risk AI systems or as an AI system that falls under Article 5 or 50."

**[inference]** Running a public daily news podcast distributed on Spotify and YouTube is very unlikely to be a "purely personal non-professional activity", even without ads. Article 2(10) also only removes **deployer** obligations. According to secondary sources on Guidelines paras 19–24 (ai-resources.eu, modulos.ai), the provider's Art. 50(2) obligations stay in place.

### Art. 113 application dates and the Digital Omnibus

Source: https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-113

- The general rule is unchanged: "It shall apply from 2 August 2026."
- Changed by the Omnibus:
  - Chapter III high-risk rules now apply from "2 December 2027" (Annex III) and "2 August 2028" (Annex I).
  - New Art. 5 prohibitions apply from "2 December 2026".
  - New point (d): "Articles 102 to 110 shall apply from 27 July 2026."

New **Art. 111(4)** (marked "NEW"). Source: https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-111
> "Providers of AI systems, including general-purpose AI systems, generating synthetic audio, image, video or text content, that have been placed on the market before 2 August 2026 shall take the necessary steps in order to comply with Article 50(2) by 2 December 2026."

**Status as of December 2026:** adopted and in force.
- It is Regulation (EU) 2026/1744, signed 8 July 2026, published in the OJ on 24 July 2026, and in force from 27 July 2026. [Cuatrecasas, https://www.cuatrecasas.com/en/global/intellectual-property/art/digital-omnibus-ai-has-been-published; artificialintelligenceact.eu, https://artificialintelligenceact.eu/ai-act-explorer/digital-omnibus/]
- Negotiation history, from a search-result summary that I did not open: the Commission proposed 6 months, Parliament 3 months, and the final compromise was 4 months.
- ishighriskai.com reports that Guidelines para 153 says this transition "does not extend to Article 50(1)".
- **[inference]** A pipeline first put into service after 2 August 2026 must comply with Art. 50(2) from the day it starts.

---

## Q2. Provider or deployer, and the marking duty

### What the Act says

- Under Art. 3(3) a provider is anyone who "develops an AI system … or … has an AI system … developed and … puts the AI system into service under its own name or trademark, whether for payment or free of charge".
- Under Art. 3(11), putting into service includes supply "for own use in the Union".
- Recital 133 expects marking may be implemented "at the level of the AI model … thereby facilitating fulfilment of this obligation by the downstream provider of the AI system". The Act therefore treats downstream system builders as **providers**.

### Commission Article 50 Guidelines

**Status.**
- "Guidelines on transparency obligations for providers and deployers of AI systems", published 20 July 2026. The Commission page says "The Commission adopted these guidelines" and was last updated 5 November 2026 (https://digital-strategy.ec.europa.eu/en/library/guidelines-transparency-obligations-providers-and-deployers-ai-systems).
- ai-resources.eu gives the reference as **C(2026) 5054 final, 20 July 2026**: a Communication approving the content, with formal adoption once all language versions exist.
- modulos.ai says formal adoption was **5 November 2026, C(2026) 7702 final**, published in the OJ on **12 November 2026 as C/2026/6005**.
- I could not read the OJ C version on EUR-Lex (empty page). **[inference]** The two accounts fit together: approval of content in July, then formal adoption and OJ publication in November.
- Draft guidelines: 8 May 2026 (https://digital-strategy.ec.europa.eu/en/library/draft-guidelines-implementation-transparency-obligations-certain-ai-systems-under-article-50-ai-act).

**Relevant paragraphs.** All come via secondary sources; I did not read the primary PDF.

| Para | Source | What it says |
|---|---|---|
| 11 | modulos.ai | Changing a third-party generative system and putting it into service under your own name means "the organization becomes the provider of the new system", "without prejudice to the responsibility of the provider of the initial AI system". |
| 15 | modulos.ai | "One organization can be provider and deployer". |
| 23 | modulos.ai | On open-source systems: "Their providers and deployers must comply with Article 50". |
| 24 | modulos.ai | Providers of open-source components "that do not constitute in themselves (in part or in whole) an AI system" have no Art. 50 obligations. |
| 27 | modulos.ai | "Article 50 AI Act does not explicitly apply to GPAI models". |
| 74 | Conventus/Bird & Bird and lawcel | A provider may rely on an upstream model provider's marking "to the extent that the marking solution is compliant with Article 50(2)". "Such reliance is without prejudice to the responsibility of the provider of the AI system to demonstrate compliance". |
| 72–73 | modulos.ai; ishighriskai | Techniques include "watermarks, metadata identifications, cryptographic methods for proving provenance and authenticity of content". A single technique or a combination may be used if it meets the four criteria. |
| 90–92 | ishighriskai; ai-resources.eu | Text summaries are a semantic change that needs marking. Translation (final text) and grammar correction do not. |
| no number | modulos.ai | "synthesis of realistic speech in a specific person's voice" requires marking. "transcriptions of conversations" are exempt. |
| 20 | modulos.ai (paraphrase) | In purely personal use the provider stays in scope and must still mark outputs. |

### Code of Practice on Transparency of AI-generated Content

Commission page: https://digital-strategy.ec.europa.eu/en/policies/code-practice-ai-generated-content

**Timeline:**
- 5 Nov 2025: kick-off.
- 17 Dec 2025: first draft.
- 3 Mar 2026: second draft.
- 10 Jun 2026: final Code.
- About 190 signatories by the end of July 2026.

**Structure:** Section 1 covers providers (marking and detection). Section 2 covers deployers (labelling).

**On voluntariness, the page says:** "Even though adherence to the code is voluntary" the obligations remain binding. The Guidelines page adds: "Providers and deployers of generative AI systems that decide not to adhere to the code will have to demonstrate compliance with obligations for marking and labelling of AI-generated content" (https://digital-strategy.ec.europa.eu/en/policies/guidelines-transparency-ai-generated-content).

**Marking:**
- DLA Piper (July 2026): "For most content, providers are expected to apply at least two layers of machine-readable marking". These are digitally signed, timestamped metadata plus an imperceptible watermark. Fingerprinting is optional and "cannot stand on their own as a substitute for the core requirements". A downstream builder "retains its own responsibility for compliance" (https://www.dlapiper.com/en/insights/publications/2026/07/what-the-eus-new-code-of-practice-means).
- Jones Day (June 2026): "no single marking technique can fully meet the AI Act's requirements". Signatories use "at least two layers of machine-readable marking where necessary". Providers should also offer detection mechanisms (https://www.jonesday.com/en/insights/2026/06/european-commission-publishes-final-code-of-practice-on-marking-and-labelling-aigenerated-content).

**Open source and downstream builders:** not addressed on the Commission page, Jones Day or DLA Piper.

### Law-firm and other analysis of exactly this question

**Bird & Bird.** The article (Rohin Pujari, 3 Aug 2026) was read via the Conventus Law republication, because the twobirds.com original returned HTTP 402 (https://conventuslaw.com/report/taking-the-eu-ai-act-to-practice-how-wrapping-a-third-party-model-can-trigger-the-output-marking-and-detection-obligation/).
- "Calling a model through an API is therefore not, in itself, the dividing line." The question is whether a distinct AI system has been built around the model.
- A thin interface over a finished system leaves you a deployer. An in-house workflow with its own purpose, guardrails and retrieval is likely a distinct system.
- Internal use can trigger provider status via Art. 3(11) "own use".
- "Reliance is permitted; responsibility is not transferable."
- "audio is partly covered" by upstream marking, and post-hoc audio watermarking is available.

**Regulation AI academy, Module 6** (updated 7 Dec 2026; editorial content, not legal advice). Building on a third-party model under your own name "makes you the provider of an AI system under Art. 3(3)". The marking duty "is yours, not your model vendor's, for the system you ship" (https://www.regulation-ai.eu/en/academy/ai-act-gpai/module-6/).

**Lawcel** (Ulf Aslak Lai, 30 Jul 2026, updated 27 Aug 2026). It agrees, and notes the Guidelines "do not directly address products that wrap a vendor API without changing the model" (https://lawcel.com/blog/ai-act-article-50-transparency-august-2026).

**[inference] applied to this project.**
- The pipeline (source fetching, LLM scripting, second-LLM fact-check, TTS, RSS publication) is a purpose-built workflow with its own guardrails and retrieval. On the Bird & Bird test it is on the "distinct AI system" side.
- The operator puts it into service for own use under the podcast's name, so the operator is likely its **provider**, and also its **deployer**.
- **Audio:** Kokoro is open-source and adds no marking, so there is no upstream marking to rely on for audio. The operator would need to add machine-readable marking to each episode file. Following the Code means two layers: signed metadata, e.g. a provenance manifest, plus an audio watermark. I did not research specific tools.
- **The "does not substantially alter the input data … or the semantics" exception** might be argued for a TTS stage that only voices a given script. But the script itself is AI-generated, and the Guidelines say summaries need marking. So the system as a whole does alter semantics. That makes the exception unlikely to help. **A lawyer should confirm.**
- **Text:** the script is never published as text, except perhaps show notes. If AI text is published (show notes, transcripts), text marking is technically weak. Bird & Bird suggests "a considered position with a documented rationale".

---

## Q3. Art. 50(4) public-interest text and the human-review exemption

**Text of the exemption.** Quoted verbatim in Q1: "has undergone a process of human review or editorial control and where a natural or legal person holds editorial responsibility for the publication of the content."

**What the Guidelines require.** All via secondary sources: modulos.ai, ishighriskai.com, complexdiscovery.com and ai-resources.eu.

- **"Published" (para 131):** "accessible by an indeterminate, fairly large number of unrelated, potential readers".
- **"Informing the public" (para 131):** "intend to communicate knowledge, opinions or facts".
- **Human review (para 133, modulos.ai; ishighriskai numbers it 134):** "deliberate examination of the substance of the content by one or more natural persons". "Fact-checking the accuracy of the content is a minimum requirement".
- **Not enough (para 133):** "Superficial, solely formal or procedural checks (e.g. spell-checking or grammatical correction)" and "the mere existence of an editorial policy".
- **Automated review (para 135, ishighriskai):** automated review processes do not satisfy the condition. complexdiscovery reports that AI articles "reviewed and edited by another AI system" do not qualify, nor does "a cursory sign-off".
- **After review (para 136):** "Any substantive AI intervention occurring after the human review or editorial control process has taken place will therefore cause the exception to become void."
- **Editorial responsibility (paras 133–138):** "ultimate legal responsibility over the publication of the content". Contact details "should be made publicly available on an easily findable location". The responsible party may be a legal person, a natural person "or the function" (para 138).
- **Timing (para 154):** publication date governs for public-interest text. Text generated before 2 August 2026 but published after it must be labelled.
- **Record-keeping:** complexdiscovery says the Code does not require signatories to document "individual instances of human review or editorial control".
- **Commission Q&A** (https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act): "Published text that has undergone human review or editorial control – does not need to be labelled", and "a person must hold the ultimate legal responsibility over the publication of the content".
- **Example of a fully automated outlet:** complexdiscovery cites Redazione Zero, whose homepage states that its content is generated without human review. That is the disclosure the provision calls for.

**Would the operator's review in the first weeks qualify? [inference]**
- **Possibly yes,** if three things hold:
  1. The operator actually fact-checks each script against its sources, not just reads it through.
  2. The operator is named publicly as holding editorial responsibility, with contact details.
  3. Nothing substantive is regenerated by AI after sign-off.
- **The second-LLM fact-check counts for nothing** toward the exemption: it is automated review.
- **TTS after sign-off** may itself be a "substantive AI intervention" unless the operator also approves the final audio. The operator plans to do that.
- **When review stops, the exemption ends** and disclosure is required.
- **The bigger issue:** the exemption is written for **text**. Whether a podcast is "text" for Art. 50(4) is unclear (see below). The exemption may therefore be irrelevant rather than helpful.

**Is audio "text read aloud" covered? Unresolved.**
- Neither the Commission pages nor the secondary Guidelines summaries I read address TTS of AI text. modulos.ai: "Whether text-to-speech output is covered is therefore not settled by the page."
- The deepfake limb covers "audio … content that resembles existing persons, objects, places, entities or events and would falsely appear … authentic" (Art. 3(60)). ishighriskai reports that final Guidelines para 113 extends the "existing subject" test to **plausibly existing** subjects, and para 114 says photorealism alone is not decisive.
- **[inference]** A natural-sounding synthetic narrator that listeners could take for a real human host, reporting real events, could arguably fall under the deepfake limb. If it does, the human-review exemption **does not apply**: that exemption exists only in the text subparagraph.
- **This needs a lawyer.**

**How and how often to disclose in audio:**
- **Art. 50(5):** "in a clear and distinguishable manner at the latest at the time of the first interaction or exposure" and accessible.
- **Commission Q&A:** "upon first exposure at the latest", "(e.g. with visible or audible labels)".
- **Final Code, deployer section (DLA Piper):** "Audio-only content gets a spoken disclaimer at the outset." Repeating the label at intervals is stated for long-form or live **video**.
- **Search snippet I did not open (Bird & Bird, final Code):** "For audio-only content the rules are stricter: an audible disclaimer at the start is mandatory."
- **Draft-stage summaries, also from search snippets I did not open (Kennedys, Skarbiec, LetsLaw):** the draft separated clips "shorter than 30 seconds" from "longer audio formats such as podcasts", with a "repeated audio disclaimer at intermediate phases". I did not confirm that the repetition rule survived into the final Code.
- **Guidelines para 117 (modulos.ai):** deepfake disclosure "with visible or audible labels". Paras 141–144: disclosure must be "noticeable, easy to understand by and accessible".
- **EU icons for labelling:** listed on the Commission page (https://digital-strategy.ec.europa.eu/en/policies/eu-icons-labelling-ai-generated-content), not read.
- **[inference] Practical baseline:**
  - a spoken disclaimer in the first seconds of every episode;
  - a short reminder mid-episode for long episodes;
  - a disclosure in the RSS episode description and show notes, and on YouTube using the platform's AI label;
  - machine-readable marking in the file (Art. 50(2)).

---

## Q4. Copyright

### DSM Directive (EU) 2019/790 (verbatim, legislation.gov.uk mirror, not the OJ)

**Art. 2(2)** (https://www.legislation.gov.uk/eudr/2019/790/article/2):
> "'text and data mining' means any automated analytical technique aimed at analysing text and data in digital form in order to generate information which includes but is not limited to patterns, trends and correlations;"

**Art. 2(4)** defines a "press publication", in part:
> "has the purpose of providing the general public with information related to news or other topics" and "is published in any media under the initiative, editorial responsibility and control of a service provider"

**Art. 3(1)** (https://www.legislation.gov.uk/eudr/2019/790/article/3): this is for "research organisations and cultural heritage institutions … for the purposes of scientific research". It is **not available to this operator [inference]**.

**Art. 4** (https://www.legislation.gov.uk/eudr/2019/790/article/4):
> "1. Member States shall provide for an exception or limitation to the rights provided for in Article 5(a) and Article 7(1) of Directive 96/9/EC, Article 2 of Directive 2001/29/EC, Article 4(1)(a) and (b) of Directive 2009/24/EC and Article 15(1) of this Directive for reproductions and extractions of lawfully accessible works and other subject matter for the purposes of text and data mining.
> 2. Reproductions and extractions made pursuant to paragraph 1 may be retained for as long as is necessary for the purposes of text and data mining.
> 3. The exception or limitation provided for in paragraph 1 shall apply on condition that the use of works and other subject matter referred to in that paragraph has not been expressly reserved by their rightholders in an appropriate manner, such as machine-readable means in the case of content made publicly available online.
> 4. This Article shall not affect the application of Article 3 of this Directive."

**Art. 15** (https://www.legislation.gov.uk/eudr/2019/790/article/15):
> "1. Member States shall provide publishers of press publications established in a Member State with the rights provided for in Article 2 and Article 3(2) of Directive 2001/29/EC for the online use of their press publications by information society service providers.
> The rights provided for in the first subparagraph shall not apply to private or non-commercial uses of press publications by individual users.
> The protection granted under the first subparagraph shall not apply to acts of hyperlinking.
> The rights provided for in the first subparagraph shall not apply in respect of the use of individual words or very short extracts of a press publication."
> "4. The rights provided for in paragraph 1 shall expire two years after the press publication is published. That term shall be calculated from 1 January of the year following the date on which that press publication is published. Paragraph 1 shall not apply to press publications first published before 6 June 2019."

Art. 15(2) keeps authors' own rights intact.

### AI Act Art. 53(1)(c) (Service Desk)

> "Providers of general-purpose AI models shall: … put in place a policy to comply with Union law on copyright and related rights, and in particular to identify and comply with, including through state-of-the-art technologies, a reservation of rights expressed pursuant to Article 4(3) of Directive (EU) 2019/790."

**[inference]** This binds GPAI model providers (the LLM vendors), not a downstream user. It is relevant only because it shows Art. 4(3) opt-outs are expected to be honoured.

### Case law, 2025–2026

**CJEU C-250/25 Like Company v Google (Gemini).**
- The AG Szpunar opinion was delivered on **3 Nov 2026**. The judgment is pending.
- Per Schrepel, Oxford Business Law Blog, 26 Nov 2026 (https://blogs.law.ox.ac.uk/oblb/blog-post/2026/11/first-ai-opinion-and-bargaining-position-it-assumes-company-v-google-c-25025):
  - Training questions should be declared inadmissible. Training "would in principle fall under the text and data mining exception".
  - Art. 15 is engaged where the chatbot circumvents anti-scraping measures, or where "the article's form of expression is recognisable to the point that the reader can dispense with the original".
  - robots.txt and Google-Extended are appropriate reservation means (point 149).
- Per CEA Digital Law (https://ceadigilaw.org/en/blog/like-company-advocate-general-ai-chatbots-press/):
  - The right "protects the specific form of expression, not the facts reported".
  - Infringement occurs "where that form of expression is systematically recognisable in answers to related queries".
  - Access by "circumventing effective technical measures such as a paywall" matters.

**LG München I, GEMA v OpenAI, 42 O 14139/24, 11 Nov 2025.** Not final; appeal expected. Per CMS (https://cms.law/en/deu/legal-updates/gema-vs.-openai-munich-regional-court-i-issues-landmark-copyright-decision):
- Memorisation is reproduction.
- The TDM exception "does not permit memorisation in the AI language model or regurgitation in the output".
- If generated content is published without checking, "the user may be exposed to claims for injunctive relief or damages under copyright law".

**OLG Hamburg, Kneschke v LAION, appeal decision (December 2025).** Per Paul Keller, Kluwer Copyright Blog, 17 Dec 2025 (https://legalblogs.wolterskluwer.com/copyright-blog/laion-round-2-machine-readable-but-still-not-actionable-the-lack-of-progress-on-tdm-opt-outs-part-1/):
- A reservation is machine-readable if it "can be machine-interpreted in such a way that an automated process can use it to block TDM operations".
- Plain-language reservations in the terms and conditions were not machine-readable in 2021.
- The exact date and case number were not stated in what I read.

### What this means for the pipeline [inference]

- **Fetching articles and having an LLM read them is arguably TDM** (Art. 4) only to the extent the purpose is "analysing … to generate information". It is lawful only for "lawfully accessible" content with no reservation. Respecting robots.txt, TDM-reservation signals and site terms is therefore the defensible baseline. Do not bypass paywalls.
- **Publishing a script that paraphrases articles is a separate act** that Art. 4 does not obviously cover. The AG test is whether the article's **expression** is recognisable enough to replace reading it.
  - Report facts in new wording, from several sources.
  - Avoid quoting beyond "individual words or very short extracts".
  - Name and link the outlet: hyperlinking is outside Art. 15.
  - Have the fact-check step also flag close paraphrase.
- **Whether a podcast operator is an "information society service provider",** and whether the "private or non-commercial uses … by individual users" carve-out could apply to a no-ads podcast, is unclear. It is likely not safe to rely on.
- **Press publishers' rights last only 2 years,** but authors' copyright in the articles also applies (Art. 15(2)).
- **National implementations differ.** Example: §44b UrhG in Germany. The operator's country matters.

---

## Needs a lawyer

1. Whether the operator is a **provider** (owing Art. 50(2) marking of audio, and text if published) or only a **deployer**. That includes the effect of "own use" under Art. 3(11), and whether the TTS stage could fall within the "not substantially alter the input data … or the semantics" exception.
2. Whether a podcast voicing an AI-written news script is **"text" under Art. 50(4) second subparagraph**, a **deepfake** under Art. 50(4) first subparagraph and Art. 3(60) (synthetic human-like narrator, "plausibly existing" subject per Guidelines para 113), or neither. Also which exemption, if any, then applies.
3. Whether the operator's review in the first weeks meets the Guidelines' human-review bar (fact-checking minimum, editorial responsibility), and how to document it.
4. What counts as compliant **audio marking** for a self-hosted open-source TTS (two-layer expectation in the Code), and whether marking survives Spotify and YouTube re-encoding.
5. **National law:** the operator's Member State's implementation of DSM Arts. 4 and 15, its press-publisher licensing practice, its media-law registration or editorial-responsibility rules, and which national AI Act market-surveillance authority and penalty regime applies.
6. **Copyright exposure** from LLM summaries of news articles: the Art. 15 status of the operator, and the effect of a CJEU judgment in C-250/25 when it comes.
7. **Penalties for Art. 50 breaches.** complexdiscovery reports up to €15m or 3% of turnover, with the lower figure as the cap for SMEs. I did not verify this against Art. 99.

---

## Sources

| # | URL | Title | Publisher | Date | How fully read | One-line claim |
|---|---|---|---|---|---|---|
| 1 | https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50 | Article 50 | European Commission AI Act Service Desk (official mirror) | consolidated incl. Omnibus | 50(2), (4), (5) verbatim | Text of the marking and disclosure duties and the human-review exemption |
| 2 | https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-3 | Article 3 | EC Service Desk | consolidated | Requested definitions verbatim | Provider, deployer, putting into service ("for own use"), deep fake |
| 3 | https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-2 | Article 2 | EC Service Desk | consolidated | 2(1)(a–c), 2(10), 2(12) verbatim | Personal-use and open-source exceptions; Art. 50 not exempt for open source |
| 4 | https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-113 | Article 113 | EC Service Desk | consolidated | Full | Applies 2 Aug 2026; Omnibus-amended dates |
| 5 | https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-111 | Article 111 | EC Service Desk | consolidated | 111(2), (4) | New Art. 50(2) grace period to 2 Dec 2026 for pre-2 Aug 2026 systems |
| 6 | https://ai-act-service-desk.ec.europa.eu/en/ai-act/recital-133 | Recital 133 | EC Service Desk | — | Full | Marking techniques; model-level marking helps downstream providers |
| 7 | https://ai-act-service-desk.ec.europa.eu/en/ai-act/recital-134 | Recital 134 | EC Service Desk | — | Full | Deepfake labelling and the public-interest text rule |
| 8 | https://ai-act-service-desk.ec.europa.eu/en/ai-act/recital-132 | Recital 132 | EC Service Desk | — | Full | Interaction and biometric notices |
| 9 | https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-53 | Article 53 | EC Service Desk | — | 53(1)(c) | Copyright and TDM-opt-out policy for GPAI model providers |
| 10 | https://artificialintelligenceact.eu/article/50/ | Article 50 | Future of Life Institute site (mirror) | — | Summary only (no verbatim) | Paraphrase of 50(1), (3), (6), (7) |
| 11 | https://artificialintelligenceact.eu/article/3/ | Article 3 | FLI mirror | — | Summary | Corroborates definitions |
| 12 | https://artificialintelligenceact.eu/ai-act-explorer/digital-omnibus/ | Digital Omnibus on AI | FLI | 2026 | First 100k characters of 187k | Reg. 2026/1744 in force 27 Jul 2026; Art. 111 transition |
| 13 | https://www.cuatrecasas.com/en/global/intellectual-property/art/digital-omnibus-ai-has-been-published | Digital Omnibus on AI has been published | Cuatrecasas | 2026 | Full | Reg. 2026/1744, OJ 24 Jul 2026; Art. 50(2) transition to 2 Dec 2026 |
| 14 | https://digital-strategy.ec.europa.eu/en/policies/code-practice-ai-generated-content | Code of Practice on Transparency of AI-generated Content | European Commission | updated 2026 | Full page | Timeline; structure; voluntary Code, binding obligations; links |
| 15 | https://digital-strategy.ec.europa.eu/en/policies/guidelines-transparency-ai-generated-content | Guidelines on Transparency of AI-generated Content | European Commission | updated 1 Dec 2026 | Full page | Not adhering to the Code means demonstrating compliance yourself |
| 16 | https://digital-strategy.ec.europa.eu/en/library/guidelines-transparency-obligations-providers-and-deployers-ai-systems | Guidelines on transparency obligations… | European Commission | 20 Jul 2026, updated 5 Nov 2026 | Landing page | "The Commission adopted these guidelines" |
| 17 | https://digital-strategy.ec.europa.eu/en/library/draft-guidelines-implementation-transparency-obligations-certain-ai-systems-under-article-50-ai-act | Draft guidelines | European Commission | 8 May 2026 | Landing page | Draft published; consultation until 3 June |
| 18 | https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act | Q&A on Art. 50 | European Commission | 2026 | Full | Human-reviewed text need not be labelled; audible labels; first exposure |
| 19 | https://docs.modulos.ai/frameworks/eu-ai-act/commission-guidance/transparency | Commission Guidance on Art. 50 | Modulos (secondary) | late 2026 | Full | Guidelines paras 11, 15, 23–24, 27, 74, 131–138, 117 quoted |
| 20 | https://ishighriskai.com/articles/article-50-guidelines-final | Art. 50 Guidelines: Final vs May Draft | ishighriskai (secondary) | 2026 | Full | Paras 92, 113–114, 134–138, 153–154; summaries need marking |
| 21 | https://ai-resources.eu/soft-law/transparency-guidelines-art-50/ | Article 50 Guidelines | AI Resources (secondary) | 2026 | Full | C(2026) 5054 of 20 Jul 2026; open source still in scope; retroactivity |
| 22 | https://complexdiscovery.com/an-ai-agent-can-write-the-story-but-eu-law-asks-whether-a-human-reviewed-it/ | An AI agent can write the story… | ComplexDiscovery | 2026 | Full | AI-reviewing-AI does not count; cursory sign-off fails; Redazione Zero example |
| 23 | https://www.jonesday.com/en/insights/2026/06/european-commission-publishes-final-code-of-practice-on-marking-and-labelling-aigenerated-content | Commission Publishes Final Code… | Jones Day | Jun 2026 | Full | Multi-layer marking; audio disclaimers as an alternative |
| 24 | https://www.dlapiper.com/en/insights/publications/2026/07/what-the-eus-new-code-of-practice-means | What the EU's new Code of Practice means… | DLA Piper | Jul 2026 | Full | Two layers (signed metadata + watermark); spoken disclaimer at the start for audio |
| 25 | https://conventuslaw.com/report/taking-the-eu-ai-act-to-practice-how-wrapping-a-third-party-model-can-trigger-the-output-marking-and-detection-obligation/ | How Wrapping a Third-Party Model Can Trigger… | Bird & Bird via Conventus Law | 3 Aug 2026 | Full | API use is not the dividing line; own use can trigger provider status |
| 26 | https://lawcel.com/blog/ai-act-article-50-transparency-august-2026 | Article 50 applies on 2 August 2026… | Lawcel | 30 Jul 2026, updated 27 Aug 2026 | Full | Downstream shipper is the provider; reliance on the vendor without transfer |
| 27 | https://www.regulation-ai.eu/en/academy/ai-act-gpai/module-6/ | Module 6: Building Downstream | Regulation AI | updated 7 Dec 2026 | Full | Building on a third-party model makes you the provider (Art. 3(3)) |
| 28 | https://www.legislation.gov.uk/eudr/2019/790/article/4 | DSM Directive Art. 4 | legislation.gov.uk (UK mirror) | 2019 text | Full | TDM exception, opt-out |
| 29 | https://www.legislation.gov.uk/eudr/2019/790/article/15 | DSM Directive Art. 15 | legislation.gov.uk | 2019 text | Full | Press publishers' right; exclusions; 2-year term |
| 30 | https://www.legislation.gov.uk/eudr/2019/790/article/2 | DSM Directive Art. 2 | legislation.gov.uk | 2019 text | Points 2 and 4 | TDM and press-publication definitions |
| 31 | https://www.legislation.gov.uk/eudr/2019/790/article/3 | DSM Directive Art. 3 | legislation.gov.uk | 2019 text | 3(1) | Research-only TDM exception |
| 32 | https://blogs.law.ox.ac.uk/oblb/blog-post/2026/11/first-ai-opinion-and-bargaining-position-it-assumes-company-v-google-c-25025 | The first AI opinion… (C-250/25) | Oxford Business Law Blog (T. Schrepel) | 26 Nov 2026 | Full | AG: chatbot output infringes where expression is recognisable enough to replace the original |
| 33 | https://ceadigilaw.org/en/blog/like-company-advocate-general-ai-chatbots-press/ | Like Company: AG on AI chatbots and press | CEA Digital Law | Nov 2026 | Full | Art. 15 protects expression, not facts |
| 34 | https://cms.law/en/deu/legal-updates/gema-vs.-openai-munich-regional-court-i-issues-landmark-copyright-decision | GEMA vs. OpenAI | CMS | 19 Nov 2025 | Full | TDM does not cover memorisation or regurgitation; user risk if publishing unchecked |
| 35 | https://legalblogs.wolterskluwer.com/copyright-blog/laion-round-2-machine-readable-but-still-not-actionable-the-lack-of-progress-on-tdm-opt-outs-part-1/ | LAION Round 2 | Kluwer Copyright Blog (P. Keller) | 17 Dec 2025 | Full | OLG Hamburg: machine-readable means machine-interpretable for blocking TDM |

---

## Unread or partly read sources

| Source | Reason |
|---|---|
| eur-lex.europa.eu: /eli/reg/2024/1689/oj, /TXT/HTML/?uri=OJ:L_202401689, /TXT/PDF/?uri=OJ:L_202401689, /eli/dir/2019/790/oj, /TXT/HTML/?uri=OJ:C_202606005 | Empty page returned each time |
| https://ec.europa.eu/newsroom/dae/redirection/document/131215 (adopted Art. 50 Guidelines PDF) | Returned as binary that could not be parsed. The harness saved the raw file locally, but my rules allow only web tools, so I did not open it. **Next step: read this PDF directly.** |
| https://ec.europa.eu/newsroom/dae/redirection/document/129555 (final Code PDF) and .../128275 (draft Guidelines PDF) | Not fetched; PDFs from this host come back as binary |
| https://www.twobirds.com/en/insights/2026/taking-the-eu-ai-act-to-practice-how-wrapping-a-thirdparty-model-can-trigger-the-output-marking-and | HTTP 402; read via the Conventus republication instead |
| https://www.twobirds.com/en/insights/2026/taking-the-eu-ai-act-to-practice-the-final-transparency-code-of-practice | HTTP 402; only a search snippet seen ("audible disclaimer at the start is mandatory") |
| https://www.taylorwessing.com/de/insights-and-events/insights/2025/11/gema-v-openai | HTTP 403 |
| AI Act Service Desk recital 136 (also 135 and 137) | HTTP 429 on 136; 135 and 137 not retried |
| artificialintelligenceact.eu Digital Omnibus page, characters 100,000 to 187,079 | Not read |
| Kennedys, Skarbiec, LetsLaw, 2eu.brussels (draft-Code audio details); podcast/TTS vendor blogs (article50.io, vois.so, z.tools and others); AG opinion text on InfoCuria; heise OLG Hamburg article | Seen only as search snippets or not fetched; nothing here rests on them except where labelled as a snippet |

---

## Red flags

- **No pages tried to instruct an AI reader.**
- **Conflicting adoption details for the Guidelines.** C(2026) 5054 of 20 July 2026 (ai-resources.eu, ishighriskai) versus C(2026) 7702 of 5 November 2026 and OJ C/2026/6005 of 12 November 2026 (modulos.ai). This is probably approval of content followed by formal adoption, but I could not verify it on EUR-Lex.
- **Guidelines paragraph numbers differ by one between secondary sources** (e.g. human review at 133 versus 134).
- **Several sources are vendor or compliance-tool marketing,** and some lawcel content is self-declared as AI-drafted. I avoided relying on vendor podcast/TTS blogs.
