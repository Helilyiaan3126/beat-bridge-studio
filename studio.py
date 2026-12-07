#!/usr/bin/env python3
"""
Beat Bridge Studio — Zero-Framework Vibe-First Video & Music Toolkit.

Workflow:
  1. Write natural-language `rhythm.md` (pretend music exists: describe pacing, moods, pauses, drops)
  2. Hand `rhythm.md` to any artist or AI -> freely vibe `video/index.html` (zero SDK required!)
     Run: python studio.py capture projects/<name> --duration 42
  3. Hand `rhythm.md` + rendered video to composer/AI -> freely vibe `music/compose.py`
     Run: python studio.py synth projects/<name>
  4. Merge:
     Run: python studio.py mux projects/<name>
"""
from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

from tools.mux import assemble_scenes, mix_buses_and_mux, mux_video_and_audio, probe_media
from tools.synth import render_midi

REPO_ROOT = Path(__file__).resolve().parent
CAPTURE_MJS = REPO_ROOT / "tools" / "capture.mjs"

STARTER_RHYTHM_MD = """# 节奏桥接案：{name}

> 这不是配置文件，给做视频的和做音乐的直接当自然语言读、照着感觉 vibe 就行。

- **画面目标**：1280×720 · 30fps · 约 35–45 秒
- **假想配乐参考**：东方辉针城《辉光之针的小人族》原曲风（170 BPM，E 小调起手，后段可升半音）

## 情绪与节奏起伏

- **0:00 – 0:06（晶莹开场）**：
  假装此刻是清脆的钢琴、钢片琴和竖琴轻轻落下来。画面不急着堆文字，先抛出反直觉的视觉悬念；最后两秒像定音鼓滚奏把情绪猛拉起来。

- **0:06 – 0:18（灵巧展开 → 推升）**：
  小提琴跳动着带节奏，画面进入真正的动态演示 / 物理模拟 / 几何变形，顺着紧迫感把原理一步步推高。

- **0:18 – 0:24（突然抽空：柔板停顿）**：
  所有鼓和重低音瞬间撤掉，只剩八音盒、竖琴和独奏小提琴。画面跟着大幅留白、放慢呼吸，给出最戳人的一句转折或隐喻。

- **0:24 – 0:38（升半音爆发 → 尾声余韵）**：
  行军鼓点拉起，全乐队升半音炸开进入终极画面巡礼，最后柔和落回到开篇意象，留 2 秒多自然余韵淡出。
"""


def _proj_dir(arg: str) -> Path:
    p = Path(arg)
    if not p.is_absolute() and (REPO_ROOT / p).exists():
        p = REPO_ROOT / p
    return p.resolve()


def cmd_new(args: argparse.Namespace) -> None:
    d = REPO_ROOT / "projects" / args.name.strip()
    (d / "video").mkdir(parents=True, exist_ok=True)
    (d / "music").mkdir(parents=True, exist_ok=True)
    rhythm = d / "rhythm.md"
    if not rhythm.exists() or args.force:
        rhythm.write_text(STARTER_RHYTHM_MD.format(name=args.name.strip()), encoding="utf-8")
    print(f"[new] project ready: {d}")
    print(f"  1) edit natural-language rhythm bridge: {rhythm}")
    print(f"  2) vibe any standalone HTML animation:  {d / 'video' / 'index.html'}")
    print(f"  3) vibe bespoke music script:           {d / 'music' / 'compose.py'}")


def cmd_capture(args: argparse.Namespace) -> None:
    d = _proj_dir(args.project)
    html = Path(args.html) if args.html else (d / "video" / "index.html")
    out_mp4 = d / "out" / "video_silent.mp4"
    cmd = [
        "node", str(CAPTURE_MJS),
        str(html),
        "--duration", str(args.duration),
        "--fps", str(args.fps),
        "--width", str(args.width),
        "--height", str(args.height),
        "--out", str(out_mp4),
    ]
    if args.lossless:
        cmd.append("--lossless")
    subprocess.run(cmd, check=True)


def cmd_synth(args: argparse.Namespace) -> None:
    d = _proj_dir(args.project)
    out_dir = d / "out"
    out_dir.mkdir(parents=True, exist_ok=True)
    mid_path = Path(args.midi) if args.midi else (out_dir / "music.mid")

    compose_py = d / "music" / "compose.py"
    if not args.midi and compose_py.exists():
        env = dict(os.environ)
        env["PYTHONPATH"] = str(REPO_ROOT) + (os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else "")
        subprocess.run([sys.executable, str(compose_py), str(mid_path)], check=True, env=env)
    if not mid_path.exists():
        raise FileNotFoundError(f"MIDI not found: {mid_path} (expected {compose_py} or --midi)")

    # Auto-match silent video duration if already rendered and --duration not explicitly passed
    target_dur = args.duration
    vid_mp4 = out_dir / "video_silent.mp4"
    if target_dur is None and vid_mp4.exists():
        info = probe_media(vid_mp4)
        target_dur = float(info["format"]["duration"])
        print(f"[synth] auto-matched video duration: {target_dur:.3f}s")

    res = render_midi(mid_path, out_dir, duration_sec=target_dur, lufs=args.lufs, stems=args.stems)
    m = res["master"]
    print(f"[synth] done: {res['mp3_path']} (dur={m['duration_sec']}s, raw_peak={res['raw_peak']}, master_peak={m['peak']}, rms={m['rms']})")


