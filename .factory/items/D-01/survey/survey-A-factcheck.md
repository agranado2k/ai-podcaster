# Survey A: grounding, fact-checking, source allowlists and story clustering for an unattended AI-news podcast

Compiled 2026-12-26 with web search and fetch. Every fetched page was treated as untrusted data. Anything marked **[inference]** is my own reasoning. Numbers come only from pages I read; when a number comes from a search-result summary and not from a page I opened, it is labelled **(search summary)**.

Process note: I ran one Bash `grep` over a locally saved copy of a fetched doc page. The brief did not allow Bash. It was read-only and nothing else used Bash.

## Sources

### 1. MiniCheck: Efficient Fact-Checking of LLMs on Grounding Documents
- **URL:** https://arxiv.org/abs/2404.10774
- **Publisher:** arXiv / EMNLP 2024
- **Authors:** Tang, Laban, Durrett
- **Date:** v1 2024-04-16; v2 2024-10-01
- **Kind:** canon
- **Read status:** abstract page read in full; the full paper was not read.
- **What it claims:**
  - Small fact-checkers trained on synthetic hard errors made with GPT-4 reach GPT-4-level accuracy at about 400x lower cost. MiniCheck-FT5 has 770M parameters.
  - The paper releases LLM-AggreFact, a benchmark that unifies fact-checking and grounding datasets.
  - The benchmark's metric is balanced accuracy (BAcc), averaged over the datasets (search summary).
  - The later Bespoke-MiniCheck-7B scores 77.4% average BAcc. I confirmed this figure in source 2.

### 2. Verify with Caution: The Pitfalls of Relying on Imperfect Factuality Metrics
- **URL:** https://arxiv.org/html/2501.14883v2
- **Authors:** Godbole and Jia (USC)
- **Date:** v2 2025-01-30
- **Kind:** dissent / new
- **Read status:** partially read, about the first 100k of 119k characters.
- **What it claims:**
  - Bespoke-7B (77.4% BAcc) and gpt-4-turbo (76.2%) score almost the same, but they flag different claims. The overlap (IoU) of the claims each marks unattributable is below 50% on 5 of 14 datasets.
  - The averages hide very different TPR/TNR trade-offs. TNR (catching unsupported claims) trails TPR by more than 10 points on 9 of 14 datasets.
  - Verifiers miss unsupported claims that copy the source's wording closely, and they penalise faithful paraphrases.
  - When chunking splits the evidence, claims get labelled "unattributable" more often: over 10% more for Bespoke-7B on 8 of 11 datasets.
  - The authors recommend validating any verifier manually in your own domain and reporting TPR/TNR, not only BAcc.

### 3. Long-form factuality in large language models (LongFact / SAFE)
- **URL:** https://arxiv.org/abs/2403.18802
- **Authors:** Wei et al. (Google DeepMind)
- **Date:** v1 2024-03-27; v4 2024-11-07
- **Venue:** NeurIPS 2024
- **Kind:** canon
- **Read status:** abstract read.
- **What it claims:**
  - SAFE splits a long answer into individual facts and checks each one with multi-step Google Search queries.
  - SAFE agreed with crowdsourced annotators 72% of the time on about 16k facts.
  - On 100 sampled disagreements, SAFE was right 76% of the time.
  - It is more than 20x cheaper than human annotators.
- **[inference]** This is the pattern of splitting text into atomic claims and verifying each one. In our case the verification has to search only the allowlisted corpus, not the open web.

### 4. LLM Evaluators Recognize and Favor Their Own Generations
- **URL:** https://arxiv.org/abs/2404.13076
- **Authors:** Panickssery, Bowman, Feng
- **Date:** 2024-04-15
- **Venue:** NeurIPS 2024
- **Kind:** canon / dissent
- **Read status:** abstract read.
- **What it claims:**
  - GPT-4 and Llama 2 can tell their own outputs apart from others' at better than chance.
  - The strength of self-recognition correlates linearly with self-preference bias, and the authors' controlled experiments support a causal link.
  - The NeurIPS listing gives GPT-4 self-recognition accuracy as 73.5% (search summary; I did not see this in the abstract).
