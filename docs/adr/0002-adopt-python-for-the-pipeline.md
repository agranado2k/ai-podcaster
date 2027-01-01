# ADR-0002: Adopt Python for the pipeline

- **Status**: Accepted
- **Date**: 2027-01-01
- **Deciders**: Arthur Granado (operator)
- **Supersedes / amends**: —
- **Superseded by**: —

## Context and problem statement

The pipeline of ADR-0001 needs one implementation language. The operator asked for Python and Rust
to be compared. Three of the pipeline's models exist only in Python and PyTorch: AudioSeal, Whisper
and Kokoro. It calls three vendors' APIs, and agents write nearly all of its code test-first.

## Decision drivers

1. Native access to the models and the vendors' official SDKs.
2. A fast red-green loop for agents writing tests first.
3. One toolchain for a solo operator to maintain for years.
4. Type safety at the boundaries.

## Considered options

1. **Python** *(chosen)*. The models are native, and the Anthropic, OpenAI and Google SDKs are all
   official. Agents write pytest fluently, and there is one toolchain.
2. **Rust**. It has the strongest types, native c2pa-rs and a fast binary. Rejected:
   - there are no official SDKs, so we would hand-write clients for APIs that change (driver 1);
   - AudioSeal and Kokoro would force Python in anyway, giving two toolchains (driver 3);
   - its compile loop is slower for agents (driver 2).
3. **A mix, with Rust at the edges**. Rejected: the only Rust piece worth having, C2PA, already comes
   as the pinned c2patool binary.

## Decision outcome

Chosen: **Python**.

1. Python 3.13, managed with uv, tested with pytest, and type-checked with pyright in strict mode.
2. Pydantic models at every episode-folder boundary, and import-linter holding ADR-0001's contexts
   apart.
3. torch is installed from the CPU wheel index, only in the jobs that use a model.
4. Rust enters only as the pinned, checksum-verified c2patool binary.
5. **Explicit non-goal**: this record does not choose libraries beyond those above.

## Consequences

- **Good**: every model and SDK is used natively, and there is one language.
- **Bad / trade-off**:
  - The types are weaker than Rust's, which pyright strict and pydantic offset.
  - torch is a heavy install: 31 s on a runner with the CPU wheels (spike P15b).
- **Honest limitation**: dependency churn. torch 2.16 dropped an API AudioSeal uses (D-01 P15), and
  more such breaks will come.

## More information

- Comparison report: `/tmp/design-brief-20270101T211908Z.md`, not kept.
- Operator's choice: "Let's use python" (2027-01-01).
