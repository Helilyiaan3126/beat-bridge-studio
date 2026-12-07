"""Mux video + single or 3-bus audio (MX + DX with sidechain ducking + SFX) & assemble scene clips."""
from __future__ import annotations

import json
import subprocess
import tempfile
from pathlib import Path
from typing import Any


def probe_media(path: Path) -> dict[str, Any]:
    res = subprocess.run(
        ["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(path)],
        capture_output=True,
        text=True,
        check=True,
    )
    return json.loads(res.stdout)


def _write_manifest(out_mp4: Path) -> dict[str, Any]:
    info = probe_media(out_mp4)
    v_stream = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
    a_stream = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
    v_dur = float(v_stream["duration"]) if v_stream and "duration" in v_stream else float(info["format"]["duration"])
    a_dur = float(a_stream["duration"]) if a_stream and "duration" in a_stream else float(info["format"]["duration"])

    manifest = {
        "final_video": str(out_mp4),
        "video_codec": v_stream["codec_name"] if v_stream else None,
        "audio_codec": a_stream["codec_name"] if a_stream else None,
        "width": int(v_stream["width"]) if v_stream else None,
        "height": int(v_stream["height"]) if v_stream else None,
        "video_duration_sec": round(v_dur, 4),
        "audio_duration_sec": round(a_dur, 4),
        "av_delta_sec": round(abs(v_dur - a_dur), 4),
        "size_bytes": out_mp4.stat().st_size,
    }
    (out_mp4.parent / "mux_manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    return manifest


def mux_video_and_audio(video_mp4: Path, audio_wav: Path, out_mp4: Path) -> dict[str, Any]:
    if not video_mp4.exists():
        raise FileNotFoundError(f"Missing silent video: {video_mp4}")
    if not audio_wav.exists():
        raise FileNotFoundError(f"Missing mastered audio: {audio_wav}")

    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        "ffmpeg", "-y",
        "-i", str(video_mp4),
        "-i", str(audio_wav),
        "-map", "0:v:0",
        "-map", "1:a:0",
        "-c:v", "copy",
        "-af", "apad",
        "-c:a", "aac",
        "-b:a", "192k",
        "-shortest",
        "-movflags", "+faststart",
        str(out_mp4),
        "-loglevel", "error",
    ]
    subprocess.run(cmd, check=True)
    return _write_manifest(out_mp4)


def mix_buses_and_mux(
    video_mp4: Path,
    music_wav: Path,
    out_mp4: Path,
    voice_wav: Path | None = None,
    sfx_wav: Path | None = None,
    bgm_gain: float = 0.56,
    voice_gain: float = 0.78,
    sfx_gain: float = 0.80,
    lufs: float = -14.0,
) -> dict[str, Any]:
    """
    3-bus broadcast mix (MX music + DX voice with gentle EQ pocket & sidechain ducking + SFX)
    muxed directly onto video_mp4 -> out_mp4. Falls back cleanly to single-bus mux if only music is passed.
    """
    if voice_wav is None and sfx_wav is None:
        return mux_video_and_audio(video_mp4, music_wav, out_mp4)
    if not video_mp4.exists():
        raise FileNotFoundError(f"Missing silent video: {video_mp4}")
    if not music_wav.exists():
        raise FileNotFoundError(f"Missing music audio: {music_wav}")

    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    v_info = probe_media(video_mp4)
    target_dur = float(v_info["format"]["duration"])

    cmd = ["ffmpeg", "-y", "-i", str(video_mp4), "-i", str(music_wav)]
    idx_voice = None
    idx_sfx = None
    next_idx = 2
    if voice_wav is not None:
        if not voice_wav.exists():
            raise FileNotFoundError(f"Missing voice audio: {voice_wav}")
        cmd.extend(["-i", str(voice_wav)])
        idx_voice = next_idx
        next_idx += 1
    if sfx_wav is not None:
        if not sfx_wav.exists():
            raise FileNotFoundError(f"Missing SFX audio: {sfx_wav}")
        cmd.extend(["-i", str(sfx_wav)])
        idx_sfx = next_idx
        next_idx += 1

    filters: list[str] = []
    mix_inputs: list[str] = []

    if idx_voice is not None:
        # Carve gentle 1.45kHz pocket in BGM & duck smoothly under EVE-style voice
        filters.append(
            f"[1:a]aformat=sample_rates=44100:channel_layouts=stereo,"
            f"apad=whole_dur={target_dur + 0.3:.4f},atrim=0:{target_dur:.4f},"
            f"equalizer=f=1450:t=q:w=1.1:g=-3.0,volume={bgm_gain:.3f}[bgm]"
        )
        filters.append(
            f"[{idx_voice}:a]aformat=sample_rates=44100:channel_layouts=stereo,"
            f"apad=whole_dur={target_dur + 0.3:.4f},atrim=0:{target_dur:.4f},"
            f"aecho=0.85:0.88:16:0.12,volume={voice_gain:.3f},asplit=2[sc][vo]"
        )
        filters.append(
            "[bgm][sc]sidechaincompress=threshold=0.07:ratio=2.3:attack=16:release=320[duck]"
        )
        mix_inputs.extend(["[duck]", "[vo]"])
    else:
        filters.append(
            f"[1:a]aformat=sample_rates=44100:channel_layouts=stereo,"
            f"apad=whole_dur={target_dur + 0.3:.4f},atrim=0:{target_dur:.4f},"
            f"volume={bgm_gain:.3f}[bgm]"
        )
        mix_inputs.append("[bgm]")

    if idx_sfx is not None:
        filters.append(
            f"[{idx_sfx}:a]aformat=sample_rates=44100:channel_layouts=stereo,"
            f"apad=whole_dur={target_dur + 0.3:.4f},atrim=0:{target_dur:.4f},"
            f"volume={sfx_gain:.3f}[sfx]"
        )
        mix_inputs.append("[sfx]")

    filters.append(
        f"{''.join(mix_inputs)}amix=inputs={len(mix_inputs)}:duration=first:normalize=0,"
        f"loudnorm=I={lufs:.1f}:TP=-1.0:LRA=8,atrim=0:{target_dur:.4f}[aout]"
    )

    cmd.extend([
        "-filter_complex", ";".join(filters),
        "-map", "0:v:0",
        "-map", "[aout]",
        "-c:v", "copy",
        "-c:a", "aac",
        "-b:a", "192k",
        "-shortest",
        "-movflags", "+faststart",
        str(out_mp4),
        "-loglevel", "error",
    ])
    subprocess.run(cmd, check=True)
    return _write_manifest(out_mp4)


def assemble_scenes(clip_paths: list[Path], out_mp4: Path, reencode: bool = False) -> dict[str, Any]:
    """Assemble multiple rendered act MP4s in order via FFmpeg concat demuxer or zero-drift filtergraph."""
    if not clip_paths:
        raise ValueError("clip_paths must not be empty")
    for p in clip_paths:
        if not p.exists():
            raise FileNotFoundError(f"Missing scene clip: {p}")

    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    if reencode:
        cmd = ["ffmpeg", "-y"]
        filters: list[str] = []
        concat_inputs: list[str] = []
        for idx, p in enumerate(clip_paths):
            info = probe_media(p)
            v_stream = next((s for s in info["streams"] if s["codec_type"] == "video"), None)
            v_dur = float(v_stream["duration"]) if v_stream and "duration" in v_stream else float(info["format"]["duration"])
            cmd.extend(["-i", str(p.resolve())])
            filters.append(f"[{idx}:v]setpts=PTS-STARTPTS[v{idx}]")
            if any(s["codec_type"] == "audio" for s in info["streams"]):
                filters.append(
                    f"[{idx}:a]aformat=sample_rates=48000:channel_layouts=stereo,"
                    f"apad,atrim=duration={v_dur:.6f},asetpts=PTS-STARTPTS[a{idx}]"
                )
            else:
                filters.append(f"anullsrc=r=48000:cl=stereo:d={v_dur:.6f}[a{idx}]")
            concat_inputs.append(f"[v{idx}][a{idx}]")
        filters.append(f"{''.join(concat_inputs)}concat=n={len(clip_paths)}:v=1:a=1[vout][aout]")
        cmd.extend([
            "-filter_complex", ";".join(filters),
            "-map", "[vout]",
            "-map", "[aout]",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "15", "-preset", "medium",
            "-c:a", "aac", "-ar", "48000", "-b:a", "192k",
            "-movflags", "+faststart",
            str(out_mp4),
            "-loglevel", "error",
        ])
        subprocess.run(cmd, check=True)
        return _write_manifest(out_mp4)

    with tempfile.NamedTemporaryFile("w", suffix=".txt", encoding="utf-8", delete=False) as tf:
        concat_file = Path(tf.name)
        for p in clip_paths:
            escaped = str(p.resolve()).replace("'", "'\\''")
            tf.write(f"file '{escaped}'\n")
    try:
        cmd = [
            "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_file),
            "-c", "copy", "-movflags", "+faststart", str(out_mp4), "-loglevel", "error",
        ]
        subprocess.run(cmd, check=True)
    finally:
        concat_file.unlink(missing_ok=True)
    return _write_manifest(out_mp4)
