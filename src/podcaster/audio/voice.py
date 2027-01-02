"""The voice port (R7): text in, the voice's own audio out, as WAV bytes.

Two adapters: `ToneVoice`, a generated tone for tests and dry runs, and `GeminiVoice`, Gemini 3.8
Flash TTS with the voice Charon — the only code in Audio that calls out.
"""
import base64
import binascii
import json
import os
import struct
import subprocess
import urllib.error
import urllib.request
from collections.abc import Callable
from pathlib import Path
from typing import Any, Protocol

DEFAULT_KEY_FILE = Path.home() / ".config" / "ai-podcaster" / "gemini.key"

Transport = Callable[[str, dict[str, str], bytes], bytes]

_REQUEST_TIMEOUT_SECONDS = 300
# The PCM rate Gemini TTS answers at when its mime type names none.
_GEMINI_PCM_RATE = 24000
_MAX_PCM_RATE = 192000


class VoiceError(RuntimeError):
    """The voice could not speak; the message says why, and never holds the key."""


class Voice(Protocol):
    @property
    def name(self) -> str: ...

    def speak(self, text: str) -> bytes:
        """Voice `text`, answering with the voice's audio as WAV bytes."""
        ...


class ToneVoice:
    """A fake voice: whatever the text, a generated, pulsing 220 Hz tone, eight seconds long."""

    name = "tone"

    def speak(self, text: str) -> bytes:
        tone = "aevalsrc=0.95*sin(2*PI*220*t)*(0.55+0.45*sin(2*PI*1.5*t)):s=24000:d=8"
        return subprocess.run(
            ["ffmpeg", "-v", "error", "-f", "lavfi", "-i", tone,
             "-ac", "1", "-c:a", "pcm_s16le", "-f", "wav", "-"],
            capture_output=True, check=True,
        ).stdout


class _RefuseRedirects(urllib.request.HTTPRedirectHandler):
    """urllib resends every header but the content ones on a redirect, the key's included: so the
    Gemini request follows none, and a 3xx is an error."""

    def redirect_request(
        self,
        req: urllib.request.Request,
        fp: Any,
        code: int,
        msg: str,
        headers: Any,
        newurl: str,
    ) -> None:
        raise urllib.error.HTTPError(
            req.full_url, code, f"refused a redirect to {newurl}", headers, fp
        )


_OPENER = urllib.request.build_opener(_RefuseRedirects)


def _https_post(url: str, headers: dict[str, str], body: bytes) -> bytes:
    request = urllib.request.Request(url, data=body, headers=headers, method="POST")
    with _OPENER.open(request, timeout=_REQUEST_TIMEOUT_SECONDS) as response:
        return response.read()


def _wav(pcm: bytes, *, rate: int, channels: int = 1, bits: int = 16) -> bytes:
    block = channels * bits // 8
    header = struct.pack(
        "<4sI4s4sIHHIIHH4sI",
        b"RIFF", 36 + len(pcm), b"WAVE", b"fmt ", 16, 1, channels, rate, rate * block, block, bits,
        b"data", len(pcm),
    )
    return header + pcm


class GeminiVoice:
    """Gemini 3.8 Flash TTS, voice Charon: the whole script in one request (D-01 spike P12)."""

    name = "gemini-3.8-flash-tts/Charon"
    model = "gemini-3.8-flash-tts"
    voice = "Charon"
    direction = "Read this as a calm, clear British newsreader:\n\n"

    def __init__(self, *, api_key: str, transport: Transport = _https_post) -> None:
        self._api_key = api_key
        self._transport = transport

    @classmethod
    def from_environment(cls) -> "GeminiVoice":
        """The key from `GEMINI_API_KEY`, else the file `GEMINI_API_KEY_FILE` names, else
        `~/.config/ai-podcaster/gemini.key`."""
        return cls(api_key=_gemini_key())

    def speak(self, text: str) -> bytes:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{self.model}:generateContent"
        body = json.dumps({
            "contents": [{"parts": [{"text": self.direction + text}]}],
            "generationConfig": {
                "responseModalities": ["AUDIO"],
                "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": self.voice}}},
            },
        }).encode()
        headers = {"content-type": "application/json", "x-goog-api-key": self._api_key}
        try:
            reply: dict[str, Any] = json.loads(self._transport(url, headers, body))
        except OSError as error:  # urllib's errors; their text names the URL, never the header
            raise VoiceError(f"Gemini TTS request failed: {error}") from None
        return _audio_from_reply(reply)


def _audio_from_reply(reply: dict[str, Any]) -> bytes:
    for candidate in reply.get("candidates", []):
        for part in candidate.get("content", {}).get("parts", []):
            inline = part.get("inlineData")
            if not inline:
                continue
            try:
                audio = base64.b64decode(inline["data"], validate=True)
            except (KeyError, binascii.Error) as error:
                raise VoiceError(f"Gemini TTS answered undecodable audio: {error}") from None
            mime: str = inline.get("mimeType", "")
            if audio[:4] == b"RIFF" and audio[8:12] == b"WAVE":
                return audio
            return _wav(audio, rate=_pcm_rate(mime))
    reasons = [c.get("finishReason") for c in reply.get("candidates", [])]
    raise VoiceError(f"Gemini TTS answered no audio (finish reasons: {reasons})")


def _pcm_rate(mime: str) -> int:
    """The sample rate a PCM mime type names, else Gemini's own; refused outside 1 Hz-192 kHz."""
    named = next(
        (p.split("=", 1)[1].strip() for p in mime.split(";") if p.strip().startswith("rate=")), None
    )
    if named is None:
        return _GEMINI_PCM_RATE
    if not named.isdigit() or not 0 < int(named) <= _MAX_PCM_RATE:
        raise VoiceError(f"Gemini TTS answered audio at an impossible rate: {named[:20]!r}")
    return int(named)


def _gemini_key() -> str:
    if key := os.environ.get("GEMINI_API_KEY", "").strip():
        return key
    key_file = Path(os.environ.get("GEMINI_API_KEY_FILE") or DEFAULT_KEY_FILE)
    try:
        key = key_file.read_text().strip()
    except OSError:
        key = ""
    if not key:
        raise VoiceError(f"the Gemini voice needs GEMINI_API_KEY, or a key in {key_file}")
    return key


def voice_from_environment() -> Voice:
    """The configured voice: `PODCASTER_VOICE` is `gemini` (the default) or `tone`."""
    chosen = os.environ.get("PODCASTER_VOICE", "gemini")
    if chosen == "tone":
        return ToneVoice()
    if chosen == "gemini":
        return GeminiVoice.from_environment()
    raise VoiceError(f"unknown voice {chosen!r}: PODCASTER_VOICE is gemini or tone")
