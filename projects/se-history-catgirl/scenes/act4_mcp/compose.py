#!/usr/bin/env python3
"""
Original Touhou-style Baroque-Minuet Light Chamber BGM
for Act 4 of "50 Years of Building Walls":
  《一封狠辣的备忘录，和 AI 的 USB-C 插座》 (API / MCP · Relic 4 / 5)

Composer Notes:
  - Tempo: 116 BPM (1 bar = 2.0690s, 1 beat = 0.5172s, 1 sixteenth = 0.1293s)
  - Total Duration: ~68.15s (aligned to cues.json 67.8538s across Bars 0–32, ending at step 527)
  - Original Key & Harmonic World (completely distinct from Acts 0–3):
      * Key I  (Bars 0–14,  0.00–31.03s): G minor — mischievous baroque-minuet syncopation for
        1980s–90s tangled "Big Ball of Mud", snapping into crisp architectural API walls after
        Bezos's 2002 desk slam, then opening to pastel Bb Major AWS workshops.
      * Interlude (Bars 15–18, 31.03–39.31s): Warm Bb Major Baroque Restaurant Minuet-Waltz —
        drumless lilting dining room + golden service-bell hatch (API) + silky cloud GPU swap.
      * Return (Bars 19–23, 39.31–49.66s): Quirky G minor 2023–24 charging-cable chaos &
        5 × 100 = 500 dongle tangle -> comedic halt -> ascending E7 starlight forge sweep.
      * Key II (Bars 24–30, 49.66–64.14s): +2 semitone Touhou Dawn to A minor / C Major!
        2024 MCP / USB-C forging right on Bar 24 Beat 1 (49.66s vs "MCP" @ 49.67s), crisp
        Gibberlink open-air pocket (55.47–56.31s), and mirror-symmetric M + N bus harmony.
      * Finale (Bars 31–32, 64.66–68.15s): Radiant Cmaj9 Toolbox Finale (4 / 5) blooming right
        on the 64.63s "咔哒入箱！" click with tender flute + violin baroque farewell.
  - Velvet Chamber Discipline (tucked beneath eve_catgirl narration):
      * Core cushion: Piano + Harp + Celesta + Soft Strings + Warm Bass + Light Chamber
        Percussion + sparse Timpani punctuation.
      * Strictly tacet: ZUNpet, synth brass, harpsichord, electric guitar.
      * Airy Flute + Warm Mid-Register Violin enter ONLY twice:
          1. Bars 24–25 (49.66–53.79s): MCP / USB-C Dawn cantabile highlight
          2. Bar 31 Beat 2 – Bar 32 (64.66–68.15s): Radiant Cmaj9 Toolbox 4 / 5 sign-off
  - Four Surgical Breathing / Comedic Pockets:
      1. 10.12–12.67s (Bar 4b–6a): Printer strike deadpan hold (dry smoke-puff chimes & bass cough)
      2. 23.63–26.43s (Bar 11b–12b): "WILL BE FIRED!" dead stop (timid sweat-drop glints & gulp)
      3. 46.82–49.42s (Bar 22b–23b): 500 dongles disbelief sigh -> starlight harp forge pickup
      4. 55.58–56.23s (Bar 26 step 13.0 – Bar 27 step 3.5): Pristine open-air Gibberlink pocket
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
    # Global Velvet Chamber Balance (CC11)
    # Warm, crisp, and transparently tucked beneath eve_catgirl narration.
    # ------------------------------------------------------------------
    band.cc("piano",   0, 11, 84)
    band.cc("harp",    0, 11, 80)
    band.cc("celesta", 0, 11, 76)
    band.cc("strings", 0, 11, 66)
    band.cc("bass",    0, 11, 76)
    band.cc("drums",   0, 11, 66)
    band.cc("timpani", 0, 11, 72)
    band.cc("flute",   0, 11, 84)
    band.cc("violin",  0, 11, 62)

    # ------------------------------------------------------------------
    # Harmonic Palette (Mid-low storybook voicings, keeping C5+ clear)
    # ------------------------------------------------------------------
    # Key I: G minor / Warm Bb Major (Bars 0–23)
    Gm9      = _chord("G2",  ["G3", "A3", "Bb3", "D4"])
    Gm7      = _chord("G2",  ["F3", "Bb3", "D4", "G4"])
    Gm_crisp = _chord("G2",  ["G3", "Bb3", "D4", "G4"])
    Gm_F     = _chord("F2",  ["G3", "Bb3", "D4", "F4"])
    Ebmaj7   = _chord("Eb3", ["G3", "Bb3", "D4", "Eb4"])
    Cm9      = _chord("C3",  ["G3", "Bb3", "D4", "Eb4"])
    Cm7      = _chord("C3",  ["G3", "Bb3", "C4", "Eb4"])
    Am7b5    = _chord("A2",  ["G3", "C4", "Eb4", "G4"])
    D7sus4   = _chord("D3",  ["G3", "C4", "D4", "A4"])
    D7       = _chord("D3",  ["F#3", "C4", "D4", "A4"])
    D7_Fsh   = _chord("F#2", ["A3", "C4", "D4", "F#4"])
    F7sus4   = _chord("F2",  ["F3", "Bb3", "C4", "Eb4"])
    F7       = _chord("F2",  ["A3", "C4", "Eb4", "F4"])
    Fadd9    = _chord("F2",  ["G3", "A3", "C4", "F4"])
    F_A      = _chord("A2",  ["F3", "A3", "C4", "F4"])
    Bbmaj7   = _chord("Bb2", ["F3", "A3", "D4", "F4"])
    Bb_D     = _chord("D3",  ["F3", "Bb3", "D4", "F4"])
    Dm7      = _chord("D3",  ["F3", "A3", "C4", "D4"])
    Csh_dim7 = _chord("C#3", ["G3", "Bb3", "C#4", "E4"])
    E7_pivot = _chord("E2",  ["G#3", "B3", "D4", "E4"])

    # Key II: +2 semitone Touhou Dawn — A minor / C Major (Bars 24–32)
    Fmaj9    = _chord("F2",  ["G3", "A3", "C4", "E4"])
    Fmaj7    = _chord("F2",  ["A3", "C4", "E4", "F4"])
    G6       = _chord("G2",  ["G3", "B3", "D4", "E4"])
    Em7      = _chord("E2",  ["G3", "B3", "D4", "E4"])
    Am9      = _chord("A2",  ["G3", "B3", "C4", "E4"])
    Dm9      = _chord("D3",  ["A3", "C4", "E4", "F4"])
    G7sus4   = _chord("G2",  ["G3", "C4", "D4", "F4"])
    G7       = _chord("G2",  ["G3", "B3", "D4", "F4"])
    Cmaj7    = _chord("C3",  ["G3", "B3", "C4", "E4"])
    Cmaj9    = _chord("C3",  ["G3", "B3", "D4", "E4"])

    # 33 Bars @ 116 BPM (Bar 0..32 -> 0.00s..68.15s)
    bars: list[list[tuple[int, int, tuple[int, list[int]]]]] = [
        # --- Section 1: Big Ball of Mud & Tangled Earphones (0.00s - 10.34s) ---
        [(0, 16, Gm9)],                                          # Bar 0:  a4_01_hook (0.00-1.70s) "第四件法器，始于一团让人崩溃的大泥球。"
        [(0, 8, Ebmaj7), (8, 4, D7sus4), (12, 4, D7)],           # Bar 1:  hold -> a4_02_mudball (3.55s) "八九十年代的软件"
        [(0, 8, Gm7), (8, 8, Cm9)],                              # Bar 2:  "像一团缠死的耳机线，全糊在一块。" (playful baroque syncopation)
        [(0, 8, F7sus4), (8, 8, Bbmaj7)],                        # Bar 3:  hold -> a4_03_button (7.82s) "改个按钮颜色，"
        [(0, 6, Am7b5), (6, 7, D7)],                             # Bar 4:  "三公里外的打印功能都能跟着当场罢工！" -> STOP @ step 13 (9.96s)!

        # --- Section 2: Comedic Drop-Out #1 — Printer Smoke Puff (10.34s - 12.41s) ---
        [],                                                      # Bar 5:  10.12-12.67s (2.55s) deadpan comedy pause & smoke-puff chimes

        # --- Section 3: 2002 Bezos Desk Slam & API Wall Mandate (12.41s - 22.76s) ---
        [(2, 6, Gm_crisp), (8, 4, Cm7), (12, 4, D7)],            # Bar 6:  a4_04_bezos (12.67s = step 2!) -> "拍桌" @ step 11.5 (13.90s)!
        [(0, 8, Gm9), (8, 8, Gm_F)],                             # Bar 7:  memo-in-air reading hold (14.52-16.87s), crisp baroque walk
        [(0, 8, Ebmaj7), (8, 8, Bb_D)],                          # Bar 8:  a4_05_api_rule (16.87s) "严禁私下串门...标准网络接口！"
        [(0, 8, Cm7), (8, 4, D7sus4), (12, 4, D7)],              # Bar 9:  clean API wall admiration hold (18.95-21.35s)
        [(0, 8, Gm7), (8, 8, Am7b5)],                            # Bar 10: a4_06_fired (21.35s) "备忘录最后一句狠到出圈：" (dry deadpan!)

        # --- Section 4: "WILL BE FIRED!" & Comedic Drop-Out #2 (22.76s - 26.90s) ---
        [(0, 2, Cm7), (2, 4, D7)],                               # Bar 11: "不照办的人，直接开除！" -> DEAD STOP @ step 6 (23.53s)!
        [(12, 4, Bbmaj7)],                                       # Bar 12: 23.63-26.43s (2.80s) deadpan freeze -> step 12 AWS slice pickup!

        # --- Section 5: AWS Independent Workshops Dawn (26.90s - 31.03s) ---
        [(0, 8, Ebmaj7), (8, 8, Fadd9)],                         # Bar 13: a4_07_aws "...劈成小作坊，后来往外一开放，就是AWS！" (step 10!)
        [(0, 6, Dm7), (6, 4, Gm7), (10, 3, Cm7), (13, 3, F7)],   # Bar 14: AWS cloud glow -> pickup into a4_08_kitchen (30.82s)

        # --- Section 6: Pixel Restaurant Serving Hatch — Bb Minuet-Waltz (31.03s - 39.31s) ---
        [(0, 8, Bbmaj7), (8, 8, F_A)],                           # Bar 15: a4_08_kitchen "前厅和后厨砌墙，只留传菜口。" (bell @ step 13!)
        [(0, 8, Gm9), (8, 8, Dm7)],                              # Bar 16: warm dining-room cross-section hold (33.19-35.59s)
        [(0, 8, Ebmaj7), (8, 8, Bb_D)],                          # Bar 17: a4_09_gpu_swap "本地显卡换成云端，前厅照样丝滑点单。"
        [(0, 8, Cm9), (8, 4, F7sus4), (12, 4, D7_Fsh)],          # Bar 18: silky service hold -> D7/F# pivot back to G minor!

        # --- Section 7: 2023-24 Cable Chaos & M x N = 500 Hell (39.31s - 47.59s) ---
        [(0, 8, Gm7), (8, 8, Cm7)],                              # Bar 19: a4_10_cables (39.98s) "行业又退回了老手机充电线乱象。"
        [(0, 8, Ebmaj7), (8, 4, Am7b5), (12, 4, D7)],            # Bar 20: Nokia/oddball plugs flying hold (42.05-44.35s)
        [(0, 8, Gm7), (8, 8, Cm7)],                              # Bar 21: a4_11_mn_hell (44.35s) "五个大模型接一百个软件，"
        [(0, 4, Ebmaj7), (4, 2, Csh_dim7), (6, 3, D7)],          # Bar 22: "傻傻焊五百根转接线！" -> DEAD STOP @ step 9 (46.68s)!

        # --- Section 8: Comedic Drop-Out #3 -> Starlight Forge Pickup (47.59s - 49.66s) ---
        [(12, 4, E7_pivot)],                                     # Bar 23: 46.82-49.42s (2.60s) dongle sigh -> step 12 E7 forge lift!

        # --- Section 9: +2 Semitone Touhou Dawn — MCP / USB-C! (49.66s - 53.79s) ---
        [(0, 8, Fmaj9), (8, 8, G6)],                             # Bar 24: a4_12_mcp ("MCP" @ 49.67s = step 0! "USB-C" @ step 8.6!)
        [(0, 8, Em7), (8, 8, Am9)],                              # Bar 25: glowing USB-C forge hold (51.12-53.57s) -> Flute/Violin #1

        # --- Section 10: Universal Plug-In & Gibberlink Open-Air Pocket (53.79s - 57.93s) ---
        [(0, 8, Dm9), (8, 5, G7sus4)],                           # Bar 26: a4_13_plug ("一插" @ step 8.7) -> CLEAR @ step 13 (55.47s)!
        [(4, 4, Cmaj7), (8, 8, Am9)],                            # Bar 27: steps 0-3.5 GIBBERLINK POCKET (55.58-56.23s) -> resume Beat 2!

        # --- Section 11: M x N -> M + N Symmetrical Standard Bus (57.93s - 64.14s) ---
        [(0, 8, Fmaj7), (8, 8, G6)],                             # Bar 28: a4_14_compress (58.79s) "五百根乱线瞬间压成一条通用标准，"
        [(0, 8, Em7), (8, 8, Am9)],                              # Bar 29: "隔墙指挥安全又顺手。" + orderly M + N hold (61.06-63.31s)
        [(0, 8, Dm9), (8, 8, G7sus4)],                           # Bar 30: a4_15_toolbox (63.31s) "传菜铃与发光USB-C插头，"

        # --- Section 12: Radiant Cmaj9 Toolbox Finale 4 / 5 (64.14s - 68.15s) ---
        [(0, 4, G7), (4, 12, Cmaj9)],                            # Bar 31: "第四件法器，咔哒入箱！" -> Beat 2 (64.66s) Cmaj9 BLOOM!
        [(0, 15, Cmaj9)],                                        # Bar 32: 66.21-68.15s warm Cmaj9 farewell tail (ends step 527)
    ]

    def add_notes(inst: str, bar: int, items: list[tuple[float, float, str, int]]) -> None:
        b = bar * 16
        for st, dur, pitch, vel in items:
            band.add(inst, b + st, dur, pitch, vel)

    # ==================================================================
    # 1. RESTRAINED SIGNATURE TOUHOU HIGHLIGHTS (ONLY 2 MOMENTS!)
    # ==================================================================
    # Highlight #1 — Bars 24–25 (49.66s – 53.79s): MCP / USB-C Dawn (+2 semitone lift)
    # Tucked gracefully beneath "MCP... USB-C!" in Bar 24, then blooming calmly across
    # the 2.45s speech-free glow of Bar 25 with a baroque-Touhou turn.
    add_notes("flute", 24, [
        (0.0,  6.0, "A5", 76),
        (6.0,  2.0, "G5", 72),
        (8.0,  4.0, "E5", 76),
        (12.0, 2.0, "G5", 74),
        (14.0, 2.0, "A5", 78),
    ])
    add_notes("flute", 25, [
        (0.0,  4.0, "B5", 82),
        (4.0,  2.0, "A5", 76),
        (6.0,  2.0, "G5", 74),
        (8.0,  6.0, "E5", 76),
        (14.0, 1.8, "C5", 66),
    ])
    add_notes("violin", 24, [
        (0.0,  8.0, "C5", 62),
        (8.0,  8.0, "B4", 62),
    ])
    add_notes("violin", 25, [
        (0.0,  8.0, "G4", 66),
        (8.0,  7.5, "C5", 64),
    ])
    band.cc("flute",  24 * 16,      11, 78)   # Gentle beneath narration
    band.cc("flute",  24 * 16 + 12, 11, 88)   # Open up as voice ends at 51.12s
    band.cc("flute",  25 * 16 + 13, 11, 56)   # Bow out cleanly before a4_13_plug
    band.cc("violin", 24 * 16,      11, 58)
    band.cc("violin", 25 * 16,      11, 66)
    band.cc("violin", 25 * 16 + 13, 11, 42)

    # Highlight #2 — Bar 31 Beat 2 through Bar 32 (64.66s – 68.15s): Toolbox Finale (4 / 5)
    # Radiant Cmaj9 baroque-Touhou farewell starting right on "咔哒入箱！" (64.63s -> step 500)
    f0 = 31 * 16 + 4  # Step 500 = 64.655s (26ms from "咔" @ 64.629s!)
    band.extend("flute", [
        (f0 + 0.0,  4.0, "E5", 74),
        (f0 + 4.0,  2.0, "G5", 76),
        (f0 + 6.0,  2.0, "A5", 78),
        (f0 + 8.0,  4.0, "B5", 80),
        (f0 + 12.0, 2.0, "D6", 78),
        (f0 + 14.0, 12.5, "C6", 76),  # Ends cleanly at step 526.5 (68.08s)
    ])
    band.extend("violin", [
        (f0 + 0.0,  6.0, "C5", 62),
        (f0 + 6.0,  2.0, "D5", 62),
        (f0 + 8.0,  6.0, "G5", 66),
        (f0 + 14.0, 12.5, "E5", 64),
    ])
    band.cc("flute",  f0 + 0.0,  11, 80)
    band.cc("flute",  f0 + 6.0,  11, 88)
    band.cc("flute",  f0 + 18.0, 11, 62)
    band.cc("flute",  f0 + 26.0, 11, 22)
    band.cc("violin", f0 + 0.0,  11, 58)
    band.cc("violin", f0 + 8.0,  11, 66)
    band.cc("violin", f0 + 18.0, 11, 46)
    band.cc("violin", f0 + 26.0, 11, 18)

    # ==================================================================
    # 2. SPARSE STORYBOOK CELESTA & HARP PUNCTUATION (NARRATIVE CUES)
    # ==================================================================
    # Bar 0: Poised baroque curtain-rise harp swirl
    for i, p in enumerate(["G3", "D4", "A4", "Bb4", "D5"]):
        band.add("harp", i * 0.9, 4.2, p, 60 + i * 3)

    # Bar 1: Curious 2-note celesta blink during a4_01 reading hold (~2.45s)
    add_notes("celesta", 1, [(3.0, 2.4, "D6", 54), (5.5, 2.6, "A5", 48)])

    # Bar 3: Tiny pixel button-click chime (blue -> green) right before "改个按钮颜色" (~7.50s)
    add_notes("celesta", 3, [(10.0, 1.8, "Bb5", 56), (11.5, 2.2, "D6", 52)])

    # Bar 5 (10.34s – 12.41s): COMEDIC DROP-OUT #1 — Printer sputter & black smoke puffs!
    add_notes("celesta", 5, [
        (2.0,  2.2, "Bb5", 48),
        (5.0,  2.2, "A5",  44),
        (9.0,  2.8, "Ab5", 38),
    ])

    # Bar 6 Beat 4 (14.16s – 14.61s): Memo paper fluttering into mid-air right after desk slam!
    for i, p in enumerate(["D4", "F#4", "A4", "D5", "F#5"]):
        band.add("harp", 6 * 16 + 13.5 + i * 0.65, 2.8, p, 58 + i * 3)

    # Bar 8 step 15 (18.49s = exact "标准网络接口" @ 18.54s): Clean API doorway chime
    add_notes("celesta", 8, [(15.0, 2.4, "Bb5", 60), (16.5, 3.0, "F6", 56)])

    # Bar 11b–12 (23.53s – 26.38s): COMEDIC DROP-OUT #2 — "WILL BE FIRED!" timid sweat drops!
    add_notes("celesta", 11, [(11.0, 2.4, "D6",  44)])   # 24.18s sweat drop #1
    add_notes("celesta", 12, [(2.0,  2.6, "C#6", 38)])   # 25.09s sweat drop #2
    # Crisp sunlit harp "slice" (26.19s – 26.44s) splitting the mudball for a4_07_aws!
    for i, p in enumerate(["F4", "A4", "C5", "F5"]):
        band.add("harp", 12 * 16 + 10.5 + i * 0.5, 2.8, p, 58 + i * 4)

    # Bar 13 step 10 (28.19s = exact "AWS!" @ 28.17s): Bright cloud-sign triad sparkle
    add_notes("celesta", 13, [(10.0, 1.8, "A5", 58), (11.2, 1.8, "C6", 62), (12.4, 3.0, "F6", 60)])

    # Bar 15 step 13 (32.72s = exact "传菜口" @ 32.71s): Golden Restaurant Service-Bell "DING!"
    add_notes("celesta", 15, [
        (13.0, 3.4, "F6",  62),
        (13.2, 3.6, "Bb6", 58),
    ])

    # Bar 17 steps 10–15 (36.47s – 37.11s = "换成云端...丝滑"): Silky harp cloud-GPU swap lift!
    for i, p in enumerate(["Eb4", "G4", "Bb4", "D5", "F5", "Bb5"]):
        band.add("harp", 17 * 16 + 10.0 + i * 0.9, 3.4, p, 54 + i * 3)
    add_notes("celesta", 17, [(15.0, 2.8, "D6", 54)])

    # Bar 20: Tiny wry oddball-plug clink during cable tangle hold (~42.67s)
    add_notes("celesta", 20, [(10.0, 1.6, "Eb6", 50), (11.5, 2.0, "C#6", 46)])

    # Bar 22b–23a (46.75s – 49.07s): COMEDIC DROP-OUT #3 — 500 mismatched dongles sigh!
    add_notes("celesta", 22, [(13.0, 2.2, "Eb6", 48)])   # 47.20s plug clink #1
    add_notes("celesta", 23, [(1.0,  2.2, "C#6", 44), (5.0, 2.8, "D6", 40)])  # 47.72s & 48.23s
    # Bar 23 steps 11.5–15.5 (49.07s – 49.59s): Starlight Forge Harp Sweep (+2 semitone pivot!)
    for i, p in enumerate(["E3", "B3", "E4", "G#4", "B4", "D5", "E5", "G#5"]):
        band.add("harp", 23 * 16 + 11.5 + i * 0.55, 3.4, p, 56 + i * 3)

    # Bar 24: Forge chime on "MCP" (49.66s = step 0) & cyan-gold glint on "USB-C" (50.76s = step 8.6)!
    add_notes("celesta", 24, [
        (0.0,  3.2, "A5", 62),
        (1.0,  3.4, "E6", 58),
        (8.5,  2.4, "G6", 60),
        (10.0, 3.2, "D6", 56),
    ])

    # Bar 26 step 8.5 (54.89s = exact "一插" @ 54.92s): Crisp USB-C snap-in glow!
    add_notes("celesta", 26, [(8.5, 1.8, "G5", 58), (9.5, 2.2, "C6", 62), (10.5, 2.2, "E6", 58)])
    for i, p in enumerate(["G4", "C5", "D5", "G5"]):
        band.add("harp", 26 * 16 + 8.5 + i * 0.6, 2.4, p, 56 + i * 3)

    # Bar 27 step 3.8 (56.35s — right after 55.58–56.23s Gibberlink ends!): Cheeky handshake reply!
    add_notes("celesta", 27, [(3.8, 2.0, "G6", 56), (5.2, 2.6, "C7", 52)])

    # Bar 28 step 14 (59.74s = "标准" @ 59.80s): Clean symmetrical M + N chime
    add_notes("celesta", 28, [(14.0, 2.2, "B5", 52), (15.5, 2.8, "G6", 50)])

    # Bar 30 step 9.5 (63.30s = exact "传菜铃" @ 63.31s): Mini golden service-bell callback!
    add_notes("celesta", 30, [(9.5, 2.6, "G6", 58), (9.8, 2.8, "C7", 54)])
    # Warm upward harp ramp into "咔哒入箱！" (Bar 30 step 12 -> Bar 31 step 3.5)
    for i, p in enumerate(["G3", "B3", "D4", "F4", "G4", "B4", "D5"]):
        band.add("harp", 30 * 16 + 12.0 + i * 1.0, 3.4, p, 56 + i * 3)

    # Bar 31 Beat 2 (f0 = 64.66s) -> Bar 32 (68.15s): Radiant Cmaj9 Toolbox 4 / 5 Bloom!
    for i, p in enumerate(["C3", "G3", "C4", "D4", "E4", "G4", "B4", "E5"]):
        band.add("harp", f0 + i * 0.9, 6.5, p, 60 + i * 2)
    band.extend("celesta", [
        (f0 + 0.0,  2.6, "G6", 62),   # Crisp "咔哒!" click chime
        (f0 + 1.2,  3.2, "C7", 60),
        (f0 + 12.0, 3.5, "E6", 54),
        (f0 + 14.0, 12.5, "C7", 50),  # Lingering starlight glow ending step 526.5 (68.08s)
    ])

    # ==================================================================
    # 3. BAROQUE-MINUET VELVET CHAMBER ACCOMPANIMENT LOOP (BAR BY BAR)
    # ==================================================================
    for bar, segs in enumerate(bars):
        b = bar * 16

        def chord_at(step: int) -> tuple[int, list[int]] | None:
            for s0, sd, ch in segs:
                if s0 <= step < s0 + sd:
                    return ch
            return None

        is_intro      = bar in (0, 1)
        is_mudball    = bar in (2, 3, 4)
        is_gag1       = bar == 5
        is_bezos      = bar in (6, 7, 8, 9)
        is_deadpan    = bar in (10, 11)
        is_gag2       = bar == 12
        is_aws        = bar in (13, 14)
        is_restaurant = 15 <= bar <= 18
        is_cables     = bar in (19, 20, 21, 22)
        is_gag3       = bar == 23
        is_dawn       = bar in (24, 25)
        is_plug       = bar in (26, 27)
        is_compress   = bar in (28, 29, 30)
        is_split_fin  = bar == 31
        is_tail       = bar == 32

        # --------------------------------------------------------------
        # A. Baroque-Chamber Piano (Poised, light-footed, mid-low register)
        # --------------------------------------------------------------
        if is_gag1 or is_tail:
            pass  # Pure breathing silence in Gag #1; Bar 32 sustained from Bar 31 Beat 2
        elif is_gag2:
            # Bar 12: Silent through step 11; bright sunlit Bbmaj7 pickup at step 12 (26.38s)!
            ch = chord_at(12)
            if ch:
                r, notes = ch
                band.add("piano", b + 12, 3.6, r, 64)
                for idx, s in enumerate((12, 14)):
                    band.add("piano", b + s, 1.8, notes[idx], 58)
                    band.add("piano", b + s, 1.8, notes[idx + 2], 54)
        elif is_gag3:
            # Bar 23: Silent through step 11.5; warm E7 forge swell on Beat 4 (49.14s)
            ch = chord_at(12)
            if ch:
                r, notes = ch
                band.add("piano", b + 12, 3.8, r, 66)
                for i, n in enumerate(notes):
                    band.add("piano", b + 12 + i * 0.9, 3.6 - i * 0.5, n, 56 + i * 3)
        elif is_mudball or is_cables:
            # Mischievous baroque 3+3+2 syncopated chamber bounce ("tangled wires!")
            # Bar 4 stops dead at step 13 (9.96s); Bar 22 stops dead at step 9 (46.68s)
            cutoff = 13 if bar == 4 else (9 if bar == 22 else 16)
            sync_steps = [0, 3, 6, 8, 11, 14]
            for idx, s in enumerate(sync_steps):
                if s >= cutoff:
                    break
                ch = chord_at(s)
                if not ch:
                    continue
                r, notes = ch
                vel = 62 if (idx % 3 == 0) else 52
                dur = 1.4 if (bar in (4, 22) and s >= cutoff - 3) else 1.7
                if s in (0, 8):
                    band.add("piano", b + s, 2.2, r, vel + 2)
                # Crisp two-voice baroque turn figure
                band.add("piano", b + s, dur, notes[idx % 4], vel)
                if idx % 2 == 0:
                    band.add("piano", b + s, dur * 0.9, notes[(idx + 2) % 4], vel - 8)
            if bar == 4:
                # Dry clipped D7 stop on "罢工！" (step 11.5 = 9.76s, releasing by 9.96s)
                for p in ("D3", "F#3", "C4", "D4"):
                    band.add("piano", b + 11.5, 1.4, p, 64)
            elif bar == 22:
                # Dry baroque chromatic pile-up on "五百根转接线！" stopping cleanly at step 9 (46.68s)
                for st, p in [(4.0, "C#4"), (5.0, "E4"), (6.0, "D4"), (7.5, "C4")]:
                    band.add("piano", b + st, 1.1, p, 64)
                for p in ("D3", "F#3", "C4"):
                    band.add("piano", b + 6.0, 2.6, p, 66)
        elif is_bezos:
            # Architectural baroque minuet precision — squared-off clean 8ths!
            # Bar 6 begins cleanly at step 2 (12.67s = exact start of a4_04_bezos)
            start_s = 2 if bar == 6 else 0
            for s in range(start_s, 16, 2):
                ch = chord_at(s)
                if not ch:
                    continue
                r, notes = ch
                i = s // 2
                pat = [notes[0], notes[2], notes[1], notes[3]]
                band.add("piano", b + s, 1.5, pat[i % 4], 62 if s % 4 == 0 else 52)
                if s in (0, 8) or (bar == 6 and s == 2):
                    band.add("piano", b + s, 3.0, r, 64)
            if bar == 6:
                # Crisp desk-slam accent right on "拍桌" (step 11.5 = 13.90s!)
                for p in ("G2", "D3", "G3", "Bb3"):
                    band.add("piano", b + 11.5, 1.8, p, 78)
        elif is_deadpan:
            # Dry detached baroque staccato bounce -> Bar 11 4-hit punchline -> DEAD STOP @ step 6!
            if bar == 10:
                for s in range(0, 16, 2):
                    ch = chord_at(s)
                    if not ch:
                        continue
                    r, notes = ch
                    if s % 4 == 0:
                        band.add("piano", b + s, 1.2, r, 62)
                        band.add("piano", b + s, 1.0, notes[1], 54)
                    else:
                        for n in (notes[1], notes[2]):
                            band.add("piano", b + s, 0.9, n, 52)
            else:
                # Bar 11: "不照办的人，直接开除！" -> 4 clipped descending hits on steps 2, 3, 4, 5!
                band.add("piano", b + 0, 1.4, "C3", 60)
                band.add("piano", b + 0, 1.2, "Eb4", 54)
                for st, p, v in [(2.0, "D4", 64), (3.0, "C4", 64), (4.0, "A3", 66), (5.0, "F#3", 68)]:
                    band.add("piano", b + st, 0.85, p, v)
                band.add("piano", b + 2.0, 2.2, "D3", 66)
                band.add("piano", b + 5.0, 0.9, "D3", 68)
        elif is_restaurant:
            # Warm Bb Major Baroque Restaurant Minuet-Waltz!
            # Graceful lilting pulse (steps 0, 4, 6, 8, 12, 14) like cozy chandelier light
            lilt = [(0, 2.8, 0, 62), (4, 1.8, 1, 52), (6, 1.8, 2, 54),
                    (8, 2.8, 3, 60), (12, 1.8, 2, 52), (14, 1.8, 1, 54)]
            for s, dur, idx, vel in lilt:
                ch = chord_at(s)
                if not ch:
                    continue
                r, notes = ch
                if s in (0, 8):
                    band.add("piano", b + s, 4.2, r, vel)
                band.add("piano", b + s, dur, notes[idx], vel)
                if s in (4, 12):
                    band.add("piano", b + s, dur, notes[(idx + 2) % 4], vel - 8)
        elif is_plug:
            # Bar 26: clear after step 12.8 (55.45s) for Gibberlink; Bar 27: resume at Beat 2 (step 4)
            for i in range(8):
                s = i * 2
                if bar == 26 and s >= 13:
                    continue
                if bar == 27 and s < 4:
                    continue
                ch = chord_at(s)
                if not ch:
                    continue
                r, notes = ch
                dur = 0.8 if (bar == 26 and s == 12) else 1.8
                pat = [notes[0], notes[2], notes[1], notes[3]]
                band.add("piano", b + s, dur, pat[i % 4], 60 if i % 2 == 0 else 52)
                if s in (0, 8) or (bar == 27 and s == 4):
                    band.add("piano", b + s, min(3.6, 12.8 - s) if bar == 26 else 3.6, r, 62)
        elif is_compress:
            # Mirror-symmetric baroque canon arpeggio ("M x N -> M + N" clean bus!)
            mirror_pat = [0, 1, 2, 3, 3, 2, 1, 0]
            for i in range(8):
                s = i * 2
                ch = chord_at(s)
                if not ch:
                    continue
                r, notes = ch
                band.add("piano", b + s, 1.8, notes[mirror_pat[i]], 60 if i % 2 == 0 else 50)
                if s in (0, 8):
                    band.add("piano", b + s, 3.8, r, 64)
        elif is_split_fin:
            # Bar 31 Beat 1 (steps 0–3): Neat G7 lead-in to "咔哒入箱！"
            ch0 = chord_at(0)
            if ch0:
                r, notes = ch0
                band.add("piano", b + 0, 3.6, r, 64)
                band.add("piano", b + 0, 1.8, notes[1], 58)
                band.add("piano", b + 2, 1.8, notes[3], 56)
            # Bar 31 Beat 2 (f0 = 64.66s) -> Bar 32 (68.15s): Radiant Cmaj9 bloom!
            for i, p in enumerate(["C3", "G3", "D4", "E4", "G4", "B4", "C5"]):
                band.add("piano", f0 + i * 1.0, 20.0 - i * 0.7, p, 66 - i)
            for p in ("C3", "G3", "D4", "E4", "B4"):
                band.add("piano", f0 + 10.0, 16.5, p, 60)  # Ends cleanly at step 526.5 (68.08s)
            band.cc("piano", f0 + 0.0,  11, 84)
            band.cc("piano", f0 + 16.0, 11, 60)
            band.cc("piano", f0 + 26.0, 11, 24)
        else:
            # Intro (Bars 0–1), AWS (Bars 13–14), MCP Dawn (Bars 24–25): Graceful baroque broken chords
            vel_hi = 64 if is_dawn else (62 if is_aws else 58)
            vel_lo = vel_hi - 10
            for i in range(8):
                s = i * 2
                ch = chord_at(s)
                if not ch:
                    continue
                r, notes = ch
                pat = [notes[0], notes[2], notes[1], notes[3], notes[2], notes[3], notes[1], notes[2]]
                band.add("piano", b + s, 1.85, pat[i], vel_hi if i % 2 == 0 else vel_lo)
                if s in (0, 8):
                    band.add("piano", b + s, 3.8, r, vel_hi + 2)

        # --------------------------------------------------------------
        # B. Baroque Harp Plucks (Sparse airy shimmer & symmetric echoes)
        # --------------------------------------------------------------
        if is_restaurant:
            # Dainty waltz-minuet harp triads on beats 1 & 3
            for s0, _, ch in segs:
                _, notes = ch
                band.add("harp", b + s0,       3.4, notes[0], 56)
                band.add("harp", b + s0 + 2.0, 3.4, notes[2], 54)
                band.add("harp", b + s0 + 4.0, 3.4, notes[3], 50)
        elif is_compress:
            # Mirror-response harp plucks on off-half-bars (steps 4 & 12)
            for s in (4, 12):
                ch = chord_at(s)
                if ch:
                    _, notes = ch
                    band.add("harp", b + s,       3.0, notes[3], 54)
                    band.add("harp", b + s + 1.5, 3.0, notes[1], 50)
        elif is_bezos or is_aws or is_dawn or (bar == 27):
            for s0, _, ch in segs:
                if bar == 6 and s0 == 2:
                    continue
                _, notes = ch
                band.add("harp", b + s0,       3.0, notes[1], 54)
                band.add("harp", b + s0 + 2.0, 3.0, notes[3], 50)

        # --------------------------------------------------------------
        # C. Velvet Symphonic Strings (Warm low-mid cushion, shaped via CC11)
        # --------------------------------------------------------------
        if is_gag1 or is_deadpan or is_gag2 or is_tail:
            pass  # Step out completely for razor-sharp comedic air
        elif is_gag3:
            # Bar 23 Beat 4 (49.14s): Gentle warm swell into MCP Dawn!
            band.cc("strings", b + 12, 11, 58)
            band.cc("strings", b + 15, 11, 74)
            for p in ("E3", "B3", "G#4"):
                band.add("strings", b + 12, 3.9, p, 62)
        elif is_split_fin:
            # Bar 31 Beat 1: soft cadence -> Beat 2 (64.66s) radiant Cmaj9 cushion to 68.15s!
            band.cc("strings", b + 0, 11, 68)
            for p in ("G3", "B3", "D4"):
                band.add("strings", b + 0, 3.8, p, 58)
            for p in ("C3", "G3", "C4", "E4", "B4"):
                band.add("strings", f0, 27.0, p, 70)  # Ends cleanly at step 527.0 (68.15s)
            band.cc("strings", f0 + 0.0,  11, 72)
            band.cc("strings", f0 + 8.0,  11, 80)
            band.cc("strings", f0 + 18.0, 11, 50)
            band.cc("strings", f0 + 26.5, 11, 16)
        elif is_plug:
            # Bar 26: fade cleanly out before step 13 (55.47s) for Gibberlink; Bar 27: re-enter Beat 2
            if bar == 26:
                band.cc("strings", b + 0,  11, 64)
                band.cc("strings", b + 11, 11, 34)
                for s0, sd, ch in segs:
                    end_d = min(sd - 0.3, 12.7 - s0)
                    if end_d > 0.5:
                        for n in (ch[1][0], ch[1][2]):
                            band.add("strings", b + s0, end_d, n, 58)
            else:
                band.cc("strings", b + 4, 11, 64)
                for s0, sd, ch in segs:
                    for n in (ch[1][0], ch[1][2]):
                        band.add("strings", b + s0, sd - 0.3, n, 58)
        elif is_intro or (bar in (7, 8, 9)) or is_aws or (bar in (16, 17, 18)) or is_dawn or is_compress:
            base_cc = 74 if is_dawn else (70 if is_compress else (68 if is_restaurant else 62))
            band.cc("strings", b, 11, base_cc)
            for s0, sd, ch in segs:
                tri = ch[1]
                for n in (tri[0], tri[2]):
                    band.add("strings", b + s0, sd - 0.35, n, 64 if is_dawn else 56)

        # --------------------------------------------------------------
        # D. Warm Grounded Bass (Baroque walking poise & comedic shrugs)
        # --------------------------------------------------------------
        if is_tail:
            pass
        elif bar == 0:
            # Let opening 2 beats float on piano + harp; enter warmly on Beat 3
            band.add("bass", b + 8, 7.0, "G2", 60)
        elif is_gag1:
            # Bar 5 (10.34–12.41s): Dry, bemused two-note printer-cough bass shrug
            band.extend("bass", [(b + 4, 2.0, "G2", 46), (b + 10, 2.2, "D2", 42)])
        elif bar == 4:
            # Stops dead right on "罢工！" (step 11.5 -> 12.8)
            band.extend("bass", [
                (b + 0,    4.5, "A2", 64),
                (b + 6,    3.5, "D2", 66),
                (b + 11.5, 1.3, "D2", 66),
            ])
        elif bar == 11:
            # Stops dead after "直接开除！" (step 5.8 = 23.50s)
            band.extend("bass", [
                (b + 0, 1.8, "C2", 64),
                (b + 2, 2.4, "D2", 68),
                (b + 5, 0.8, "D2", 68),
            ])
        elif is_gag2:
            # Bar 12: Timid sweat-drop gulp in silence -> warm Bb2 pickup at step 12!
            band.extend("bass", [
                (b + 0,  1.8, "D2",  44),
                (b + 2,  2.0, "G2",  38),
                (b + 12, 3.6, "Bb2", 64),
            ])
        elif bar == 22:
            # Dizzying chromatic climb stopping dead at step 9 (46.68s)
            band.extend("bass", [
                (b + 0, 3.6, "Eb2", 66),
                (b + 4, 1.8, "C#2", 68),
                (b + 6, 2.6, "D2",  70),
            ])
        elif is_gag3:
            # Exhausted dongle sigh at step 0 -> glowing E2 forge pedal on Beat 4!
            band.extend("bass", [
                (b + 0,  2.4, "D2", 44),
                (b + 12, 3.8, "E2", 70),
            ])
        elif is_plug:
            if bar == 26:
                # Releases cleanly at step 12.8 (55.45s) for crystal-pure Gibberlink pocket!
                band.extend("bass", [
                    (b + 0, 4.5, "D2", 66),
                    (b + 6, 1.8, "A2", 56),
                    (b + 8, 4.6, "G2", 64),
                ])
            else:
                # Silent during Gibberlink (steps 0–3.5), resumes warmly at Beat 2 (step 4)
                band.extend("bass", [
                    (b + 4, 3.6, "C3", 66),
                    (b + 8, 4.5, "A2", 66),
                    (b + 14, 1.8, "E2", 56),
                ])
        elif is_restaurant:
            # Cozy lilting minuet-waltz bass (dotted-quarter + 8th sway!)
            for s0, sd, ch in segs:
                r = ch[0] if ch[0] <= 46 else ch[0] - 12
                band.extend("bass", [
                    (b + s0,     5.2, r,     64),
                    (b + s0 + 6, 1.8, r + 7, 54),
                ])
        elif is_split_fin:
            band.extend("bass", [
                (b + 0, 3.6, "G2", 68),
                (f0,   24.0, "C2", 76),  # Warm Cmaj9 closing anchor
            ])
            band.cc("bass", f0 + 0.0,  11, 76)
            band.cc("bass", f0 + 18.0, 11, 40)
            band.cc("bass", f0 + 25.0, 11, 18)
        else:
            for s0, sd, ch in segs:
                r = ch[0] if ch[0] <= 46 else ch[0] - 12
                vel = 72 if is_dawn else 64
                if sd >= 16:
                    band.extend("bass", [
                        (b + 0,  4.5, r,     vel),
                        (b + 6,  2.0, r + 7, vel - 10),
                        (b + 8,  4.5, r,     vel - 4),
                        (b + 12, 3.2, r + 5, vel - 8),
                    ])
                elif sd >= 8:
                    band.extend("bass", [
                        (b + s0,     4.2, r,     vel),
                        (b + s0 + 6, 1.8, r + 7, vel - 10),
                    ])
                else:
                    band.add("bass", b + s0, sd - 0.35, r, vel)

        # --------------------------------------------------------------
        # E. Sparse Orchestral Timpani (Tasteful narrative punctuation only)
        # --------------------------------------------------------------
        if is_gag1:
            band.add("timpani", b + 4, 2.0, "G2", 46)       # Soft comedic printer puff
        elif bar == 6:
            # Bezos desk slam right on "怒拍桌子" (step 11.5 = 13.90s!)
            band.extend("timpani", [(b + 11.5, 2.2, "G2", 84), (b + 11.5, 2.0, "D3", 74)])
        elif bar == 24:
            band.add("timpani", b + 0, 3.5, "F2", 74)       # Warm MCP Dawn arrival (49.66s)
        elif is_split_fin:
            band.add("timpani", f0, 10.0, "C3", 72)         # Warm Toolbox 4 / 5 bloom (64.66s)

        # --------------------------------------------------------------
        # F. Light Chamber Percussion (Brushed/side-stick & dainty chimes)
        # --------------------------------------------------------------
        if is_gag1 or is_gag3 or is_tail or bar == 0:
            pass
        elif bar == 1:
            # Feather-light hi-hat pickup into mudball syncopation
            band.extend("drums", [(b + 12, 0.3, 42, 44), (b + 14, 0.3, 42, 50)])
        elif bar == 4:
            # Stops dead after "罢工！" (step 11.5)
            band.extend("drums", [
                (b + 0, 0.35, 36, 62), (b + 3, 0.3, 37, 54), (b + 6, 0.35, 36, 58),
                (b + 8, 0.3, 42, 50), (b + 11.5, 0.35, 37, 64), (b + 11.5, 0.35, 36, 60),
            ])
        elif bar == 6:
            # Enters cleanly at step 2 -> crisp desk-slam rim/kick at step 11.5!
            band.extend("drums", [
                (b + 2, 0.35, 36, 62), (b + 4, 0.3, 37, 58), (b + 8, 0.35, 36, 64),
                (b + 11.5, 0.45, 36, 82), (b + 11.5, 0.4, 38, 76),
                (b + 4, 0.25, 42, 46), (b + 6, 0.25, 42, 40), (b + 8, 0.25, 42, 48),
            ])
        elif bar == 11:
            # Clipped dry hits on "直接开除！" -> DEAD STOP at step 6!
            band.extend("drums", [
                (b + 0, 0.35, 36, 60),
                (b + 2, 0.3, 37, 60), (b + 4, 0.3, 37, 64), (b + 5, 0.35, 36, 68),
            ])
        elif is_gag2:
            # Two timid distant rim ticks during the 2.80s "WILL BE FIRED" sweat freeze
            band.extend("drums", [(b + 2, 0.25, 37, 34), (b + 8, 0.25, 37, 32)])
        elif is_restaurant:
            # Drumless cozy restaurant! Just whisper-light closed hi-hat & dainty triangle shimmer
            for h in (0, 4, 6, 8, 12, 14):
                band.add("drums", b + h, 0.25, 42, 46 if h % 4 == 0 else 36)
            if bar in (15, 17):
                band.add("drums", b + 12, 0.5, 81, 44)  # Feather-soft open triangle
        elif bar == 22:
            # Tangled cables halt cleanly before step 9 (46.68s)
            band.extend("drums", [
                (b + 0, 0.35, 36, 64), (b + 3, 0.3, 37, 56), (b + 6, 0.35, 36, 66),
                (b + 7.5, 0.3, 37, 62),
                (b + 0, 0.25, 42, 48), (b + 2, 0.25, 42, 40), (b + 4, 0.25, 42, 48), (b + 6, 0.25, 42, 44),
            ])
        elif is_plug:
            # Bar 26: clears cleanly at step 12.8 for Gibberlink! Bar 27: resumes at Beat 2 (step 4)
            if bar == 26:
                band.extend("drums", [
                    (b + 0, 0.35, 36, 64), (b + 4, 0.3, 37, 60), (b + 8, 0.35, 36, 64),
                    (b + 0, 0.25, 42, 50), (b + 2, 0.25, 42, 40), (b + 4, 0.25, 42, 48),
                    (b + 6, 0.25, 42, 40), (b + 8, 0.25, 42, 52), (b + 10, 0.25, 42, 42),
                ])
            else:
                band.extend("drums", [
                    (b + 4, 0.35, 36, 60), (b + 8, 0.35, 36, 62), (b + 12, 0.3, 37, 60),
                    (b + 4, 0.25, 42, 48), (b + 6, 0.25, 42, 40), (b + 8, 0.25, 42, 50),
                    (b + 10, 0.25, 42, 40), (b + 12, 0.25, 42, 50), (b + 14, 0.25, 42, 42),
                ])
        elif is_split_fin:
            # Bar 31 Beat 1 gentle tick -> Beat 2 (64.66s) single soft kick + warm ride shimmer, then open sky!
            band.extend("drums", [
                (b + 0, 0.35, 36, 62), (b + 0, 0.25, 42, 48), (b + 2, 0.25, 42, 40),
                (f0, 0.55, 36, 70), (f0, 0.85, 51, 64),
            ])
        elif is_mudball or is_cables:
            # Playful syncopated 3+3+2 light chamber bounce
            band.extend("drums", [
                (b + 0, 0.35, 36, 64), (b + 3, 0.3, 37, 56), (b + 6, 0.35, 36, 58),
                (b + 8, 0.35, 36, 60), (b + 12, 0.3, 37, 62),
            ])
            for h in range(0, 16, 2):
                band.add("drums", b + h, 0.25, 42, 52 if h % 4 == 0 else 42)
        else:
            # Crisp baroque-chamber groove (Bezos walls, AWS, MCP Dawn, M + N compression)
            k_vel = 70 if is_dawn else 64
            s_vel = 68 if is_dawn else 60
            band.extend("drums", [
                (b + 0,  0.35, 36, k_vel),
                (b + 4,  0.30, 37, s_vel),
                (b + 12, 0.30, 37, s_vel + 2),
            ])
            if not is_deadpan:
                band.add("drums", b + 8, 0.35, 36, k_vel - 6)
            if is_aws or is_dawn:
                band.add("drums", b + 6, 0.30, 36, k_vel - 14)
            for h in range(0, 16, 2):
                band.add("drums", b + h, 0.25, 42, 54 if h % 4 == 0 else 42)
                if is_dawn and h % 4 == 2:
                    band.add("drums", b + h, 0.25, 54, 44)  # Gentle dawn tambourine shimmer
            if bar == 24:
                band.add("drums", b + 0, 0.8, 51, 66)  # Warm ride cymbal touch on MCP Dawn

    dur = band.save(out_mid)
    print(f"[compose] saved Act 4 API/MCP Touhou chamber score: {out_mid} ({dur:.2f}s @ {BPM:.0f} BPM)")
    return dur


if __name__ == "__main__":
    out = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).resolve().parents[2] / "out" / "act4_mcp" / "music.mid"
    )
    compose(out)
