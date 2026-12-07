#!/usr/bin/env python3
"""
Procedural Electric-Robot Chinese-Tone Voice ("WALL-E / EVE × Animalese × Gibberlink").
Zero cloud TTS dependency:
  - Uses pypinyin initials + finals + Mandarin 4-tone (with 3rd-tone sandhi)
  - Synthesizes consonant micro-transients (electric sparks / soft servo clicks)
    + moving vowel-tract formants + subtle ring-modulation / mechanical buzz
  - Coarticulates syllables at brisk natural chatter speed (no DTMF keypad beeping!)
  - Emits exact millisecond char/line timestamps (`cues.json`) for 1:1 typewriter
    subtitles and catgirl mouth-flap sync.
"""
from __future__ import annotations

import json
import math
import re
import wave
from pathlib import Path
from typing import Any

import numpy as np
from pypinyin import Style, pinyin
from scipy.signal import butter, lfilter

SR = 44100

# Vowel formant targets (F1, F2, F3 in Hz) for robotic vocal-tract resonance
VOWEL_FORMANTS: dict[str, tuple[float, float, float]] = {
    "a": (860.0, 1480.0, 2750.0),
    "o": (590.0, 1080.0, 2550.0),
    "e": (560.0, 1720.0, 2650.0),
    "i": (380.0, 2480.0, 3250.0),
    "u": (410.0, 980.0, 2450.0),
    "v": (390.0, 2050.0, 2750.0),  # ü
}

# Initial consonant acoustic classes for lively articulation (anti-keypad secret!)
FRICATIVE_INITIALS = {"zh", "ch", "sh", "r", "z", "c", "s", "j", "q", "x", "f", "h"}
PLOSIVE_INITIALS = {"b", "p", "d", "t", "g", "k"}
NASAL_INITIALS = {"m", "n", "l"}

# WALL-E / EVE inspired electric-catgirl voice recipes
PRESETS: dict[str, dict[str, Any]] = {
    # 1. EVE-inspired crystalline electric catgirl (airy formant sweep + light ring-mod sparkle)
    "eve_catgirl": {
        "label": "伊娃星辉电音猫娘（EVE 清亮电感 · 轻快连读）",
        "base_hz": 445.0,
        "syllable_sec": 0.084,
        "overlap_sec": 0.012,       # subtle legato overlap so phrases flow instead of beep-beep
        "tone_scale": 0.42,         # restrained Mandarin tone contour (feels Chinese, not slide-whistle)
        "osc": "eve_reed",
        "ring_hz": 1240.0,          # gentle electric ring-mod shimmer
        "ring_mix": 0.22,
        "crush_step": 0.0,          # clean crystalline electric
        "formant_mix": 0.72,
        "consonant_gain": 0.30,
        "lpf_hz": 5400.0,
    },
    # 2. WALL-E-inspired cozy mechanical servo-catgirl (warm buzzing reed + subtle bit-crush + servo clicks)
    "walle_cozy": {
        "label": "瓦力暖萌机械猫娘（WALL-E 温暖机械簧片味）",
        "base_hz": 365.0,
        "syllable_sec": 0.088,
        "overlap_sec": 0.010,
        "tone_scale": 0.44,
        "osc": "walle_buzz",
        "ring_hz": 290.0,           # warm mechanical servo rattle
        "ring_mix": 0.26,
        "crush_step": 0.055,        # cozy lo-fi speaker quantization grit
        "formant_mix": 0.78,
        "consonant_gain": 0.36,
        "lpf_hz": 4200.0,
    },
    # 3. EVE × WALL-E hybrid cyber-pet (snappy electric harmonic core + micro mechanical chatter)
    "eve_walle_hybrid": {
        "label": "伊娃×瓦力赛博萌宠混合版（电感清晰 + 轻机械味）",
        "base_hz": 415.0,
        "syllable_sec": 0.078,
        "overlap_sec": 0.013,
        "tone_scale": 0.38,
        "osc": "hybrid_elec",
        "ring_hz": 740.0,
        "ring_mix": 0.28,
        "crush_step": 0.032,
        "formant_mix": 0.74,
        "consonant_gain": 0.34,
        "lpf_hz": 5100.0,
    },
}

