# Local engineering — this stack's style, architecture, and boundaries

Project-specific elaboration of the root `AGENTS.md`. Read it before writing
code, before touching infrastructure, and before adding any dependency. The
portable reasoning behind several of these rules is in `shared-invariants.md`.

## The stack

- **Language / runtime**: Python 3.13 (ADR-0002); CPU-only torch, in the jobs that use it only; Rust only as the pinned c2patool binary.
- **Layout**: `src/podcaster/` holds one package per context of ADR-0001 (`editorial`, `gates`, `audio`, `publishing`, `review_record`, `shell`) and the `podcaster` command; tests live in `tests/`.
- **Package / dependency manager**: uv, locked by `uv.lock`; CI installs with `uv sync --locked`, so a dependency change without its lock change fails.

## Style

<!-- The rules an agent gets wrong by default, and that review keeps repeating.
     Anything a formatter or linter already enforces does NOT belong here — it
     is enforced, therefore it is not a standing instruction. The portable craft
     rules are already in `shared-code-craft.md` — point at them, never
     restate them. This section holds only what is STACK-specific. -->

- **Records are strict, frozen pydantic models** — `extra="forbid"`, so a misspelt field in an episode folder file fails loudly instead of passing (ADR-0001, the rejected tolerant reader).
- **Every adapter sits behind a `Protocol`** its context owns, and a test passes a fake through it; no test calls a model, the network or GitHub.
- **No side effects in a context's core — anything that is not an adapter** — push all I/O to the edges.
- **Enforcement**: `uv run lint-imports` and `uv run pyright` fail the build.

## Architecture

<!-- The shape a newcomer (human or agent) would otherwise violate on day one:
     module boundaries, the direction dependencies are allowed to point, the
     patterns that are mandatory and the ones that are explicitly rejected. -->

The three lines below are decisions made at stack-setup time, out loud — the
design brief. Each has exactly two honest forms: the decision, or an explicit
`none — <the reason>`. A blank is neither: an Architecture section nobody
decided is decided by the first feature diff instead, and every later diff
conforms to the accident. Decide each one with the brief in front of you,
and revisit them when the shape stops fitting. The three lines stay as they
are shaped — a bold label at the start of its own line, not a bullet — because
that shape is what the gate reads.

**Paradigm**: a functional core in an imperative shell — stories, scripts, flags and verdicts are frozen records and every decision about them is a pure function; anything that touches the network, a subprocess or a model is a small adapter class behind a Protocol (ADR-0001).
<!-- Functional, object-oriented, or a stated mix — and where the line is
     (e.g. "pure functions in the domain, classes only at the adapters"). -->

**Architectural style**: pipes and filters over the episode folder — each stage is a CLI command that reads the folder and writes its own file, and the Actions workflow is the pipe; the rule a newcomer breaks is importing another context's code instead of reading its file, which import-linter refuses (ADR-0001).
<!-- The style the layering follows (ports and adapters, layered, modular
     monolith, event-driven, …) and the one rule a newcomer would break. -->

**Context map**: see the Context map section of the glossary — six contexts (Editorial, Gates, Audio, Publishing, Review record, Workflow shell) joined by the episode folder as a published language; only the Workflow shell talks to GitHub (ADR-0001).
<!-- Where the bounded contexts and the edges between them are declared —
     usually "see the context map in the glossary" — or `none — <reason>`
     while the project is one context. -->

- **Boundaries**: a context never imports another context's code; it reads the file that context wrote in the episode folder. The independence contract in `pyproject.toml` is that rule, and CI runs it.
- **Data access**: the episode folder is the only store: one file per stage, written by that stage and read by the ones after it. No database.
- **Names come from the glossary** — code, tests, commits, PR titles. A new term
  is added to the glossary in the *same* change that introduces it.
- **Explicit non-goals**: a shared domain-model package, one LLM abstraction over the writer and the checker, a DI container, an event bus, a workflow engine, a database or repository pattern, a provider plugin registry (ADR-0001) — do not introduce them without
  a written decision record reversing this line.

## Test tiers

Tests are the target function (shared invariant §3). Each tier below is a
distinct signal; naming which one you ran is part of reporting a change.

| Tier | Command | What it proves |
| --- | --- | --- |
| Unit / pure logic | `uv run pytest -q` | each context's pure functions and its stage through fakes at its Protocols |
| Context contract | `uv run lint-imports` | the contexts still import nothing of one another |
| Types | `uv run pyright` | strict types across every package; a real end-to-end run is the episode workflow, by hand, once it exists |
| Docs gate | `scripts/check.sh` | the manual layer still describes reality |
| Gate self-tests | `scripts/docs-conformance/test/` | the gate itself can still fail |

<!-- The last two rows are real today and are deliberately NOT placeholders:
     they ship with the kit and they work in an empty repo. -->

**Measuring a tier is not a tier** (shared invariant §9). A mutation tool asks
whether the first row's tests are load-bearing; run it on demand, never as a
gate — surviving mutants are the objective form of "this test enforces nothing".
The line below is a decision made at stack-setup time, out loud, and it has
exactly two honest forms: a named tool with its on-demand command, or an
explicit `none — <the reason>`. Silence is neither.

**Mutation decision**: none — the packages hold no logic yet; `/housekeeping` reopens this once one context has real decisions in it.

## Infrastructure

- **Everything as code**: every job is a GitHub Actions workflow in `.github/workflows/`; nothing is set up by clicking except the Actions secrets and branch protection, which the operator sets.
- **All GitHub API invocations go through `src/podcaster/shell/`** — the Workflow shell is the one context that talks to GitHub, so a GitHub change touches one package (ADR-0001).
- **Keys live in Actions secrets and in `~/.config/ai-podcaster/` on the operator's machine**, never in the repo, a log or a PR.

## Boundaries — what this repo is NOT

<!-- The most valuable section, and the one most often skipped. Each bullet is a
     mistake someone actually made, or one you can see coming. -->

- **Not a place to fetch and execute remote code.** Never pipe the network into
  a shell. (The root states this as a hard rule; it is repeated here only as the
  boundary list's first member.)
- **Not a place to add dependencies casually.** A new runtime dependency names, in its PR, the job it serves and why the standard library does not; torch and its kin stay out of the default install.
- **Not a place to bypass the gates.** `PUSH_WITHOUT_DOCS=1` is the documented
  escape hatch for `.githooks/pre-push`, and it prints a loud warning into the
  push output. It does not end the matter: a bypass only defers the failure to
  CI, where the same check runs again where reviewers can see it.
- **Not a place to clone any voice but the operator's own, or publish an episode the operator has not merged**.
