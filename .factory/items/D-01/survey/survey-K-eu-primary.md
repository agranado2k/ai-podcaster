# Survey K — EU primary texts: AI Act (OJ), Digital Omnibus on AI, Art. 50 Guidelines, Code of Practice

Worker run: 2026-12-27. Tools: WebFetch, WebSearch, and Read only on PDFs that WebFetch said it had saved under the session `tool-results` folder. No runpod.io page was fetched.

## Summary

- **EUR-Lex still returns empty pages** on every route tried, including HTML, PDF, ALL, ELI, consolidated and OJ C. **The Publications Office Cellar works.** `publications.europa.eu/resource/celex/<CELEX>` answers 303 with a Cellar UUID. `…/cellar/<uuid>.0006.01/DOC_1` serves the English OJ PDF, which WebFetch saves locally so the Read tool can render it page by page. `…/cellar/<uuid>.0006.03/DOC_1` serves the English XHTML. That gave me the official OJ text of Reg. 2024/1689, Reg. 2026/1744 (Omnibus), Dir. 2019/790 and Reg. 2016/679.
- **The two Commission PDFs are now read.** The binary was saved to disk and read with the Read tool. The English Guidelines file at newsroom document 131215 is now **C(2026) 7702 final, "Brussels, 5.11.2026"**: "Communication from the Commission – Guidelines on the implementation of the transparency obligations for certain AI systems under Article 50 of Regulation (EU) 2024/1689". It is 50 pages plus a cover. The Code of Practice is newsroom document 129555: 38 pages, PDF metadata dated 10 June 2026.
- **The Omnibus (Reg. (EU) 2026/1744, OJ L 24.7.2026, in force on the 3rd day after publication) makes only two changes affecting Art. 50:**
  - Art. 50(7) is replaced. The Commission now assesses codes "taking utmost account of the opinion of the Board".
  - A new Art. 111(4) gives a grace period **to 2 December 2026** for Art. 50(2) marking, for generative systems placed on the market before 2 August 2026.
  - Art. 50(1)–(6), Art. 2(1)(c), Art. 2(12) and Art. 3(3), (4), (60) are **unchanged**, according to the Service Desk flags and the Omnibus amendment list I read.
  - Art. 99(4)(g) is unchanged, so the Art. 50 fine cap is still EUR 15 m / 3 %. The Omnibus adds Art. 99(6a), giving SMCs the "whichever is lower" rule.
- **Provider vs deployer (Guidelines §2.3, §2.4.3, §4.2.1).** These points cover third-country use, model modification, upstream marking and open-source; they matter for a UK operator:
  - Third-country providers and deployers are in scope where output is used in the Union. A deployer is caught where it "foresees dissemination and use of the AI outputs in the Union … including by posting deep fakes on the globally accessible internet".
  - A company that modifies an existing generative system "becomes a provider of the new system".
  - Providers "may rely on the marking solution implemented by an upstream model provider", but that reliance is "without prejudice to the responsibility of the provider of the AI system to demonstrate compliance".
  - Open-source systems that fall under Art. 50 must still comply. Open-source *components* that are not themselves an AI system are not subject to Art. 50.
- **Audio marking (Code §1, Measure 1.1).** Signatories "will implement a multi-layered marking approach … at least two layers": (1.1.1) digitally signed, time-stamped metadata where the format supports it, and (1.1.2) an imperceptible watermark. Fingerprinting or logging is optional and "not considered sufficient" alone. Detection must be made available (Measure 2.1). The robustness test covers "common alterations and adversarial attacks".
- **Audio-only disclosure of deep fakes (Code §2, Measures 1.1 and 1.2.3).**
  - A "short audible disclaimer in plain and simple natural language" goes "at the beginning of the deep fake itself", in the same language as the content or in English.
  - For "long-form or live exposure", reminders at regular intervals are added "where appropriate", "and at minimum after interruptions (e.g., by advertisements)".
  - Where a screen is available, a visual "AI" icon is added as well.
- **Human-review exception for public-interest text, Art. 50(4) 2nd subpara (Guidelines §6.2.3; Code §2 Commitment 4).**
  - It needs human review or editorial control, and "Fact-checking the accuracy of the content is a minimum requirement".
  - "Superficial, solely formal or procedural checks … automated review processes or cursory editorial approval" do not qualify.
  - Any substantive AI change made after sign-off voids the exception.
  - The person with editorial responsibility must be identified publicly; the Code asks for name, role and contact details.
  - The exception covers **text** only. It does not extend to audio or video deep fakes.
- **Deep fake examples that bear directly on an AI podcast (Guidelines p.36).**
  - A deep fake: "AI-generated audio involving voice cloning of a newspaper podcast's regular presenters and a guest interlocutor discussing some news events."
  - Not a deep fake: "AI voice replication for fictional characters … when there is no deception as to the identity of the narrators."

## Table of every URL tried

| # | URL | Result |
|---|---|---|
| 1 | https://eur-lex.europa.eu/eli/reg/2024/1689/oj/eng | Fetch OK but **empty page body** |
| 2 | https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32024R1689 | **Empty** |
| 3 | https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=OJ:L_202401689 | **Empty** (only "---" separators) |
| 4 | https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX:32024R1689 | **Empty** |
| 5 | https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:02024R1689-20260727 (consolidated) | **Empty** |
| 6 | https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=OJ:C_202606005 (Guidelines in OJ C) | **Empty** |
| 7 | http://data.europa.eu/eli/reg/2024/1689/oj | **HTTP 403 Forbidden** |
| 8 | http://publications.europa.eu/resource/celex/32024R1689 | **303** → cellar/dc8116a1-3fe6-11ef-865a-01aa75ed71a1/rdf/object/full |
| 9 | http://publications.europa.eu/resource/cellar/dc8116a1-3fe6-11ef-865a-01aa75ed71a1 | **303** → same RDF |
| 10 | …/cellar/dc8116a1-…/rdf/object/full | RDF/XML metadata, 5.1 M chars; no manifestation URIs in first 100k |
| 11 | …/cellar/dc8116a1-3fe6-11ef-865a-01aa75ed71a1.0006.01/DOC_1 | **WORKS**: English OJ PDF/A-2a, 2.5 MB, 144 pp, saved locally → read with Read tool |
| 12 | …/cellar/dc8116a1-3fe6-11ef-865a-01aa75ed71a1.0006.03/DOC_1 | **WORKS**: English XHTML (CONVEX), 1.26 M chars (only first 100k summarised; I used the PDF instead) |
| 13 | http://publications.europa.eu/resource/celex/32026R1744 | **303** → cellar/b459c07f-86fb-11f1-bf5e-01aa75ed71a1 |
| 14 | …/cellar/b459c07f-86fb-11f1-bf5e-01aa75ed71a1.0006.01/DOC_1 | **WORKS**: OJ PDF of Reg. 2026/1744, 41 pp, read with Read tool |
| 15 | http://publications.europa.eu/resource/celex/32019L0790 | **303** → cellar/214471fe-786e-11e9-9f05-01aa75ed71a1 |
| 16 | …/cellar/214471fe-…0006.02/DOC_1 | Formex XML **metadata only** (no article text) |
| 17 | …/cellar/214471fe-…0006.01/DOC_1 | **WORKS**: OJ L 130 PDF, read with Read tool |
| 18 | http://publications.europa.eu/resource/celex/32016R0679 | **303** → cellar/3e485e15-11bd-11e6-ba9a-01aa75ed71a1 |
| 19 | …/cellar/3e485e15-…0006.02/DOC_1 | Formex XML **metadata only** |
| 20 | …/cellar/3e485e15-…0006.01/DOC_1 | **WORKS**: OJ L 119 PDF, read with Read tool |
| 21 | https://digital-strategy.ec.europa.eu/en/library/guidelines-transparency-obligations-providers-and-deployers-ai-systems | OK. Published 20 July 2026, updated 5 Nov 2026. 23 language links; EN = newsroom doc 131215. No C-number on the page; no HTML or Word version |
| 22 | https://ec.europa.eu/newsroom/dae/redirection/document/131215 | Binary PDF (539.8 KB) **saved locally → read with Read tool**. It is C(2026) 7702 final, 5.11.2026 |
| 23 | https://digital-strategy.ec.europa.eu/en/policies/code-practice-ai-generated-content | OK. Last update 25 Nov 2026. Single PDF link = newsroom doc 129555; no HTML or Word version |
| 24 | https://ec.europa.eu/newsroom/dae/redirection/document/129555 | Binary PDF (1.2 MB, 38 pp) **saved locally → read with Read tool** |
| 25 | https://digital-strategy.ec.europa.eu/en/news/commission-publishes-guidelines-transparency-obligations-providers-and-deployers-certain-ai-systems | OK. Published 20 July 2026, updated 27 July 2026; no C-number |
| 26 | https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50 | OK (summarised only; tool limits quotes to 125 chars). Paragraph 7 flagged AMENDED; based on "EUR-Lex consolidated version … as at 27 July 2026" |
| 27 | https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-111 | OK. Para 4 NEW (2 Dec 2026 grace period) |
| 28 | https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-2 | OK. Paras 2 and 7 AMENDED, para 13 NEW; 1(c) and 12 unchanged |
| 29 | https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-3 | OK. Points 14 AMENDED, 14a and 14b NEW; (3), (4), (60) unchanged |
| 30 | WebSearch ×3 (Art. 50 guidelines; Code of Practice; Reg 2026/1744) | Results listed; used only to find URLs |