- **[inference]** A verifier from the same model family as the writer is a weak independent check. This is the reason to use a verifier from a different vendor or family.

### 5. Replacing Judges with Juries (PoLL)
- **URL:** https://arxiv.org/abs/2404.18796
- **Authors:** Verga et al. (Cohere)
- **Date:** 2024-04-29
- **Kind:** canon / practice
- **Read status:** abstract read.
- **What it claims:**
  - A panel of smaller judges from different model families beats a single large judge (GPT-4) across 3 judge settings and 6 datasets.
  - The panel is more than 7x cheaper.
  - It shows less bias toward the family of the model being evaluated, because its judges come from disjoint families.

### 6. EBU/BBC, "News Integrity in AI Assistants" press release
- **URL:** https://www.ebu.ch/news/2025/10/ai-s-systemic-distortion-of-news-is-consistent-across-languages-and-territories-international-study-by-public-service-broadcaste
- **Publisher:** EBU
- **Date:** 2025-10-22
- **Kind:** new / dissent
- **Read status:** read in full.
- **What it claims:**
  - 22 public service media organisations in 18 countries and 14 languages evaluated more than 3,000 answers from ChatGPT, Copilot, Gemini and Perplexity.
  - 45% of answers had at least one significant issue.
  - 31% had serious sourcing problems: missing, misleading or incorrect attribution.
  - 20% had major accuracy issues, including invented details and outdated information.
  - Gemini had significant issues in 76% of its answers, mostly because of sourcing.
  - Results improved on the BBC's February 2025 study but remain high. Search summaries put that study at 51% of answers with significant issues; I could not fetch the BBC PDF (see Open questions).
- **Related link, not read:** the toolkit at https://www.ebu.ch/research/open/report/news-integrity-in-ai-assistants

### 7. Apple Intelligence notification summaries and the false BBC headline (Dec 2024 – Jan 2025)
- **Kind:** dissent / incident
- **Read status:** search summaries only; no primary page fetched.
- **Coverage seen in search:**
  - https://9to5mac.com/2024/12/13/apple-intelligence-summary-luigi-mangione/
  - https://daringfireball.net/2025/01/bbc_news_apple_intelligence_notification_summaries
  - https://simonwillison.net/2024/Dec/14/bbc-complains-to-apple-over-misleading-shooting-headline/
- **What the coverage says:**
  - An AI summary of a bundle of BBC alerts falsely said Luigi Mangione had shot himself. The other items in the bundle were accurate.
  - The BBC complained formally.
  - In the iOS 18.3 betas, Apple turned off notification summaries for news and entertainment apps. Summaries were then shown in italics with a beta warning.
  - Other outlets reported summary errors for Sky News, the NYT and the Washington Post.
- **Unverified:** I did not confirm the exact suspension date from a primary source.
- **[inference]** Compressing several sources into one short line is where meaning got inverted. A podcast intro or headline recap is the same risk.

### 8. CNET's AI-written articles (Engadget report)
- **URL:** https://www.engadget.com/cnet-corrected-41-of-its-77-ai-written-articles-201519489.html
- **Publisher:** Engadget
- **Date:** 2023-01-25
- **Kind:** dissent / post-mortem
- **Read status:** read in full. CNET's own post on cnet.com could not be fetched; the tool reported it is "unable to fetch from www.cnet.com".
- **What it claims:**
  - CNET corrected 41 of 77 AI-written CNET Money articles. A "small number" needed substantial correction.
  - Other problems included incomplete company names and vague language. Some phrases were replaced as "not entirely original": the plagiarism checker was misused or missed them.
  - CNET paused the tool.

### 9. Google, "AI Overviews: About last week"
- **URL:** https://blog.google/products/search/ai-overviews-update-may-2024/
- **Publisher:** Google
- **Author:** Liz Reid
- **Date:** 2024-05-30
- **Kind:** practice / post-mortem
- **Read status:** read in full.
- **What it claims:**
  - Root causes: "data voids", satire republished on another site, and sarcastic or troll forum posts used as sources.
  - Google made more than a dozen fixes: less user-generated content, limits on satire, more trigger restrictions, and stronger safeguards for news and health.
  - Google claims a content-policy violation on fewer than 1 in 7 million unique queries.
