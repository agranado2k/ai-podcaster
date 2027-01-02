# Operator steps for Audio (T-04)

Things only the operator does, on their own machine. No agent and no CI job runs them.

## 1. The project's signing CA — once, kept offline

```sh
sh ops/signing-certificate.sh ca ~/ai-podcaster-ca
```

It asks for a passphrase for `ca.key`. EC P-256, ten years, `pathlen:0`. Keep `ca.key` off any
machine that runs the pipeline, and back it up offline. `ca.pem` is public: it is the trust
anchor a listener loads to see the episode's signature as **Trusted** rather than
`signingCredential.untrusted` (D-01 spike P13).

## 2. The episode signer — under that CA

```sh
sh ops/signing-certificate.sh leaf ~/ai-podcaster-ca ~/.config/ai-podcaster/signer
```

It writes `signing.pem` and `signing.key` (EC P-256, PKCS#8, unencrypted, mode 600), valid for
825 days, with the profile the suite's throwaway signer has: `CA:FALSE`, `digitalSignature`,
`emailProtection`. Re-run it before the certificate expires. No timestamp authority is used
yet, so a signature is only checkable while its certificate is valid.

## 3. The Actions secrets

`podcaster audio finish` reads **paths** from `PODCASTER_SIGNING_CERT` and
`PODCASTER_SIGNING_KEY`. Store the two files' contents as the repository's Actions secrets of
those names (`gh secret set PODCASTER_SIGNING_CERT < signing.pem`, the same for the key); the
episode workflow writes each to a file and points the variable at it. Never commit either file.

## 4. The live Gemini contract check — on demand

```sh
uv run python ops/gemini-voice-contract.py
```

One short request to Gemini 3.8 Flash TTS, voice Charon, with the key in `GEMINI_API_KEY` or
`~/.config/ai-podcaster/gemini.key`. It prints `OK` with the path of a WAV to listen to, or
`FAIL` and why. It spends quota, so the suite never runs it.

## 5. The demo — a short real script, by ear

```sh
mkdir -p /tmp/demo/2026-12-31 && cat > /tmp/demo/2026-12-31/script.json <<'EOF'
{"day": "2026-12-31", "sentences": [
 {"text": "This episode was written and voiced by AI from public sources, and reviewed by a human editor.", "source": "https://tldr.tech/ai"},
 {"text": "Welcome to the show for the thirty-first of December 2026.", "source": "https://tldr.tech/ai"}]}
EOF
PODCASTER_VOICE=gemini \
PODCASTER_SIGNING_CERT=~/.config/ai-podcaster/signer/signing.pem \
PODCASTER_SIGNING_KEY=~/.config/ai-podcaster/signer/signing.key \
C2PATOOL=/path/to/c2patool-0.27.23 \
uv run podcaster audio finish /tmp/demo/2026-12-31
```

Then listen to `/tmp/demo/2026-12-31/episode.mp3`, and check its signature:
`$C2PATOOL /tmp/demo/2026-12-31/episode.mp3 trust --trust_anchors ~/ai-podcaster-ca/ca.pem`.