Not attempted: the op.europa.eu publication-detail search page. Cellar answered the same need. I did not try Word versions because the Commission pages link only PDFs.

**Working recipe for EUR-Lex text [inference, verified for 4 acts]:**
1. Fetch `http://publications.europa.eu/resource/celex/<CELEX>` and read the UUID from the 303 Location header.
2. Fetch `http://publications.europa.eu/resource/cellar/<UUID>.0006.01/DOC_1`. This returned the English PDF all four times. `.0006.03/DOC_1` returned XHTML for the AI Act.
3. Read the saved PDF with the Read tool's `pages` parameter.

The `.0006` suffix is the language expression. It was English in all four cases, but that is not guaranteed for other acts.

---

## Task 1 — verbatim quotes from the Official Journal

Source: Regulation (EU) 2024/1689, OJ L, 12.7.2024. Read as the PDF from Cellar URL #11; page numbers below are "x/144".

### Art. 2(1) (p. 45/144)
> 1. This Regulation applies to:
> (a) providers placing on the market or putting into service AI systems or placing on the market general-purpose AI models in the Union, irrespective of whether those providers are established or located within the Union or in a third country;
> (b) deployers of AI systems that have their place of establishment or are located within the Union;
> (c) providers and deployers of AI systems that have their place of establishment or are located in a third country, where the output produced by the AI system is used in the Union;
> (d) importers and distributors of AI systems;
> (e) product manufacturers placing on the market or putting into service an AI system together with their product and under their own name or trademark;
> (f) authorised representatives of providers, which are not established in the Union;
> (g) affected persons that are located in the Union.

Also Art. 2(10) and 2(12) (p. 46/144):
> 10. This Regulation does not apply to obligations of deployers who are natural persons using AI systems in the course of a purely personal non-professional activity.

> 12. This Regulation does not apply to AI systems released under free and open-source licences, unless they are placed on the market or put into service as high-risk AI systems or as an AI system that falls under Article 5 or 50.

### Art. 3 (pp. 46–50/144)
> (3) 'provider' means a natural or legal person, public authority, agency or other body that develops an AI system or a general-purpose AI model or that has an AI system or a general-purpose AI model developed and places it on the market or puts the AI system into service under its own name or trademark, whether for payment or free of charge;

> (4) 'deployer' means a natural or legal person, public authority, agency or other body using an AI system under its authority except where the AI system is used in the course of a personal non-professional activity;

> (9) 'placing on the market' means the first making available of an AI system or a general-purpose AI model on the Union market;

> (10) 'making available on the market' means the supply of an AI system or a general-purpose AI model for distribution or use on the Union market in the course of a commercial activity, whether in return for payment or free of charge;

> (11) 'putting into service' means the supply of an AI system for first use directly to the deployer or for own use in the Union for its intended purpose;

> (60) 'deep fake' means AI-generated or manipulated image, audio or video content that resembles existing persons, objects, places, entities or events and would falsely appear to a person to be authentic or truthful;

### Art. 50 in full (pp. 82–83/144), original 2024 text
> **Article 50 — Transparency obligations for providers and deployers of certain AI systems**
>
> 1. Providers shall ensure that AI systems intended to interact directly with natural persons are designed and developed in such a way that the natural persons concerned are informed that they are interacting with an AI system, unless this is obvious from the point of view of a natural person who is reasonably well-informed, observant and circumspect, taking into account the circumstances and the context of use. This obligation shall not apply to AI systems authorised by law to detect, prevent, investigate or prosecute criminal offences, subject to appropriate safeguards for the rights and freedoms of third parties, unless those systems are available for the public to report a criminal offence.
>
> 2. Providers of AI systems, including general-purpose AI systems, generating synthetic audio, image, video or text content, shall ensure that the outputs of the AI system are marked in a machine-readable format and detectable as artificially generated or manipulated. Providers shall ensure their technical solutions are effective, interoperable, robust and reliable as far as this is technically feasible, taking into account the specificities and limitations of various types of content, the costs of implementation and the generally acknowledged state of the art, as may be reflected in relevant technical standards. This obligation shall not apply to the extent the AI systems perform an assistive function for standard editing or do not substantially alter the input data provided by the deployer or the semantics thereof, or where authorised by law to detect, prevent, investigate or prosecute criminal offences.
>
> 3. Deployers of an emotion recognition system or a biometric categorisation system shall inform the natural persons exposed thereto of the operation of the system, and shall process the personal data in accordance with Regulations (EU) 2016/679 and (EU) 2018/1725 and Directive (EU) 2016/680, as applicable. This obligation shall not apply to AI systems used for biometric categorisation and emotion recognition, which are permitted by law to detect, prevent or investigate criminal offences, subject to appropriate safeguards for the rights and freedoms of third parties, and in accordance with Union law.
>
> 4. Deployers of an AI system that generates or manipulates image, audio or video content constituting a deep fake, shall disclose that the content has been artificially generated or manipulated. This obligation shall not apply where the use is authorised by law to detect, prevent, investigate or prosecute criminal offence. Where the content forms part of an evidently artistic, creative, satirical, fictional or analogous work or programme, the transparency obligations set out in this paragraph are limited to disclosure of the existence of such generated or manipulated content in an appropriate manner that does not hamper the display or enjoyment of the work.
>
> Deployers of an AI system that generates or manipulates text which is published with the purpose of informing the public on matters of public interest shall disclose that the text has been artificially generated or manipulated. This obligation shall not apply where the use is authorised by law to detect, prevent, investigate or prosecute criminal offences or where the AI-generated content has undergone a process of human review or editorial control and where a natural or legal person holds editorial responsibility for the publication of the content.
>
> 5. The information referred to in paragraphs 1 to 4 shall be provided to the natural persons concerned in a clear and distinguishable manner at the latest at the time of the first interaction or exposure. The information shall conform to the applicable accessibility requirements.
>
> 6. Paragraphs 1 to 4 shall not affect the requirements and obligations set out in Chapter III, and shall be without prejudice to other transparency obligations laid down in Union or national law for deployers of AI systems.
>
> 7. The AI Office shall encourage and facilitate the drawing up of codes of practice at Union level to facilitate the effective implementation of the obligations regarding the detection and labelling of artificially generated or manipulated content. The Commission may adopt implementing acts to approve those codes of practice in accordance with the procedure laid down in Article 56 (6). If it deems the code is not adequate, the Commission may adopt an implementing act specifying common rules for the implementation of those obligations in accordance with the examination procedure laid down in Article 98(2).