- **[inference]** This supports a strict allowlist. Low-quality or satirical sources being admitted was the failure here, not the generation step.

### 10. AP generative AI standards (Aug 2023)
- **Kind:** practice
- **Read status:** search summaries only. Coverage seen in search:
  - https://www.niemanlab.org/2023/08/not-a-replacement-of-journalists-in-any-way-ap-clarifies-standards-around-generative-ai/
  - https://fortune.com/2023/08/17/associated-press-ai-guidelines-no-publishable-content-images/
- **What the coverage says:**
  - Standards released 2023-08-16.
  - Generative AI output is to be treated as "unvetted source material".
  - Generative AI is not used to produce publishable content.
  - The guidance would be revisited about every 3 months.
- **[inference]** AP's model needs a human to vet output. Our pipeline replaces that human with automated gates, which is stricter than the newsroom norm in what it has to catch.

### 11. Claude Citations API docs
- **URL:** https://platform.claude.com/docs/en/build-with-claude/citations
- **Publisher:** Anthropic
- **Date:** undated live doc, read 2026-12-26
- **Kind:** practice
- **Read status:** read in part, the sections on the comparison with prompting and on structured output.
- **What it claims:**
  - Citations "are guaranteed to contain valid pointers to the provided documents". `cited_text` does not count toward output tokens.
  - Anthropic's evaluations say it cites more relevant quotes than prompt-based approaches.
  - The docs also note the API "doesn't guarantee" that every field gets a value and at least one citation.
- **[inference]** A valid pointer is not the same as support. A sentence can cite a real span that does not entail it, so we still need an entailment check (sources 1 and 2).

### 12. High level of correspondence across different news domain quality rating sets
- **Authors:** Lin, Lasser, Lewandowsky, Cole, Gully, Rand, Pennycook
- **Publisher:** PNAS Nexus 2(9), pgad286
- **Date:** Sept 2023
- **Kind:** canon (source quality)
- **Read status:** could not read; PMC served a reCAPTCHA browser check. Details come from search summaries.
  - PMC page: https://pmc.ncbi.nlm.nih.gov/articles/PMC10500312/
  - Data: github.com/hauselin/domain-quality-ratings
- **What the summaries say:**
  - Six expert domain-rating sets largely agree with each other.
  - A PCA ensemble of them gives an aggregate score for 11,520 domains, published on GitHub.
- **[inference]** This can be a sanity check on the operator's allowlist. It mainly covers general and political news domains, so AI-lab blogs and security vendors are probably not in it.

### 13. IPTC Media Topics
- **URL:** https://iptc.org/standards/media-topics/
- **Publisher:** IPTC
- **Date:** live standard, updated at least yearly
- **Kind:** canon (taxonomy)
- **Read status:** read; the tree of individual terms was not read.
- **What it claims:**
  - Over 1,200 terms, 17 top-level categories and 5 hierarchy levels.
  - Formats: NewsML-G2, RDF/XML, Turtle and Excel, also on cv.iptc.org.
  - The page does not state a license; it points to the NewsCodes terms of use.
- **Not verified:** I did not check whether a "cybersecurity" term exists.

### 14. Large Language Model Enhanced Clustering for News Event Detection
- **URL:** https://arxiv.org/abs/2406.10552
- **Author:** Tarekegn
- **Date:** v1 2024-06-15; v4 2024-07-06
- **Kind:** new
- **Read status:** abstract read.
- **What it claims:**
  - LLMs help at both ends of event clustering of GDELT news: keyword extraction and embeddings before clustering, summaries and topic labels after.
  - LLM embeddings "significantly improved" results.
  - It proposes a Cluster Stability Assessment Index (CSAI).
  - The abstract gives no numbers.
- **Related, not read:** arXiv 2412.17408 (Dec 2024; search summary). It embeds events, retrieves nearest neighbours, then asks an LLM for a pairwise "same event?" judgement and requires matching dates before merging.

## Schools of practice