# Backwards-compatible alias for unit tests or scripts referencing the old default name
PRESETS["catgirl_flute"] = PRESETS["eve_catgirl"]

PUNCT_PAUSES: dict[str, float] = {
    "，": 0.14, ",": 0.14, "、": 0.09,
    "：": 0.16, ":": 0.16, "；": 0.17, ";": 0.17,
    "。": 0.24, ".": 0.19, "！": 0.24, "!": 0.24,
    "？": 0.26, "?": 0.26, "—": 0.10, "…": 0.14,
}

_GIBBERLINK_RE = re.compile(r"\[gibberlink(?::([0-9.]+))?\]", re.IGNORECASE)
_PAUSE_RE = re.compile(r"\[pause:([0-9.]+)\]", re.IGNORECASE)


def _tone_contour(tone: int, u: np.ndarray, scale: float = 0.42, is_half_third: bool = False) -> np.ndarray:
    """Restrained Mandarin tone pitch contour in semitones (avoids exaggerated slide-whistle)."""
    if tone == 1:  # 55 high level
        raw = 3.6 + 0.25 * np.sin(np.pi * u)
    elif tone == 2:  # 35 rising
        raw = -0.7 + 4.8 * (u ** 1.1)
    elif tone == 3:  # 214 dipping
        if is_half_third:
            raw = -1.2 - 2.3 * np.sin(np.pi * 0.55 * u)
        else:
            raw = -1.4 - 2.2 * np.sin(np.pi * np.minimum(u * 1.35, 1.0)) + 2.6 * np.maximum(0.0, (u - 0.55) / 0.45) ** 1.15
    elif tone == 4:  # 51 falling
        raw = 4.4 - 7.4 * (u ** 0.85)
    else:  # neutral
        raw = -0.4 - 0.9 * u
    return raw * scale


def _extract_vowels(final_py: str) -> tuple[str, str]:
    """Extract start & end vowel colors from a Pinyin final for diphthong formant glide."""
    s = final_py.lower()
    found = [ch for ch in s if ch in VOWEL_FORMANTS]
    if not found:
        return ("e", "e")
    if len(found) == 1:
        return (found[0], found[0])
    return (found[0], found[-1])


def _bandpass(x: np.ndarray, freq: float, bw: float) -> np.ndarray:
    nyq = SR * 0.5
    f0 = max(140.0, min(nyq - 300.0, freq))
    lo = max(0.004, (f0 - bw * 0.5) / nyq)
    hi = min(0.97, (f0 + bw * 0.5) / nyq)
    if hi <= lo + 0.002:
        return np.zeros_like(x)
    b, a = butter(2, [lo, hi], btype="band")
    return lfilter(b, a, x)


def _lowpass(x: np.ndarray, cutoff_hz: float) -> np.ndarray:
    b, a = butter(3, min(0.95, cutoff_hz / (SR * 0.5)), btype="low")
    return lfilter(b, a, x)


def _highpass(x: np.ndarray, cutoff_hz: float) -> np.ndarray:
    b, a = butter(2, max(0.005, min(0.9, cutoff_hz / (SR * 0.5))), btype="high")
    return lfilter(b, a, x)