**Art. 50(7) as replaced by Reg. (EU) 2026/1744, Art. 1 point (20)** (Omnibus OJ PDF p. 22/41):
> '7. The Commission shall encourage and facilitate the drawing up of codes of practice at Union level to facilitate the effective implementation of the obligations regarding the detection, marking and labelling of artificially generated or manipulated content. The Commission, taking utmost account of the opinion of the Board, shall assess whether adherence to those codes of practice is adequate to ensure compliance with the obligations laid down in paragraphs 2 and 4 of this Article, in accordance with the procedure laid down in Article 56(6). If it deems the code of practice to be inadequate, the Commission may adopt an implementing act specifying common rules for the implementation of those obligations in accordance with the examination procedure laid down in Article 98(2).';

### Recitals 132–137 (pp. 33–35/144)
> (132) Certain AI systems intended to interact with natural persons or to generate content may pose specific risks of impersonation or deception irrespective of whether they qualify as high-risk or not. In certain circumstances, the use of these systems should therefore be subject to specific transparency obligations without prejudice to the requirements and obligations for high-risk AI systems and subject to targeted exceptions to take into account the special need of law enforcement. In particular, natural persons should be notified that they are interacting with an AI system, unless this is obvious from the point of view of a natural person who is reasonably well-informed, observant and circumspect taking into account the circumstances and the context of use. When implementing that obligation, the characteristics of natural persons belonging to vulnerable groups due to their age or disability should be taken into account to the extent the AI system is intended to interact with those groups as well. Moreover, natural persons should be notified when they are exposed to AI systems that, by processing their biometric data, can identify or infer the emotions or intentions of those persons or assign them to specific categories. Such specific categories can relate to aspects such as sex, age, hair colour, eye colour, tattoos, personal traits, ethnic origin, personal preferences and interests. Such information and notifications should be provided in accessible formats for persons with disabilities.

> (133) A variety of AI systems can generate large quantities of synthetic content that becomes increasingly hard for humans to distinguish from human-generated and authentic content. The wide availability and increasing capabilities of those systems have a significant impact on the integrity and trust in the information ecosystem, raising new risks of misinformation and manipulation at scale, fraud, impersonation and consumer deception. In light of those impacts, the fast technological pace and the need for new methods and techniques to trace origin of information, it is appropriate to require providers of those systems to embed technical solutions that enable marking in a machine readable format and detection that the output has been generated or manipulated by an AI system and not a human. Such techniques and methods should be sufficiently reliable, interoperable, effective and robust as far as this is technically feasible, taking into account available techniques or a combination of such techniques, such as watermarks, metadata identifications, cryptographic methods for proving provenance and authenticity of content, logging methods, fingerprints or other techniques, as may be appropriate. When implementing this obligation, providers should also take into account the specificities and the limitations of the different types of content and the relevant technological and market developments in the field, as reflected in the generally acknowledged state of the art. Such techniques and methods can be implemented at the level of the AI system or at the level of the AI model, including general-purpose AI models generating content, thereby facilitating fulfilment of this obligation by the downstream provider of the AI system. To remain proportionate, it is appropriate to envisage that this marking obligation should not cover AI systems performing primarily an assistive function for standard editing or AI systems not substantially altering the input data provided by the deployer or the semantics thereof.

> (134) Further to the technical solutions employed by the providers of the AI system, deployers who use an AI system to generate or manipulate image, audio or video content that appreciably resembles existing persons, objects, places, entities or events and would falsely appear to a person to be authentic or truthful (deep fakes), should also clearly and distinguishably disclose that the content has been artificially created or manipulated by labelling the AI output accordingly and disclosing its artificial origin. Compliance with this transparency obligation should not be interpreted as indicating that the use of the AI system or its output impedes the right to freedom of expression and the right to freedom of the arts and sciences guaranteed in the Charter, in particular where the content is part of an evidently creative, satirical, artistic, fictional or analogous work or programme, subject to appropriate safeguards for the rights and freedoms of third parties. In those cases, the transparency obligation for deep fakes set out in this Regulation is limited to disclosure of the existence of such generated or manipulated content in an appropriate manner that does not hamper the display or enjoyment of the work, including its normal exploitation and use, while maintaining the utility and quality of the work. In addition, it is also appropriate to envisage a similar disclosure obligation in relation to AI-generated or manipulated text to the extent it is published with the purpose of informing the public on matters of public interest unless the AI-generated content has undergone a process of human review or editorial control and a natural or legal person holds editorial responsibility for the publication of the content.

> (135) Without prejudice to the mandatory nature and full applicability of the transparency obligations, the Commission may also encourage and facilitate the drawing up of codes of practice at Union level to facilitate the effective implementation of the obligations regarding the detection and labelling of artificially generated or manipulated content, including to support practical arrangements for making, as appropriate, the detection mechanisms accessible and facilitating cooperation with other actors along the value chain, disseminating content or checking its authenticity and provenance to enable the public to effectively distinguish AI-generated content.

> (136) The obligations placed on providers and deployers of certain AI systems in this Regulation to enable the detection and disclosure that the outputs of those systems are artificially generated or manipulated are particularly relevant to facilitate the effective implementation of Regulation (EU) 2022/2065. This applies in particular as regards the obligations of providers of very large online platforms or very large online search engines to identify and mitigate systemic risks that may arise from the dissemination of content that has been artificially generated or manipulated, in particular the risk of the actual or foreseeable negative effects on democratic processes, civic discourse and electoral processes, including through disinformation. The requirement to label content generated by AI systems under this Regulation is without prejudice to the obligation in Article 16(6) of Regulation (EU) 2022/2065 for providers of hosting services to process notices on illegal content received pursuant to Article 16(1) of that Regulation and should not influence the assessment and the decision on the illegality of the specific content. That assessment should be performed solely with reference to the rules governing the legality of the content.

> (137) Compliance with the transparency obligations for the AI systems covered by this Regulation should not be interpreted as indicating that the use of the AI system or its output is lawful under this Regulation or other Union and Member State law and should be without prejudice to other transparency obligations for deployers of AI systems laid down in Union or national law.

### Art. 99, as it applies to Art. 50 (p. 115–116/144)
> 1. In accordance with the terms and conditions laid down in this Regulation, Member States shall lay down the rules on penalties and other enforcement measures, which may also include warnings and non-monetary measures, applicable to infringements of this Regulation by operators, and shall take all measures necessary to ensure that they are properly and effectively implemented, thereby taking into account the guidelines issued by the Commission pursuant to Article 96. The penalties provided for shall be effective, proportionate and dissuasive. They shall take into account the interests of SMEs, including start-ups, and their economic viability.

> 4. Non-compliance with any of the following provisions related to operators or notified bodies, other than those laid down in Articles 5, shall be subject to administrative fines of up to EUR 15 000 000 or, if the offender is an undertaking, up to 3 % of its total worldwide annual turnover for the preceding financial year, whichever is higher: […] (g) transparency obligations for providers and deployers pursuant to Article 50.

> 6. In the case of SMEs, including start-ups, each fine referred to in this Article shall be up to the percentages or amount referred to in paragraphs 3, 4 and 5, whichever thereof is lower.

Omnibus changes (Reg. 2026/1744 Art. 1 point (38), p. 35/41):
- Art. 99(1) is replaced. The new text adds "administrative fines" to the list of measures and "SMCs" to the interests considered.
- In para 4, new point (da) "obligations of providers and operators pursuant to Article 25(2) and (4)" is inserted. Point (g) is unchanged.
- New para 6a: "In the case of SMCs, each fine referred to in paragraphs 4 and 5 shall be up to the percentages or amount referred to therein, whichever is lower."

### Art. 113 (p. 123/144), original
> This Regulation shall enter into force on the twentieth day following that of its publication in the Official Journal of the European Union.
> It shall apply from 2 August 2026.
> However:
> (a) Chapters I and II shall apply from 2 February 2025;
> (b) Chapter III Section 4, Chapter V, Chapter VII and Chapter XII and Article 78 shall apply from 2 August 2025, with the exception of Article 101;
> (c) Article 6(1) and the corresponding obligations in this Regulation shall apply from 2 August 2027.

