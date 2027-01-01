# ADR-0001: Adopt a functional core over an episode-folder pipeline

- **Status**: Accepted
- **Date**: 2027-01-01
- **Deciders**: Arthur Granado (operator)
- **Supersedes / amends**: —
- **Superseded by**: —

## Context and problem statement

No code exists yet. D-01 shaped a daily AI-news podcast, and PRD-01 to PRD-07 specify it: an intake
of TLDR AI and nine lab blogs; a script written by one provider (Anthropic) with a source for every
sentence; a fact-check by another (OpenAI); a local audio check; a law check; a voice with two
fallbacks; mastering, a watermark and a C2PA signature; a review pull request the operator merges to
publish; and weekly jobs. It runs on GitHub Actions in one public repository, and agents write nearly
all of it test-first. Without a recorded shape, the first feature diff would pick one by accident, and
every later diff would conform to that accident.

## Decision drivers

1. The checker's independence from the writer, which is D-01's main safeguard against false claims.
2. Few edges between the parts, so that a change in one place forces little elsewhere.
3. A flow a newcomer, human or agent, can follow from intake to feed.
4. Tests that never make a live call, and a stage that can be re-run from its inputs alone (PRD-02
   R11).

## Considered options

Subdomains: **core** is Editorial and the Gates; **supporting** is Audio, Publishing and the Review
record; **generic** is RSS, the GitHub API, scheduling, the voice providers, C2PA and ffmpeg.

1. **Hybrid: candidate A's context map with candidate B's strict models** *(chosen)*. Six contexts,
   with the gates separate from Editorial and only the Workflow shell talking to GitHub; strict,
   versioned models for every file in the episode folder.
2. **Candidate A, minimise dependencies**: the same six contexts, with tolerant readers. Rejected as
   it stood because a misspelt field would pass silently, leaving an unknown unknown.
3. **Candidate B, minimise obscurity**: four contexts, with the gates inside Editorial and a GitHub
   adapter in each context. Rejected because a GitHub change would touch every context (change
   amplification), and the gates sharing Editorial's code ties the checker to the writer (driver 1).

The two candidates converged on paradigm and style; they differed on the map and the patterns.

## Decision outcome

Chosen: **the hybrid**.

1. **Paradigm**: a functional core in an imperative shell. Stories, scripts, flags and verdicts are
   frozen records, and every decision about them is a pure function. Anything that touches the
   network, a subprocess or a model is a small adapter class behind a Protocol.
2. **Style**: pipes and filters over the **episode folder**. Each stage is a CLI command that reads
   the folder and writes its own file; the Actions workflow is the pipe. The rule a newcomer breaks is
   importing another context's code instead of reading its file; import-linter refuses it in CI.
3. **Contexts**: Editorial, Gates, Audio, Publishing, Review record and Workflow shell. The episode
   folder is their published language, and only the Workflow shell talks to GitHub: contexts write
   `status.json` and `comment.md`, and the shell posts them and saves `pr.json` into the folder. The
   glossary's Context map holds every edge.
4. **Patterns adopted**:
   - ports with fakes for each provider, so no test makes a live call;
   - strict, versioned models for each folder file, validated when written and when read, so a
     malformed reply fails at one place;
   - the law rules as data, one file serving the check, the skill and the watch list;
   - the voice fallback as an ordered list;
   - the feed as a pure rebuild from every published episode, so there are no merge conflicts and a
     failed publish changes nothing;
   - dependency groups per job, so torch is installed only where it is used.
5. **Patterns rejected**:
   - a shared domain-model package, because it creates the edges this shape avoids;
   - one LLM abstraction over Anthropic and OpenAI, because it would tie the writer to the checker;
   - a DI container, event bus, workflow engine, database or repository pattern, because the files
     and Actions already do each job;
   - a provider plugin registry, because there are four providers, not N;
   - a port over ffmpeg's arguments, which stay pure functions.

   The named risk is over-application: a pattern that removes no dependency and hides no obscurity is
   decoration.
6. **Coexistence with test-driven development**: test-driven development drives every ticket's
   tactical loop — red, green, refactor, one behaviour at a time — and this brief plus the periodic
   red-flag scan are the strategic investment around it. Ousterhout's critique of test-first (that it
   optimises for working features over good design) is answered by keeping both: the tests are the
   target function, the brief decides the target's shape.
7. **Explicit non-goals**: this record does not choose the language (ADR-0002), the hosting of the
   MP3s, a database, or any library beyond the patterns above.

## Consequences

- **Good**:
  - Any stage can be re-run, tested or debugged from the folder alone.
  - The checker never shares code with the writer.
  - A GitHub API change touches one context.
- **Bad / trade-off**:
  - Every folder file needs a model and a version.
  - The shell must fetch and save whatever GitHub state a context needs before it runs.
- **Neutral**: the workflow file is the one place that lists the stages in order.
- **Honest limitation**:
  - The untested seam is the join between "contexts never call GitHub" and PRD-03's checkboxes: the
    law-check reads the ticked boxes from a `pr.json` the shell saved. Nobody designed it in fresh
    context, so the first law-check ticket proves it.
  - This shape makes a cross-stage transaction expensive. None is expected.

## More information

- Comparison report: `/tmp/design-brief-20270101T211908Z.md`, outside the repository and not kept.
- The engineering article is still its template; its three Architecture lines were filled there and
  carry over when it is stamped.
- Glossary terms coined: episode, episode folder, intake, story, source, allowlist, lab list, script,
  spoken AI notice, fact-check, audio check, law-check, block, flag, voice, mastering, watermark,
  review pull request, feed, clean episode, clean run, stage.
