#!/usr/bin/env python3
"""
Original Touhou-style velvet chamber BGM for Act 5 of "50 Years of Building Walls":
  《1947 年那只烤焦的飞蛾，如何倒转软件经济学》 (Bug / CI · Relic 5 / 5 · FULL!)

Composer Notes:
  - Tempo: 116 BPM (1 bar = 2.0690s, 1 beat = 0.5172s, 1 sixteenth = 0.1293s)
  - Total Duration: ~69.12s (aligned to cues.json 68.7802s across Bars 0–33, ending cleanly at step 534.5)
  - Original Key & Harmonic World (distinct from Acts 0–3; mirrors Act 0's 1947 moth and crowns the 5 / 5 finale):
      * Key I  (Bars 0–23,  0.00–49.66s): Vintage Clockwork G minor / Warm Amber Bb Major —
        delicate 1947 Harvard Mark II relay ticks, nostalgic cream logbook warmth, weary 50-year QA
        checklist pulse, crisp 2000s CI green-stamp conveyor, crimson regression iron-gate lock,
        and 2026 Lydian starlight flip.
      * Key II (Bars 24–31, 49.66–66.21s): +2 Semitone Touhou Philosophical Lift to A minor / Open-Sky C Major —
        weightless soaring harmony for the Great Scale Reversal ("天平瞬间倒转"), self-healing CI loop
        with a crystal-clear Gibberlink pocket, and serene human-taste craftsmanship.
      * Finale (Bars 32–33, 66.21–69.12s): Radiant Cmaj9 Sunrise Resolution ("五格满载入箱 · 5 / 5 FULL!"),
        completing the five-relic toolbox cycle with a tender 5-note ascending Touhou sign-off and
        a nostalgic 1947 music-box echo.
  - Velvet Chamber Discipline (tucked warmly beneath eve_catgirl narration):
      * Core ensemble: Piano + Harp + Celesta + Soft Strings + Warm Bass + Light Chamber Percussion + Sparse Timpani.
      * Strictly tacet: ZUNpet, synth brass, harpsichord, electric guitar.
      * Airy Flute + Warm Mid-Register Violin enter ONLY at the two signature highlights:
          1. Bars 24–25 (49.66–53.79s): Great Scale Reversal philosophical motif & 2.75s awe bloom
          2. Bars 32–33 (66.21–69.12s): 5 / 5 FULL! radiant Cmaj9 Toolbox Grand Sign-Off
  - Three Surgical Breathing / Comedic / Easter-Egg Pockets:
      1. 19.66–22.11s (Bar 9 Beat 3 – Bar 10 Beat 3.5): CD-ROM shipped-with-Bug deadpan drop-out
      2. 46.94–49.27s (Bar 22 step 11 – Bar 23 step 13): AI east-wall/west-wall comedic drop-out -> golden harp lift
      3. 56.12–57.09s (Bar 27 steps 2–9.5): Full mid/high clear pocket for 56.32–56.97s Gibberlink telegraph
"""
from __future__ import annotations

import sys
from pathlib import Path

# Allow standalone execution even if PYTHONPATH is omitted
_REPO_ROOT = Path(__file__).resolve().parents[4]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from tools.touhou_kit import TouhouBand, midi_note as N

BPM = 116.0


def _chord(root: str, tones: list[str]) -> tuple[int, list[int]]:
    return (N(root), [N(t) for t in tones])