Omnibus (Art. 1 point (40), p. 35/41):
- Point (a) is replaced, so that Art. 5(1) first subpara points (ba) and (bb) and Art. 5(1a) and (1b) apply from 2 December 2026.
- Point (c) is replaced. Chapter III Sections 1–3 apply from "(i) 2 December 2027 as regards AI systems classified as high-risk pursuant to Article 6(2) and Annex III; and (ii) 2 August 2028 as regards … Article 6(1) and Annex I".
- New point (d): "Articles 102 to 110 shall apply from 27 July 2026."
- **Art. 50 keeps its 2 August 2026 date** [inference: the third paragraph's exceptions do not mention Chapter IV].

**New Art. 111(4)** (Omnibus Art. 1 point (39)(b), p. 35/41):
> '4. Providers of AI systems, including general-purpose AI systems, generating synthetic audio, image, video or text content, that have been placed on the market before 2 August 2026 shall take the necessary steps in order to comply with Article 50(2) by 2 December 2026.';

**Omnibus Art. 4** (p. 41/41): "This Regulation shall enter into force on the third day following that of its publication in the Official Journal of the European Union." Published OJ L 24.7.2026; "Done at Strasbourg, 8 July 2026".

### Directive (EU) 2019/790 (OJ L 130, 17.5.2019; Cellar PDF #17)
Art. 4 (L 130/113–114):
> 1. Member States shall provide for an exception or limitation to the rights provided for in Article 5(a) and Article 7(1) of Directive 96/9/EC, Article 2 of Directive 2001/29/EC, Article 4(1)(a) and (b) of Directive 2009/24/EC and Article 15(1) of this Directive for reproductions and extractions of lawfully accessible works and other subject matter for the purposes of text and data mining.
> 2. Reproductions and extractions made pursuant to paragraph 1 may be retained for as long as is necessary for the purposes of text and data mining.
> 3. The exception or limitation provided for in paragraph 1 shall apply on condition that the use of works and other subject matter referred to in that paragraph has not been expressly reserved by their rightholders in an appropriate manner, such as machine-readable means in the case of content made publicly available online.
> 4. This Article shall not affect the application of Article 3 of this Directive.

Art. 15 (L 130/118–119):
> 1. Member States shall provide publishers of press publications established in a Member State with the rights provided for in Article 2 and Article 3(2) of Directive 2001/29/EC for the online use of their press publications by information society service providers.
> The rights provided for in the first subparagraph shall not apply to private or non-commercial uses of press publications by individual users.
> The protection granted under the first subparagraph shall not apply to acts of hyperlinking.
> The rights provided for in the first subparagraph shall not apply in respect of the use of individual words or very short extracts of a press publication.
> 2. The rights provided for in paragraph 1 shall leave intact and shall in no way affect any rights provided for in Union law to authors and other rightholders, in respect of the works and other subject matter incorporated in a press publication. […]
> 4. The rights provided for in paragraph 1 shall expire two years after the press publication is published. That term shall be calculated from 1 January of the year following the date on which that press publication is published.
> Paragraph 1 shall not apply to press publications first published before 6 June 2019.
> 5. Member States shall provide that authors of works incorporated in a press publication receive an appropriate share of the revenues that press publishers receive for the use of their press publications by information society service providers.

Art. 2(4) "press publication" (L 130/113), for context: "(c) is published in any media under the initiative, editorial responsibility and control of a service provider."

### Regulation (EU) 2016/679 GDPR (OJ L 119, 4.5.2016; Cellar PDF #20)
Art. 3 (L 119/32–33):
> 1. This Regulation applies to the processing of personal data in the context of the activities of an establishment of a controller or a processor in the Union, regardless of whether the processing takes place in the Union or not.
> 2. This Regulation applies to the processing of personal data of data subjects who are in the Union by a controller or processor not established in the Union, where the processing activities are related to:
> (a) the offering of goods or services, irrespective of whether a payment of the data subject is required, to such data subjects in the Union; or
> (b) the monitoring of their behaviour as far as their behaviour takes place within the Union.
> 3. This Regulation applies to the processing of personal data by a controller not established in the Union, but in a place where Member State law applies by virtue of public international law.

Art. 85 (L 119/83–84):
> 1. Member States shall by law reconcile the right to the protection of personal data pursuant to this Regulation with the right to freedom of expression and information, including processing for journalistic purposes and the purposes of academic, artistic or literary expression.
> 2. For processing carried out for journalistic purposes or the purpose of academic artistic or literary expression, Member States shall provide for exemptions or derogations from Chapter II (principles), Chapter III (rights of the data subject), Chapter IV (controller and processor), Chapter V (transfer of personal data to third countries or international organisations), Chapter VI (independent supervisory authorities), Chapter VII (cooperation and consistency) and Chapter IX (specific data processing situations) if they are necessary to reconcile the right to the protection of personal data with the freedom of expression and information.
> 3. Each Member State shall notify to the Commission the provisions of its law which it has adopted pursuant to paragraph 2 and, without delay, any subsequent amendment law or amendment affecting them.

[inference] This is the EU GDPR as published in 2016. The UK applies its own "UK GDPR" and the Data Protection Act 2018; this report did not read either.

---

## Task 2 — Commission documents on Art. 50

### 2A. Guidelines: C(2026) 7702 final, Brussels 5.11.2026
Source: newsroom doc 131215, saved PDF, read pages 1–4, 6–11, 21–30, 34–51. Title page: "COMMUNICATION FROM THE COMMISSION — Guidelines on the implementation of the transparency obligations for certain AI systems under Article 50 of Regulation (EU) 2024/1689 (the 'AI Act')". Page numbers below are the document's printed numbers.

**Status / dates**
- §1(2), p.3: "These transparency obligations apply two years after the entry into force of the AI Act, i.e. as from 2 August 2026."
- §1(3): "Pursuant to Article 96(1)(d) AI Act, these Commission Guidelines are issued with the aim to serve as practical guidance…"
- §1(5): "These Guidelines are non-binding. Any authoritative interpretation of the AI Act may ultimately only be given by the Court of Justice of the European Union ('CJEU')."
- §8.4(153), p.50: "Regulation amending the AI Act (the AI Omnibus), which has been recently adopted by the Union legislature, envisages a targeted grandfathering rule only with regard to the marking and detection obligations under Article 50(2) AI Act for generative AI systems placed on the market or put into service before 2 August 2026. It gives providers of those existing systems a transitional period to bring their systems in conformity by 2 December 2026. Systems that are partly interactive and partly generative may benefit from this transitional period only with regard to the marking obligation under Article 50(2) AI Act, while compliance with the disclosure obligation for AI systems directly interacting with natural persons must be ensured as of 2 August 2026."
- §8.4(154): "AI-generated or manipulated outputs … which have been generated or manipulated before 2 August 2026 do not need to be marked or labelled retroactively. … Conversely, if texts that have been generated or manipulated before 2 August 2026 are published on or after that date, they need to be labelled."

**Provider vs deployer; third-country; modified or third-party systems** (§2.3, pp.5–7)
- (10): "Providers established or located outside the Union are also subject to the AI Act if the output of their AI system is used in the Union (4). However, incidental, unforeseeable or unauthorised downstream use should not alone trigger the application of the obligations to such third country providers of interactive or generative AI systems that are not placed on the market or put into service in the Union, without prejudice to the powers for competent market surveillance authorities to consider their outputs as non-compliant with the AI Act." Footnote (4): "Article 2(1)(c) and recital 22 AI Act."
- Box: "Another example of a provider is a company or another organisation (e.g. a public authority) that has developed an interactive AI system (e.g. chatbot) in-house and puts it into service in the Union for its own use and under its name or trademark."
- Box (p.6): "If a company takes an already existing generative AI system placed on the market by another provider and modifies that system (e.g. with new training data), which it afterwards puts into service under its own name or trade market, then that company becomes a provider of the new system without prejudice to the responsibility of the provider of the initial AI system for the latter."
- (12): "The 'authority' over an AI system should be understood as assuming responsibility over the decision to deploy the system and over the manner of the actual use of the system (including its outputs). It does not necessarily require technical control over the operation of the AI system…"
- (13): "Deployers fall within the scope of the transparency obligations in Article 50(3) and (4) AI Act if their place of establishment or location is within the Union, or if they are established or located in a third country where the output of the AI system is used in the Union (6). In the latter case, the transparency obligations apply to entities located or established outside the Union where the deployer itself foresees dissemination and use of the AI outputs in the Union (i.e. by directing or authorising distribution within the Union, including by posting deep fakes on the globally accessible internet). However, third country deployers are not bound by the transparency obligations where the content of the AI system reaches audiences in the Union through channels that are unforeseeable and outside their control."
- Box (p.6): "For example, a media outlet established in the Union, whose editors use an AI system to support their written coverage of current events with AI-generated text publications on matters of public interests posted on a globally accessible website, is a deployer falling within the scope of the AI Act. Similarly, a company established in a third country that uses an AI system to generate a deep fake of a celebrity featured in an advertisement displayed in the Union is also a deployer falling within the scope of the AI Act."
- (15), p.7: "Operators (e.g. providers and deployers) may fulfil more than one role concurrently in relation to an AI system. For example, a company might develop an in-house generative AI system and use it for the generation of deep fakes. In such a case, it will qualify as both a provider and a deployer that must ensure compliance with the machine-readable marking obligations under Article 50(2) and the requirements for a clear and perceivable labelling of the deep fakes under Article 50(4) AI Act."
- (16): hosting services, online platforms and broadcasters that only disseminate are "not deployers within the meaning of the AI Act" but are "strongly encouraged to preserve the marking and labelling".

**Personal use** (§2.4.1, p.8): "(19) … Any activity through which natural persons gain an economic benefit on a regular basis or are otherwise involved in a professional, business, trade, occupational or freelance activity should be considered as a 'professional' activity."

**Open source** (§2.4.3, p.9)
- (23): "According to Article 2(12) AI Act, AI systems released under free and open-source licences are outside the scope of the AI Act provided they do not fall under the prohibitions of Article 5 AI Act or the transparency obligations of Article 50 AI Act, or they are not classified as high-risk (11). This means that providers and deployers of open-source AI systems within the scope of Article 50 AI Act still need to ensure compliance with their respective transparency obligations."
- (24): "By contrast, providers of free and open-source AI components that cover software, data, models, tools, services or processes for customisation and integration into an AI system and that do not constitute in themselves (in part or in whole) an AI system, are not subject to the transparency obligations in Article 50 AI Act. Providers of such systems are nevertheless encouraged to design those models, components, and services in a manner described in point 27 below, insofar as this is proportionate and feasible."

**GPAI models / upstream** (§2.6, p.10)
- (27): "Article 50 AI Act does not explicitly apply to GPAI models. However, if an interactive or generative AI system that falls within scope of Article 50(1) or (2) AI Act is built upon a GPAI model provided by the same provider, the transparency measures set out in these Guidelines could also be implemented at the model level (see also Section 4 below). Furthermore, while they fall outside the scope of Article 50 AI Act, providers of other GPAI models and of other generative AI models are also encouraged to implement appropriate transparency measures at the model level … This is particularly beneficial to facilitate compliance by downstream AI system providers with their obligations under Article 50(1) and (2) AI Act…"

**Art. 50(2) scope, audio, mixed content** (§4.1, pp.21–22)
- (59): "…Article 50(2) AI Act does not require that the content is solely AI-generated or manipulated. Content that is mixed with human-created material also qualifies as synthetic content, if manipulated or generated in one of the modalities referred to in Article 50(2) AI Act."
- (60), audio: "Audio refers to a time-varying signal encoding sound that is capable of being perceived through hearing by humans. This may cover speech, instrumental music or other audio signals."
- (68), outside scope: "Outputs that are only used in closed loop environments in industrial and product development workflows (for example for film, animation, games or advertising production), unless they are the final output of the AI system in the form of AI-generated or manipulated text, audio, image or video content. In those cases, only the final output from workflow stages has to be marked and detectable."

**Marking, detection, and reliance on upstream marking** (§4.2, pp.24–27)
- (70): "Fulfilling only one element (e.g. for machine-readable marking of outputs without the means for their detection being available) will not suffice to comply with that provision."
- (71): "The scope of the marking obligation is limited to implementing marks in a machine-readable format. … Perceptible marks and labels are not excluded as a complementary measure…"
- (72): "providers may rely on a single marking technique or a combination of techniques, so long as their overall technical solution is machine-readable and meets the requirements for effectiveness, interoperability, robustness and reliability to the legally required degree…"
- (73): "…providers are not required to record or keep a full provenance chain containing information on content origin and modifications…"
- (74): "Providers may implement the marking solution for the outputs at different stages of the value chain (e.g. post hoc after content generation at the level of the AI system, at the level of the underlying AI model or integrated in the AI system's inference process). They may rely on the marking solution implemented by an upstream model provider or a third party providing the solution (e.g. as an open standard or a specialised service) to the extent that the marking solution is compliant with Article 50(2) AI Act. Such reliance is without prejudice to the responsibility of the provider of the AI system to demonstrate compliance with Article 50(2) AI Act."
- (76): "To ensure full interoperability, providers must rely on publicly-available industry standard detection solutions that allow any third party to implement detection that is ideally locally executable on the digital device… Where such standards are not available … the provider may rely on its own detection solution or on a third party or shared detection solution, so long as those solutions ensure interoperability…"
- (78): "If the provider of the AI system depends on another actor for the provision or access to a detection solution, it must ensure that the detection solution complies with Article 50(2) and (5) AI Act…"
- (79), robustness: "Robustness refers to the capability of the technical solution to accurately identify and distinguish AI-generated or manipulated content produced by the provider's AI system from other content under varying conditions, covering both common alterations and adversarial attacks."
- (81): "Technical feasibility is an objective notion that is not dependent on the specific resources and capabilities of individual providers."
- (84): "In light of Article 50(7) AI Act, providers may rely on a code of practice, assessed as adequate pursuant to that provision to demonstrate compliance with the marking and detection obligations in Article 50(2) and (5) AI Act…"

**Art. 50(2) exceptions, with audio examples** (§4.3, pp.28–29)
- Standard-editing examples (not marked) include: "Formatting, format conversions, technical compression, noise reduction or removal for enhanced clarity…"; "Rescaling of a video clip, dynamic range compression and equalisation…"; "Transcriptions of conversations; AI-generated content that only transforms authentic human input through assistive technologies allowing persons with disabilities to communicate (e.g., … customized neural voices (CNV))…"
- Must be marked: "AI-generated summaries of text; paraphrasing or rewriting text that changes style, structure and meaning beyond mere grammatical and minor stylistic correction"; "Synthesis of realistic speech in a specific person's voice, or generation of realistic video depicting events that did not occur…"
- (94): "…for the purpose of marking and detection the information related to the creator of the content should not be processed and any other personal data processed should be deleted as soon as the purpose of detection is fulfilled…"

**Deep fakes vs text; audio examples** (§6.1, pp.33–40)
- (111): "Article 50(4) AI Act lays down two separate obligations addressed to deployers of generative AI systems requiring clear and distinguishable disclosures of (i) deep fakes and (ii) AI-generated or manipulated text published with the purpose of informing the public on matters of public interest except in defined cases. These labelling obligations apply in addition and without prejudice to the obligations for machine-readable marking and detection under Article 50(2) AI Act…"
- (113)(iii): "'Persons' is to be understood as realistic, human beings (including digital replicas of real persons, realistic AI-generated human avatars or personas, and personal characteristics or expressions, such as image, voice, behaviour, performances etc.)."
- (113)(ii): "…it is sufficient for simulated persons, objects, places, entities or events to resemble someone or something that exists, can plausibly exist or could have plausibly existed in reality to be considered a deep fake…"
- (114): "…this assessment is objective and does not require the intention of the deployer to deceive or mislead…"
- Box p.36, deep fakes: "AI-generated audio involving voice cloning of a newspaper podcast's regular presenters and a guest interlocutor discussing some news events."
- Box p.36, not deep fakes: "AI voice replication for fictional characters (e.g., for audiobooks, games or animation) when there is no deception as to the identity of the narrators." and "AI-manipulated radio broadcast adjusting technical audio parameters (e.g. normalising volume levels, noise reduction, audio compression) without altering the actual words spoken by speakers or their way of speaking."
- (117): "Labelling or disclosure methods applied in accordance with Article 50(4), first subparagraph, AI Act should be understandable and perceivable by natural persons (e.g. with visible or audible labels), without them needing to rely on any specific technical tools or performing dedicated actions. Therefore, deployers cannot rely on the machine-readable marking embedded in the content by the provider under Article 50(2) AI Act…"
- (122): "…the condition that content should 'evidently' fall in one of the above content categories excludes content from the scope of those content categories if its nature is exclusively informative or commercial and is recognisable as such (e.g. news reporting). … When the deep fake combines multiple characters (e.g. informative and creative), the informative character should always prevail and require compliance with the standard labelling requirements."
- (127) and (129): deep fakes of identifiable living persons engage data protection law; "deployers will also need to comply with relevant legal regimes protecting personality rights over personal images or voices."

**Public-interest text and the human review / editorial responsibility exemption** (§6.2, pp.41–45)
- (131)(i): "…the text should be accessible by an indeterminate, fairly large number of unrelated, potential readers simultaneously and/or successively, whether or not against payment (e.g. subscriptions)…"
- (131)(iii): public-interest topics include "…public health, environmental protection, consumer safety, and any economic, financial, political, scientific, or cultural development that may be relevant subject of public debate."
- Box p.42, in scope: "AI-generated summary of a human-authored article on a newspaper's website discussing a recent decision by a town council." Out of scope: "News summary generated by a chatbot that is only available to the user that prompted the chatbot."
- (132): "…labelling or disclosure methods (including disclaimers) applied in accordance with Article 50(4), second subparagraph, AI Act should also be clear and perceivable by natural persons (e.g. visible or audible measures)…"
- (133): "…two cumulative conditions are met: (i) the AI generated or manipulated text must have undergone human review or editorial control and (ii) a legal or natural person must hold editorial responsibility for the publication. Where relevant, deployers may rely on relevant applicable professional or deontological standards…"
- (134): "Human review refers to the deliberate examination of the substance of the content by one or more natural persons possessing relevant knowledge and professional judgement pertaining to the subject matter under scrutiny (e.g. academic peer review or professional validation chains). Fact-checking the accuracy of the content is a minimum requirement that should be part of that review. Editorial control refers to the control exercised in practice by a responsible editorial entity (e.g. an editor-in-chief) over the content having the authority to approve, alter or reject the substance of the text based on substantive grounds (incl. fact-checking of information and ensuring the trustworthiness of sources)."
- (135): "Superficial, solely formal or procedural checks (e.g. spell-checking or grammatical correction), the mere existence of an editorial policy, automated review processes or cursory editorial approval without substantive engagement by the human reviewer or the editorial entity, cannot fulfil the conditions for human review or editorial control for the purposes of this exception."
- (136): "Where AI systems are used to modify, supplement, or reformulate content following editorial sign-off, the resulting content must be treated as AI-generated or manipulated for the purposes of Article 50(4) AI Act. Any substantive AI intervention occurring after the human review or editorial control process has taken place will therefore cause the exception to become void."
- (138): "…the identity and contact details of the legal person, the natural person or the function with editorial responsibility should be made publicly available on an easily findable location (if not yet otherwise available). This can happen online through e.g. a website's terms and conditions or other user-facing legal information."
- Box p.44, qualifying: "AI-supported translation of a human-written article whereby the translation has undergone human review." Box p.45, not qualifying: "AI-generated articles that are reviewed and edited by another AI system and where a human editor performs a mere superficial, grammatical check before publication."
- (140): editorial responsibility "should therefore be interpreted in line with the existing media acquis, notwithstanding the fact that it remains a distinct concept that may also apply in broader contexts and to other deployers…" (refers to EMFA Art. 2(8)).

**Timing and position of disclosure** (§7, pp.45–47)
- (142): "Information will not be considered to be provided in a clear and distinguishable manner where it can be easily overlooked or missed … (e.g. only included as part of a manual or hidden under layers of menu options on an online interface, part of terms of use that are often not read by users)."
- (143): "As regards AI-generated or manipulated content falling within the scope of Article 50(2) and (4) AI Act, the information obligation applies to each output of an AI system with respect to any natural person exposed to the content. … However, if it is reasonably foreseeable that persons may not perceive content from its beginning, then only disclosure at the beginning of content does not adequately inform those persons and should be complemented with disclosure at later moments, where possible."
- Box p.47: "First exposure: at the start of a video featuring a deep fake, at the start of an AI-generated or manipulated text publication on matters of public interest…"

**Enforcement and penalties** (§8, pp.47–49)
- (147): "…adherence to a code of practice that is deemed adequate is a straightforward, predictable, and legally certain way of demonstrating compliance."
- (148): non-signatories "should carry out a gap analysis that compares the measures they have implemented with the measures set out by a code of practice that is assessed as adequate."
- (152): "Provider and deployers that do not comply with the applicable transparency obligations laid down in Article 50 AI Act may be fined up to EUR 15 000 000 or, if the offender is an undertaking, up to 3% of its total worldwide annual turnover for the preceding financial year, whichever is higher. … In the case of small and medium-sized enterprises (SMEs), including start-ups, each fine shall be up to the above percentages or amount, whichever is lower."
- Footnote (43) p.48 cites the Code "published on 10 June 2026".

### 2B. Code of Practice on Transparency of AI-Generated Content (final)
Source: newsroom doc 129555, saved PDF of 38 pp, read pages 1–12, 17, 26–33, 35–36. Cover: "Code of Practice on Transparency of AI-Generated Content". The chairs and vice-chairs are named on the cover; their names are omitted here. The Commission page (#23) says the final code was published on 10 June 2026. The Guidelines (§8.1) and the WebSearch results describe Commission and AI Board adequacy findings of July 2026; I did not read the Commission opinion itself.

**Legal status** (p.5): "…adherence to the Code does not constitute conclusive evidence of compliance with these obligations…"

**Model providers and downstream providers** (p.7): "Without prejudice to the primary responsibility of providers of generative AI systems under Article 50(2) AI Act, providers of generative AI models that are placed on the Union market independently from AI systems and third-party providers of marking and detection solutions may also, on a voluntary basis, adhere to the Code to demonstrate that their marking and detection solutions comply with the requirements of Article 50(2) and (5) AI Act and this Section of the Code, with a view to facilitating compliance by downstream providers of AI systems built on those models and/or using third parties' marking and detection solutions."

Terms (p.7): "'will' is used for mandatory measures under the Code that need to be met for the Signatory to be compliant with Article 50(2) and (5) AI Act…"

**Measure 1.1: layered marking** (p.8)
- "So long as no single marking technique can, under the state of the art, ensure by itself compliance with the four requirements in Article 50(2) AI Act of effectiveness, interoperability, robustness, and reliability for audio, images, video, and containerised text, in particular for content that can be disseminated online, Signatories will implement a multi-layered marking approach to ensure that the outputs of their generative AI systems are marked with at least two layers of machine-readable marking, as specified in Sub-measures 1.1.1 and 1.1.2 below."
- "…given that free-form text cannot transport metadata, a single-layer of marking as described in Sub-measure 1.1.2 is considered sufficient…"
- p.9: "The marking techniques may be implemented at different stages of the value chain (e.g., by the provider of the AI system itself or by an upstream model provider) and may also be provided by third parties … Signatories may rely on those third-party technical solutions without prejudice to the Signatories' own responsibility under the AI Act and the Code to ensure that the outputs of their AI systems are suitably and compliantly marked."

**Sub-measure 1.1.1: digitally signed metadata** (p.9): "If content is generated, manipulated or exported in a data format that supports attaching metadata (e.g., an audio, image, video, or containerised text), Signatories will record information in the metadata on whether the content is AI-generated or manipulated. All recorded information will be digitally signed and time-stamped (on systems where time information is available) in a secure and tamper-evident manner. Signatories will adopt means for ensuring the secure usage of the signing certificates and the confidentiality of the associated private keys, except in circumstances where the deployment context does not permit the secure handling or provisioning of the key, for example in a local deployment scenario."

**Sub-measure 1.1.2: imperceptible watermark** (p.9)
- "Signatories will ensure that AI-generated or manipulated content is marked with an imperceptible watermark, with the exception of very short text. … The imperceptible watermark will be embedded within the content in a manner that is difficult for it to be separated from the content. The watermark is intended to serve as a robust mechanism to complement the digitally signed metadata under Sub-measure 1.1.1."
- "Signatories who provide generative AI models are encouraged to implement watermarking at the model level and to enable the smooth integration of the watermarking at the AI system's inference process, to facilitate compliance of downstream providers…"

**Sub-measure 1.1.3: fingerprinting or logging (optional)** (pp.9–10): "…fingerprinting approaches may be preferable for audio and visual content. … However, relying on fingerprinting or logging alone is not considered sufficient to meet the quality requirements…"

**Measure 1.2: non-removal; open source** (p.10): "…include in the acceptable use policy, terms and conditions or the documentation accompanying their generative AI system a prohibition of the intentional removal of or tampering with metadata markings by deployers or any other third party. … For AI systems and models provided under free and open-source licenses, it is sufficient for Signatories to alert users to this best practice in the documentation accompanying the AI system or model, without prejudice to the free and open-source nature of the license."

**Measure 1.3: provenance (optional)** (p.11): Signatories are "encouraged to add or record … the name of the AI system, the company name of the AI provider, and a timestamp…"

**Measure 2.1: detection** (p.12): "Signatories will make available a detection solution, composed of one or more detection mechanisms, to enable deployers, users of their generative AI system, third-party integrators, end-users exposed to the content, and other legitimate parties … to verify whether content has been generated or manipulated by their AI system…". Delivery options listed: "(i) a public, ideally standardised, specification … (ii) a piece of software … (iii) a cloud-based service accessible to users in the Union through an API."

**Measure 3.3: robustness** (p.17): "Signatories will implement marking and detection solutions which, together, maintain intended performance levels under varying conditions, covering both common alterations and adversarial attacks, to the extent technically feasible, and in alignment with the state of the art. This requirement does not apply to AI systems that are exceptionally subject only to one layer of metadata marking as specified in Measure 1.1." (The rest of Measures 3.3 and 3.4 on p.18 was not read.)

**Section 2 (deployers): scope** (p.28): "This Section of the Code applies only to Signatories in so far as they are deployers of AI systems that generate or manipulate image, audio or video content constituting a deep fake or text published with the purpose of informing the public on matters of public interest … without human review or editorial control and where no natural or legal person holds editorial responsibility for the publication of the content…"

**Commitment 1 / Measure 1.1: design; audio-only** (pp.29–30)
- p.29: "Signatories commit to implement such disclosure through the available EU icon provided in Annex 1 of the Code or through an equivalent icon or label…"; visual: "the capitalised acronym 'AI' in the English language…"
- p.30: "**Where visual disclosure is not possible** (e.g., audio-only content), Signatories will implement the following design specifications:
  a) The disclosure will include, at the beginning of the deep fake itself, a short audible disclaimer in plain and simple natural language, either in the same language as the content or in English, disclosing the artificial origin of the audio deep fake in a perceivable manner.
  b) Where appropriate, the audio disclaimer will be complemented with information regarding whether it is AI-generated or manipulated. Signatories are furthermore encouraged to disclose what has been modified by the AI system.
  Alternatively, Signatories may develop and rely on other forms of audible disclosures (e.g., an earcon) ahead of the development of a common EU-wide audio solution by the Task Force, described in Measure 1.3, if the deployment of such an audible disclosure solution is accompanied by appropriate awareness raising measures (e.g., public information campaigns, repeated explanatory notices or disclaimers) to ensure broad understanding of the solution by the natural persons exposed to the deep fake audio."
