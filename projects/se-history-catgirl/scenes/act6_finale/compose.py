#!/usr/bin/env python3
"""
Original Touhou-style light chamber finale / storybook BGM
for Act 6 Finale of "50 Years of Building Walls":
  《五件旧法器，合体成你的个人超级工厂》 (Five Artifacts Unite — Grand Finale)

Composer Notes:
  - Tempo: 116 BPM (1 bar = 2.0690s, 1 beat = 0.5172s, 1 sixteenth = 0.1293s)
  - Total Duration: ~50.04s (aligned to cues.json 49.7013s across Bars 0–23 + 3-step starlight tail)
  - Instrumentation ("Velvet Light Chamber", strictly tucked beneath eve_catgirl narration):
      Piano + Harp + Celesta + Soft Strings + Warm Bass + Light Chamber Percussion + Sparse Timpani.
      Airy Flute & Warm Mid-Register Violin enter ONLY twice:
        1) The 25.35s Five-Artifact Combine & Personal Super Factory panorama (ducked cleanly
           for the 27.16–27.77s Gibberlink telegraph pocket, blooming across 27.93–30.48s).
        2) The 44.48s Hajimi Farewell & Starlight Ending Card (warmly recalling and completing
           the Act 0 Prologue A-Major Touhou pentatonic theme across the 46.60–50.04s fade-out).
      ZUNpet, synth brass, harpsichord, and electric guitar remain strictly tacet.
  - Harmonic & Dramatic Arc (G Major starlight -> 5-step artifact ascent -> radiant A Major finale):
      Bars 0–1    (0.00–4.14s)  : Return to 2026 Tokyo starlight desk (Gmaj9 -> D/F# -> Em9 -> D7sus4)
                                  + 1.40–1.68s "click open!" celesta latch & stardust harp spray
      Bars 2–3    (4.14–8.28s)  : Step 1 / Slot 1 — Worktree folding desks (Gmaj9 -> Bm7 -> Cmaj9 -> D6)
                                  Light bass & brushed chamber pulse join; 5 parallel clone pings
      Bars 4–5    (8.28–12.41s) : Step 2 / Slot 2 — Sandbox glass dome (Am9 -> D9sus4 -> Gmaj9/B -> Cmaj9)
                                  Velvet 2-note strings dome enters with serene harp arch
      Bars 6–7    (12.41–16.55s): Step 3 / Slot 3 — Lockfile foundation (Bm7 -> Em9 -> Cmaj7 -> A7/C# -> D7sus4)
                                  Grounded bass + gentle timpani anchor & weld glint on "焊得死死的"
      Bars 8–9    (16.55–20.69s): Step 4 / Slot 4 — USB-C / MCP bus (modulates to bright Dmaj9 -> A/C# -> Bm9 -> Gmaj9)
                                  Flowing data-bus piano & crisp 3-note plug-in chime
      Bars 10–11  (20.69–24.83s): Step 5 / Slot 5 — 1947 Moth & CI Gate (Em9 -> F#m7 -> Gmaj9 -> E7sus4 -> E7)
                                  Ascending Touhou bassline + 3 green-light chimes + upward harp launch
      Bar 12–14c  (24.83–30.52s): FIVE ARTIFACTS UNITE -> Radiant A Major (Amaj9 -> F#m9 -> Dmaj9 -> Eadd9 -> C#m7)
                                  Exact 25.345s downbeat bloom, 27.155–27.802s crystal Gibberlink pocket,
                                  and 27.93–30.48s Flute + Violin Personal Super Factory panorama
      Bar 14d–19a (30.52–39.83s): Sincere Piano + Harp + Whisper Strings reflection (drums & solos tacet)
                                  f08_essence ("野心涨十倍 → 画道新边界") & f09_giants (5 era glints)
      Bar 19b–21b (39.83–44.48s): Warm Starlight Armor bloom on A Major (Amaj9 -> E/G# -> F#m9 -> Bm9)
                                  Gentle chamber pulse returns comfortably around the solo creator
      Bar 21c–24a (44.48–50.04s): Hajimi Farewell & ALL GREEN ✓ Finale (Dmaj9 -> Eadd9 -> F#m9 -> Dmaj9 -> Amaj9)
                                  Tender reprise of the Prologue A-Major Touhou pentatonic motif fading to 50.04s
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
    # Velvety, transparent, and comfortably tucked beneath eve_catgirl narration.
    # ------------------------------------------------------------------
    band.cc("piano",   0, 11, 84)
    band.cc("harp",    0, 11, 80)
    band.cc("celesta", 0, 11, 76)
    band.cc("strings", 0, 11, 62)
    band.cc("bass",    0, 11, 76)
    band.cc("drums",   0, 11, 64)
    band.cc("timpani", 0, 11, 68)
    band.cc("flute",   0, 11, 84)
    band.cc("violin",  0, 11, 60)

    # ------------------------------------------------------------------
    # Harmonic Palette (Warm mid-low voicings, zero upper-register clutter)
    # ------------------------------------------------------------------
    # Key I: G Major Starlight Desk & Steps 1–3 (Bars 0–7)
    Gmaj9      = _chord("G2",  ["A3", "B3", "D4", "F#4"])
    Dadd9_Fsh  = _chord("F#2", ["A3", "D4", "E4", "F#4"])
    Em9        = _chord("E2",  ["B3", "E4", "F#4", "G4"])
    D7sus4     = _chord("D3",  ["A3", "C4", "D4", "G4"])
    Bm7        = _chord("B2",  ["F#3", "A3", "B3", "D4"])
    Cmaj9      = _chord("C3",  ["G3", "B3", "D4", "E4"])
    D6         = _chord("D3",  ["A3", "B3", "D4", "F#4"])
    Am9        = _chord("A2",  ["G3", "B3", "C4", "E4"])
    D9sus4     = _chord("D3",  ["A3", "C4", "E4", "G4"])
    Gmaj9_B    = _chord("B2",  ["A3", "B3", "D4", "F#4"])
    Cmaj7      = _chord("C3",  ["G3", "B3", "C4", "E4"])
    A7_Csh     = _chord("C#3", ["G3", "A3", "C#4", "E4"])

    # Key II: D Major Ascension — Steps 4–5 (Bars 8–11)
    Dmaj9      = _chord("D3",  ["A3", "C#4", "E4", "F#4"])
    Aadd9_Csh  = _chord("C#3", ["A3", "B3", "C#4", "E4"])
    Bm9        = _chord("B2",  ["A3", "C#4", "D4", "F#4"])
    Fshm7      = _chord("F#2", ["A3", "C#4", "E4", "F#4"])
    E7sus4     = _chord("E2",  ["A3", "B3", "D4", "E4"])
    E7         = _chord("E2",  ["G#3", "B3", "D4", "E4"])

    # Key III: Radiant A Major Grand Finale — Echoing Act 0 Prologue (Bars 12–23)
    Amaj9      = _chord("A2",  ["A3", "B3", "C#4", "E4"])
    Fshm9      = _chord("F#2", ["A3", "C#4", "E4", "G#4"])
    Eadd9      = _chord("E2",  ["B3", "E4", "F#4", "G#4"])
    Cshm7      = _chord("C#3", ["G#3", "B3", "C#4", "E4"])
    Eadd9_D    = _chord("D3",  ["B3", "E4", "F#4", "G#4"])
    Eadd9_Gsh  = _chord("G#2", ["B3", "E4", "F#4", "G#4"])

    # 24 Bars @ 116 BPM (Bar 0..23 = 0.000s..49.655s; Bar 23 blooms +3 steps to 50.043s)
    bars: list[list[tuple[int, int, tuple[int, list[int]]]]] = [
        # --- Section 1: 2026 Tokyo Starlight Desk & Toolbox Click Open (0.00s - 4.14s) ---
        [(0, 8, Gmaj9), (8, 8, Dadd9_Fsh)],            # Bar 0:  f01_open (0.00-1.92s) "咔哒弹开!" @ 1.40-1.68s
        [(0, 8, Em9), (8, 8, D7sus4)],                 # Bar 1:  Starlight particles drift -> lead into Slot 1

        # --- Section 2: Five-Step Artifact Ascent (4.14s - 24.83s) ---
        # Step 1 / Slot 1: Worktree folding desks (4.14s - 8.28s)
        [(0, 8, Gmaj9), (8, 8, Bm7)],                  # Bar 2:  f02_slot1 (4.07-6.10s) 5 AI clones take seats
        [(0, 8, Cmaj9), (8, 8, D6)],                   # Bar 3:  Parallel desks shimmer hold -> lift to Am9

        # Step 2 / Slot 2: Sandbox glass dome (8.28s - 12.41s)
        [(0, 8, Am9), (8, 8, D9sus4)],                 # Bar 4:  f03_slot2 (8.25-10.49s) dome settles over lab
        [(0, 8, Gmaj9_B), (8, 8, Cmaj9)],              # Bar 5:  Safe explosion-proof hold -> step up to Bm7

        # Step 3 / Slot 3: Lockfile gray brick & golden chain (12.41s - 16.55s)
        [(0, 8, Bm7), (8, 8, Em9)],                    # Bar 6:  f04_slot3 (12.64-14.74s) "焊得死死的" @ 14.15-14.50s
        [(0, 8, Cmaj7), (8, 4, A7_Csh), (12, 4, D7sus4)],  # Bar 7: Foundation grid locks -> pivot to D Major!

        # Step 4 / Slot 4: Bezos hatch -> USB-C / MCP data bus (16.55s - 20.69s)
        [(0, 8, Dmaj9), (8, 8, Aadd9_Csh)],            # Bar 8:  f05_slot4 (16.89-18.91s) "USB-C，AI一插" @ 17.58-18.06s
        [(0, 8, Bm9), (8, 8, Gmaj9)],                  # Bar 9:  Starlight bus links canvas, browser & memory

        # Step 5 / Slot 5: 1947 Moth & CI traffic-light arch (20.69s - 24.83s)
        [(0, 8, Em9), (8, 8, Fshm7)],                  # Bar 10: f06_slot5 (21.06-23.10s) 3 green lights @ 21.62-22.02s
        [(0, 8, Gmaj9), (8, 4, E7sus4), (12, 4, E7)],  # Bar 11: Ascending launch -> E7 dominant to A Major!

        # --- Section 3: Five Artifacts Unite & Personal Super Factory (24.83s - 30.52s) ---
        [(0, 4, E7), (4, 12, Amaj9)],                  # Bar 12: Beat 2 (25.345s) EXACT f07_combine bloom!
        [(0, 8, Fshm9), (8, 8, Dmaj9)],                # Bar 13: Steps 2-7 GIBBERLINK POCKET (27.16-27.80s) -> Beat 3 panorama!
        [(0, 8, Eadd9), (8, 4, Cshm7), (12, 4, Fshm9)],# Bar 14: Super Factory panorama -> Beat 4 (30.52s) soften to f08_essence

        # --- Section 4: Sincere Piano & Harp Reflection (30.52s - 39.83s) ---
        [(0, 8, Dmaj9), (8, 8, Eadd9_D)],              # Bar 15: f08_essence "野心涨十倍，就画道新边界。" (31.57-32.58s)
        [(0, 8, Cshm7), (8, 8, Fshm9)],                # Bar 16: Starlight calligraphy hold & 5-era silhouettes
        [(0, 8, Bm9), (8, 8, Aadd9_Csh)],              # Bar 17: f09_giants (35.42-37.55s) tribute to 50 years of pioneers
        [(0, 8, Dmaj9), (8, 8, E7sus4)],               # Bar 18: 5 era starlight glints -> warm swell toward solo creator

        # --- Section 5: Warm Starlight Armor Around You (39.83s - 44.48s) ---
        [(0, 4, E7), (4, 12, Amaj9)],                  # Bar 19: Beat 2 (39.828s) EXACT f10_you warm armor bloom!
        [(0, 8, Eadd9_Gsh), (8, 8, Fshm9)],            # Bar 20: Serene coffee & starlight armor glow
        [(0, 8, Bm9), (8, 8, Dmaj9)],                  # Bar 21: Beat 3 (44.483s) EXACT f11_farewell entrance!

        # --- Section 6: Hajimi Farewell & ALL GREEN ✓ Finale (44.48s - 50.04s) ---
        [(0, 8, Eadd9), (8, 4, Fshm9), (12, 4, Dmaj9)],# Bar 22: "愿你的代码一路全绿，下期见!" -> Beat 3 (46.55s) vocal ends
        [(0, 19, Amaj9)],                              # Bar 23 (+3-step tail): 47.59-50.04s radiant starlight fade-out
    ]

    def add_notes(inst: str, bar: int, items: list[tuple[float, float, str, int]]) -> None:
        b = bar * 16
        for st, dur, pitch, vel in items:
            band.add(inst, b + st, dur, pitch, vel)

    # ==================================================================
    # 1. RESTRAINED SIGNATURE TOUHOU PHRASES (ONLY 2 SPOTLIGHT MOMENTS!)
    #    Warmly echoing the Act 0 Prologue A-Major pentatonic theme
    # ==================================================================
    # Moment #1 — Bar 12 Beat 2 through Bar 14 Beat 3 (25.35s – 30.52s):
    # Five Artifacts Unite -> duck cleanly during 27.16–27.80s Gibberlink -> bloom across panorama!
    add_notes("flute", 12, [
        (4.0,  4.0, "E5",  72),
        (8.0,  2.0, "F#5", 70),
        (10.0, 2.0, "A5",  74),
        (12.0, 4.0, "B5",  76),
    ])
    # Bar 13: Settle gently on Beat 1 (step 0–1.6), COMPLETE SILENCE across steps 2–7 (Gibberlink!),
    # then soar warmly across the 27.93–30.48s visual panorama!
    add_notes("flute", 13, [
        (0.0,  1.6, "A5",  68),
        (8.0,  4.0, "F#5", 78),
        (12.0, 2.0, "A5",  76),
        (14.0, 2.0, "B5",  80),
    ])
    add_notes("flute", 14, [
        (0.0,  4.0, "C#6", 82),
        (4.0,  2.0, "B5",  76),
        (6.0,  2.0, "A5",  74),
        (8.0,  3.8, "G#5", 70),  # Releases cleanly right before f08_essence (30.52s)
    ])
    add_notes("violin", 12, [
        (4.0,  6.0, "C#5", 58),
        (10.0, 6.0, "E5",  62),
    ])
    add_notes("violin", 13, [
        (0.0,  1.6, "C#5", 54),
        (8.0,  6.0, "D5",  64),
        (14.0, 2.0, "F#5", 64),
    ])
    add_notes("violin", 14, [
        (0.0,  6.0, "G#5", 66),
        (6.0,  2.0, "E5",  60),
        (8.0,  3.8, "E5",  56),
    ])
    band.cc("flute",  12 * 16 + 4,  11, 78)  # Tucked under f07_combine narration
    band.cc("flute",  13 * 16 + 8,  11, 88)  # Open bloom during 27.93-30.48s visual hold
    band.cc("flute",  14 * 16 + 8,  11, 72)
    band.cc("flute",  14 * 16 + 11, 11, 46)
    band.cc("violin", 12 * 16 + 4,  11, 56)
    band.cc("violin", 13 * 16 + 8,  11, 66)
    band.cc("violin", 14 * 16 + 10, 11, 40)

    # Moment #2 — Bar 21 Beat 3 through Bar 23+tail (44.48s – 50.00s):
    # Hajimi Farewell & Full-Circle Reprise of the Act 0 《五十年造墙史》 A-Major Theme!
    add_notes("flute", 21, [
        (8.0,  4.0, "F#5", 70),  # Softly cradles "谢谢陪伴! 我是Hajimi"
        (12.0, 2.0, "E5",  66),
        (14.0, 2.0, "D5",  66),
    ])
    add_notes("flute", 22, [
        (0.0,  4.0, "E5",  72),  # "愿你的代码一路全绿，下期见!"
        (4.0,  2.0, "G#5", 72),
        (6.0,  2.0, "B5",  76),
        (8.0,  4.0, "A5",  80),  # 46.55s vocal ends -> full warm Touhou glow!
        (12.0, 2.0, "F#5", 76),
        (14.0, 2.0, "E5",  74),
    ])
    add_notes("flute", 23, [
        (0.0,  4.0, "E5",  76),
        (4.0,  2.0, "F#5", 74),
        (6.0, 12.5, "A5",  74),  # Ends softly at step 386.5 = 49.978s
    ])
    add_notes("violin", 21, [
        (8.0,  6.0, "D5",  56),
        (14.0, 2.0, "B4",  54),
    ])
    add_notes("violin", 22, [
        (0.0,  4.0, "B4",  58),
        (4.0,  4.0, "E5",  60),
        (8.0,  4.0, "C#5", 64),
        (12.0, 4.0, "D5",  62),
    ])
    add_notes("violin", 23, [
        (0.0,  6.0, "C#5", 62),
        (6.0, 12.5, "E5",  62),  # Warm 5th halo ending at 49.978s
    ])
    band.cc("flute",  21 * 16 + 8,  11, 76)  # Gentle under farewell narration
    band.cc("flute",  22 * 16 + 8,  11, 88)  # Radiant open bloom during 46.60-50.04s end card
    band.cc("flute",  23 * 16 + 10, 11, 66)
    band.cc("flute",  23 * 16 + 17, 11, 22)
    band.cc("violin", 21 * 16 + 8,  11, 54)
    band.cc("violin", 22 * 16 + 8,  11, 64)
    band.cc("violin", 23 * 16 + 10, 11, 46)
    band.cc("violin", 23 * 16 + 17, 11, 16)

    # ==================================================================
    # 2. STORYBOOK HARP GLIDES & SPARSE CELESTA ARTIFACT PUNCTUATION
    # ==================================================================
    # Bar 0: Return to 2026 starlight desk + "咔哒弹开!" (1.40-1.68s = steps 10.8-13.0)
    for i, p in enumerate(["G3", "D4", "A4", "B4"]):
        band.add("harp", i * 1.0, 4.5, p, 58 + i * 3)
    add_notes("celesta", 0, [
        (10.8, 1.4, "D6",  56),  # "咔" latch
        (11.8, 2.2, "A6",  62),  # "哒" lid springs open!
    ])
    for i, p in enumerate(["G4", "A4", "B4", "D5", "F#5", "A5"]):
        band.add("harp", 12.2 + i * 0.55, 3.6, p, 56 + i * 3)

    # Bar 2: Step 1 (Worktree) — 5 parallel AI clones take seats ("五个AI分身各占一桌" @ 5.17-5.85s = Bar 2 steps 8.0-13.3)
    for i, p in enumerate(["G5", "A5", "B5", "D6", "E6"]):
        band.add("celesta", 2 * 16 + 8.0 + i * 1.0, 2.2, p, 50 + i * 2)

    # Bar 4: Step 2 (Sandbox) — translucent protective dome settles ("防爆沙盒" @ 9.03-9.36s = Bar 4 steps 5.8-8.4)
    for i, p in enumerate(["A4", "C5", "E5", "G5", "E5", "C5"]):
        band.add("harp", 4 * 16 + 5.8 + i * 0.65, 3.4, p, 52 + (i if i < 3 else 5 - i) * 3)

    # Bar 6b -> Bar 7a: Step 3 (Lockfile) — exact "焊得死死的" (14.15-14.50s = Bar 6 step 13.4 to Bar 7 step 0.1)
    add_notes("celesta", 6, [(13.5, 2.2, "B5", 58), (15.0, 3.0, "E6", 60)])

    # Bar 8: Step 4 (USB-C / MCP) — crisp plug-in click ("USB-C，AI一插" @ 17.58-18.06s = Bar 8 steps 8.0-11.7)
    add_notes("celesta", 8, [(8.0, 1.6, "A5", 54), (9.5, 1.8, "D6", 58), (11.0, 2.6, "F#6", 62)])

    # Bar 10: Step 5 (CI Traffic-Light Arch) — 3 green lights ignite ("红绿灯考官" @ 21.62-22.02s = Bar 10 steps 7.2-10.3)
    add_notes("celesta", 10, [(7.2, 2.0, "B5", 54), (8.6, 2.0, "D6", 58), (10.0, 2.8, "F#6", 62)])

    # Bar 11b -> Bar 12 Beat 2: Rising stardust harp launch into 25.345s FIVE ARTIFACTS UNITE!
    for i, p in enumerate(["E4", "G#4", "B4", "D5", "E5", "G#5", "B5"]):
        band.add("harp", 11 * 16 + 12.5 + i * 0.9, 3.8, p, 58 + i * 3)
    # Radiant combine shimmer on Bar 12 Beat 2 (25.345s = step 196)
    add_notes("celesta", 12, [(4.0, 3.2, "A5", 62), (6.0, 3.2, "C#6", 60), (8.0, 3.6, "E6", 58)])

    # Bar 13: Two tiny cheeky celesta reply twinkles right AFTER the 27.16-27.77s Gibberlink pocket (~27.87s)!
    add_notes("celesta", 13, [(7.5, 2.0, "E6", 54), (9.5, 2.6, "A5", 50)])

    # Bar 15b: Delicate calligraphy glint right after "野心涨十倍，就画道新边界。" (32.58s = Bar 15 step 12.0)
    add_notes("celesta", 15, [(12.5, 2.4, "F#5", 48), (14.0, 2.4, "A5", 50), (15.5, 3.0, "B5", 48)])

    # Bar 18: Five tender era glints (1947, 1972, 1979, 2002, 2016) floating in starlight hold (37.55-39.20s)
    for i, p in enumerate(["A5", "B5", "C#6", "E6", "F#6"]):
        band.add("celesta", 18 * 16 + 2.5 + i * 2.2, 2.8, p, 46 + i * 2)

    # Bar 19 Beat 1: Gentle upward harp ribbon ushering f10_you ("今天一个人..." @ 39.85s = Bar 19 step 4)
    for i, p in enumerate(["E4", "G#4", "B4", "E5", "G#5"]):
        band.add("harp", 19 * 16 + 0.0 + i * 0.75, 3.4, p, 56 + i * 3)

    # Bar 21 Beat 1–2: Soft harp transition into Hajimi's farewell at Beat 3 (44.48s)
    for i, p in enumerate(["B3", "F#4", "A4", "C#5", "D5"]):
        band.add("harp", 21 * 16 + 3.0 + i * 0.95, 3.4, p, 54 + i * 2)

    # Bar 23 (47.59s – 50.04s): Grand Starlight Finale harp cascade & ALL GREEN ✓ celesta sign-off!
    fin0 = 23 * 16  # Step 368 = 47.586s
    for i, p in enumerate(["A3", "E4", "A4", "B4", "C#5", "E5", "G#5", "A5"]):
        band.add("harp", fin0 + i * 0.85, 6.5, p, 60 + i * 2)
    band.extend("celesta", [
        (fin0 + 8.0,  3.0, "C#6", 58),
        (fin0 + 10.0, 3.5, "E6",  54),
        (fin0 + 12.0, 7.0, "A6",  48),  # Ends cleanly at step 387.0 = 50.043s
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

        is_intro    = bar in (0, 1)
        is_step1    = bar in (2, 3)
        is_step2    = bar in (4, 5)
        is_step3    = bar in (6, 7)
        is_step4    = bar in (8, 9)
        is_step5    = bar in (10, 11)
        is_combine  = bar == 12
        is_gibber   = bar == 13
        is_panorama = bar == 14
        is_reflect  = 15 <= bar <= 18
        is_armor    = bar in (19, 20)
        is_fare_in  = bar in (21, 22)
        is_finale   = bar == 23

        # --------------------------------------------------------------
        # A. Warm Storybook Piano (Gentle 8th-note broken chords, mid-low register)
        # --------------------------------------------------------------
        if is_finale:
            # Bar 23 (47.59s -> 50.04s): Radiant Amaj9 roll + lingering warm velvet cushion
            for i, p in enumerate(["A2", "E3", "A3", "B3", "C#4", "E4"]):
                band.add("piano", b + i * 1.0, 14.0 - i * 0.5, p, 66 - i)
            for p in ("A2", "E3", "A3", "B3", "C#4", "E4"):
                band.add("piano", b + 8.0, 11.0, p, 58)  # Ends cleanly at step 387.0 = 50.043s
            band.cc("piano", b + 0.0,  11, 84)
            band.cc("piano", b + 11.0, 11, 60)
            band.cc("piano", b + 18.0, 11, 22)
        elif is_gibber:
            # Bar 13: Soft settle on Beat 1 (step 0) -> COMPLETELY CLEAR steps 2–7 (27.16–27.80s) for Gibberlink!
            # Resume lush broken-chord glow from Beat 3 (step 8 = 27.93s) across the Super Factory panorama!
            ch0 = chord_at(0)
            if ch0:
                band.add("piano", b + 0, 1.6, ch0[0], 62)
                band.add("piano", b + 0, 1.5, ch0[1][1], 56)
                band.add("piano", b + 0, 1.5, ch0[1][2], 52)
            for i in range(4, 8):
                s = i * 2
                ch = chord_at(s)
                if not ch:
                    continue
                r, notes = ch
                pat = [notes[0], notes[1], notes[2], notes[3]]
                band.add("piano", b + s, 1.9, pat[i - 4], 64 if i % 2 == 0 else 56)
                if s == 8:
                    band.add("piano", b + s, 4.0, r, 68)
        elif is_combine or bar == 19:
            # Beat 1: Gentle E7 pickup (steps 0, 2); Beat 2 (step 4): Radiant Amaj9 bloom & flowing cradle!
            ch_pre = chord_at(0)
            if ch_pre:
                band.add("piano", b + 0, 3.2, ch_pre[0], 64)
                band.add("piano", b + 0, 1.8, ch_pre[1][0], 58)
                band.add("piano", b + 2, 1.8, ch_pre[1][2], 54)
            ch_main = chord_at(4)
            if ch_main:
                r, notes = ch_main
                vel_hi = 66 if is_combine else 64
                band.add("piano", b + 4, 6.0, r, vel_hi + 2)
                band.add("piano", b + 12, 3.8, r, vel_hi - 2)
                pat = [notes[0], notes[1], notes[2], notes[3], notes[2], notes[1]]
                for idx, s in enumerate(range(4, 16, 2)):
                    band.add("piano", b + s, 1.9, pat[idx], vel_hi if idx % 2 == 0 else vel_hi - 8)
        elif is_reflect:
            # Bars 15–18 (31.03–39.31s): Tender, unhurried storybook narrative piano (spacious quarter/8th breath)
            for s0, sd, ch in segs:
                r, notes = ch
                band.add("piano", b + s0, min(sd - 0.3, 7.5), r, 60)
                band.add("piano", b + s0,     3.2, notes[0], 56)
                band.add("piano", b + s0 + 2, 2.4, notes[1], 50)
                band.add("piano", b + s0 + 4, 3.2, notes[2], 54)
                band.add("piano", b + s0 + 6, 1.9, notes[3], 48)
        else:
            # Cozy Touhou broken-chord cradle with gentle 5-step dynamic lift across Slots 1–5
            if is_intro:
                vel_hi = 56
            elif is_step1:
                vel_hi = 58
            elif is_step2:
                vel_hi = 60
            elif is_step3:
                vel_hi = 62
            elif is_step4:
                vel_hi = 64
            elif is_step5 or is_panorama or is_armor or is_fare_in:
                vel_hi = 65
            else:
                vel_hi = 60
            vel_lo = vel_hi - 10
            for i in range(8):
                s = i * 2
                ch = chord_at(s)
                if not ch:
                    continue
                r, notes = ch
                if is_step4:
                    # Sleek, agile USB-C / MCP starlight bus contour
                    pat = [notes[0], notes[2], notes[1], notes[3], notes[2], notes[3], notes[1], notes[2]]
                else:
                    pat = [notes[0], notes[1], notes[2], notes[3], notes[2], notes[1], notes[2], notes[3]]
                band.add("piano", b + s, 1.9, pat[i], vel_hi if i % 2 == 0 else vel_lo)
                if s in (0, 8) or (is_panorama and s == 12):
                    band.add("piano", b + s, 3.8, r, vel_hi + 2)

        # --------------------------------------------------------------
        # B. Gentle Harp Thread Plucks (Sparse harmonic shimmer on chord changes)
        # --------------------------------------------------------------
        if is_gibber:
            # Stay completely silent during Gibberlink steps 2–7; shimmer back on Beat 3!
            ch_post = chord_at(8)
            if ch_post:
                band.add("harp", b + 8,  3.4, ch_post[1][1], 58)
                band.add("harp", b + 10, 3.4, ch_post[1][3], 54)
        elif is_reflect:
            # Sincere, breathing harp ripples pairing with piano during f08 & f09
            for s0, _, ch in segs:
                _, notes = ch
                band.add("harp", b + s0,       4.0, notes[1], 54)
                band.add("harp", b + s0 + 2.0, 3.8, notes[2], 50)
                band.add("harp", b + s0 + 4.0, 3.8, notes[3], 52)
        elif is_step1 or is_step2 or is_step3 or is_step4 or is_step5 or is_combine or is_panorama or is_armor or is_fare_in:
            for s0, _, ch in segs:
                _, notes = ch
                vel_h = 58 if (is_step4 or is_step5 or is_combine or is_panorama or is_fare_in) else 54
                band.add("harp", b + s0,       3.2, notes[1], vel_h)
                band.add("harp", b + s0 + 2.0, 3.2, notes[3], vel_h - 4)

        # --------------------------------------------------------------
        # C. Velvet Symphonic Strings (Low-mid cushion strictly under C5, shaped via CC11)
        # --------------------------------------------------------------
        if is_step1:
            pass  # Step 1 stays ultra-crisp on piano + harp + bass + brushed drums; strings enter on Step 2!
        elif is_finale:
            # Bar 23 (47.59s -> 50.04s): Radiant warm Amaj9 starlight halo fading gently to silence
            for p in ("A3", "C#4", "E4", "B4"):
                band.add("strings", b, 19.0, p, 70)
            band.cc("strings", b + 0.0,  11, 74)
            band.cc("strings", b + 5.0,  11, 78)
            band.cc("strings", b + 12.0, 11, 48)
            band.cc("strings", b + 18.5, 11, 16)
        elif is_gibber:
            # Clear strings completely for Gibberlink (steps 0–7), bloom softly on Beat 3 panorama!
            ch_post = chord_at(8)
            if ch_post:
                band.cc("strings", b + 8, 11, 74)
                for n in (ch_post[1][0], ch_post[1][2]):
                    band.add("strings", b + 8, 7.6, n, 64)
        else:
            if is_intro:
                base_cc = 54
            elif is_step2:
                base_cc = 60
            elif is_step3:
                base_cc = 64
            elif is_step4:
                base_cc = 68
            elif is_step5:
                base_cc = 72
            elif is_combine or is_panorama or is_armor or is_fare_in:
                base_cc = 74
            elif is_reflect:
                base_cc = 58
            else:
                base_cc = 62
            band.cc("strings", b, 11, base_cc)
            if bar == 11:
                band.cc("strings", b + 8, 11, 78)  # Gentle pre-combine swell
            if bar == 14:
                band.cc("strings", b + 12, 11, 58)  # Soften right into f08_essence reflection
            if bar == 18:
                band.cc("strings", b + 8, 11, 68)   # Warm breath leading back into f10_you
            for s0, sd, ch in segs:
                tri = ch[1]
                # Step 5, Combine, Armor & Farewell get warm 3-note glow; earlier bars stay sparse 2-note
                voices = (tri[0], tri[1], tri[2]) if (is_step5 or is_combine or is_armor or is_fare_in) else (tri[0], tri[2])
                v_str = 62 if (is_step5 or is_combine or is_panorama or is_armor or is_fare_in) else 56
                for n in voices:
                    band.add("strings", b + s0, sd - 0.35, n, v_str)

        # --------------------------------------------------------------
        # D. Warm Grounded Electric Bass (Unhurried half/quarter heartbeat)
        # --------------------------------------------------------------
        if bar == 0:
            pass  # Let 2026 starlight desk float gently on piano + harp + whisper strings
        elif bar == 1:
            band.add("bass", b + 8, 6.5, "D2", 58)
        elif is_gibber:
            # Feather-soft sustained root anchor cradling the Gibberlink pocket, then resume on Beat 3
            band.add("bass", b + 0, 5.5, "F#2", 54)
            band.add("bass", b + 8, 5.0, "D2",  68)
            band.add("bass", b + 14, 1.8, "A2", 58)
        elif is_reflect:
            # Calm, sustained half-note bass roots during f08_essence & f09_giants reflection
            for s0, sd, ch in segs:
                r = ch[0] if ch[0] <= 46 else ch[0] - 12
                band.add("bass", b + s0, sd - 0.5, r, 60)
        elif is_finale:
            band.add("bass", b, 18.0, "A2", 74)
            band.cc("bass", b + 0.0,  11, 76)
            band.cc("bass", b + 12.5, 11, 42)
        else:
            for s0, sd, ch in segs:
                r = ch[0] if ch[0] <= 46 else ch[0] - 12
                vel = 72 if (is_step4 or is_step5 or is_combine or is_panorama or is_armor or is_fare_in) else 66
                if sd >= 12:
                    # Warm 3-beat anchor on Amaj9 blooms (Bar 12 & Bar 19)
                    band.extend("bass", [
                        (b + s0,      4.5, r,     vel),
                        (b + s0 + 6,  2.0, r + 7, vel - 10),
                        (b + s0 + 8,  3.5, r,     vel - 4),
                    ])
                elif sd >= 8:
                    band.extend("bass", [
                        (b + s0,     4.5, r,     vel),
                        (b + s0 + 6, 1.8, r + 7, vel - 10),
                    ])
                else:
                    band.add("bass", b + s0, sd - 0.35, r, vel)

        # --------------------------------------------------------------
        # E. Sparse Orchestral Timpani (Tasteful structural anchors only)
        # --------------------------------------------------------------
        if bar == 7:
            # Step 3 (Lockfile): Gentle low anchor cementing the welded foundation grid
            band.add("timpani", b + 0, 2.8, "C3", 62)
        elif bar == 11:
            # Step 5 (CI): Soft structural build into the A-Major combine
            band.extend("timpani", [(b + 0, 2.6, "G2", 62), (b + 12, 2.6, "E2", 68)])
        elif is_combine:
            # Exact 25.345s Five Artifacts Unite warm landing
            band.add("timpani", b + 4, 4.0, "A2", 74)
        elif bar == 19:
            # Exact 39.828s Solo Starlight Armor warm landing
            band.add("timpani", b + 4, 3.6, "A2", 68)
        elif is_finale:
            # Radiant storybook ALL GREEN ✓ closing bloom at 47.59s
            band.add("timpani", b + 0, 8.5, "A2", 70)

        # --------------------------------------------------------------
        # F. Light Chamber Percussion (Brushed/side-stick cozy bounce, CC11 = 64)
        # --------------------------------------------------------------
        if is_intro or is_reflect:
            pass  # Complete percussive serenity in opening desk & sincere reflection
        elif is_gibber:
            # Soft beat-1 touch -> COMPLETELY SILENT across steps 2–7 (27.16–27.80s Gibberlink!)
            # Resume warm chamber pulse on Beat 3 (step 8) for the Super Factory panorama
            band.extend("drums", [
                (b + 0,  0.4,  36, 58),
                (b + 0,  0.3,  42, 46),
                (b + 8,  0.5,  36, 68),
                (b + 8,  0.7,  51, 62),  # Gentle ride sparkle opening the panorama
                (b + 12, 0.35, 37, 64),
                (b + 10, 0.3,  42, 44),
                (b + 12, 0.3,  42, 52),
                (b + 14, 0.3,  42, 44),
            ])
        elif is_combine or bar == 19:
            # Beat 1 light pickup -> Beat 2 (step 4) warm ride shimmer & kick on exact vocal landing!
            k_vel = 72 if is_combine else 66
            band.extend("drums", [
                (b + 0,  0.3,  42, 46),
                (b + 2,  0.3,  42, 42),
                (b + 4,  0.5,  36, k_vel),
                (b + 4,  0.8,  51, 66 if is_combine else 60),
                (b + 8,  0.35, 37, 64),
                (b + 12, 0.4,  36, k_vel - 6),
                (b + 14, 0.3,  54, 46 if is_combine else 40),
            ])
            for h in (4, 6, 8, 10, 12, 14):
                band.add("drums", b + h, 0.3, 42, 52 if h % 4 == 0 else 42)
        elif is_panorama:
            # Bar 14 Beats 1–3 glow -> drop out cleanly at Beat 4 (30.52s) as f08_essence turns reflective!
            band.extend("drums", [
                (b + 0,  0.4,  36, 68),
                (b + 4,  0.35, 37, 64),
                (b + 6,  0.35, 36, 54),
                (b + 8,  0.4,  36, 62),
                (b + 0,  0.3,  42, 52), (b + 2, 0.3, 42, 42),
                (b + 4,  0.3,  42, 50), (b + 6, 0.3, 42, 42),
                (b + 8,  0.3,  42, 48), (b + 10, 0.3, 42, 38),
            ])
        elif is_finale:
            # Single soft kick + warm ride cymbal shimmer at 47.59s, then open starlight sky!
            band.extend("drums", [
                (b + 0, 0.6, 36, 66),
                (b + 0, 0.8, 51, 62),
            ])
        else:
            # Cozy chamber groove scaling gently with the 5-step artifact ascent
            k_vel = 68 if (is_step4 or is_step5 or is_armor or is_fare_in) else (64 if (is_step2 or is_step3) else 60)
            s_vel = 64 if (is_step4 or is_step5 or is_armor or is_fare_in) else 58
            band.extend("drums", [
                (b + 0,  0.4,  36, k_vel),
                (b + 4,  0.35, 37, s_vel),
                (b + 8,  0.4,  36, k_vel - 6),
                (b + 12, 0.35, 37, s_vel + 2),
            ])
            if is_step4 or is_step5 or is_armor or is_fare_in:
                band.add("drums", b + 6, 0.35, 36, k_vel - 14)  # Gentle buoyant bounce
            for h in range(0, 16, 2):
                band.add("drums", b + h, 0.3, 42, 52 if h % 4 == 0 else 42)
                if (is_step5 or bar == 22) and h % 4 == 2:
                    band.add("drums", b + h, 0.3, 54, 42)       # Feather-light tambourine starlight
            if bar in (8, 21):
                # Subtle warm ride shimmer marking D-Major modulation (Slot 4) & Farewell entry
                st_ride = 8 if bar == 21 else 0
                band.add("drums", b + st_ride, 0.8, 51, 60)

    dur = band.save(out_mid)
    print(f"[compose] saved Act 6 finale Touhou chamber score: {out_mid} ({dur:.3f}s @ {BPM:.0f} BPM)")
    return dur


if __name__ == "__main__":
    out = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).resolve().parents[2] / "out" / "act6_finale" / "music.mid"
    )
    compose(out)