def _consonant_transient(initial: str, rng: np.random.Generator, gain: float) -> np.ndarray:
    """Short electric/mechanical consonant burst so syllables articulate like WALL-E / EVE."""
    if not initial or gain <= 0:
        return np.zeros(0, dtype=np.float64)
    if initial in FRICATIVE_INITIALS:
        # Tiny electric spark / airy servo hiss (14ms)
        n = int(0.014 * SR)
        t = np.arange(n, dtype=np.float64) / SR
        noise = rng.standard_normal(n)
        spark = _bandpass(noise, 3600.0 if initial in ("j", "q", "x", "z", "c", "s") else 2400.0, 1400.0)
        # Subtle high-freq electric carrier chirp mixed into the consonant
        chirp = 0.25 * np.sin(2.0 * np.pi * (2800.0 + 900.0 * t / 0.014) * t)
        env = np.sin(np.pi * np.linspace(0.0, 1.0, n)) ** 1.1
        out = (spark * 1.6 + chirp) * env
        peak = float(np.max(np.abs(out))) or 1.0
        return (out / peak) * (0.42 * gain)
    if initial in PLOSIVE_INITIALS:
        # Soft mechanical micro-click / pop (9ms)
        n = int(0.009 * SR)
        t = np.arange(n, dtype=np.float64) / SR
        f_sweep = 1650.0 * np.exp(-t * 280.0) + 260.0
        pop = np.sin(2.0 * np.pi * np.cumsum(f_sweep) / SR)
        noise = _bandpass(rng.standard_normal(n), 2100.0, 1100.0) * 0.35
        env = np.exp(-t * 320.0) * np.minimum(1.0, np.arange(n) / 14.0)
        out = (pop + noise) * env
        peak = float(np.max(np.abs(out))) or 1.0
        return (out / peak) * (0.48 * gain)
    if initial in NASAL_INITIALS:
        # Gentle resonant vocal hum onset (10ms)
        n = int(0.010 * SR)
        t = np.arange(n, dtype=np.float64) / SR
        hum = np.sin(2.0 * np.pi * 340.0 * t) + 0.3 * np.sin(2.0 * np.pi * 680.0 * t)
        env = np.sin(np.pi * np.linspace(0.0, 1.0, n))
        return hum * env * (0.28 * gain)
    return np.zeros(0, dtype=np.float64)