- Accessibility (p.30): "tactile and haptic cues for audio-only content, considering the needs of end-users with hearing impediments (e.g., a vibration alert before audio playing identifying that the audio contains deep fake content)".

**Measure 1.2: placement** (pp.31–33)
- 1.2.1(b): "The icon or equivalent label will remain visible at least for a sufficient duration to be noticed under normal exposure conditions…"
- 1.2.2(e) (p.32): "For audio deep fakes, when a screen is available, an additional visual disclosure based on the icon or equivalent label will be made available (e.g., when a screen is available in a car or on a smartphone display), in addition to the audible disclaimer."
- 1.2.2(f): "For published text, Signatories will place the icon or equivalent label, for example above or at the top of the text, near the headline of the text, or in the colophon at the beginning of the text… Where appropriate, Signatories may label only that part of the text which is AI-generated or manipulated."
- 1.2.3 (pp.32–33): "In addition to the overarching principles, where visual disclosure is not possible, Signatories will include an audible disclaimer at the latest at the time of the first exposure to the deep fake. Additionally, audible cues may be used (e.g., tones or earcons) to support recognition. In order to cater for downstream use (e.g., clipped audio fragments) and for long-form or live exposure, Signatories will, where appropriate, supplement the initial audible disclaimer at the beginning of the content with reminders at regular intervals (e.g., disclaimers, tones or earcons) for the entire duration of the audio deep fake to ensure ongoing awareness, and at minimum after interruptions (e.g., by advertisements)."

