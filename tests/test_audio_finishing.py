"""Acceptance tests for T-04: Audio's stages on the real tools (PRD-01 R8-R10).

One stage per requirement, as ADR-0001's pipes and filters have it, all exported
from `podcaster.audio`: `master` (R8) and `tag` (R9) need ffmpeg alone; `sign`
(R10) and the `podcaster audio finish` command (R10) need c2patool as well. Each
test makes its own input, so a fault in one stage cannot fail another's test.

The voice is a fake that answers with a generated tone. c2patool is found through
the `C2PATOOL` environment variable or on `PATH`; where it is absent the R10 tests
fail, they never skip.

Every certificate comes from a throwaway CA generated with openssl in the test's
temporary directory. It is never the project's own CA, and no key under
`~/.config/ai-podcaster/` is read.
"""
import json
import os
import shutil
import subprocess
import sys
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Any

import pytest

AI_NOTICE = (
    "This episode was written and voiced by AI from public sources, and reviewed by a human editor."
)
STORY_URL = "https://news.example.org/2026/12/31/open-weights-model"
SCRIPT_SENTENCES = [
    AI_NOTICE,
    "Welcome to the show for the thirty-first of December 2026.",
    "An open-weights model arrived today.",
]
TITLE = "The thirty-first of December 2026: one story"
DAY = date(2026, 12, 31)
SHOW = "ai-podcaster test show"
PROJECT_SIGNER_ORG = "ai-podcaster throwaway project signer"
VOICE_VENDOR_ORG = "ai-podcaster throwaway voice vendor"

TONE = "aevalsrc=0.95*sin(2*PI*220*t)*(0.55+0.45*sin(2*PI*1.5*t)):s=24000:d=8"


class ToneVoice:
    """A fake voice: whatever the text, it answers with a loud, pulsing generated tone as WAV."""

    def speak(self, text: str) -> bytes:
        return subprocess.run(
            ["ffmpeg", "-v", "error", "-f", "lavfi", "-i", TONE,
             "-ac", "1", "-c:a", "pcm_s16le", "-f", "wav", "-"],
            capture_output=True, check=True,
        ).stdout


def _tone_file(path: Path) -> Path:
    """A generated tone written by plain ffmpeg, in the format the path's suffix names."""
    subprocess.run(
        ["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", TONE, "-ac", "1", str(path)],
        capture_output=True, check=True,
    )
    return path


def _c2patool() -> str:
    found = os.environ.get("C2PATOOL") or shutil.which("c2patool")
    if not found:
        pytest.fail("c2patool not found: set C2PATOOL to its path or put it on PATH")
    return found


def _openssl(*args: str) -> None:
    subprocess.run(["openssl", *args], capture_output=True, check=True)


@dataclass(frozen=True)
class Leaf:
    certificate: Path
    private_key: Path


@dataclass(frozen=True)
class ThrowawayPki:
    ca_certificate: Path
    project_signer: Leaf
    voice_vendor: Leaf


def _leaf(pki: Path, name: str, org: str, ca_cert: Path, ca_key: Path, serial: str) -> Leaf:
    key, csr, cert = pki / f"{name}.key", pki / f"{name}.csr", pki / f"{name}.pem"
    extensions = pki / f"{name}.ext"
    _openssl(
        "req", "-new", "-newkey", "ec", "-pkeyopt", "ec_paramgen_curve:P-256", "-nodes",
        "-keyout", str(key), "-out", str(csr), "-subj", f"/CN={name}/O={org}",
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
        "-set_serial", serial, "-days", "2", "-sha256",
        "-extfile", str(extensions), "-out", str(cert),
    )
    return Leaf(certificate=cert, private_key=key)


@pytest.fixture
def throwaway_pki(tmp_path: Path) -> ThrowawayPki:
    """A CA made for this test alone, and two leaves under it: the project's signer and a
    voice vendor's. EC P-256, valid for two days."""
    pki = tmp_path / "throwaway-pki"
    pki.mkdir()
    ca_key, ca_cert = pki / "ca.key", pki / "ca.pem"
    _openssl(
        "req", "-x509", "-newkey", "ec", "-pkeyopt", "ec_paramgen_curve:P-256", "-nodes",
        "-keyout", str(ca_key), "-out", str(ca_cert), "-days", "2", "-sha256",
        "-subj", "/CN=Throwaway test CA/O=ai-podcaster throwaway test CA",
        "-addext", "basicConstraints=critical,CA:TRUE",
        "-addext", "keyUsage=critical,keyCertSign,cRLSign",
        "-addext", "subjectKeyIdentifier=hash",
    )
    return ThrowawayPki(
        ca_certificate=ca_cert,
        project_signer=_leaf(pki, "project-signer", PROJECT_SIGNER_ORG, ca_cert, ca_key, "0x5eed0004"),
        voice_vendor=_leaf(pki, "voice-vendor", VOICE_VENDOR_ORG, ca_cert, ca_key, "0x5eed0005"),
    )


def _read_manifests(c2patool: str, asset: Path, ca_certificate: Path) -> dict[str, Any]:
    report = subprocess.run(
        [c2patool, str(asset), "trust", "--trust_anchors", str(ca_certificate)],
        capture_output=True, text=True, check=True,
    ).stdout
    return json.loads(report)