def compose(out_mid: Path) -> float:
    band = TouhouBand(bpm=BPM)

    # ------------------------------------------------------------------
    # Global Chamber-Balance Expression (CC11)
    # Velvety, intimate chamber headroom leaving eve_catgirl narration crisp.
    # ------------------------------------------------------------------
    band.cc("piano",   0, 11, 84)
    band.cc("harp",    0, 11, 80)
    band.cc("celesta", 0, 11, 76)
    band.cc("strings", 0, 11, 66)
    band.cc("bass",    0, 11, 76)
    band.cc("drums",   0, 11, 66)
    band.cc("timpani", 0, 11, 70)
    band.cc("flute",   0, 11, 86)
    band.cc("violin",  0, 11, 62)

    # ------------------------------------------------------------------
    # Harmonic Palette (Mid-low storybook voicings, zero muddy clutter)
    # ------------------------------------------------------------------
    # Key I: Vintage Clockwork G minor / Warm Amber Bb Major (Bars 0–23)
    Gm9       = _chord("G2",  ["G3", "A3", "Bb3", "D4"])
    Gm7       = _chord("G2",  ["G3", "Bb3", "D4", "F4"])
    Ebmaj7    = _chord("Eb3", ["G3", "Bb3", "D4", "Eb4"])
    Ebmaj7s11 = _chord("Eb3", ["G3", "A3", "Bb3", "D4"])
    Cm9       = _chord("C3",  ["G3", "C4", "D4", "Eb4"])
    Cm7       = _chord("C3",  ["G3", "Bb3", "C4", "Eb4"])
    D7sus4    = _chord("D3",  ["G3", "A3", "C4", "D4"])
    D7        = _chord("D3",  ["F#3", "A3", "C4", "D4"])
    Bbmaj7    = _chord("Bb2", ["F3", "A3", "Bb3", "D4"])
    Bb_D      = _chord("D3",  ["F3", "Bb3", "D4", "F4"])
    Fadd9     = _chord("F2",  ["F3", "G3", "A3", "C4"])
    F6        = _chord("F2",  ["F3", "A3", "C4", "D4"])
    F_A       = _chord("A2",  ["F3", "A3", "C4", "F4"])
    F7sus4    = _chord("F2",  ["F3", "Bb3", "C4", "Eb4"])
    Dm7_F     = _chord("F2",  ["F3", "A3", "C4", "D4"])
    Am7b5     = _chord("A2",  ["G3", "A3", "C4", "Eb4"])
    Edim7     = _chord("E2",  ["G3", "Bb3", "Db4", "E4"])
    A7_Csh    = _chord("C#3", ["G3", "A3", "C#4", "E4"])

    # Key II: +2 Semitone Philosophical Lift — A minor / Open-Sky C Major (Bars 24–31)
    Fmaj7     = _chord("F2",  ["F3", "A3", "C4", "E4"])
    Gadd9     = _chord("G2",  ["G3", "A3", "B3", "D4"])
    G7sus4    = _chord("G2",  ["G3", "C4", "D4", "F4"])
    G7        = _chord("G2",  ["G3", "B3", "D4", "F4"])
    Am9       = _chord("A2",  ["G3", "A3", "B3", "E4"])
    Em7_G     = _chord("G2",  ["G3", "B3", "D4", "E4"])
    Em7_B     = _chord("B2",  ["G3", "B3", "D4", "E4"])
    Dm9       = _chord("D3",  ["F3", "A3", "C4", "E4"])
    Cmaj7     = _chord("C3",  ["G3", "B3", "C4", "E4"])

    # Finale Key III: Radiant Cmaj9 Sunrise Resolution (Bars 32–33)
    Cmaj9     = _chord("C3",  ["G3", "B3", "D4", "E4"])

    # 34 Bars @ 116 BPM (Bar 0..33 -> ending smoothly at step 534.5 = 69.12s)
    bars: list[list[tuple[int, int, tuple[int, list[int]]]]] = [
        # --- Section 1: 1947 Harvard Mark II Relay Room & Moth Logbook (0.00–12.41s) ---
        [(0, 16, Gm9)],                                  # Bar 0:  a5_01_1947 (0.00–1.72s) "回到1947年9月9日的哈佛机房。"
        [(0, 8, Ebmaj7), (8, 8, D7sus4)],                # Bar 1:  hold -> a5_02_moth starts @ 3.77s (step 13.2)
        [(0, 8, Cm9), (8, 8, D7)],                       # Bar 2:  "继电器里夹出一只烤焦飞蛾！" (5.29s = step 8.9)
        [(0, 16, Gm9)],                                  # Bar 3:  amazed hold -> a5_03_logbook starts @ 8.15s (step 15)
        [(0, 8, Ebmaj7), (8, 8, Bb_D)],                  # Bar 4:  "大家用胶带把它贴进日志：发现第一例真正的虫子。"
        [(0, 8, Cm9), (8, 8, D7sus4)],                   # Bar 5:  warm cream logbook reading hold (10.11–12.56s)

        # --- Section 2: 50 Years of Manual QA & CD-ROM Despair (12.41–22.11s) ---
        [(0, 8, Gm7), (8, 8, Dm7_F)],                    # Bar 6:  a5_04_qa (12.56s) "之后五十年靠人海捉虫："
        [(0, 8, Ebmaj7), (8, 8, D7sus4)],                # Bar 7:  "几十人拿纸单点一个月。" + checklist calendar hold
        [(0, 8, Bbmaj7), (8, 8, F_A)],                   # Bar 8:  a5_05_cdrom (17.28s) "压成几十万张光盘发往全国，"
        [(0, 4, Edim7), (4, 4, D7)],                     # Bar 9:  "出厂才发现Bug直接绝望！" (19.17s = step 4.2) -> Beat 3 DEAD STOP!
        [(12, 4, Fadd9)],                                # Bar 10: 19.66–22.11s GAG #1 VACUUM -> Beat 4 (22.24s) CI pickup!

        # --- Section 3: 2000s Automated CI Conveyor & Red-Light Lock (22.24–31.03s) ---
        [(0, 8, Bbmaj7), (8, 8, Fadd9)],                 # Bar 11: a5_06_ci (22.18–24.36s) "写代码查代码，装上自动红绿灯考官！"
        [(0, 8, Gm9), (8, 8, Ebmaj7)],                   # Bar 12: crisp green PASS stamp hold -> a5_07 starts @ 26.76s (step 15)
        [(0, 6, Gm7), (6, 4, Cm7), (10, 2, A7_Csh), (12, 4, D7)],  # Bar 13: "碰塌老功能，立刻亮红灯锁门！" (28.53s = Beat 4 LOCK!)
        [(0, 8, Gm9), (8, 8, F7sus4)],                   # Bar 14: hazard safely gated hold (29.10–31.55s)

        # --- Section 4: Old Law -> 2026 Flip -> Free Code -> East/West Gag (31.03–49.66s) ---
        [(0, 8, Gm9), (8, 8, Ebmaj7)],                   # Bar 15: a5_08_oldlaw (31.55s = Beat 2) "过去五十年有条铁律：写代码最贵，"
        [(0, 8, Cm9), (8, 4, D7sus4), (12, 4, D7)],      # Bar 16: "一赶工期先砍测试。" + weighted scale hold
        [(0, 8, Gm9), (8, 8, Ebmaj7s11)],                # Bar 17: a5_09_flip (36.09s; "2026" @ 36.22s = Beat 3 Lydian glint!)
        [(0, 8, Fadd9), (8, 8, Gm9)],                    # Bar 18: "彻底翻天了！" (37.47s = step 1.8) + midair formula flip hold
        [(0, 8, Bbmaj7), (8, 8, Fadd9)],                 # Bar 19: a5_10_free (40.29s = Beat 3) "强AI几十秒吐出一千行代码，"
        [(0, 8, Gm7), (8, 8, Ebmaj7)],                   # Bar 20: "‘写代码’几乎免费了——" + price-to-zero fountain hold
        [(0, 8, Gm7), (8, 8, Cm7)],                      # Bar 21: a5_11_halluc (44.51s = Beat 3) "可它特爱一本正经胡说八道，"
        [(0, 4, Am7b5), (4, 4, D7), (8, 3, Gm7)],        # Bar 22: "修好东墙顺手把西墙撞塌！" (46.55s = Beat 3 tumble) -> step 11 DEAD STOP!
        [],                                              # Bar 23: 46.94–49.27s GAG #2 VACUUM -> steps 13–15.5 golden harp dawn sweep!

        # --- Section 5: +2 Semitone Great Scale Reversal & Self-Healing Loop (49.66–57.93s) ---
        [(0, 8, Fmaj7), (8, 8, Gadd9)],                  # Bar 24: a5_12_scale (49.63s = Beat 1!) "天平瞬间倒转：代码砖轻如羽毛，验收尺子才最贵！"
        [(0, 8, Am9), (8, 8, Em7_G)],                    # Bar 25: 51.72–54.47s (2.75s) AWE HOLD — Flute & Violin soaring philosophical arc
        [(0, 8, Dm9), (8, 8, Gadd9)],                    # Bar 26: a5_13_loop (54.47s) "人类先立好红绿灯，让AI自己撞红改到全绿再交卷："
        [(0, 8, Fmaj7), (8, 8, G7sus4)],                 # Bar 27: Steps 2–9.5 (56.12–57.09s) GIBBERLINK POCKET -> ALL GREEN reply!

        # --- Section 6: Human Taste & 5 / 5 FULL! Toolbox Grand Finale (57.93–69.12s) ---
        [(0, 8, Cmaj7), (8, 8, Em7_B)],                  # Bar 28: calm loop -> a5_14_taste starts @ 59.53s (Beat 4)
        [(0, 8, Am9), (8, 8, Fmaj7)],                    # Bar 29: "机械对错交给机器死守，你只需要把关最后的审美和手感。"
        [(0, 8, Dm9), (8, 8, Gadd9)],                    # Bar 30: warm serif cadence -> a5_15_toolbox starts @ 63.99s (step 14.8)
        [(0, 8, Fmaj7), (8, 4, Gadd9), (12, 4, G7)],     # Bar 31: "胶带飞蛾与红绿灯标尺，最后一件法器，五格满载入箱！" -> 5-slot lightup!
        [(0, 16, Cmaj9)],                                # Bar 32: 66.21s (hugs 66.08s click!) RADIANT Cmaj9 5 / 5 FULL! BLOOM!
        [(0, 12, Cmaj9)],                                # Bar 33: 68.28–69.12s tender music-box echo & sunrise fade-out
    ]

    def add_notes(inst: str, bar: int, items: list[tuple[float, float, str, int]]) -> None:
        b = bar * 16
        for st, dur, pitch, vel in items:
            band.add(inst, b + st, dur, pitch, vel)

    # ==================================================================
    # 1. RESTRAINED SIGNATURE TOUHOU PHRASES (ONLY 2 MOMENTS IN THE PIECE!)
    # ==================================================================
    # Moment #1 — Bars 24–25 (49.66s – 53.79s): The Great Scale Reversal (+2 Semitone Lift)
    # Weightless, wide-open Touhou philosophical Flute phrase shadowed softly by mid-register Violin.
    # Long breathing values stay translucent under narration (Bar 24) and open wide across the 2.75s awe hold (Bar 25).
    add_notes("flute", 24, [
        (0,  6.0, "E5", 74),
        (6,  2.0, "G5", 72),
        (8,  6.0, "A5", 78),
        (14, 2.0, "B5", 74),
    ])
    add_notes("flute", 25, [
        (0,  4.0, "C6", 76),
        (4,  2.0, "B5", 72),
        (6,  2.0, "G5", 70),
        (8,  7.5, "A5", 74),
    ])
    add_notes("violin", 24, [
        (0,  8.0, "C5", 62),
        (8,  8.0, "D5", 66),
    ])
    add_notes("violin", 25, [
        (0,  8.0, "E5", 66),
        (8,  7.5, "E5", 60),
    ])
    band.cc("flute",  24 * 16,      11, 84)
    band.cc("flute",  25 * 16,      11, 88)
    band.cc("flute",  25 * 16 + 13, 11, 56)
    band.cc("violin", 24 * 16,      11, 60)
    band.cc("violin", 25 * 16 + 13, 11, 40)

    # Moment #2 — Bars 32–33 (66.21s – 69.12s): 5 / 5 FULL! Toolbox Grand Sign-Off
    # Tender 5-note ascending starlight motif (one note per relic!) over radiant Cmaj9,
    # tapering naturally to step 534.5 (69.12s).
    f0 = 32 * 16  # Step 512 = 66.207s (immediately crowning the 66.08s 5/5 click!)
    band.extend("flute", [
        (f0 + 0.0,  4.0, "E5", 76),
        (f0 + 4.0,  2.0, "G5", 74),
        (f0 + 6.0,  2.0, "A5", 76),
        (f0 + 8.0,  2.0, "B5", 74),
        (f0 + 10.0, 12.0, "C6", 72),   # Ends at step 534.0 = 69.05s
    ])
    band.extend("violin", [
        (f0 + 0.0,  6.0, "C5", 64),
        (f0 + 6.0,  2.0, "D5", 62),
        (f0 + 8.0, 14.0, "E5", 64),    # Ends at step 534.0 = 69.05s
    ])
    band.cc("flute",  f0 + 0.0,  11, 86)
    band.cc("flute",  f0 + 13.0, 11, 66)
    band.cc("flute",  f0 + 18.0, 11, 42)
    band.cc("flute",  f0 + 21.5, 11, 20)
    band.cc("violin", f0 + 0.0,  11, 62)
    band.cc("violin", f0 + 13.0, 11, 48)
    band.cc("violin", f0 + 21.5, 11, 18)

    # ==================================================================
    # 2. VINTAGE RELAY CELESTA & HARP PUNCTUATION (NARRATIVE MICRO-GLINTS)
    # ==================================================================
    # Bar 0: 1947 Harvard Mark II sepia relay ticks + gentle curtain-rise harp
    for i, p in enumerate(["G3", "D4", "A4", "Bb4"]):
        band.add("harp", i * 1.0, 4.5, p, 60 + i * 3)
    add_notes("celesta", 0, [
        (4, 1.8, "D6", 50), (8, 1.8, "A5", 46), (12, 2.2, "Bb5", 52),
    ])
    # Bar 1: Gentle relay tick during 1947 hold (2.07–3.77s)
    add_notes("celesta", 1, [(2, 1.8, "G5", 48), (6, 2.0, "D6", 50), (10, 2.2, "A5", 46)])

    # Bar 2: Relay sputter + tweezers plucking toasted moth ("烤焦飞蛾" @ 5.29s = step 8.9!)
    add_notes("celesta", 2, [
        (2, 1.4, "Eb6", 52), (3.5, 1.4, "D6", 46),
        (9, 2.0, "A5", 58), (11, 2.0, "C6", 54), (13, 3.0, "F#5", 50),
    ])

    # Bar 4–5: Cream logbook tape shimmer ("发现第一例真正的虫子。")
    add_notes("celesta", 4, [(10, 2.4, "Bb5", 54), (13, 3.2, "D6", 52)])
    add_notes("celesta", 5, [(4, 2.2, "G5", 50), (8, 2.4, "A5", 48), (12, 3.0, "D6", 46)])

    # Bar 6–7: Tiny rhythmic "paper checklist tick-tick" accents during 50-year QA
    add_notes("celesta", 6, [(6, 1.4, "D6", 48), (14, 1.4, "C6", 46)])
    add_notes("celesta", 7, [(6, 1.4, "Bb5", 48), (10, 1.4, "A5", 46), (14, 1.8, "G5", 44)])

    # Bar 9b–10a (19.66–22.11s): GAG #1 COMEDIC DROP-OUT — red pixel Bug sign & stone-faced freeze!
    add_notes("celesta", 9,  [(10.5, 2.2, "D6", 54), (13.5, 2.2, "Db6", 48)])
    add_notes("celesta", 10, [(0.5, 2.6, "C6", 44), (5.5, 2.4, "G5", 38)])
    # Crisp 3-note clockwork pickup into 2000s CI conveyor (Bar 10 steps 12–15 = 22.24–22.63s)
    for i, p in enumerate(["F4", "A4", "C5", "F5"]):
        band.add("harp", 10 * 16 + 12.0 + i * 0.9, 2.6, p, 58 + i * 3)

    # Bar 11–12: Crisp automated CI green "PASS" double-chime stamps!
    add_notes("celesta", 11, [(12, 1.6, "D6", 56), (14, 2.4, "F6", 58)])
    add_notes("celesta", 12, [(6, 1.6, "D6", 54), (8, 2.4, "G6", 56)])

    # Bar 13 Beat 4 (28.45s = "红灯锁门！"): Dignified crimson warning bell + iron-gate lock glint
    add_notes("celesta", 13, [(12, 2.4, "D6", 62), (14, 3.0, "A5", 56)])

    # Bar 17 Beat 3 (36.21s = "2026年") & Bar 18 (37.47s = "翻天了！"): Starlight formula flip arpeggio!
    for i, p in enumerate(["Eb4", "G4", "A4", "Bb4", "D5", "A5"]):
        band.add("harp", 17 * 16 + 8.0 + i * 0.8, 3.0, p, 56 + i * 3)
    add_notes("celesta", 18, [(2, 1.8, "A5", 56), (4, 1.8, "C6", 58), (6, 2.8, "F6", 56)])

    # Bar 19–20: Weightless AI code-brick fountain droplets ("几乎免费 ≈ $0")
    add_notes("celesta", 19, [(10, 1.4, "F6", 50), (12, 1.4, "D6", 52), (14, 1.6, "C6", 50)])
    add_notes("celesta", 20, [(4, 1.4, "Bb5", 50), (7, 1.4, "A5", 48), (10, 2.0, "G5", 46), (13, 2.4, "D5", 44)])

    # Bar 22: Shiny "east wall fixed" glint (step 3 = 45.91s) -> Beat 3 west wall crumble -> GAG #2 pebbles!
    add_notes("celesta", 22, [(3, 1.5, "D6", 56), (4.5, 1.6, "G6", 58)])
    # Bar 23 (47.59–49.27s): Three stray falling pixel-brick chimes in the comedic silence
    add_notes("celesta", 23, [(1, 2.4, "Bb5", 44), (4.5, 2.4, "A5", 38), (8.5, 2.6, "G5", 32)])
    # Bar 23 steps 13.0–15.5 (49.27–49.59s): Warm golden harp dawn sweep launching Bar 24.00 Scale Reversal!
    for i, p in enumerate(["E3", "A3", "B3", "C4", "E4", "G4", "B4"]):
        band.add("harp", 23 * 16 + 12.6 + i * 0.48, 3.4, p, 56 + i * 4)

    # Bar 24–25: Great Scale Reversal starlight shimmer
    add_notes("celesta", 24, [(0, 3.2, "C6", 56), (8, 3.2, "D6", 58)])
    add_notes("celesta", 25, [(0, 3.6, "E6", 56), (8, 3.8, "B5", 52)])

    # Bar 27 (56.12–57.09s GIBBERLINK POCKET): Zero celesta inside steps 2–9.5!
    # Right after Gibberlink ends (56.97s = step 8.6): two bright "ALL GREEN!" reply chimes (57.16s & 57.41s)
    add_notes("celesta", 27, [(10, 2.0, "G6", 56), (12, 2.8, "C7", 54)])

    # Bar 29: Gentle aesthetic magnifying-glass glint during human taste hold
    add_notes("celesta", 29, [(10, 2.4, "E6", 52), (13, 3.0, "G6", 50)])

    # Bar 31 (64.14–66.21s): FIVE-SLOT TOOLBOX LIGHTING SEQUENCE ("五格满载入箱！" @ 65.42–66.08s = steps 10–15!)
    # Five crystal notes lighting Slots 1 -> 2 -> 3 -> 4 -> 5 straight into the Bar 32.00 Cmaj9 bloom!
    add_notes("celesta", 31, [
        (10.0, 2.0, "C6", 56),  # Slot 1
        (11.2, 2.0, "D6", 58),  # Slot 2
        (12.4, 2.0, "E6", 60),  # Slot 3
        (13.6, 2.2, "G6", 62),  # Slot 4
        (14.8, 2.6, "B6", 64),  # Slot 5 -> 66.05s click anticipation!
    ])
    for i, p in enumerate(["G3", "B3", "D4", "F4", "G4", "B4"]):
        band.add("harp", 31 * 16 + 10.0 + i * 0.95, 3.4, p, 56 + i * 3)

    # Bar 32–33 (66.21–69.12s): Radiant Cmaj9 harp bloom + nostalgic 1947 music-box closing echo!
    for i, p in enumerate(["C3", "G3", "C4", "D4", "E4", "G4", "B4", "E5"]):
        band.add("harp", f0 + i * 0.85, 6.5, p, 62 + i * 2)
    band.extend("celesta", [
        (f0 + 10.0, 2.8, "G6", 56),
        (f0 + 12.5, 3.2, "E6", 52),
        (f0 + 15.0, 7.5, "C7", 48),   # Soft music-box starlight echo ending at step 534.5 = 69.12s
    ])

    # ==================================================================
    # 3. TRANSPARENT VELVET ACCOMPANIMENT LOOP (BAR BY BAR)
    # ==================================================================
    for bar, segs in enumerate(bars):
        b = bar * 16

        def chord_at(step: int) -> tuple[int, list[int]] | None:
            for s0, sd, ch in segs:
                if s0 <= step < s0 + sd:
                    return ch
            return None

        is_1947      = bar <= 5
        is_qa        = bar in (6, 7)
        is_cdrom     = bar in (8, 9)
        is_gag1      = bar == 10
        is_ci        = bar in (11, 12, 13, 14)
        is_oldlaw    = bar in (15, 16)
        is_flip_free = bar in (17, 18, 19, 20)
        is_halluc    = bar in (21, 22)
        is_gag2      = bar == 23
        is_scale     = bar in (24, 25)
        is_loop      = bar == 26
        is_gibber    = bar == 27
        is_taste     = bar in (28, 29, 30)
        is_pre_fin   = bar == 31
        is_fin_bloom = bar == 32
        is_fin_tail  = bar == 33

        # --------------------------------------------------------------
        # A. Warm Storybook Piano (Precision clockwork & unhurried cradle)
        # --------------------------------------------------------------
        if is_gag2 or is_fin_tail:
            pass  # Complete breathing silence in Gag #2; Bar 33 sustains from Bar 32 bloom
        elif is_fin_bloom:
            # Radiant Cmaj9 rolled bloom + warm lingering cushion fading gently to 69.12s
            for i, p in enumerate(["C3", "G3", "D4", "E4", "G4", "B4"]):
                band.add("piano", f0 + i * 0.9, 15.0 - i * 0.6, p, 66 - i)
            for p in ("C3", "G3", "B3", "D4", "E4"):
                band.add("piano", f0 + 8.0, 14.0, p, 60)
            band.cc("piano", f0 + 0.0,  11, 84)
            band.cc("piano", f0 + 13.0, 11, 60)
            band.cc("piano", f0 + 21.5, 11, 24)
        elif is_gag1:
            # Bar 10 steps 0–11: COMPLETE SILENCE for CD-ROM deadpan freeze!
            # Beat 4 (steps 12–15): Crisp 2-chord clockwork pickup into 2000s CI factory
            ch = chord_at(12)
            if ch:
                r, notes = ch
                band.add("piano", b + 12, 1.6, r, 64)
                band.add("piano", b + 12, 1.5, notes[1], 56)
                band.add("piano", b + 14, 1.5, notes[2], 58)
                band.add("piano", b + 14, 1.5, notes[3], 56)
        elif is_cdrom:
            # Bar 8: bright shipping bounce; Bar 9: wry punch on Beat 2 (step 4 = "绝望") -> DEAD STOP Beat 3!
            end_step = 8 if bar == 9 else 16
            for i in range(end_step // 2):
                s = i * 2
                ch = chord_at(s)
                if not ch:
                    continue
                r, notes = ch
                if bar == 9 and s == 4:
                    # Crisp dry deadpan punctuation right on "绝望！" (19.17s)
                    band.add("piano", b + 4, 2.2, r, 72)
                    for n in notes:
                        band.add("piano", b + 4, 1.8, n, 64)
                    break
                pat = [notes[0], notes[1], notes[2], notes[3]]
                band.add("piano", b + s, 1.4, pat[i % 4], 60 if i % 2 == 0 else 52)
                if s in (0, 8):
                    band.add("piano", b + s, 3.2, r, 64)
        elif is_qa:
            # Mechanical, slightly weary paper-checklist 8th-note ticking (detached mid-register)
            for i in range(8):
                s = i * 2
                ch = chord_at(s)
                if not ch:
                    continue
                r, notes = ch
                if s % 4 == 0:
                    band.add("piano", b + s, 1.5, r, 62)
                    band.add("piano", b + s, 1.2, notes[0], 54)
                else:
                    for n in (notes[1], notes[2]):
                        band.add("piano", b + s, 1.0, n, 52)
        elif is_ci:
            if bar == 13:
                # Bar 13: New box slips -> Beat 4 (step 12 = 28.45s) crisp crimson REGRESSION gate lock!
                for i in range(6):
                    s = i * 2
                    ch = chord_at(s)
                    if not ch:
                        continue
                    r, notes = ch
                    pat = [notes[0], notes[2], notes[1], notes[3]]
                    band.add("piano", b + s, 1.4, pat[i % 4], 62 if i % 2 == 0 else 54)
                    if s in (0, 6):
                        band.add("piano", b + s, 2.8, r, 66)
                # Beat 4 iron-gate lock chord (D7 crisp fermata block)
                band.add("piano", b + 12, 3.2, "D2", 78)
                for p in ("D3", "F#3", "A3", "C4"):
                    band.add("piano", b + 12, 3.0, p, 70)
            else:
                # Tidy, springy clockwork CI conveyor arpeggio (neat alternating pulse)
                for i in range(8):
                    s = i * 2
                    ch = chord_at(s)
                    if not ch:
                        continue
                    r, notes = ch
                    pat = [notes[0], notes[2], notes[1], notes[3], notes[0], notes[2], notes[3], notes[1]]
                    band.add("piano", b + s, 1.5, pat[i], 62 if i % 2 == 0 else 52)
                    if s in (0, 8):
                        band.add("piano", b + s, 3.2, r, 66)
        elif is_halluc:
            # Bar 21: Cheeky detached east-wall tinker; Bar 22: Beat 3 (step 8 = 46.55s) west-wall tumble -> DEAD STOP!
            end_step = 8 if bar == 22 else 16
            for s in range(0, end_step, 2):
                ch = chord_at(s)
                if not ch:
                    continue
                r, notes = ch
                if s % 4 == 0:
                    band.add("piano", b + s, 1.4, r, 62)
                    band.add("piano", b + s, 1.1, notes[1], 54)
                else:
                    for n in (notes[1], notes[2], notes[3]):
                        band.add("piano", b + s, 1.0, n, 52)
            if bar == 22:
                # Beat 3 (46.55s = "西墙撞塌"): comical muffled low brick-tumble, dead silent by step 11 (46.94s)!
                for p in ("G2", "D3", "Bb3"):
                    band.add("piano", b + 8, 2.2, p, 76)
                band.add("piano", b + 9.2, 1.4, "D2", 64)
        elif is_gibber:
            # Bar 27: Soft step 0 arrival -> COMPLETE CLEAR POCKET steps 2–9.5 (56.12–57.09s) -> resume steps 10–15!
            ch0 = chord_at(0)
            if ch0:
                band.add("piano", b + 0, 1.8, ch0[0], 60)
                band.add("piano", b + 0, 1.8, ch0[1][1], 52)
            for i, s in enumerate((10, 12, 14)):
                ch = chord_at(s)
                if not ch:
                    continue
                r, notes = ch
                band.add("piano", b + s, 1.8, notes[(i + 1) % 4], 56 if i == 1 else 50)
                if s == 10:
                    band.add("piano", b + s, 4.5, r, 60)
        else:
            # Signature velvety broken-chord cradle (1947, Old Law, 2026 Flip/Free, Scale Reversal, Loop, Taste, Pre-Finale)
            vel_hi = 64 if (is_scale or is_pre_fin) else (60 if (is_flip_free or is_taste or is_loop) else 56)
            vel_lo = vel_hi - 10
            for i in range(8):
                s = i * 2
                ch = chord_at(s)
                if not ch:
                    continue
                r, notes = ch
                # Delicate clockwork / storybook broken-chord contour
                pat = [notes[0], notes[1], notes[2], notes[3], notes[2], notes[1], notes[3], notes[2]]
                band.add("piano", b + s, 1.85, pat[i], vel_hi if i % 2 == 0 else vel_lo)
                if s in (0, 8):
                    band.add("piano", b + s, 3.8, r, vel_hi + 2)

        # --------------------------------------------------------------
        # B. Gentle Harp Thread Plucks (Airy harmonic shimmer)
        # --------------------------------------------------------------
        if (bar in (1, 3, 4, 5, 11, 12, 14, 15, 18, 19, 20, 24, 25, 26, 28, 29, 30)) or (bar == 31):
            for s0, _, ch in segs:
                if bar == 31 and s0 >= 8:
                    continue  # Bar 31 beats 3–4 covered by dedicated 5-slot harp glide above
                _, notes = ch
                band.add("harp", b + s0,       3.0, notes[1], 54)
                band.add("harp", b + s0 + 2.0, 3.0, notes[3], 50)

        # --------------------------------------------------------------
        # C. Velvet Symphonic Strings (Low-mid warm cushion, CC11 sculpted)
        # --------------------------------------------------------------
        if is_qa or is_cdrom or is_gag1 or is_halluc or is_gag2 or is_fin_tail:
            pass  # Stay crisp & dry for manual QA ticking and both comedic drop-outs
        elif is_fin_bloom:
            # Radiant warm Cmaj9 sunrise cushion across Bars 32–33 (66.21–69.12s)
            for p in ("C3", "G3", "C4", "E4", "G4"):
                band.add("strings", f0, 22.0, p, 70)
            band.cc("strings", f0 + 0.0,  11, 72)
            band.cc("strings", f0 + 6.0,  11, 80)
            band.cc("strings", f0 + 14.0, 11, 52)
            band.cc("strings", f0 + 21.5, 11, 16)
        elif is_gibber:
            # Clear strings completely during Gibberlink pocket (steps 0–9.5), glide gently back at step 10
            ch = chord_at(10)
            if ch:
                for n in (ch[1][0], ch[1][2]):
                    band.add("strings", b + 10, 5.6, n, 54)
            band.cc("strings", b + 10, 11, 62)
        elif bar == 13:
            # Brief tense swell into Beat 4 red-light lock
            band.cc("strings", b, 11, 68)
            for s0, sd, ch in segs:
                for n in (ch[1][0], ch[1][2]):
                    band.add("strings", b + s0, sd - 0.25, n, 64 if s0 == 12 else 56)
        elif (bar in (0, 1, 2, 4, 5, 14, 15, 16, 17, 18, 24, 25, 26, 28, 29, 30, 31)):
            base_cc = 74 if is_scale else (72 if is_pre_fin else (68 if is_taste else 62))
            band.cc("strings", b, 11, base_cc)
            if is_scale:
                band.cc("strings", b + 8, 11, 78)
            for s0, sd, ch in segs:
                tri = ch[1]
                # Sparse 2-note warm pad strictly under C5
                for n in (tri[0], tri[2]):
                    band.add("strings", b + s0, sd - 0.35, n, 64 if is_scale else 56)

        # --------------------------------------------------------------
        # D. Warm Grounded Electric Bass (Unhurried chamber heartbeat)
        # --------------------------------------------------------------
        if is_fin_tail or bar == 0:
            pass  # Bar 0 floats on antique relay celesta + piano + harp alone
        elif bar == 1:
            band.add("bass", b + 0, 5.5, "Eb2", 58)
            band.add("bass", b + 8, 6.0, "D2",  60)
        elif bar == 9:
            # Dry landing on "绝望！" (step 4) -> DEAD STOP before Beat 3!
            band.extend("bass", [
                (b + 0, 3.2, "E2", 62),
                (b + 4, 2.2, "D2", 72),
            ])
        elif is_gag1:
            # Bar 10 (19.66–22.11s): Shy, stone-faced freeze plucks -> Beat 4 CI bass pickup!
            band.extend("bass", [
                (b + 1,  2.2, "D2",  52),
                (b + 5,  2.2, "C#2", 46),
                (b + 12, 3.4, "F2",  66),
            ])
        elif bar == 13:
            band.extend("bass", [
                (b + 0,  4.5, "G2",  66),
                (b + 6,  3.2, "C2",  66),
                (b + 10, 1.8, "C#2", 68),
                (b + 12, 3.4, "D2",  78),  # Crimson gate lock anchor
            ])
        elif bar == 22:
            # East wall -> Beat 3 west wall tumble (step 8) -> DEAD STOP before step 11!
            band.extend("bass", [
                (b + 0, 3.2, "A2", 62),
                (b + 4, 3.2, "D2", 64),
                (b + 8, 2.4, "G2", 76),
            ])
        elif is_gag2:
            # Bar 23 (47.59–49.27s): Dry wry bass shrug in comedic void
            band.extend("bass", [
                (b + 2,  2.2, "D2",  52),
                (b + 6,  2.2, "Eb2", 46),
                (b + 10, 2.0, "D2",  44),
            ])
        elif is_gibber:
            # Gentle root anchor at step 0, quiet across Gibberlink pocket, resume cleanly at step 10
            band.add("bass", b + 0,  3.5, "F2", 56)
            band.add("bass", b + 10, 5.5, "G2", 64)
        elif is_fin_bloom:
            band.add("bass", f0, 21.0, "C2", 76)
            band.cc("bass", f0 + 0.0,  11, 76)
            band.cc("bass", f0 + 14.0, 11, 44)
            band.cc("bass", f0 + 21.0, 11, 18)
        else:
            for s0, sd, ch in segs:
                r = ch[0] if ch[0] <= 46 else ch[0] - 12
                vel = 72 if (is_scale or is_pre_fin) else (68 if is_ci else 64)
                if sd >= 16:
                    band.extend("bass", [
                        (b + 0,  4.5, r,     vel),
                        (b + 6,  2.0, r + 7, vel - 10),
                        (b + 8,  4.5, r,     vel - 4),
                        (b + 12, 3.2, r + 5, vel - 8),
                    ])
                elif sd >= 8:
                    band.extend("bass", [
                        (b + s0,     4.5, r,     vel),
                        (b + s0 + 6, 1.8, r + 7, vel - 10),
                    ])
                else:
                    band.add("bass", b + s0, sd - 0.35, r, vel)

        # --------------------------------------------------------------
        # E. Sparse Orchestral Timpani (Tasteful dramatic punctuation only)
        # --------------------------------------------------------------
        if bar == 9:
            band.add("timpani", b + 4, 2.2, "D3", 68)   # Dry "绝望" beat-2 thump
        elif is_gag1:
            band.add("timpani", b + 1, 2.0, "D2", 46)   # Faint comedic freeze knock
        elif bar == 13:
            band.add("timpani", b + 12, 3.0, "D3", 82)  # Dignified red-light iron gate lock!
        elif bar == 22:
            band.add("timpani", b + 8, 2.2, "G2", 76)   # Muffled west-wall brick tumble!
        elif is_gag2:
            band.add("timpani", b + 2, 1.8, "D2", 44)   # Shy comedic aftermath tap
        elif bar == 24:
            band.add("timpani", b + 0, 4.5, "F2", 70)   # Warm noble foundation for Great Scale Reversal
        elif is_fin_bloom:
            band.add("timpani", f0, 10.0, "C3", 74)     # Warm resonant 5 / 5 FULL! closing bloom

        # --------------------------------------------------------------
        # F. Light Chamber Percussion (Clockwork ticks & velvet groove, CC11 = 66)
        # --------------------------------------------------------------
        if is_gag2 or is_fin_tail or bar in (0, 1, 2, 3):
            # Subtle vintage relay woodblock/rim tick ONLY in Bars 0–2? Kept whisper-light:
            if bar in (0, 1, 2):
                for h in (0, 4, 8, 12):
                    if bar == 2 and h == 8:
                        continue  # Brief relay sputter pause right before "烤焦飞蛾"
                    band.add("drums", b + h, 0.2, 42, 42 if h % 8 == 0 else 34)
        elif bar == 4 or bar == 5:
            # Gentle nostalgic logbook pulse entering softly
            band.extend("drums", [
                (b + 0, 0.4, 36, 56), (b + 4, 0.3, 37, 50), (b + 12, 0.3, 37, 52),
            ])
            for h in range(0, 16, 2):
                band.add("drums", b + h, 0.25, 42, 46 if h % 4 == 0 else 36)
        elif bar == 9:
            # Dry Beat 1–2 punch on "绝望" -> complete silence from Beat 3!
            band.extend("drums", [
                (b + 0, 0.4, 36, 62), (b + 4, 0.4, 36, 70), (b + 4, 0.35, 37, 68),
                (b + 0, 0.25, 42, 48), (b + 2, 0.25, 42, 40), (b + 4, 0.25, 42, 54),
            ])
        elif is_gag1:
            # Complete silence in steps 0–11 -> neat 2-tap clockwork pickup on Beat 4 (22.24s)!
            band.extend("drums", [
                (b + 12, 0.3, 37, 58), (b + 14, 0.3, 42, 52), (b + 15, 0.3, 42, 56),
            ])
        elif bar == 13:
            # CI conveyor into Beat 4 crimson iron-gate lock
            band.extend("drums", [
                (b + 0, 0.4, 36, 66), (b + 4, 0.3, 37, 64), (b + 8, 0.4, 36, 66),
                (b + 12, 0.6, 36, 82), (b + 12, 0.4, 38, 72),
            ])
            for h in range(0, 12, 2):
                band.add("drums", b + h, 0.25, 42, 54 if h % 4 == 0 else 44)
        elif bar == 22:
            # Cheeky beat 1–2 -> Beat 3 muffled west-wall brick tumble (step 8) -> SILENCE from step 11!
            band.extend("drums", [
                (b + 0, 0.4, 36, 62), (b + 4, 0.3, 37, 60),
                (b + 0, 0.25, 42, 48), (b + 2, 0.25, 42, 40), (b + 4, 0.25, 42, 48), (b + 6, 0.25, 42, 42),
                (b + 7, 0.25, 48, 58), (b + 8, 0.4, 45, 74), (b + 8, 0.5, 36, 78), (b + 9.2, 0.35, 43, 56),
            ])
        elif is_gibber:
            # Bar 27: Soft step-0 downbeat, ZERO drums across steps 2–9.5 Gibberlink pocket, resume steps 10–15!
            band.add("drums", b + 0, 0.4, 36, 56)
            band.add("drums", b + 0, 0.25, 42, 46)
            for h in (10, 12, 14):
                band.add("drums", b + h, 0.25, 42, 48 if h == 12 else 40)
            band.add("drums", b + 12, 0.35, 37, 60)
        elif is_fin_bloom:
            # Bar 32 Beat 1 (66.21s): Single warm sunrise kick + soft ride shimmer, then open sky!
            band.extend("drums", [
                (f0, 0.6, 36, 70),
                (f0, 0.9, 51, 64),
            ])
        else:
            # Cozy clockwork chamber groove (QA, CI conveyor, Old Law, 2026 Flip/Free, Scale Reversal, Loop, Taste, Pre-Finale)
            k_vel = 72 if (is_scale or is_pre_fin) else (68 if is_ci else 64)
            s_vel = 68 if (is_scale or is_ci) else 62
            band.extend("drums", [
                (b + 0,  0.4,  36, k_vel),
                (b + 4,  0.32, 37, s_vel),
                (b + 12, 0.32, 37, s_vel + 2),
            ])
            if not is_qa and not is_halluc:
                band.add("drums", b + 8, 0.4, 36, k_vel - 6)
            if is_ci or is_scale or is_flip_free:
                band.add("drums", b + 6, 0.32, 36, k_vel - 14)  # Light clockwork syncopation
            # Whisper 8th-note hi-hat (plus gentle tambourine shimmer on CI conveyor Bars 11–12 & Scale Reversal Bars 24–25)
            for h in range(0, 16, 2):
                hat_v = 56 if (is_ci and h % 4 == 0) else (52 if h % 4 == 0 else 42)
                band.add("drums", b + h, 0.25, 42, hat_v)
                if bar in (11, 12, 24, 25) and h % 4 == 2:
                    band.add("drums", b + h, 0.25, 54, 44)
            if bar == 24:
                # Subtle warm ride touch heralding the Great Scale Reversal
                band.add("drums", b + 0, 0.8, 51, 66)

    dur = band.save(out_mid)
    print(f"[compose] saved Act 5 Bug/CI Touhou chamber score: {out_mid} ({dur:.2f}s @ {BPM:.0f} BPM)")
    return dur


if __name__ == "__main__":
    out = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).resolve().parents[2] / "out" / "act5_ci" / "music.mid"
    )
    compose(out)