**Commitment 3: artistic or creative works** (p.35): disclosure "at the latest at the time of first exposure to the content containing the deep fake (e.g., in the accompanying notes or description provided to users, at the beginning/ end credits etc.)"; for digital content the label "may be placed outside but adjacent to the video or image frame, or adjacent to the audio content…"

**Commitment 4: human review and editorial control for published text** (pp.35–36)
- "Signatories who are media service providers within the meaning of Art. 2(2) of Regulation (EU) 2024/1083 and already subject to editorial standards … may rely on the exception … by applying their existing review and editorial procedures…"
- "All other Signatories, including those without such review or editorial procedures, commit to establish, adapt, or maintain appropriate policies for human review or editorial control prior to publication and that a natural or legal person holds editorial responsibility for the publication. These internal policies may rely on existing processes, will be proportionate to the deployer's size and resources, and will include at least the following elements: a) The identification of the natural or legal person with editorial responsibility (name, role and contact details); b) An overview of the concrete organisational measures as well as human resources, allocated to ensure adequate human review or editorial control is performed and editorial responsibility is assumed before publication of the published text. This does not entail having to document individual instances of human review or editorial control over individual text publications."
- "Where not already publicly available, Signatories commit to publish the contact details of the function, the natural persons or the legal persons with editorial responsibility to ensure accountability."

