# D-01 decisions

Append only. One dated line per decision and per finished phase.

- 2026-12-26 **Discovery opened.** From the operator's build spec (S-1), pasted into the session because its claude.ai thread link could not be read here; kept verbatim at sources/S-1-build-spec.md.
- 2026-12-26 **Owner's defaults carried in as given, not yet decided.** S-1 §2 lists defaults the operator owns (one narrator, ElevenLabs stock voice, SoundCloud off, no blocking human review, English, ~05:00 UTC, tech-curious professionals). They are treated as the operator's current position, to be confirmed or changed in phase 5.
- 2026-12-26 **Phase 1 scope set by the operator.** Sub-questions refined: (1) facts come only from a fixed, operator-provided list of trusted sources, and a second AI model reviews the script for hallucinations; (2) stories are grouped by category (breaking news, cyber threats, etc.); (3) start with an open-source TTS voice, replacing S-1's ElevenLabs default; (4) distribution focuses on Spotify and YouTube; (5) follow all podcast-platform and EU rules (AI disclosure, EU AI Act Art. 50, etc.); (6) study existing AI podcasters and their mistakes, including dev forums. (operator, 2026-12-26)
- 2026-12-26 **Survey width: the default** (≥12 sources across canon, practice, new, dissent). (operator, 2026-12-26)
- 2026-12-26 **S-2 not available.** Asked for the full research report; the operator re-sent the S-1 text, so S-2 stays unread and phase 1 runs without it. (operator, 2026-12-26)
- 2026-12-26 **Repository setup: follow agentic-sdlc's standard initialization.** (operator, 2026-12-26)
- 2026-12-26 **Phase 1 survey done.** 63 literature sources (S-19–S-81) from four research workers, reports kept in survey/; schools per area in research.md §2; S-1 changes in §2.6. Gaps: Reddit (refused), EUR-Lex text, GDPR/DSA, S-2.
- 2026-12-27 **Gaps before phase 2.** Every phase 1 gap is researched before phase 2 starts: Reddit and dev forums, the EUR-Lex texts, GDPR and the DSA, and the two lawyer questions (operator).
- 2026-12-27 **The checker is from another provider.** The script is checked by a model from a different provider than the writer's (operator). This settles research.md §1's cross-family recommendation.
- 2026-12-27 **The operator reviews the first weeks.** For the first few weeks the operator reviews each script and its audio before publishing, and distribution is held. How distribution will work is still to be researched before it opens (operator).
- 2026-12-27 **Bootstrap approved.** The operator said go to the agentic-sdlc setup plan: git init, bootstrap with `/dogfood` and the trace, a private GitHub repository, no push (operator).
- 2026-12-27 **Phase 1 gaps covered.** Four more workers (survey/survey-E to -H), sources S-82–S-241; research.md §2.7, §1, §5, §6 updated. Still unreachable: Reddit, EUR-Lex (mirrors used), S-2. Red flag: injected instructions reported on S-192, not followed.
- 2026-12-27 **The operator is the editor.** The operator reviews every script and its audio daily until confident in the process, and is the named human holding editorial responsibility (operator). This is the basis for the Art. 50(4) human-review exemption while it lasts (research.md §2.7.2).
- 2026-12-27 **Find a better open-source voice.** Kokoro-82M is not settled; research a better open-source model that meets every requirement (operator).
- 2026-12-27 **UK and EU law on named people.** The operator is based in the UK. Stories are expected to name mainly researchers and developers; UK and EU law on named people is followed either way (operator).
- 2026-12-27 **RunPod excluded.** Stop checking RunPod; no more research or fetches of its pages (operator), after the red flag on S-192.
- 2026-12-27 **Marking idea to check.** The operator proposes marking AI text with a Claude watermark; whether one exists and whether text marking covers audio is being researched (operator).
- 2026-12-27 **First trusted source: TLDR AI.** The pipeline starts from the TLDR AI newsletter (sample in sources/S-242); how the agent receives it daily is being researched (operator).
- 2026-12-27 **Reddit, EUR-Lex and the Commission PDFs retried.** The operator asked why Reddit is blocked and how to test it, a deeper EUR-Lex search, and another try at the Commission's Art. 50 PDFs (operator).
- 2026-12-27 **Second gap round done.** Five workers (survey/survey-I to -M), sources S-243–S-390; research.md §2.8, §1, §2.6, §5, §6 updated. Voice shortlist Phonon 31M, Ming-3.0-tts, Kokoro baseline; UK law; EU primary texts and both Commission PDFs read via the Publications Office; marking stack; Reddit closed; TLDR AI by RSS and web issue. Red flags: Gradium AI-directed link, not followed.