def _synth_syllable(
    preset: dict[str, Any],
    initial: str,
    final_py: str,
    tone: int,
    dur_sec: float,
    pitch_shift: float,
    gain: float,
    rng: np.random.Generator,
    is_half_third: bool = False,
) -> np.ndarray:
    n = max(128, int(round(dur_sec * SR)))
    t = np.arange(n, dtype=np.float64) / SR
    u = np.linspace(0.0, 1.0, n, endpoint=False)

    # Restrained Mandarin tone + lively micro-inflection
    semis = _tone_contour(tone, u, scale=preset["tone_scale"], is_half_third=is_half_third) + pitch_shift
    # Subtle EVE-like robotic pitch bend at attack
    semis += -1.3 * np.exp(-u * 22.0)

    freq = preset["base_hz"] * (2.0 ** (semis / 12.0))
    phase = 2.0 * np.pi * np.cumsum(freq) / SR

    # Rich harmonic vocal-tract excitation source (NOT a bare DTMF sine!)
    osc = preset["osc"]
    if osc == "eve_reed":
        # Silky electric reed: warm odd+even harmonics + light FM electric glint
        src = (
            0.55 * np.sin(phase)
            + 0.34 * np.sin(2.0 * phase + 0.2)
            + 0.22 * np.sin(3.0 * phase)
            + 0.14 * np.sin(4.0 * phase)
            + 0.09 * np.sin(5.0 * phase)
            + 0.12 * np.sin(phase + 0.7 * np.sin(3.0 * phase))
        )
    elif osc == "walle_buzz":
        # Warm mechanical saw/pulse reed (band-limited 8 harmonics)
        src = np.zeros(n, dtype=np.float64)
        for h in range(1, 9):
            src += (1.0 / (h ** 0.88)) * np.sin(h * phase + (0.35 if h % 2 == 0 else 0.0))
        # Subtle mechanical pitch jitter (servo charm)
        src *= (1.0 + 0.08 * np.sin(2.0 * np.pi * 48.0 * t))
    else:  # hybrid_elec
        src = (
            0.50 * np.sin(phase)
            + 0.36 * np.sin(2.0 * phase)
            + 0.26 * np.sin(3.0 * phase + 0.2)
            + 0.16 * np.sin(4.0 * phase)
            + 0.12 * np.sin(5.0 * phase)
            + 0.18 * np.sin(phase + 1.1 * np.exp(-u * 4.0) * np.sin(2.5 * phase))
        )

    # Dynamic 3-formant vocal-tract filter (crossfade start vowel -> end vowel for natural speech feel)
    v1, v2 = _extract_vowels(final_py)
    f1a, f2a, f3a = VOWEL_FORMANTS[v1]
    f1b, f2b, f3b = VOWEL_FORMANTS[v2]

    def formant_bank(x: np.ndarray, f1: float, f2: float, f3: float) -> np.ndarray:
        return (
            1.15 * _bandpass(x, f1, 180.0)
            + 0.85 * _bandpass(x, f2, 260.0)
            + 0.42 * _bandpass(x, f3, 360.0)
        )

    bank_a = formant_bank(src, f1a, f2a, f3a)
    if v1 == v2:
        vocal = bank_a
    else:
        bank_b = formant_bank(src, f1b, f2b, f3b)
        blend = u ** 1.2
        vocal = (1.0 - blend) * bank_a + blend * bank_b

    fm = preset["formant_mix"]
    sig = (1.0 - fm) * src + fm * (vocal * 2.1)

    # Electric ring modulation (the signature WALL-E / EVE metallic-electric vocal sheen!)
    ring_mix = preset["ring_mix"]
    if ring_mix > 0:
        ring_freq = preset["ring_hz"] * (1.0 + 0.06 * np.sin(2.0 * np.pi * 12.0 * t))
        ring_car = np.sin(2.0 * np.pi * np.cumsum(ring_freq) / SR)
        sig = (1.0 - ring_mix) * sig + ring_mix * (sig * ring_car * 1.45)

    # Optional subtle lo-fi mechanical speaker quantization grit (WALL-E vibe)
    step = preset["crush_step"]
    if step > 0:
        peak_pre = float(np.max(np.abs(sig))) or 1.0
        norm = sig / peak_pre
        norm = np.round(norm / step) * step
        sig = norm * peak_pre

    sig = _highpass(sig, 180.0)
    sig = _lowpass(sig, preset["lpf_hz"])

    # Lively expressive envelope (snappy attack, organic tail)
    atk = max(14, int(0.008 * SR))
    rel = max(24, int(0.018 * SR))
    env = np.ones(n, dtype=np.float64)
    if atk < n:
        env[:atk] = np.sin(np.linspace(0.0, np.pi * 0.5, atk)) ** 1.15
    if rel < n:
        env[-rel:] = np.cos(np.linspace(0.0, np.pi * 0.5, rel)) ** 1.5
    env *= (0.72 + 0.28 * np.exp(-u * 2.6))
    sig = sig * env

    peak = float(np.max(np.abs(sig)))
    if peak > 1e-6:
        sig = sig / peak * (0.72 * gain)

    # Prepend crisp electric/servo consonant transient blended into onset
    cons = _consonant_transient(initial, rng, preset["consonant_gain"] * gain)
    if len(cons) > 0:
        overlap = min(len(cons) // 2, n // 3)
        out = np.zeros(len(cons) + n - overlap, dtype=np.float64)
        out[:len(cons)] += cons
        out[len(cons) - overlap:] += sig
        return out
    return sig


def synth_gibberlink_burst(dur_sec: float = 0.72, seed: int = 42) -> np.ndarray:
    """Playful fast FSK chirp burst inspired by the viral AI-to-AI Gibberlink (ggwave) gag."""
    rng = np.random.default_rng(seed)
    carriers = np.array([1244.5, 1396.9, 1568.0, 1864.7, 2093.0, 2489.0, 2793.8, 3135.9, 3520.0])
    hop_sec = 0.038
    n_hops = max(5, int(round(dur_sec / hop_sec)))
    chunks: list[np.ndarray] = []
    for _ in range(n_hops):
        n = int(round(hop_sec * SR))
        t = np.arange(n, dtype=np.float64) / SR
        f1 = float(carriers[rng.integers(0, len(carriers))])
        f2 = float(carriers[rng.integers(0, len(carriers))])
        w = 0.60 * np.sin(2.0 * np.pi * f1 * t) + 0.40 * np.sin(2.0 * np.pi * f2 * t)
        env = np.sin(np.pi * np.linspace(0.0, 1.0, n)) ** 0.55
        chunks.append(w * env * 0.48)
    out = np.concatenate(chunks)
    return _lowpass(out, 4800.0)


def _tokenize_line(text: str) -> list[dict[str, Any]]:
    """Split a dialogue line into Chinese chars (initial + final + tone), ASCII words, pauses, tags."""
    tokens: list[dict[str, Any]] = []
    i = 0
    n = len(text)
    while i < n:
        m_gib = _GIBBERLINK_RE.match(text, i)
        if m_gib:
            dur = float(m_gib.group(1)) if m_gib.group(1) else 0.70
            tokens.append({"kind": "gibberlink", "text": "", "dur": dur})
            i = m_gib.end()
            continue
        m_pause = _PAUSE_RE.match(text, i)
        if m_pause:
            tokens.append({"kind": "pause", "text": "", "dur": float(m_pause.group(1))})
            i = m_pause.end()
            continue
        ch = text[i]
        if "\u4e00" <= ch <= "\u9fff":
            py_raw = pinyin(ch, style=Style.TONE3, neutral_tone_with_five=True)[0][0]
            ini = pinyin(ch, style=Style.INITIALS, strict=False)[0][0]
            fin = pinyin(ch, style=Style.FINALS, strict=False)[0][0] or py_raw[:-1]
            tone = int(py_raw[-1]) if py_raw and py_raw[-1].isdigit() else 5
            tokens.append({
                "kind": "hanzi",
                "text": ch,
                "pinyin": py_raw,
                "initial": ini,
                "final": fin,
                "tone": tone,
            })
            i += 1
        elif ch.isalnum() or ch in ("-", "_"):
            j = i
            while j < n and (text[j].isalnum() or text[j] in ("-", "_", ".")):
                j += 1
            tokens.append({"kind": "ascii", "text": text[i:j]})
            i = j
        elif ch in PUNCT_PAUSES:
            tokens.append({"kind": "punct", "text": ch, "dur": PUNCT_PAUSES[ch]})
            i += 1
        elif ch.isspace():
            i += 1
        else:
            tokens.append({"kind": "silent_char", "text": ch})
            i += 1
    return tokens


def render_dialogue(
    lines: list[dict[str, Any]],
    out_wav: Path,
    out_cues: Path | None = None,
    preset_name: str = "eve_catgirl",
    speed: float = 1.0,
) -> dict[str, Any]:
    """
    Render dialogue lines into a brisk, coarticulated WALL-E/EVE-style electric voice WAV
    plus exact millisecond char/line cues JSON.
    """
    if preset_name not in PRESETS:
        raise ValueError(f"Unknown preset '{preset_name}'. Available: {list(PRESETS)}")
    preset = PRESETS[preset_name]
    rng = np.random.default_rng(2026)

    # Dynamic overlap-add buffer so adjacent syllables flow like connected speech
    buf = np.zeros(SR * 4, dtype=np.float64)
    cursor_samples = 0
    line_cues: list[dict[str, Any]] = []

    def ensure_cap(end_sample: int) -> None:
        nonlocal buf
        if end_sample + SR > len(buf):
            new_len = max(len(buf) * 2, end_sample + SR * 4)
            nb = np.zeros(new_len, dtype=np.float64)
            nb[:len(buf)] = buf
            buf = nb

    def place_audio(arr: np.ndarray, overlap_sec: float = 0.0) -> tuple[float, float]:
        nonlocal cursor_samples
        ov = min(int(round(overlap_sec * SR)), cursor_samples, len(arr) // 3)
        start_s = max(0, cursor_samples - ov)
        end_s = start_s + len(arr)
        ensure_cap(end_s)
        buf[start_s:end_s] += arr
        cursor_samples = end_s
        return round(start_s / SR, 4), round(end_s / SR, 4)

    def advance_silence(sec: float) -> None:
        nonlocal cursor_samples
        if sec <= 0:
            return
        cursor_samples += max(1, int(round(sec * SR)))
        ensure_cap(cursor_samples)

    for idx, item in enumerate(lines):
        line_id = item.get("id", f"line_{idx + 1:02d}")
        raw_text = item["text"]
        emotion = item.get("emotion", "normal")
        lp = PRESETS.get(item.get("preset", preset_name), preset)
        tokens = _tokenize_line(raw_text)

        emo_pitch = {
            "normal": 0.0,
            "excited": 1.3,
            "startled": 2.4,
            "squint": -1.8,
            "serious": -1.0,
        }.get(emotion, 0.0)
        emo_speed = {
            "excited": 1.12,
            "startled": 1.16,
            "squint": 0.88,
        }.get(emotion, 1.0) * speed

        visible_text = "".join(t["text"] for t in tokens if t["text"])
        is_question = visible_text.rstrip("”」』)）").endswith(("？", "?"))
        is_exclaim = visible_text.rstrip("”」』)）").endswith(("！", "!"))

        hanzi_indices = [k for k, tk in enumerate(tokens) if tk["kind"] == "hanzi"]
        last_two = set(hanzi_indices[-2:]) if len(hanzi_indices) >= 2 else set(hanzi_indices)

        line_start = round(cursor_samples / SR, 4)
        char_cues: list[dict[str, Any]] = []
        prev_was_speech = False

        for k, tk in enumerate(tokens):
            kind = tk["kind"]
            if kind == "hanzi":
                tone = tk["tone"]
                next_tok = tokens[k + 1] if k + 1 < len(tokens) else None
                next_is_hanzi = bool(next_tok and next_tok["kind"] == "hanzi")
                # Authentic Mandarin 3rd-tone sandhi: 3 + 3 -> 2 + 3
                eff_tone = 2 if (tone == 3 and next_is_hanzi and next_tok["tone"] == 3) else tone
                is_half_third = (eff_tone == 3 and next_is_hanzi)

                # Slight natural duration variation so chatter feels alive, never metronomic
                jitter_dur = float(rng.uniform(0.90, 1.10))
                dur = (lp["syllable_sec"] * jitter_dur) / emo_speed
                if eff_tone == 5:
                    dur *= 0.68
                gain = 0.72 if eff_tone == 5 else (1.04 if is_exclaim else 0.96)
                shift = emo_pitch + float(rng.uniform(-0.32, 0.32))
                if is_question and k in last_two:
                    shift += 1.9 if k == hanzi_indices[-1] else 0.8
                elif is_exclaim and k == (hanzi_indices[-1] if hanzi_indices else -1):
                    shift += 1.0

                sig = _synth_syllable(
                    lp, tk["initial"], tk["final"], eff_tone, dur,
                    pitch_shift=shift, gain=gain, rng=rng, is_half_third=is_half_third,
                )
                ov = (lp["overlap_sec"] / emo_speed) if prev_was_speech else 0.0
                t0, t1 = place_audio(sig, overlap_sec=ov)
                char_cues.append({
                    "text": tk["text"],
                    "pinyin": tk["pinyin"],
                    "tone": tone,
                    "start": t0,
                    "end": t1,
                })
                prev_was_speech = True

            elif kind == "ascii":
                word = tk["text"]
                n_syl = max(1, min(3, math.ceil(len(word) / 3.5)))
                t0_word = round(cursor_samples / SR, 4)
                for s_i in range(n_syl):
                    tone = 1 if s_i < n_syl - 1 else 4
                    dur = (lp["syllable_sec"] * 0.85) / emo_speed
                    sig = _synth_syllable(lp, "k" if s_i == 0 else "t", "i", tone, dur, emo_pitch + 0.6, 0.92, rng)
                    place_audio(sig, overlap_sec=(lp["overlap_sec"] if (prev_was_speech or s_i > 0) else 0.0))
                char_cues.append({
                    "text": word,
                    "pinyin": word,
                    "tone": 0,
                    "start": t0_word,
                    "end": round(cursor_samples / SR, 4),
                })
                prev_was_speech = True

            elif kind == "gibberlink":
                advance_silence(0.05)
                gib = synth_gibberlink_burst(dur_sec=tk["dur"], seed=100 + idx * 17 + k)
                t0, t1 = place_audio(gib, overlap_sec=0.0)
                char_cues.append({
                    "text": "⟪♪⟫",
                    "pinyin": "gibberlink",
                    "tone": -1,
                    "start": t0,
                    "end": t1,
                    "is_gibberlink": True,
                })
                advance_silence(0.06)
                prev_was_speech = False

            elif kind == "punct":
                t_now = round(cursor_samples / SR, 4)
                char_cues.append({"text": tk["text"], "pinyin": "", "tone": 0, "start": t_now, "end": t_now})
                advance_silence(tk["dur"] / speed)
                prev_was_speech = False

            elif kind == "pause":
                advance_silence(tk["dur"])
                prev_was_speech = False

            elif kind == "silent_char":
                t_now = round(cursor_samples / SR, 4)
                char_cues.append({"text": tk["text"], "pinyin": "", "tone": 0, "start": t_now, "end": t_now})

        line_end = round(cursor_samples / SR, 4)
        line_cues.append({
            "id": line_id,
            "emotion": emotion,
            "text": visible_text,
            "start": line_start,
            "end": line_end,
            "chars": char_cues,
        })
        pause_after = float(item.get("pause_after", 0.28))
        if pause_after > 0:
            advance_silence(pause_after)

    full = buf[:max(1, cursor_samples)].copy()
    # Gentle soft-clip warmth + clean normalization to -2.5 dBFS
    peak = float(np.max(np.abs(full)))
    if peak > 1e-6:
        full = np.tanh((full / peak) * 1.15) / math.tanh(1.15) * 0.74

    out_wav.parent.mkdir(parents=True, exist_ok=True)
    pcm = np.clip(full * 32767.0, -32768, 32767).astype(np.int16)
    with wave.open(str(out_wav), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm.tobytes())

    manifest = {
        "preset": preset_name,
        "preset_label": preset["label"],
        "sample_rate": SR,
        "duration_sec": round(len(full) / SR, 4),
        "lines": line_cues,
    }
    if out_cues is not None:
        out_cues.parent.mkdir(parents=True, exist_ok=True)
        out_cues.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    return manifest


if __name__ == "__main__":
    import argparse

    p = argparse.ArgumentParser(description="Synthesize WALL-E/EVE-inspired Mandarin-tone electric voice + cues.json")
    p.add_argument("text", help="Inline text or path to JSON lines file")
    p.add_argument("--out", "-o", required=True, help="Output WAV path")
    p.add_argument("--cues", help="Optional output cues.json path")
    p.add_argument("--preset", default="eve_catgirl", choices=list(PRESETS))
    p.add_argument("--speed", type=float, default=1.0)
    args = p.parse_args()

    src_path = Path(args.text)
    if src_path.exists() and src_path.suffix.lower() == ".json":
        lines_data = json.loads(src_path.read_text(encoding="utf-8"))
    else:
        lines_data = [{"id": "line_01", "text": args.text, "emotion": "normal", "pause_after": 0.25}]

    out_wav = Path(args.out)
    out_cues = Path(args.cues) if args.cues else out_wav.with_suffix(".cues.json")
    info = render_dialogue(lines_data, out_wav, out_cues, preset_name=args.preset, speed=args.speed)
    print(f"[voice_blip] {args.preset}: {out_wav} ({info['duration_sec']}s, {len(info['lines'])} lines) -> {out_cues}")