---

## Differences found vs mirrors

1. **AI Act Service Desk, Art. 50 (#26).** The Service Desk text is based on the "EUR-Lex consolidated version … as at 27 July 2026" and flags **paragraph 7 as AMENDED**. That matches the Omnibus Art. 1(20) text I read in the OJ. Paragraphs 1–6 carry no flag, and the excerpts the tool returned match the OJ wording. Because of the tool's 125-character quote limit I could not compare the Service Desk text word for word. **No differences were detected in the parts compared.**
2. **Service Desk, Art. 2 (#28).** Paras 2 and 7 are flagged AMENDED and para 13 NEW. Para 1(c) and para 12 are unchanged and match the OJ text quoted above. The new Art. 2(13) concerns high-risk systems covered by Annex I Section A, so it is irrelevant to Art. 50.
3. **Service Desk, Art. 3 (#29).** Points (14) AMENDED and (14a)/(14b) NEW (SME and SMC definitions). Points (3), (4), (60) are unchanged.
4. **Service Desk, Art. 111 (#27).** The new para 4 matches the OJ Omnibus Art. 1(39)(b) word for word, based on the excerpts.
5. **Guidelines versions.** The prompt mentions "C(2026) 5054, July 2026". The file served today at the same newsroom link (131215) is **C(2026) 7702 final dated 5.11.2026**. The library page shows "last updated 5 November 2026". [inference] The July text was replaced at the same URL by the formally adopted November Communication; WebSearch lists the OJ C version as C/2026/6005 (12 Nov 2026). I could not read the July version or the OJ C version (EUR-Lex empty), so **I cannot list textual changes between the July and November versions.** The November text refers to the Omnibus as "recently adopted" and includes the 2 Dec 2026 grandfathering.
6. **Art. 50(7) wording.** The original says "approve those codes of practice" by implementing acts. The amended text says the Commission "shall assess whether adherence … is adequate", taking utmost account of the Board, and adds "marking" to "detection … and labelling".

## Sources

| URL | Title | Publisher | Date | How read |
|---|---|---|---|---|
| http://publications.europa.eu/resource/cellar/dc8116a1-3fe6-11ef-865a-01aa75ed71a1.0006.01/DOC_1 | Regulation (EU) 2024/1689 (AI Act), OJ L 12.7.2024 | Publications Office of the EU | 12.7.2024 | WebFetch saved PDF → Read tool pp. 33–37, 45–50, 81–84, 115–117, 123 |
| http://publications.europa.eu/resource/cellar/b459c07f-86fb-11f1-bf5e-01aa75ed71a1.0006.01/DOC_1 | Regulation (EU) 2026/1744 (Digital Omnibus on AI), OJ L 24.7.2026 | Publications Office | 24.7.2026 | Saved PDF → Read pp. 1, 22–28, 34–38, 41 |
| http://publications.europa.eu/resource/cellar/214471fe-786e-11e9-9f05-01aa75ed71a1.0006.01/DOC_1 | Directive (EU) 2019/790 (DSM Copyright), OJ L 130 | Publications Office | 17.5.2019 | Saved PDF → Read pp. 21–23, 27–29 |
| http://publications.europa.eu/resource/cellar/3e485e15-11bd-11e6-ba9a-01aa75ed71a1.0006.01/DOC_1 | Regulation (EU) 2016/679 (GDPR), OJ L 119 | Publications Office | 4.5.2016 | Saved PDF → Read pp. 32–33, 83–84 |
| https://ec.europa.eu/newsroom/dae/redirection/document/131215 | Guidelines on the implementation of the transparency obligations … Article 50 — C(2026) 7702 final | European Commission | 5.11.2026 | Saved PDF → Read pp. 1–4, 6–11, 21–30, 34–51 |
| https://ec.europa.eu/newsroom/dae/redirection/document/129555 | Code of Practice on Transparency of AI-Generated Content | Commission-facilitated, independent chairs | 10.6.2026 (PDF metadata; Commission page) | Saved PDF → Read pp. 1–12, 17, 26–33, 35–36 |
| https://digital-strategy.ec.europa.eu/en/library/guidelines-transparency-obligations-providers-and-deployers-ai-systems | Guidelines library page | European Commission | 20.7.2026, upd. 5.11.2026 | WebFetch summary |
| https://digital-strategy.ec.europa.eu/en/policies/code-practice-ai-generated-content | Code of Practice policy page | European Commission | upd. 25.11.2026 | WebFetch summary |
| https://digital-strategy.ec.europa.eu/en/news/commission-publishes-guidelines-transparency-obligations-providers-and-deployers-certain-ai-systems | News: Commission publishes guidelines… | European Commission | 20.7.2026, upd. 27.7.2026 | WebFetch summary |
| https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50 , /article-2 , /article-3 , /article-111 | AI Act Service Desk article pages | European Commission (AI Office) | consolidated as at 27.7.2026 | WebFetch summaries (quotes limited to 125 chars) |

## Unread / gaps

- EUR-Lex: every route returned an empty body (#1–6), the ELI resolver returned 403 (#7), and the op.europa.eu publication-detail search was not tried. The OJ C version of the Guidelines (C/2026/6005) is therefore unread. [inference] It should be reachable via `publications.europa.eu/resource/celex/52026XC06005` → Cellar `.0006.01/DOC_1`, but I did not try it.
- The **July 2026 version (C(2026) 5054)** of the Guidelines is unread; the same URL now serves the November version.
- **Consolidated AI Act text** (CELEX 02024R1689-20260727) is unread on EUR-Lex. I rebuilt the relevant parts from the OJ original plus the Omnibus amending text.
- Pages not read:
  - Guidelines: p.4 (doc p.4, rationale), doc pp.11–19 (Art. 50(1)), doc pp.30–32 (Art. 50(3)), and the end of p.29 / §4.4.
  - Code: pp.13–16, 18–25 (detection details, interoperability, testing, glossary), p.34, p.37 (Annex icon).
  - Omnibus: pp.2–21 (recitals and earlier amendments), apart from what is quoted.
- The Commission opinion and the AI Board adequacy assessment of the Code are unread; only search snippets mention the dates of 8 and 9 July 2026.
- UK law (UK GDPR, DPA 2018, Online Safety Act, CDPA 1988) is outside this task and unread.

## Red flags

- I found no text in any fetched page or PDF that tried to instruct an AI reader.
- Tool behaviour, not page content: WebFetch's summariser refused to quote more than 125 characters per quote and sometimes described pages as "content you provided". The verbatim quotes in this report therefore come from the Read tool's rendering of the saved PDFs, not from WebFetch summaries.
- The Service Desk comparison relies on the summariser's excerpts.

## Implications for the operator (all [inference], not legal advice)

1. **Territorial reach.** A UK-based operator that publishes audio and text openly online, aimed at or foreseeably reaching EU listeners, is likely caught under Art. 2(1)(c) and Guidelines (10) and (13): "directing or authorising distribution within the Union, including by posting … on the globally accessible internet".
2. **Running an open-source TTS model yourself.** Building a voice pipeline from an open-source TTS model and running it under the operator's own name likely makes the operator both **provider** (Art. 50(2) marking and detection) and **deployer** (Art. 50(4)); see Guidelines (15) and the "in-house … for its own use" example.
   - The Art. 2(12) open-source carve-out does not remove Art. 50.
   - Reliance on any upstream watermark is allowed only if it is compliant, and responsibility stays with the operator.
3. **Audio marking to Code standard.** At least two layers: signed, time-stamped metadata in the audio container plus an imperceptible audio watermark. Add a detection means available to the public or third parties, and robustness to common alterations (e.g. compression, which matters for podcast distribution).
4. **Deep fake status of a synthetic voice.** A synthetic presenter voice that does not clone a real person may still meet the deep fake test: realistic "AI-generated human avatars or personas" and "voice" count as "persons" (Guidelines 113(iii)), and the test is objective. The Guidelines' only explicit podcast example (voice-cloned real presenters) is a deep fake. The safe course for news audio is the Code's audio-only disclosure:
   - a short spoken AI disclaimer at the start;
   - regular reminders for long-form content, at minimum after ad breaks;
   - a visual "AI" icon wherever a screen exists (show notes or player).
   News content cannot use the lighter "evidently artistic/fictional" regime (Guidelines 122).
5. **What the human-review exception covers.** It applies only to **text** (e.g. a written newsletter or show notes). It requires substantive human review, including fact-checking, before publication; no AI edits after sign-off; and a publicly named person with editorial responsibility, with contact details. It does **not** remove the disclosure duty for the AI-voiced audio if that audio is a deep fake.
6. **Dates and penalties.**
   - Art. 50 has applied since 2 Aug 2026.
   - The Art. 50(2) grace period to 2 Dec 2026 has passed, and it only covered systems placed on the market before 2 Aug 2026.
   - Fines run up to EUR 15 m / 3 %, and for SMEs the lower of the two amounts.