### A. Split into claims, then check each claim against retrieved sources (SAFE / FActScore style)
- **Idea:** Break the script into atomic claims. Retrieve evidence for each one and label it supported or unsupported. Drop or rewrite anything unsupported.
- **When it fits:** Long-form text where each sentence carries facts. That is our script.
- **Cost:** About N verifier calls per episode. For a 1,200–1,500-word script that is roughly 60–150 claims [inference]. SAFE reports being more than 20x cheaper than humans.
- **Who uses it:** Google DeepMind (SAFE, source 3), and the FActScore line of work (not read).
- **Our variant [inference]:** Retrieval is limited to the stored allowlisted articles for that day.

### B. Small dedicated grounding checkers (NLI-style)
- **Idea:** Run a specialised model on (document, claim) pairs. Examples: MiniCheck, Bespoke-MiniCheck-7B, AlignScore.
- **When it fits:** A cheap, deterministic first-pass gate that can run on every sentence.
- **Cost:** About 400x cheaper than GPT-4 (source 1). It can be self-hosted.
- **Accuracy:** BAcc tops out in the high 70s on LLM-AggreFact (sources 1 and 2).
- **Known weaknesses:** Errors that copy the source's wording, and evidence split across chunks (source 2).

### C. A second LLM as judge, ideally from a different family, or a jury
- **Idea:** A separate model reviews the script against its sources.
- **When it fits:** Catching errors that need reasoning: a wrong date or number, a misattributed actor, an inverted claim like the Apple case.
- **Cost:** One or more frontier-model calls per episode. A jury of smaller models was more than 7x cheaper than one GPT-4 judge (source 5).
- **Risks:** Self-preference when the judge shares the writer's family (source 4). Two good verifiers disagree on which claims are bad (source 2: IoU below 50% on 5 of 14 datasets).
- **[inference]:** Combine verifiers with an AND rule: publish a sentence only if every verifier passes it. For a fail-safe show this costs recall, which is acceptable, and gives the precision we want.

### D. Restrict the sources and constrain the output
- **Idea:** A fixed allowlist of sources, structured citations with each sentence tied to a source span (source 11), and no user-generated content.
- **When it fits:** Always. It prevents the AI Overviews class of failure (source 9).
- **Cost:** Low. The trade-off is coverage: single-source stories need "reported by" framing.
- **Who uses it:**
  - Google, after May 2024 (it reduced user-generated content).
  - AP, which treats AI output as unvetted source material.

## Emerging
- Small reasoning-based grounding models such as HalluGuard (arXiv 2510.00880; search only, not read) report results on LLM-AggreFact.
- Calibrating verifier thresholds to minimise system-level error-rate bias, not to maximise BAcc (source 2).
- Rolling, multilingual monitoring of AI news accuracy by broadcasters, with the EBU toolkit and a push for regulators to enforce existing law (source 6).
- Clustering that retrieves candidates by embedding, then asks an LLM "same event?" and requires matching dates (arXiv 2412.17408, search only).

## Open questions (not settled)
- **Benchmarks I did not reach:** HaluEval, TRUE, AlignScore, RAGAS faithfulness and FActScore. I have no measured precision/recall for them, and I am not stating any figures from memory.
- **Numbers and dates:** No source I read gave a recall figure specifically for number and date errors. The BBC February 2025 report (likely URL https://www.bbc.co.uk/aboutthebbc/documents/bbc-research-into-ai-assistants.pdf) reportedly has counts of factual and number errors, but the tool could not fetch from www.bbc.co.uk.
- **Practices not covered:** I did not cover Reuters, Bloomberg, Axios, Particle, Artifact, NotebookLM Audio Overviews or Perplexity.
- **The right verifier pass threshold** for a show where a false positive means missing a story and a false negative means publishing a falsehood. [inference] This needs a seeded-error test set from our own domain, as source 2 recommends.
- **AI and security coverage:** Whether IPTC Media Topics has fine-grained enough terms for AI or cybersecurity, or whether we need a custom taxonomy that maps to IPTC top levels.
- **License** for the Lin et al. domain-rating dataset, and for IPTC vocabularies when used commercially.
- **Clustering method:** I found no measured comparison of MinHash and embedding dedup for news clustering in this pass.

## Red flags
- None found. No fetched page contained instructions aimed at AI readers or agents.
- Partial-coverage caveat: for source 2 I only saw the first 100k characters, and for source 11 I only saw parts.