def test_the_mastered_episode_measures_minus_16_lufs_with_true_peak_at_or_below_minus_2_dbtp(
    tmp_path: Path,
) -> None:
    from podcaster.audio import master

    mastered = tmp_path / "mastered.mp3"
    master(ToneVoice().speak(" ".join(SCRIPT_SENTENCES)), mastered)

    analysis = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostats", "-i", str(mastered),
         "-af", "loudnorm=print_format=json", "-f", "null", "-"],
        capture_output=True, text=True, check=True,
    ).stderr
    measured: dict[str, Any] = json.loads(analysis[analysis.rindex("{") : analysis.rindex("}") + 1])
    loudness, true_peak = float(measured["input_i"]), float(measured["input_tp"])

    assert -17.0 <= loudness <= -15.0 and true_peak <= -2.0, (
        f"measured {loudness} LUFS integrated, true peak {true_peak} dBTP"
    )


def test_the_episode_mp3_carries_id3_tags_for_title_day_show_and_ai_disclosure(
    tmp_path: Path,
) -> None:
    from podcaster.audio import EpisodeTags, tag

    mp3 = _tone_file(tmp_path / "episode.mp3")
    tag(mp3, EpisodeTags(title=TITLE, day=DAY, show=SHOW))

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
    tmp_path: Path, throwaway_pki: ThrowawayPki
) -> None:
    c2patool = _c2patool()
    from podcaster.audio import SigningCredentials, sign

    mp3 = _tone_file(tmp_path / "episode.mp3")
    signer = throwaway_pki.project_signer
    sign(mp3, SigningCredentials(certificate=signer.certificate, private_key=signer.private_key))

    store = _read_manifests(c2patool, mp3, throwaway_pki.ca_certificate)
    active = store["manifests"][store["active_manifest"]]

    assert (active["signature_info"]["issuer"], store.get("validation_state")) == (
        PROJECT_SIGNER_ORG,
        "Trusted",
    ), f"c2patool read back: {json.dumps(store)}"


def test_the_signed_episode_keeps_the_voice_manifest_as_its_parent_ingredient(
    tmp_path: Path, throwaway_pki: ThrowawayPki
) -> None:
    c2patool = _c2patool()
    from podcaster.audio import SigningCredentials, sign

    vendor = throwaway_pki.voice_vendor
    vendor_manifest = tmp_path / "voice-vendor-manifest.json"
    vendor_manifest.write_text(json.dumps({
        "alg": "es256",
        "private_key": str(vendor.private_key),
        "sign_cert": str(vendor.certificate),
        "claim_generator_info": [{"name": "throwaway voice vendor", "version": "0.0.0"}],
    }))
    voiced = tmp_path / "voiced.wav"
    subprocess.run(
        [c2patool, str(_tone_file(tmp_path / "tone.wav")), "-m", str(vendor_manifest),
         "-o", str(voiced), "-f"],
        capture_output=True, check=True,
    )

    mp3 = _tone_file(tmp_path / "episode.mp3")
    signer = throwaway_pki.project_signer
    sign(
        mp3,
        SigningCredentials(certificate=signer.certificate, private_key=signer.private_key),
        parent=voiced,
    )

    store = _read_manifests(c2patool, mp3, throwaway_pki.ca_certificate)
    manifests: dict[str, Any] = store["manifests"]
    active = manifests[store["active_manifest"]]
    parents = [i for i in active.get("ingredients", []) if i.get("relationship") == "parentOf"]
    parent_issuer = (
        manifests[parents[0]["active_manifest"]]["signature_info"]["issuer"]
        if len(parents) == 1 and parents[0].get("active_manifest") in manifests
        else None
    )

    assert (
        store.get("validation_state"),
        len(parents),
        parent_issuer,
        active["signature_info"]["issuer"],
    ) == ("Trusted", 1, VOICE_VENDOR_ORG, PROJECT_SIGNER_ORG), (
        f"c2patool read back: {json.dumps(store)}"
    )


def test_the_audio_finish_command_writes_a_signed_episode_and_audio_json_into_the_folder(
    tmp_path: Path, throwaway_pki: ThrowawayPki
) -> None:
    c2patool = _c2patool()
    folder = tmp_path / "2026-12-31"
    folder.mkdir()
    (folder / "script.json").write_text(json.dumps(
        {"sentences": [{"text": text, "source": STORY_URL} for text in SCRIPT_SENTENCES]}
    ))
    signer = throwaway_pki.project_signer
    env = {
        **os.environ,
        "PODCASTER_VOICE": "tone",
        "PODCASTER_SIGNING_CERT": str(signer.certificate),
        "PODCASTER_SIGNING_KEY": str(signer.private_key),
        "C2PATOOL": c2patool,
    }

    run = subprocess.run(
        [sys.executable, "-m", "podcaster", "audio", "finish", str(folder)],
        capture_output=True, text=True, env=env, check=False,
    )
    episode, audio_json = folder / "episode.mp3", folder / "audio.json"
    store = (
        _read_manifests(c2patool, episode, throwaway_pki.ca_certificate)
        if run.returncode == 0 and episode.is_file() else {}
    )
    try:
        json.loads(audio_json.read_text())
        audio_json_is_json = True
    except (OSError, ValueError):
        audio_json_is_json = False

    assert (run.returncode, store.get("validation_state"), audio_json_is_json) == (
        0,
        "Trusted",
        True,
    ), f"exit {run.returncode}; stderr: {run.stderr}"
