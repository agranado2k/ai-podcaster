"""Acceptance tests for T-04: Audio finishes an episode on the real tools (PRD-01 R8-R10).

The seam is `podcaster.audio.finish_episode`: script text in, through the voice
port, out comes the finished MP3 — mastered, tagged and signed. The voice here is
a fake that answers with a generated tone; ffmpeg, ffprobe and c2patool are the
real tools. c2patool is found through the `C2PATOOL` environment variable or on
`PATH`; where it is absent these tests fail, they never skip.

The signing certificate comes from a throwaway CA generated with openssl in the
test's temporary directory. It is never the project's own CA, and no key under
`~/.config/ai-podcaster/` is read.
"""
import json
import os
import shutil
import subprocess
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Any

import pytest

SCRIPT = (
    "This episode was written and voiced by AI from public sources, and reviewed by a human "
    "editor. Welcome to the show for the first of January 2027."
)
AI_NOTICE = (
    "This episode was written and voiced by AI from public sources, and reviewed by a human editor."
)
TITLE = "The first of January 2027: one story"
DAY = date(2027, 1, 1)
SHOW = "ai-podcaster test show"
TEST_SIGNER_ORG = "ai-podcaster throwaway test signer"


class ToneVoice:
    """A fake voice: whatever the text, it answers with a loud, pulsing generated tone as WAV."""

    def speak(self, text: str) -> bytes:
        result = subprocess.run(
            [
                "ffmpeg", "-v", "error", "-f", "lavfi",
                "-i", "aevalsrc=0.95*sin(2*PI*220*t)*(0.55+0.45*sin(2*PI*1.5*t)):s=24000:d=8",
                "-ac", "1", "-c:a", "pcm_s16le", "-f", "wav", "-",
            ],
            capture_output=True,
            check=True,
        )
        return result.stdout


@dataclass(frozen=True)
class ThrowawaySigner:
    ca_certificate: Path
    certificate: Path
    private_key: Path


def _openssl(*args: str) -> None:
    subprocess.run(["openssl", *args], capture_output=True, check=True)


@pytest.fixture
def throwaway_signer(tmp_path: Path) -> ThrowawaySigner:
    """A CA and a signing certificate made for this test alone, EC P-256, valid for two days."""
    pki = tmp_path / "throwaway-pki"
    pki.mkdir()
    ca_key, ca_cert = pki / "ca.key", pki / "ca.pem"
    key, csr, cert = pki / "signer.key", pki / "signer.csr", pki / "signer.pem"
    extensions = pki / "signer.ext"
    _openssl(
        "req", "-x509", "-newkey", "ec", "-pkeyopt", "ec_paramgen_curve:P-256", "-nodes",
        "-keyout", str(ca_key), "-out", str(ca_cert), "-days", "2", "-sha256",
        "-subj", "/CN=Throwaway test CA/O=ai-podcaster throwaway test CA",
        "-addext", "basicConstraints=critical,CA:TRUE",
        "-addext", "keyUsage=critical,keyCertSign,cRLSign",
        "-addext", "subjectKeyIdentifier=hash",
    )
    _openssl(
        "req", "-new", "-newkey", "ec", "-pkeyopt", "ec_paramgen_curve:P-256", "-nodes",
        "-keyout", str(key), "-out", str(csr),
        "-subj", f"/CN=Throwaway test signer/O={TEST_SIGNER_ORG}",
    )
    extensions.write_text(
        "basicConstraints=critical,CA:FALSE\n"
        "keyUsage=critical,digitalSignature\n"
        "extendedKeyUsage=emailProtection\n"
        "subjectKeyIdentifier=hash\n"
        "authorityKeyIdentifier=keyid\n"
    )
    _openssl(
        "x509", "-req", "-in", str(csr), "-CA", str(ca_cert), "-CAkey", str(ca_key),
        "-set_serial", "0x5eed0004", "-days", "2", "-sha256",
        "-extfile", str(extensions), "-out", str(cert),
    )
    return ThrowawaySigner(ca_certificate=ca_cert, certificate=cert, private_key=key)


def _finish(tmp_path: Path, signer: ThrowawaySigner) -> Path:
    from podcaster.audio import EpisodeTags, SigningCredentials, finish_episode

    mp3 = tmp_path / "episode.mp3"
    finish_episode(
        SCRIPT,
        voice=ToneVoice(),
        tags=EpisodeTags(title=TITLE, day=DAY, show=SHOW),
        signing=SigningCredentials(certificate=signer.certificate, private_key=signer.private_key),
        out=mp3,
    )
    return mp3


def _c2patool() -> str:
    found = os.environ.get("C2PATOOL") or shutil.which("c2patool")
    if not found:
        pytest.fail("c2patool not found: set C2PATOOL to its path or put it on PATH")
    return found


def test_the_mastered_episode_measures_minus_16_lufs_with_true_peak_at_or_below_minus_2_dbtp(
    tmp_path: Path, throwaway_signer: ThrowawaySigner
) -> None:
    mp3 = _finish(tmp_path, throwaway_signer)

    analysis = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostats", "-i", str(mp3),
         "-af", "loudnorm=print_format=json", "-f", "null", "-"],
        capture_output=True, text=True, check=True,
    ).stderr
    measured: dict[str, Any] = json.loads(analysis[analysis.rindex("{") :])
    loudness, true_peak = float(measured["input_i"]), float(measured["input_tp"])

    assert -17.0 <= loudness <= -15.0 and true_peak <= -2.0, (
        f"measured {loudness} LUFS integrated, true peak {true_peak} dBTP"
    )


def test_the_episode_mp3_carries_id3_tags_for_title_day_show_and_ai_disclosure(
    tmp_path: Path, throwaway_signer: ThrowawaySigner
) -> None:
    mp3 = _finish(tmp_path, throwaway_signer)

    probe = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format_tags", "-of", "json", str(mp3)],
        capture_output=True, text=True, check=True,
    ).stdout
    tags: dict[str, str] = json.loads(probe)["format"].get("tags", {})
    comments = [value for key, value in tags.items() if key.startswith("comment")]

    assert (
        tags.get("title"),
        tags.get("date"),
        tags.get("album"),
        any(AI_NOTICE in comment for comment in comments),
    ) == (TITLE, DAY.isoformat(), SHOW, True), f"tags read back: {tags}"


def test_the_episode_mp3_carries_a_c2pa_manifest_signed_with_the_project_certificate(
    tmp_path: Path, throwaway_signer: ThrowawaySigner
) -> None:
    c2patool = _c2patool()
    mp3 = _finish(tmp_path, throwaway_signer)

    report = subprocess.run(
        [c2patool, str(mp3), "trust", "--trust_anchors", str(throwaway_signer.ca_certificate)],
        capture_output=True, text=True, check=True,
    ).stdout
    store: dict[str, Any] = json.loads(report)
    active = store["manifests"][store["active_manifest"]]
    failures: list[Any] = [
        *store.get("validation_status", []),
        *store.get("validation_results", {}).get("activeManifest", {}).get("failure", []),
    ]

    assert (
        active["signature_info"]["issuer"],
        failures,
        store.get("validation_state", "Trusted"),
    ) == (TEST_SIGNER_ORG, [], "Trusted"), f"c2patool read back: {report}"
