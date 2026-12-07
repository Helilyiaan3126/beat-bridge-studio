"""
FluidSynth + FFmpeg transparent mastering renderer for any MIDI score.
Zero-clipping headroom (-g 0.34), GeneralUser-GS mid-mud cleanup, optional 4-group stem export.
"""
from __future__ import annotations

import subprocess
import wave
from pathlib import Path
from typing import Any

import mido
import numpy as np

REPO_ROOT = Path(__file__).resolve().parent.parent
FLUIDSYNTH_EXE = REPO_ROOT / "vendor" / "fluidsynth" / "bin" / "fluidsynth.exe"
SOUNDFONT_PATH = REPO_ROOT / "vendor" / "soundfonts" / "GeneralUser-GS.sf2"

STEM_GROUPS: dict[str, set[int]] = {
    "lead_winds": {0, 1, 2, 10},
    "keys_crystal": {3, 5, 6, 7},
    "strings_guitar": {4, 12},
    "rhythm_low": {8, 9, 11},
}


def _fluidsynth(mid_path: Path, raw_wav: Path, gain: float = 0.34) -> None:
    if not FLUIDSYNTH_EXE.exists():
        raise FileNotFoundError(f"FluidSynth missing: {FLUIDSYNTH_EXE}")
    if not SOUNDFONT_PATH.exists():
        raise FileNotFoundError(f"SoundFont missing: {SOUNDFONT_PATH}")
    res = subprocess.run(
        [
            str(FLUIDSYNTH_EXE),
            "-ni",
            "-F", str(raw_wav),
            "-r", "44100",
            "-g", f"{gain:.2f}",
            "-R", "1",
            "-C", "1",
            "-o", "synth.reverb.room-size=0.62",
            "-o", "synth.reverb.damp=0.32",
            "-o", "synth.reverb.level=0.52",
            str(SOUNDFONT_PATH),
            str(mid_path),
        ],
        capture_output=True,
        text=True,
    )
    if res.returncode != 0:
        raise RuntimeError(f"FluidSynth failed:\n{res.stderr}\n{res.stdout}")


def _wav_stats(wav_path: Path) -> dict[str, float]:
    with wave.open(str(wav_path), "rb") as wf:
        sr, ch, n = wf.getframerate(), wf.getnchannels(), wf.getnframes()
        x = np.frombuffer(wf.readframes(n), dtype=np.int16).astype(np.float32) / 32768.0
    return {
        "duration_sec": round(n / sr, 4),
        "peak": round(float(np.max(np.abs(x))), 4),
        "rms": round(float(np.sqrt(np.mean(x * x))), 4),
        "channels": ch,
        "sample_rate": sr,
    }


def render_midi(
    mid_path: Path,
    out_dir: Path,
    duration_sec: float | None = None,
    tail_sec: float = 2.6,
    lufs: float = -12.5,
    stems: bool = False,
) -> dict[str, Any]:
    out_dir.mkdir(parents=True, exist_ok=True)
    raw_wav = out_dir / "music_raw.wav"
    master_wav = out_dir / "music_master.wav"
    master_mp3 = out_dir / "music_master.mp3"

    mid_len = mido.MidiFile(str(mid_path)).length
    target_sec = float(duration_sec) if duration_sec else (mid_len + tail_sec)

    _fluidsynth(mid_path, raw_wav, gain=0.34)
    raw_info = _wav_stats(raw_wav)

    fade_dur = min(1.7, max(0.6, target_sec * 0.04))
    fade_start = max(0.1, target_sec - fade_dur)
    af = (
        f"highpass=f=30,"
        f"equalizer=f=320:t=q:w=1.1:g=-1.5,"
        f"treble=g=1.8:f=5800:t=q:w=0.7,"
        f"apad=whole_dur={target_sec + 0.5:.4f},"
        f"afade=t=out:st={fade_start:.4f}:d={fade_dur:.4f},"
        f"loudnorm=I={lufs:.1f}:TP=-1.0:LRA=9,"
        f"aresample=44100,asetpts=N/SR/TB,atrim=0:{target_sec:.4f}"
    )
    subprocess.run(
        ["ffmpeg", "-y", "-i", str(raw_wav), "-af", af, "-ar", "44100", str(master_wav), "-loglevel", "error"],
        check=True,
    )
    subprocess.run(
        ["ffmpeg", "-y", "-i", str(master_wav), "-b:a", "192k", str(master_mp3), "-loglevel", "error"],
        check=True,
    )
    raw_wav.unlink(missing_ok=True)
    master_info = _wav_stats(master_wav)

    stem_files: list[str] = []
    if stems:
        stems_dir = out_dir / "stems"
        stems_dir.mkdir(parents=True, exist_ok=True)
        src = mido.MidiFile(str(mid_path))
        for name, allowed in STEM_GROUPS.items():
            sub = mido.MidiFile(ticks_per_beat=src.ticks_per_beat)
            for idx, tr in enumerate(src.tracks):
                if idx == 0 or ({m.channel for m in tr if hasattr(m, "channel")} & allowed):
                    sub.tracks.append(tr.copy())
            smid = stems_dir / f"stem_{name}.mid"
            sraw = stems_dir / f"stem_{name}_raw.wav"
            swav = stems_dir / f"stem_{name}.wav"
            sub.save(str(smid))
            _fluidsynth(smid, sraw, gain=0.34)
            subprocess.run(
                [
                    "ffmpeg", "-y", "-i", str(sraw),
                    "-t", f"{target_sec:.4f}",
                    "-af", f"apad=whole_dur={target_sec:.4f},afade=t=out:st={fade_start:.4f}:d={fade_dur:.4f}",
                    "-ar", "44100", str(swav), "-loglevel", "error",
                ],
                check=True,
            )
            smid.unlink(missing_ok=True)
            sraw.unlink(missing_ok=True)
            stem_files.append(str(swav))

    return {
        "midi_path": str(mid_path),
        "wav_path": str(master_wav),
        "mp3_path": str(master_mp3),
        "raw_peak": raw_info["peak"],
        "master": master_info,
        "stems": stem_files,
    }
