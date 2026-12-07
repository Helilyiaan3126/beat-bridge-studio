#!/usr/bin/env python3
"""Lightweight retro 8-bit / chiptune SFX synthesizer for Beat Bridge Studio scenes."""
from __future__ import annotations

import math
import wave
from pathlib import Path
from typing import Iterable

import numpy as np

SR = 44100


def _square(freq: np.ndarray | float, t: np.ndarray, duty: float = 0.5) -> np.ndarray:
    phase = np.cumsum(freq / SR) if isinstance(freq, np.ndarray) else (freq * t)
    return np.where((phase % 1.0) < duty, 1.0, -1.0)


def _triangle(freq: np.ndarray | float, t: np.ndarray) -> np.ndarray:
    phase = np.cumsum(freq / SR) if isinstance(freq, np.ndarray) else (freq * t)
    p = phase % 1.0
    return 4.0 * np.abs(p - 0.5) - 1.0


def _synth_kind(kind: str, rng: np.random.Generator) -> np.ndarray:
    if kind == "chime":
        # Gentle two-note crystalline 8-bit sparkle
        parts = []
        for f, d in [(880.0, 0.08), (1318.5, 0.22)]:
            n = int(d * SR)
            t = np.arange(n) / SR
            env = np.exp(-t * 14.0) * np.minimum(1.0, t / 0.006)
            parts.append((0.6 * np.sin(2 * np.pi * f * t) + 0.4 * _triangle(f, t)) * env * 0.42)
        return np.concatenate(parts)

    if kind == "whoosh":
        # Soft filtered noise sweep (time door / scene shift)
        n = int(0.42 * SR)
        t = np.arange(n) / SR
        noise = rng.standard_normal(n)
        f = 260.0 + 1800.0 * np.sin(np.pi * t / 0.42) ** 1.4
        carrier = np.sin(2 * np.pi * np.cumsum(f) / SR)
        env = np.sin(np.pi * t / 0.42) ** 1.2
        return (0.55 * noise * 0.22 + 0.45 * carrier * 0.30) * env

    if kind == "pop":
        # Snappy desk / card / chalk pop
        n = int(0.11 * SR)
        t = np.arange(n) / SR
        f = 340.0 + 620.0 * (t / 0.11)
        env = np.exp(-t * 28.0) * np.minimum(1.0, t / 0.004)
        return _triangle(f, t) * env * 0.50

    if kind == "snap_multi":
        # Rapid 5-desk unfold "pa-pa-pa-pa-pa!"
        n = int(0.55 * SR)
        out = np.zeros(n)
        for i in range(5):
            st = int(i * 0.085 * SR)
            ln = int(0.08 * SR)
            t = np.arange(ln) / SR
            f = (520.0 + i * 95.0) * np.exp(-t * 6.0)
            env = np.exp(-t * 32.0) * np.minimum(1.0, t / 0.003)
            seg = (0.65 * _square(f, t, 0.25) + 0.35 * _triangle(f * 1.5, t)) * env * 0.40
            out[st:st + ln] += seg
        return out

    if kind == "alarm":
        # Restrained 2-pulse retro warning beep (conflict / error)
        parts = []
        for f in [620.0, 465.0]:
            n = int(0.14 * SR)
            t = np.arange(n) / SR
            env = np.exp(-t * 10.0) * np.minimum(1.0, t / 0.005)
            parts.append(_square(f, t, 0.25) * env * 0.34)
        return np.concatenate(parts)

    if kind == "crash":
        # Retro pixel impact / thud / explosion (soft-clipped, non-harsh)
        n = int(0.55 * SR)
        t = np.arange(n) / SR
        noise = rng.standard_normal(n)
        # Simple 1-pole lowpass via cumulative moving average
        kernel = np.ones(14) / 14.0
        rumble = np.convolve(noise, kernel, mode="same")
        f = 165.0 * np.exp(-t * 6.5) + 38.0
        sub = _triangle(f, t)
        env = np.exp(-t * 5.2) * np.minimum(1.0, t / 0.005)
        return (0.55 * rumble + 0.55 * sub) * env * 0.52

    if kind == "spark":
        # Keyboard rage sparks / electric sizzle
        n = int(0.28 * SR)
        t = np.arange(n) / SR
        f = 1100.0 + 900.0 * np.sin(2 * np.pi * 24.0 * t)
        env = np.exp(-t * 11.0) * np.minimum(1.0, t / 0.004)
        return (_square(f, t, 0.18) * 0.24 + rng.standard_normal(n) * 0.12) * env

    if kind == "clank":
        # Metallic container / glass dome drop "kuang-dang!"
        n = int(0.34 * SR)
        t = np.arange(n) / SR
        metal = (
            0.45 * np.sin(2 * np.pi * 310.0 * t)
            + 0.35 * np.sin(2 * np.pi * 684.0 * t)
            + 0.25 * np.sin(2 * np.pi * 1190.0 * t)
        )
        thud = _triangle(140.0 * np.exp(-t * 10.0) + 52.0, t) * 0.55
        env = np.exp(-t * 11.0) * np.minimum(1.0, t / 0.004)
        return (metal * 0.5 + thud) * env * 0.50

    if kind == "bell":
        # Pass-through service bell "ding!"
        n = int(0.45 * SR)
        t = np.arange(n) / SR
        s = (
            0.60 * np.sin(2 * np.pi * 1568.0 * t)
            + 0.30 * np.sin(2 * np.pi * 3136.0 * t)
            + 0.15 * np.sin(2 * np.pi * 4700.0 * t)
        )
        env = np.exp(-t * 7.5) * np.minimum(1.0, t / 0.002)
        return s * env * 0.44

    if kind == "toolbox_snap":
        # Crisp 8-bit level-up / artifact-locked-in arpeggio + latch click
        notes = [(587.33, 0.075), (739.99, 0.075), (880.00, 0.085), (1174.66, 0.24)]
        parts = []
        for f, d in notes:
            n = int(d * SR)
            t = np.arange(n) / SR
            env = np.exp(-t * 10.0) * np.minimum(1.0, t / 0.004)
            parts.append((0.55 * _square(f, t, 0.25) + 0.45 * _triangle(f, t)) * env * 0.38)
        return np.concatenate(parts)

    if kind == "fanfare":
        # Warm 5-note victory chord bloom for finale / title card
        notes = [(523.25, 0.08), (659.25, 0.08), (783.99, 0.08), (1046.50, 0.30)]
        parts = []
        for f, d in notes:
            n = int(d * SR)
            t = np.arange(n) / SR
            env = np.exp(-t * 7.0) * np.minimum(1.0, t / 0.005)
            parts.append((0.45 * _square(f, t, 0.25) + 0.55 * _triangle(f, t)) * env * 0.36)
        return np.concatenate(parts)

    raise ValueError(f"Unknown SFX kind: {kind}")


def render_sfx_track(
    events: Iterable[tuple[float, str, float]],
    duration_sec: float,
    out_wav: Path,
    seed: int = 2026,
) -> Path:
    """Render (time_sec, kind, gain) tuples into a clean mono 44.1kHz WAV."""
    rng = np.random.default_rng(seed)
    total_n = max(SR, int(math.ceil(duration_sec * SR)))
    buf = np.zeros(total_n, dtype=np.float64)
    for t_sec, kind, gain in events:
        sig = _synth_kind(kind, rng) * float(gain)
        st = max(0, int(round(t_sec * SR)))
        end = min(total_n, st + len(sig))
        if end > st:
            buf[st:end] += sig[:end - st]

    peak = float(np.max(np.abs(buf)))
    if peak > 0.85:
        buf = np.tanh(buf / peak * 1.15) / math.tanh(1.15) * 0.80

    out_wav.parent.mkdir(parents=True, exist_ok=True)
    pcm = np.clip(buf * 32767.0, -32768, 32767).astype(np.int16)
    with wave.open(str(out_wav), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm.tobytes())
    return out_wav
