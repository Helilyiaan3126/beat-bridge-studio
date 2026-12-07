#!/usr/bin/env python3
"""
Original Touhou-style velvet chamber BGM for Act 2 of "50 Years of Building Walls":
  《粉笔小黑屋与蓝色集装箱》 (Docker / Sandbox · Toolbox Artifact 2 / 5)

Composer Notes:
  - Tempo: 116 BPM (1 bar = 2.0690s, 1 beat = 0.5172s, 1 sixteenth = 0.1293s)
  - Total Duration: ~68.86s (aligned to cues.json 68.6269s across Bars 0–33)
  - Ensemble: Velvet light chamber scoring — Piano, Harp, Celesta, Soft Strings, Warm Bass,
    Light Chamber Percussion, and sparse Timpani; Airy Flute + muted mid-register Violin
    enter ONLY twice (Docker Harbor Lift & Emaj9 Toolbox Sign-Off).
    ZUNpet, Synth Brass, Harpsichord, and Electric Guitar remain strictly tacet.
  - Tonal & Dramatic Arc (original harmonic journey distinct from Act 3):
      Bars 0–5   (0.00–12.41s)  : Midnight F# minor — 1990s DLL clash & 02:00 server-room noodles
      Bars 6–7a  (12.41–15.35s) : Dry deadpan bounce -> "Works on my machine!" dead stop
      Bar 7b–8a  (15.35–18.10s) : 2.85s Comedic Drop-Out #1 (icy AC drip + awkward bass blink)
      Bars 8b–11 (18.10–24.83s) : Lumbering F#m Matryoshka march — 2000s VM & apple cruise ship
      Bar 12–13a (24.83–27.41s) : Anchor thud -> 2.55s Comedic Drop-Out #2 ("Booting... 02:00"
                                  slow progress-bar crawl) -> magical harp rewind to 1979
      Bars 13b–16(27.41–35.17s) : 1979 Chalk Circle (chroot) — drumless A Major / F#m9 music-box
                                  celesta & circular harp arpeggios
      Bars 17–19 (35.17–41.38s) : Namespaces & cgroups blueprint clicks -> climbing B7 harbor ramp
      Bars 20–23 (41.38–49.66s) : 2013 Docker Blue Whale Harbor — breezy E Major ZUN Royal Road,
                                  Signature Flute/Violin #1 & mint-cyan "OK!" chime
      Bars 24–25 (49.66–53.79s) : 2026 AI "rm -rf /" scare — controlled C# minor chamber tension
      Bar 26     (53.79–55.86s) : Beat 2 (54.31s) crisp glass-dome "CLANG" slam -> bright E relief
      Bar 27     (55.86–57.93s) : Steps 0–7 (55.86–56.90s) Gibberlink crystal pocket (55.99–56.64s)
                                  followed by 2 cheeky celesta spark replies
      Bars 28–31a(57.93–65.17s) : Host-safe serenity -> warm rising cadence toward 2 / 5 click
      Bar 31b–33 (65.17–68.86s) : Radiant Emaj9 Starlight Harbor Toolbox Finale ("咔哒" @ 65.19s),
                                  Signature Flute/Violin #2 & tender 2.7s closing bloom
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
    # Global Velvet Chamber Balance (CC11) — always polite beneath EVE voice
    # ------------------------------------------------------------------
    band.cc("piano",   0, 11, 84)
    band.cc("harp",    0, 11, 82)
    band.cc("celesta", 0, 11, 78)
    band.cc("strings", 0, 11, 66)
    band.cc("bass",    0, 11, 76)
    band.cc("drums",   0, 11, 66)
    band.cc("timpani", 0, 11, 70)
    band.cc("flute",   0, 11, 88)
    band.cc("violin",  0, 11, 62)

    # ------------------------------------------------------------------
    # Harmonic Palette (Tokyo Starlight Indigo -> Chalk Pastel -> Harbor E Major)
    # Kept predominantly in the warm mid-low register (below C5) for speech clarity
    # ------------------------------------------------------------------
    # Key I: F# minor / A Major (Midnight Server Room, Cruise VM & 1979 Chalk Circle)
    Fshm9    = _chord("F#2", ["F#3", "A3",  "C#4", "G#4"])
    Fshm7    = _chord("F#2", ["F#3", "A3",  "C#4", "E4"])
    Dmaj7    = _chord("D3",  ["F#3", "A3",  "C#4", "F#4"])
    Eadd9    = _chord("E2",  ["G#3", "B3",  "E4",  "F#4"])
    E_D      = _chord("D3",  ["G#3", "B3",  "E4",  "G#4"])
    Cshm7    = _chord("C#3", ["G#3", "B3",  "C#4", "E4"])
    Csh7sus4 = _chord("C#3", ["F#3", "B3",  "C#4", "F#4"])
    Csh7     = _chord("C#3", ["G#3", "B3",  "C#4", "F4"])
    Bm9      = _chord("B2",  ["F#3", "A3",  "C#4", "D4"])
    Bm7      = _chord("B2",  ["F#3", "A3",  "B3",  "D4"])
    Amaj7    = _chord("A2",  ["G#3", "C#4", "E4",  "G#4"])
    Gshm7b5  = _chord("G#2", ["F#3", "B3",  "D4",  "G#4"])
    B7sus4   = _chord("B2",  ["F#3", "A3",  "B3",  "E4"])
    B7       = _chord("B2",  ["F#3", "A3",  "B3",  "D#4"])

    # Key II: E Major Harbor Breeze (Docker Blue Whale & Sandbox Relief)
    Amaj7_H  = _chord("A2",  ["G#3", "B3",  "C#4", "E4"])
    Badd9    = _chord("B2",  ["F#3", "B3",  "C#4", "D#4"])
    B6       = _chord("B2",  ["F#3", "G#3", "B3",  "D#4"])
    Gshm7    = _chord("G#2", ["F#3", "G#3", "B3",  "D#4"])
    Cshm9    = _chord("C#3", ["G#3", "B3",  "D#4", "E4"])
    Emaj7    = _chord("E2",  ["G#3", "B3",  "D#4", "E4"])
    Emaj9    = _chord("E2",  ["G#3", "B3",  "D#4", "F#4"])

    # Key III: Taut C# minor (2026 AI rm -rf / Alert)
    Cshm_taut = _chord("C#3", ["G#3", "C#4", "E4",  "G#4"])
    A_taut    = _chord("A2",  ["A3",  "C#4", "E4",  "A4"])
    Fshm7b5   = _chord("F#2", ["F#3", "A3",  "C4",  "E4"])
    Gsh7sus4  = _chord("G#2", ["F#3", "G#3", "C#4", "D#4"])
    Gsh7      = _chord("G#2", ["F#3", "G#3", "C4",  "D#4"])

    # 34 Bars @ 116 BPM (Bar 0..33 -> 0.00s..68.86s)
    # Bar start times: bar * 2.0689655s
    bars: list[list[tuple[int, int, tuple[int, list[int]]]]] = [
        # --- Section 1: Midnight Server Room & 1990s DLL Clash (0.00s - 12.41s) ---
        [(0, 16, Fshm9)],                              # Bar 0  (0.00s):  a2_01_hook "代码文件夹隔开了，可软件一搬家，照样当场罢工。"
        [(0, 8, Dmaj7), (8, 8, Csh7sus4)],             # Bar 1  (2.07s):  reading hold -> a2_02_dll @ 3.94s
        [(0, 8, Fshm9), (8, 8, Eadd9)],                # Bar 2  (4.14s):  a2_02_dll "换掉个共用零件，旧软件瞬间黑屏。" (黑屏 @ 5.81s)
        [(0, 8, Dmaj7), (8, 8, Csh7)],                 # Bar 3  (6.21s):  1990s retro desktop hold
        [(0, 8, Bm9), (8, 8, Eadd9)],                  # Bar 4  (8.28s):  a2_03_noodle (8.52s) "凌晨两点在冷气机房吃泡面，敲错一个空格，"
        [(0, 6, Amaj7), (6, 5, Gshm7b5), (11, 5, Csh7)],  # Bar 5 (10.34s): "全公司瘫痪。" + cold red-LED hold

        # --- Section 2: Deadpan Wink & Comedic Drop-Out #1 (12.41s - 18.62s) ---
        [(0, 8, Fshm7), (8, 8, Bm7)],                  # Bar 6  (12.41s): hold -> a2_04_works (13.23s) "最后憋出千古名句：‘可是在我’"
        [(0, 4, Gshm7b5), (4, 3, Csh7)],               # Bar 7  (14.48s): "电脑上明明能跑啊！”" -> DEAD STOP @ step 7 (15.39s)!
        [(12, 4, Csh7)],                               # Bar 8  (16.55s): steps 0-11 VOID (15.35-18.10s)! Beat 4 (18.10s) VM pickup

        # --- Section 3: 2000s Heavy VM & Apple Cruise Ship (18.62s - 24.83s) ---
        [(0, 8, Fshm7), (8, 8, Dmaj7)],                # Bar 9  (18.62s): a2_05_vm (18.20s) "干脆在电脑里重装一整台假电脑。"
        [(0, 8, Bm7), (8, 8, Csh7)],                   # Bar 10 (20.69s): nested VM hold -> a2_06_cruise (22.47s) "稳是真稳，"
        [(0, 6, Dmaj7), (6, 4, Bm7), (10, 3, Gshm7b5), (13, 3, Csh7)],  # Bar 11 (22.76s): "为了运一箱苹果造艘邮轮，开机得等两分钟！"

        # --- Section 4: Comedic Drop-Out #2 -> 1979 Chalk Circle (24.83s - 35.17s) ---
        [(0, 2, Fshm7)],                               # Bar 12 (24.83s): clunky anchor thud -> DEAD STOP @ 25.02s! ("Booting... 02:00")
        [(4, 12, Dmaj7)],                              # Bar 13 (26.90s): steps 0-3 harp rewind -> Beat 2 (27.41s) 1979 CHALK CIRCLE!
        [(0, 8, E_D), (8, 8, Cshm7)],                  # Bar 14 (28.97s): "画过一道粉笔小黑屋。" (粉笔 @ 29.02s) + glowing ring hold
        [(0, 8, Fshm9), (8, 8, Bm9)],                  # Bar 15 (31.03s): hold -> a2_08_chroot (32.12s) "它哄程序说‘这圈就是全世界’，"
        [(0, 8, Eadd9), (8, 8, Amaj7)],                # Bar 16 (33.10s): "抬头看不见外面真系统。" + warm chalk-world hold

        # --- Section 5: Namespaces & cgroups Blueprint Ramp (35.17s - 41.38s) ---
        [(0, 8, Bm9), (8, 8, Cshm7)],                  # Bar 17 (35.17s): hold -> a2_09_linux (36.56s) "后来系统又补上独立房间号，"
        [(0, 8, Dmaj7), (8, 8, Eadd9)],                # Bar 18 (37.24s): "并掐死每个程序的内存上限。" + puzzle snap hold
        [(0, 6, Fshm9), (6, 5, B7sus4), (11, 5, B7)],  # Bar 19 (39.31s): climbing harbor ramp -> "2013年" (41.16s)

        # --- Section 6: 2013 Docker Blue Whale Harbor — E Major (41.38s - 49.66s) ---
        [(0, 8, Amaj7_H), (8, 8, Badd9)],              # Bar 20 (41.38s): "Docker"@41.36s! Breezy E Major lift + Signature Flute #1
        [(0, 8, Gshm7), (8, 8, Cshm9)],                # Bar 21 (43.45s): gantry crane hold -> "一秒开机" @ 45.50s
        [(0, 8, Fshm9), (8, 8, Badd9)],                # Bar 22 (45.52s): a2_11_fast "一秒开机，扔到全世界任何一台服务器，"
        [(0, 8, Emaj7), (8, 4, Gshm7), (12, 4, Gsh7)], # Bar 23 (47.59s): "开箱分毫不差！" + mint-cyan OK! chime -> pivot to C#m

        # --- Section 7: 2026 AI "rm -rf /" Scare — Taut C# minor (49.66s - 53.79s) ---
        [(0, 8, Cshm_taut), (8, 8, A_taut)],           # Bar 24 (49.66s): a2_12_2026ai (49.91s) "手速飞快的AI抽风敲错删库命令怎么办？"
        [(0, 8, Fshm7b5), (8, 8, Gsh7)],               # Bar 25 (51.72s): sparks & rm -rf terminal warning hold

        # --- Section 8: Anti-Blast Glass Sandbox + Gibberlink Pocket (53.79s - 57.93s) ---
        [(0, 4, Gsh7sus4), (4, 6, Amaj7_H), (10, 6, Badd9)],  # Bar 26 (53.79s): Beat 2 (54.31s) CLANG dome drop! ("反扣"@54.39s)
        [(0, 8, Emaj7), (8, 8, B7sus4)],               # Bar 27 (55.86s): Steps 0-7 GIBBERLINK CRYSTAL POCKET (55.99-56.64s)!

        # --- Section 9: Host-Safe Serenity & 2 / 5 Toolbox Finale (57.93s - 68.86s) ---
        [(0, 8, Emaj7), (8, 8, Gshm7)],                # Bar 28 (57.93s): post-chirp air -> a2_14_safe (59.20s) "就算里面炸成废墟，"
        [(0, 8, Amaj7_H), (8, 8, B6)],                 # Bar 29 (60.00s): "一秒换只新箱子，宿主机纹丝不动。"
        [(0, 8, Cshm9), (8, 8, Fshm9)],                # Bar 30 (62.07s): calm desktop hold -> a2_15_toolbox (63.83s)
        [(0, 4, Amaj7_H), (4, 4, B7), (8, 8, Emaj9)],  # Bar 31 (64.14s): "第二件法器，" -> Beat 3 (65.17s) "咔哒"@65.19s Emaj9 BLOOM!
        [(0, 16, Emaj9)],                              # Bar 32 (66.21s): radiant harbor-starlight bloom (2 / 5)
        [(0, 5, Emaj9)],                               # Bar 33 (68.28s): tender final shimmer resolving cleanly at 68.86s
    ]

    def add_notes(inst: str, bar: int, items: list[tuple[float, float, str, int]]) -> None:
        b = bar * 16
        for st, dur, pitch, vel in items:
            band.add(inst, b + st, dur, pitch, vel)

    # ==================================================================
    # 1. RESTRAINED SIGNATURE TOUHOU MELODIES (ONLY 2 MOMENTS IN THE ACT!)
    # ==================================================================
    # Moment #1 — Bars 20–22 (41.38s – 47.59s): 2013 Docker Blue Whale Harbor Lift
    # Breezy, soaring Touhou E-Major melody with long unhurried values so EVE voice
    # rides effortlessly above the sea-breeze chamber cushion.
    add_notes("flute", 20, [
        (0,  4.0, "E5",  78),
        (4,  2.0, "F#5", 74),
        (6,  2.0, "G#5", 76),
        (8,  6.0, "B5",  82),
        (14, 2.0, "G#5", 74),
    ])
    add_notes("flute", 21, [
        (0,  4.0, "F#5", 78),
        (4,  2.0, "E5",  74),
        (6,  2.0, "D#5", 72),
        (8,  8.0, "E5",  78),
    ])
    add_notes("flute", 22, [
        (0,  4.0, "C#5", 74),
        (4,  2.0, "E5",  76),
        (6,  2.0, "F#5", 78),
        (8,  7.5, "G#5", 80),
    ])
    # Soft mid-register Violin shadow (warm 3rd/6th below flute)
    add_notes("violin", 20, [
        (0, 8.0, "C#5", 64),
        (8, 8.0, "D#5", 68),
    ])
    add_notes("violin", 21, [
        (0, 8.0, "B4",  66),
        (8, 8.0, "C#5", 66),
    ])
    add_notes("violin", 22, [
        (0, 8.0, "A4",  64),
        (8, 7.5, "B4",  66),
    ])
    band.cc("flute",  20 * 16,      11, 86)
    band.cc("flute",  22 * 16 + 8,  11, 82)
    band.cc("flute",  22 * 16 + 15, 11, 56)
    band.cc("violin", 20 * 16,      11, 62)
    band.cc("violin", 22 * 16 + 14, 11, 42)

    # Moment #2 — Bar 31 Beat 3 through Bar 33 (65.17s – 68.86s): Emaj9 Toolbox Finale (2 / 5)
    # Matches "咔哒" @ 65.19s (step 504 = 65.172s), fading gracefully out to 68.86s.
    f0 = 31 * 16 + 8  # Step 504 = 65.1724s
    band.extend("flute", [
        (f0 + 0.0,  4.0, "G#5", 78),
        (f0 + 4.0,  2.0, "F#5", 74),
        (f0 + 6.0,  2.0, "E5",  72),
        (f0 + 8.0,  6.0, "B5",  78),
        (f0 + 14.0, 13.5, "G#5", 72),  # Ends at 531.5 = 68.73s
    ])
    band.extend("violin", [
        (f0 + 0.0,  6.0, "E5",  64),
        (f0 + 6.0,  2.0, "C#5", 60),
        (f0 + 8.0,  6.0, "F#5", 64),
        (f0 + 14.0, 13.5, "E5", 60),
    ])
    band.cc("flute",  f0 + 0.0,  11, 86)
    band.cc("flute",  f0 + 16.0, 11, 68)
    band.cc("flute",  f0 + 23.0, 11, 42)
    band.cc("flute",  f0 + 27.0, 11, 18)
    band.cc("violin", f0 + 0.0,  11, 62)
    band.cc("violin", f0 + 16.0, 11, 48)
    band.cc("violin", f0 + 26.5, 11, 16)

    # ==================================================================
    # 2. STORYBOOK CELESTA & HARP PUNCTUATION (BREATHABLE ACCENTS)
    # ==================================================================
    # Bar 0: Soft midnight curtain-rise harp welcome
    for i, p in enumerate(["F#3", "C#4", "G#4", "A4"]):
        band.add("harp", i * 1.0, 4.5, p, 62 + i * 3)

    # Bar 1: Tiny wry 2-note celesta "smoke puff" droop during a2_01 hold (~2.71s)
    add_notes("celesta", 1, [(5.0, 2.2, "A5", 54), (7.5, 2.8, "G#5", 48)])

    # Bar 2: Playful "black-screen error" 2-note blip right on "黑屏" (~5.81s = step 13)
    add_notes("celesta", 2, [(13.0, 1.8, "C#6", 58), (14.5, 2.2, "G#5", 50)])

    # Bar 5: Server-rack green->red power-down cascade right on "瘫痪" (~10.47s = step 1)
    add_notes("celesta", 5, [(1.0, 1.8, "E6", 54), (3.0, 1.8, "D6", 50), (5.0, 2.6, "C#6", 44)])

    # Bar 7b–8a (15.35s – 18.10s): COMEDIC DROP-OUT #1 ("Works on my machine!")
    # Ultra-sparse chilly server-room AC drip in the dead silence (~16.68s & 17.07s)
    add_notes("celesta", 8, [(1.0, 2.0, "G#5", 46), (4.0, 2.4, "F#5", 38)])

    # Bar 12 (25.02s – 27.41s): COMEDIC DROP-OUT #2 ("Booting... 02:00" slow crawl!)
    # Three hilariously sluggish progress-bar ticks, then a magical upward harp rewind!
    add_notes("celesta", 12, [
        (5.0,  1.6, "A5",  50),  # 25.47s tick 1
        (10.0, 1.6, "G#5", 46),  # 26.12s tick 2
        (15.0, 1.8, "F#5", 42),  # 26.77s tick 3
    ])
    # Magical harp time-rewind (27.03s – 27.36s) ushering 1979 Chalk Circle
    for i, p in enumerate(["D4", "F#4", "A4", "C#5", "E5"]):
        band.add("harp", 13 * 16 + 1.0 + i * 0.65, 3.6, p, 56 + i * 4)

    # Bars 13b–16 (27.41s – 35.17s): 1979 CHALK CIRCLE MUSIC-BOX MOTIF
    # Delicate glowing celesta ring tracing the white chalk circle on the indigo floor
    add_notes("celesta", 13, [(4.0, 3.0, "F#5", 58), (8.0, 2.6, "A5", 54), (12.0, 3.2, "C#6", 56)])
    add_notes("celesta", 14, [(0.0, 3.0, "B5", 60), (4.0, 2.4, "G#5", 54), (8.0, 3.2, "E5", 56), (12.0, 3.0, "G#5", 52)])
    add_notes("celesta", 15, [(0.0, 3.2, "A5", 56), (6.0, 2.4, "C#6", 52), (10.0, 3.0, "D6", 54), (14.0, 2.2, "C#6", 48)])
    add_notes("celesta", 16, [(0.0, 3.0, "B5", 54), (6.0, 2.4, "G#5", 50), (10.0, 3.5, "A5", 54)])

    # Bar 18: Two crisp "blueprint puzzle snap" glints (Namespaces @ ~37.6s, cgroups @ ~38.7s)
    add_notes("celesta", 18, [
        (3.0,  1.8, "A5",  56), (4.5,  2.2, "D6", 60),
        (11.0, 1.8, "B5",  56), (12.5, 2.2, "E6", 60),
    ])

    # Bar 19 Beat 4 (40.86s – 41.32s): Rising harbor-breeze harp glissando into Docker!
    for i, p in enumerate(["B3", "D#4", "F#4", "A4", "B4", "E5"]):
        band.add("harp", 19 * 16 + 11.5 + i * 0.75, 3.4, p, 58 + i * 3)

    # Bar 20 & Bar 23: Docker harbor sparkle + mint-cyan "OK!" 3-note chime (~48.23s)
    add_notes("celesta", 20, [(0.0, 3.4, "E6", 60), (8.0, 3.4, "D#6", 56)])
    add_notes("celesta", 23, [(5.0, 1.8, "G#5", 58), (6.5, 1.8, "B5", 62), (8.0, 3.2, "E6", 60)])

    # Bar 24: Quick electric spark glint right on "删库" (~51.00s = step 10.4)
    add_notes("celesta", 24, [(10.5, 1.4, "G#5", 58), (12.0, 1.6, "A5", 54)])

    # Bar 26 Beat 2 (54.31s = "反扣"): Crisp glass-dome CLANG shimmer!
    add_notes("celesta", 26, [(4.0, 3.2, "E6", 64), (5.5, 3.0, "B6", 58)])
    for i, p in enumerate(["A3", "E4", "G#4", "B4", "E5"]):
        band.add("harp", 26 * 16 + 4.0 + i * 0.6, 3.8, p, 60 + i * 3)

    # Bar 27 (55.86s – 56.90s GIBBERLINK CRYSTAL POCKET):
    # Strictly silent through 55.99–56.64s, then two cheeky glass-spark replies (~56.83s)!
    add_notes("celesta", 27, [(7.5, 2.0, "B5", 54), (9.5, 2.4, "E6", 50)])

    # Bar 29: Fresh gleaming sandbox swap shimmer (~60.52s = step 4)
    add_notes("celesta", 29, [(4.0, 2.0, "G#5", 54), (6.0, 2.6, "C#6", 56)])

    # Bar 31 Beats 1–2 (64.40s – 65.05s): Warm rising harp pickup ushering "咔哒" @ 65.19s
    for i, p in enumerate(["B3", "D#4", "F#4", "A4", "B4", "F#5"]):
        band.add("harp", 31 * 16 + 2.5 + i * 0.9, 3.4, p, 58 + i * 3)

    # Bar 31 Beat 3 through Bar 33 (65.17s – 68.86s): Radiant Emaj9 harp wave + starlight echo!
    for i, p in enumerate(["E3", "B3", "E4", "F#4", "G#4", "B4", "E5", "G#5"]):
        band.add("harp", f0 + i * 1.0, 7.0, p, 62 + i * 2)
    band.extend("celesta", [
        (f0 + 0.0,  2.8, "E6",  62),   # Crisp "咔哒" lock glint @ 65.172s
        (f0 + 1.5,  3.2, "B6",  58),
        (f0 + 12.0, 3.5, "G#6", 56),
        (f0 + 15.0, 3.8, "B6",  52),
        (f0 + 18.0, 10.5, "E7", 48),   # Ends cleanly at step 532.5 = 68.86s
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

        is_midnight = bar <= 5
        is_deadpan  = bar in (6, 7)
        is_void1    = bar == 8
        is_vm       = bar in (9, 10, 11)
        is_void2    = bar == 12
        is_chalk    = 13 <= bar <= 16
        is_linux    = 17 <= bar <= 19
        is_docker   = 20 <= bar <= 23
        is_alert    = bar in (24, 25)
        is_slam     = bar == 26
        is_gibber   = bar == 27
        is_safe     = 28 <= bar <= 30
        is_split_fin = bar == 31
        is_fin_tail = bar >= 32

        # --------------------------------------------------------------
        # A. Warm Storybook Piano
        # --------------------------------------------------------------
        if is_fin_tail:
            pass  # Sustained cleanly from f0 (Bar 31 Beat 3) through 68.86s
        elif is_void1:
            # Bar 8: Steps 0–11 dead silent for Comedic Drop-Out #1; Beat 4 (18.10s) low VM pickup
            band.add("piano", b + 12, 1.8, "C#3", 64)
            band.add("piano", b + 14, 1.8, "F#3", 68)
        elif is_void2:
            # Bar 12 Beat 1 (24.83s): Clunky cruise-ship anchor thud -> DEAD STOP @ 25.02s!
            for p in ("F#2", "C#3", "F#3", "A3"):
                band.add("piano", b + 0, 1.4, p, 80)
        elif is_deadpan:
            # Cheeky dry detached staccato bounce; stops DEAD after Bar 7 step 6 (15.26s)!
            end_step = 8 if bar == 7 else 16
            for s in range(0, end_step, 2):
                ch = chord_at(s)
                if not ch:
                    continue
                r, notes = ch
                if s % 4 == 0:
                    band.add("piano", b + s, 1.3, r, 62)
                    band.add("piano", b + s, 1.1, notes[1], 54)
                else:
                    for n in (notes[1], notes[2], notes[3]):
                        band.add("piano", b + s, 0.9, n, 52)
        elif is_vm:
            # Deliberate, slightly heavy Matryoshka VM march (grounded quarter/8th lumber)
            for s in range(0, 16, 2):
                ch = chord_at(s)
                if not ch:
                    continue
                r, notes = ch
                if s % 4 == 0:
                    band.add("piano", b + s, 2.2, r, 68)
                    band.add("piano", b + s, 1.8, notes[0], 56)
                else:
                    band.add("piano", b + s, 1.2, notes[1], 54)
                    band.add("piano", b + s, 1.2, notes[2], 52)
        elif is_chalk:
            # 1979 Chalk Circle: Weightless music-box upper-register arpeggios (starts Bar 13 Beat 2!)
            start_s = 4 if bar == 13 else 0
            for s in range(start_s, 16, 2):
                ch = chord_at(s)
                if not ch:
                    continue
                _, notes = ch
                idx = (s // 2) % 4
                band.add("piano", b + s, 2.6, notes[idx], 54 if idx in (0, 2) else 46)
                if s in (0, 8) or (bar == 13 and s == 4):
                    band.add("piano", b + s, 5.0, notes[0], 56)
        elif is_alert:
            # Controlled C# minor tense 8th-note pulse (no noisy boss-fight clutter)
            for i in range(8):
                s = i * 2
                ch = chord_at(s)
                if not ch:
                    continue
                r, notes = ch
                pat = [notes[0], notes[1], notes[2], notes[3]]
                band.add("piano", b + s, 1.5, pat[i % 4], 66 if i % 2 == 0 else 56)
                if s in (0, 8):
                    band.add("piano", b + s, 3.4, r, 70)
        elif is_slam:
            # Bar 26 Beat 1 (steps 0–3): quick rise -> Beat 2 (54.31s): crisp dome CLANG -> bright E relief!
            band.add("piano", b + 0, 1.6, "G#3", 64)
            band.add("piano", b + 2, 1.6, "C4",  68)
            for p in ("A2", "E3", "A3", "C#4", "G#4"):
                band.add("piano", b + 4, 3.6, p, 80)
            for i, s in enumerate((8, 10, 12, 14)):
                ch = chord_at(s)
                if not ch:
                    continue
                r, notes = ch
                band.add("piano", b + s, 1.8, notes[i % 4], 60 if i % 2 == 0 else 52)
                if s == 10:
                    band.add("piano", b + s, 3.8, r, 64)
        elif is_gibber:
            # Bar 27 steps 0–7 (55.86–56.90s): COMPLETELY OPEN for 55.99–56.64s Gibberlink chirp!
            for i in range(4, 8):
                s = i * 2
                ch = chord_at(s)
                if not ch:
                    continue
                r, notes = ch
                pat = [notes[0], notes[2], notes[1], notes[3]]
                band.add("piano", b + s, 1.9, pat[i % 4], 58 if i % 2 == 0 else 50)
                if s == 8:
                    band.add("piano", b + s, 4.0, r, 62)
        elif is_split_fin:
            # Bar 31 Beats 1–2: warm cadence cradle -> Beat 3 (65.17s) radiant Emaj9 bloom!
            for i in range(4):
                s = i * 2
                ch = chord_at(s)
                if not ch:
                    continue
                r, notes = ch
                band.add("piano", b + s, 1.8, notes[i % 4], 62 if i % 2 == 0 else 54)
                if s in (0, 4):
                    band.add("piano", b + s, 3.6, r, 64)
            # f0 (65.17s) -> 68.86s: Emaj9 starlight arpeggio + warm lingering cushion
            for i, p in enumerate(["E3", "B3", "F#4", "G#4", "B4", "E5"]):
                band.add("piano", f0 + i * 1.1, 18.0 - i * 0.8, p, 66 - i)
            for p in ("E3", "B3", "E4", "F#4", "G#4"):
                band.add("piano", f0 + 10.0, 17.5, p, 58)
            band.cc("piano", f0 + 0.0,  11, 84)
            band.cc("piano", f0 + 16.0, 11, 62)
            band.cc("piano", f0 + 25.0, 11, 24)
        else:
            # Signature cozy 8th-note Touhou broken-chord cradle (Midnight, Linux, Docker, Safe)
            vel_hi = 64 if is_docker else (60 if (is_linux or is_safe) else 58)
            vel_lo = vel_hi - 10
            for i in range(8):
                s = i * 2
                ch = chord_at(s)
                if not ch:
                    continue
                r, notes = ch
                pat = [notes[0], notes[1], notes[2], notes[3], notes[2], notes[1], notes[2], notes[3]]
                band.add("piano", b + s, 1.9, pat[i], vel_hi if i % 2 == 0 else vel_lo)
                if s in (0, 8):
                    band.add("piano", b + s, 4.0, r, vel_hi + 2)

        # --------------------------------------------------------------
        # B. Gentle Harp Thread Plucks (Sparse harmonic shimmer)
        # --------------------------------------------------------------
        if is_chalk:
            # Circular dreamy harp ring for the 1979 Chalk Circle
            for s0, sd, ch in segs:
                _, notes = ch
                for j, idx in enumerate((0, 1, 2, 3)):
                    st = b + s0 + j * 2.0
                    if st < b + s0 + sd:
                        band.add("harp", st, 3.8, notes[idx], 54 if j % 2 == 0 else 48)
        elif (is_midnight and bar >= 1) or is_linux or is_docker or is_safe:
            for s0, _, ch in segs:
                _, notes = ch
                band.add("harp", b + s0,       3.2, notes[1], 56 if is_docker else 52)
                band.add("harp", b + s0 + 2.0, 3.2, notes[3], 52 if is_docker else 48)

        # --------------------------------------------------------------
        # C. Velvet Symphonic Strings (Warm low-mid cushion, CC11 shaped)
        # --------------------------------------------------------------
        if is_deadpan or is_void1 or is_vm or is_void2 or is_fin_tail:
            pass  # Step out cleanly for dry comedy, heavy VM wit, and voids
        elif is_split_fin:
            band.cc("strings", b, 11, 70)
            for s0, sd, ch in segs:
                if s0 < 8:
                    for n in (ch[1][0], ch[1][2]):
                        band.add("strings", b + s0, sd - 0.2, n, 58)
            # f0 (65.17s) -> 68.86s: Radiant Emaj9 velvet strings swell & sigh
            for p in ("E3", "B3", "E4", "G#4", "B4"):
                band.add("strings", f0, 28.5, p, 70)  # Ends cleanly at step 532.5 = 68.86s
            band.cc("strings", f0 + 0.0,  11, 72)
            band.cc("strings", f0 + 8.0,  11, 80)
            band.cc("strings", f0 + 18.0, 11, 52)
            band.cc("strings", f0 + 27.5, 11, 16)
        elif is_alert:
            for s0, sd, ch in segs:
                for n in (ch[1][0], ch[1][1], ch[1][2]):
                    band.add("strings", b + s0, sd - 0.25, n, 72)
            if bar == 24:
                band.cc("strings", b,     11, 72)
                band.cc("strings", b + 8, 11, 80)
            else:
                band.cc("strings", b,     11, 82)
                band.cc("strings", b + 8, 11, 88)
        elif is_slam:
            # Brief release after Beat 2 dome slam
            band.cc("strings", b + 4, 11, 72)
            for s0, sd, ch in segs:
                if s0 >= 4:
                    for n in (ch[1][0], ch[1][2]):
                        band.add("strings", b + s0, sd - 0.3, n, 60)
        elif is_gibber:
            # Pause strings during Gibberlink pocket (steps 0–7), softly re-enter on Beat 3
            ch = chord_at(8)
            if ch:
                for n in (ch[1][0], ch[1][2]):
                    band.add("strings", b + 8, 7.6, n, 56)
            band.cc("strings", b + 8, 11, 62)
        elif is_chalk:
            # Ethereal whisper-soft string halo inside the chalk circle
            band.cc("strings", b + (4 if bar == 13 else 0), 11, 54)
            for s0, sd, ch in segs:
                for n in (ch[1][0], ch[1][2]):
                    band.add("strings", b + s0, sd - 0.3, n, 52)
        elif is_midnight or is_linux or is_docker or is_safe:
            base_cc = 74 if is_docker else (70 if is_safe else (68 if is_linux else 62))
            band.cc("strings", b, 11, base_cc)
            for s0, sd, ch in segs:
                tri = ch[1]
                for n in (tri[0], tri[2]):
                    band.add("strings", b + s0, sd - 0.4, n, 64 if is_docker else 56)

        # --------------------------------------------------------------
        # D. Warm Grounded Bass (Spacious chamber heartbeat)
        # --------------------------------------------------------------
        if bar in (0, 13, 14, 15) or is_fin_tail:
            pass  # Float on piano/harp/celesta in opening bar and 1979 chalk flashback!
        elif bar == 1:
            band.add("bass", b + 8, 6.0, "C#2", 60)
        elif bar == 7:
            # Dry landing right on "跑啊！" (step 6 = 15.26s) -> DEAD STOP!
            band.extend("bass", [
                (b + 0, 3.2, "G#2", 62),
                (b + 4, 2.2, "C#2", 66),
            ])
        elif is_void1:
            # Bar 8: Lone awkward low blink in silence (~16.55s) + lumbering VM pickup on Beat 4!
            band.add("bass", b + 0,  2.0, "C#2", 52)
            band.add("bass", b + 12, 1.8, "C#2", 66)
            band.add("bass", b + 14, 1.8, "E2",  68)
        elif is_void2:
            # Bar 12: Clunky anchor thud on Beat 1 -> total silence for progress-bar crawl
            band.add("bass", b + 0, 1.5, "F#2", 80)
        elif bar == 16:
            # Gentle root cushion quietly returning at the end of the chalk circle
            band.add("bass", b + 0, 7.2, "E2", 58)
            band.add("bass", b + 8, 7.2, "A2", 60)
        elif is_vm:
            # Heavy plodding half-note VM bass
            for s0, sd, ch in segs:
                r = ch[0] if ch[0] <= 46 else ch[0] - 12
                band.add("bass", b + s0, max(1.6, sd - 0.5), r, 72)
        elif is_slam:
            band.extend("bass", [
                (b + 0, 3.4, "G#2", 68),
                (b + 4, 5.4, "A2",  78),  # Beat 2 dome landing
                (b + 10, 5.4, "B2", 72),
            ])
        elif is_gibber:
            # Gentle root anchor on step 0 during Gibberlink pocket, zero busy movement
            band.add("bass", b + 0, 6.0, "E2", 56)
            band.add("bass", b + 8, 7.0, "B2", 64)
        elif is_split_fin:
            band.extend("bass", [
                (b + 0, 3.6, "A2", 66),
                (b + 4, 3.6, "B2", 70),
                (f0,   25.0, "E2", 76),  # Warm Emaj9 closing anchor
            ])
            band.cc("bass", f0 + 0.0,  11, 76)
            band.cc("bass", f0 + 18.0, 11, 40)
        else:
            for s0, sd, ch in segs:
                r = ch[0] if ch[0] <= 46 else ch[0] - 12
                vel = 72 if (is_docker or is_alert) else 64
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
                    band.add("bass", b + s0, max(1.5, sd - 0.4), r, vel)

        # --------------------------------------------------------------
        # E. Sparse Orchestral Timpani (Tasteful dramatic punctuation only)
        # --------------------------------------------------------------
        if is_void1:
            band.add("timpani", b + 0, 1.8, "C#3", 46)  # Dry comedic sigh in silence
        elif is_void2:
            band.add("timpani", b + 0, 1.6, "F#2", 82)  # Clunky cruise-ship anchor drop
        elif bar == 24:
            band.extend("timpani", [(b + 0, 2.4, "C#3", 66), (b + 8, 2.4, "A2", 70)])
        elif bar == 25:
            band.extend("timpani", [(b + 0, 2.4, "F#2", 72), (b + 8, 2.4, "G#2", 76)])
        elif is_slam:
            band.add("timpani", b + 4, 3.2, "E3", 88)   # Beat 2 (54.31s) crisp dome CLANG!
        elif is_split_fin:
            band.add("timpani", f0, 10.0, "E3", 72)     # Warm storybook 2 / 5 bloom @ 65.17s

        # --------------------------------------------------------------
        # F. Light Chamber Percussion (Brushed/side-stick cozy groove, CC11 = 66)
        # --------------------------------------------------------------
        if bar in (0, 1) or is_void1 or is_chalk or is_fin_tail:
            pass
        elif bar == 7:
            # Dry deadpan hits through step 6 (15.26s) -> complete silence!
            band.extend("drums", [
                (b + 0, 0.4, 36, 62), (b + 4, 0.35, 37, 64), (b + 6, 0.3, 42, 54),
                (b + 0, 0.3, 42, 50), (b + 2, 0.3, 42, 42), (b + 4, 0.3, 42, 52),
            ])
        elif is_void2:
            # Beat 1 clunky thud, then hilarious slow rim-ticks for "Booting... 02:00"!
            band.extend("drums", [
                (b + 0,  0.5, 36, 82), (b + 0, 0.4, 38, 66),
                (b + 5,  0.25, 37, 46),  # slow crawl tick 1
                (b + 10, 0.25, 37, 42),  # slow crawl tick 2
                (b + 15, 0.25, 37, 38),  # slow crawl tick 3
            ])
        elif bar == 17:
            # Feather-light re-entry on Beat 3 (36.21s) as Linux blueprints appear
            band.extend("drums", [
                (b + 8, 0.4, 36, 60), (b + 12, 0.35, 37, 58),
                (b + 8, 0.3, 42, 46), (b + 10, 0.3, 42, 40),
                (b + 12, 0.3, 42, 48), (b + 14, 0.3, 42, 42),
            ])
        elif is_slam:
            # Crisp dome slam on Beat 2 (54.31s), light recovery on Beats 3–4
            band.extend("drums", [
                (b + 0, 0.35, 36, 64), (b + 2, 0.3, 42, 50),
                (b + 4, 0.6,  36, 86), (b + 4, 0.45, 38, 76), (b + 4, 0.8, 51, 66),
                (b + 10, 0.35, 36, 60), (b + 12, 0.35, 37, 62),
                (b + 8, 0.3, 42, 48), (b + 10, 0.3, 42, 42), (b + 12, 0.3, 42, 50), (b + 14, 0.3, 42, 42),
            ])
        elif is_gibber:
            # Gibberlink pocket (steps 0–7): just soft step-0 anchor, resume Beats 3–4
            band.add("drums", b + 0, 0.4, 36, 56)
            for h in (0, 8, 10, 12, 14):
                band.add("drums", b + h, 0.3, 42, 46 if h % 4 == 0 else 38)
            band.add("drums", b + 12, 0.35, 37, 60)
        elif is_split_fin:
            # Bar 31 Beats 1–2 gentle cadence -> Beat 3 (65.17s) soft kick + ride shimmer, then open sky!
            band.extend("drums", [
                (b + 0, 0.4, 36, 64), (b + 4, 0.35, 37, 62),
                (b + 0, 0.3, 42, 52), (b + 2, 0.3, 42, 42), (b + 4, 0.3, 42, 52), (b + 6, 0.3, 42, 44),
                (f0, 0.6, 36, 70), (f0, 0.9, 51, 64),
            ])
        else:
            k_vel = 72 if (is_docker or is_alert) else (68 if is_vm else 64)
            s_vel = 70 if is_docker else 62
            band.extend("drums", [
                (b + 0,  0.4,  36, k_vel),
                (b + 4,  0.35, 37, s_vel),
                (b + 12, 0.35, 37, s_vel + 2),
            ])
            if not is_deadpan:
                band.add("drums", b + 8, 0.4, 36, k_vel - 6)
            if is_docker or is_safe:
                band.add("drums", b + 6, 0.35, 36, k_vel - 14)  # Breezy syncopated harbor bounce
            # Whisper 8th-note closed hi-hat (plus subtle tambourine shimmer on Docker harbor bars 20–22)
            for h in range(0, 16, 2):
                band.add("drums", b + h, 0.3, 42, 54 if h % 4 == 0 else 42)
                if bar in (20, 21, 22) and h % 4 == 2:
                    band.add("drums", b + h, 0.3, 54, 44)
            if bar in (20, 22):
                # Subtle warm ride shimmer marking Docker lift & 1-second launch
                band.add("drums", b + 0, 0.8, 51, 66)

    dur = band.save(out_mid)
    print(f"[compose] saved Act 2 docker Touhou chamber score: {out_mid} ({dur:.2f}s @ {BPM:.0f} BPM)")
    return dur


if __name__ == "__main__":
    out = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).resolve().parents[2] / "out" / "act2_docker" / "music.mid"
    )
    compose(out)