def cmd_mux(args: argparse.Namespace) -> None:
    d = _proj_dir(args.project)
    out_dir = Path(args.out_dir).resolve() if args.out_dir else (d / "out")
    vid = Path(args.video).resolve() if args.video else (out_dir / "video_silent.mp4")
    mus = Path(args.music).resolve() if args.music else (out_dir / "music_master.wav")
    voice = Path(args.voice).resolve() if args.voice else None
    sfx = Path(args.sfx).resolve() if args.sfx else None
    out_mp4 = Path(args.out).resolve() if args.out else (out_dir / "final.mp4")
    res = mix_buses_and_mux(vid, mus, out_mp4, voice_wav=voice, sfx_wav=sfx)
    print(
        f"[mux] final ready: {res['final_video']} "
        f"({res['width']}x{res['height']}, v={res['video_duration_sec']}s, a={res['audio_duration_sec']}s, "
        f"delta={res['av_delta_sec']}s, {res['size_bytes'] / 1024 / 1024:.2f} MB)"
    )


def cmd_assemble(args: argparse.Namespace) -> None:
    d = _proj_dir(args.project)
    clips = [Path(c).resolve() if Path(c).is_absolute() else (d / c).resolve() for c in args.clips]
    out_mp4 = Path(args.out).resolve() if args.out else (d / "out" / "assembled_final.mp4")
    res = assemble_scenes(clips, out_mp4, reencode=args.reencode)
    print(
        f"[assemble] ready: {res['final_video']} "
        f"({len(clips)} clips, v={res['video_duration_sec']}s, a={res['audio_duration_sec']}s, "
        f"{res['size_bytes'] / 1024 / 1024:.2f} MB)"
    )


def main(argv: list[str] | None = None) -> None:
    p = argparse.ArgumentParser(prog="studio.py", description="Beat Bridge Studio — Zero-Framework Video & Touhou Music Toolkit")
    sub = p.add_subparsers(dest="cmd", required=True)

    p_new = sub.add_parser("new", help="Create a new project folder with natural-language rhythm.md")
    p_new.add_argument("name")
    p_new.add_argument("--force", action="store_true")
    p_new.set_defaults(func=cmd_new)

    p_cap = sub.add_parser("capture", help="Record any standalone HTML animation (video/index.html) to MP4 via virtual clock")
    p_cap.add_argument("project")
    p_cap.add_argument("--duration", "-d", type=float, required=True, help="Total duration in seconds")
    p_cap.add_argument("--fps", type=int, default=30)
    p_cap.add_argument("--width", type=int, default=1280)
    p_cap.add_argument("--height", type=int, default=720)
    p_cap.add_argument("--html", help="Optional custom HTML path instead of video/index.html")
    p_cap.add_argument("--lossless", action="store_true")
    p_cap.set_defaults(func=cmd_capture)

    p_syn = sub.add_parser("synth", help="Run music/compose.py (or render --midi) via portable FluidSynth + mastering")
    p_syn.add_argument("project")
    p_syn.add_argument("--midi", help="Optional existing MIDI file")
    p_syn.add_argument("--duration", "-d", type=float, default=None, help="Target audio duration (defaults to video_silent.mp4 length)")
    p_syn.add_argument("--lufs", type=float, default=-12.5)
    p_syn.add_argument("--stems", action="store_true", help="Also export 4 grouped WAV stems")
    p_syn.set_defaults(func=cmd_synth)

    p_mux = sub.add_parser("mux", help="Merge video + music (+ optional --voice / --sfx with sidechain ducking)")
    p_mux.add_argument("project")
    p_mux.add_argument("--video", help="Optional custom silent video path")
    p_mux.add_argument("--music", help="Optional custom music WAV path")
    p_mux.add_argument("--voice", help="Optional DX voice WAV path (triggers BGM ducking)")
    p_mux.add_argument("--sfx", help="Optional 8-bit SFX WAV path")
    p_mux.add_argument("--out-dir", help="Optional output directory override")
    p_mux.add_argument("--out", help="Optional final MP4 output path")
    p_mux.set_defaults(func=cmd_mux)

    p_asm = sub.add_parser("assemble", help="Concatenate ordered rendered act MP4s into one long-form MP4")
    p_asm.add_argument("project")
    p_asm.add_argument("clips", nargs="+", help="Ordered list of rendered MP4 clip paths")
    p_asm.add_argument("--out", help="Output assembled MP4 path")
    p_asm.add_argument("--reencode", action="store_true", help="Re-encode instead of stream copy")
    p_asm.set_defaults(func=cmd_assemble)

    args = p.parse_args(argv)
    args.func(args)


if __name__ == "__main__":
    main()
