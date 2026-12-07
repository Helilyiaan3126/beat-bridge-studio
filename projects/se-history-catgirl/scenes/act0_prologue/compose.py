#!/usr/bin/env python3
"""
Original Touhou-style light chamber overture / storybook BGM
for Act 0 Prologue of "50 Years of Building Walls":
  《一只贴在日记本里的飞蛾，和五个发光的分身》

Composer Notes:
  - Tempo: 112.5 BPM (1 bar = 2.1333s, 1 beat = 0.5333s, 1 sixteenth = 0.1333s)
  - Total Duration: ~43.20s (aligned to cues.json 42.862s across Bars 0–19 + gentle 4-step bloom tail)
  - Instrumentation ("Velvet Light Chamber", strictly tucked beneath eve_catgirl narration):
      Piano + Harp + Celesta + Soft Strings + Warm Bass + Light Chamber Percussion + Sparse Timpani.
      Airy Flute & Warm Mid-Register Violin enter ONLY twice (the 29.87s armor twist shimmer and
      the 38.40s 《五十年造墙史》 main title theme).
      ZUNpet, synth brass, harpsichord, and electric guitar remain strictly tacet.
  - Harmonic & Dramatic Arc (fresh original key world: Em / G -> +2 semitone Touhou Dawn to F#m / A):
      Bars 0–1   (0.00–4.27s)  : 1947 sepia relay room (Em9 -> Cmaj7 -> D7sus4) & time-portal harp sweep
      Bars 2–3   (4.27–8.53s)  : 2026 Tokyo starlight desk (Gmaj9 -> Dadd9/F# -> Cmaj7 -> G/B) + 5 AI clone pings
      Bars 4–5   (8.53–12.80s) : 10 glowing hands coding (Am9 -> D7sus4) + 9.73–10.53s Gibberlink crystal pocket
      Bars 6–7   (12.80–17.07s): "Magic" myth (Cmaj9#11 Lydian sparkle -> Bm7) & gentle wry brush-away (Am9 -> B7)
      Bars 8–9   (17.07–21.33s): 50-year ledger & amber boomerang arc (Em9 -> Cmaj7 -> Am9 -> Dadd9 -> B7)
      Bar 10     (21.33–23.20s): Deadpan old-programmer pitfalls (detached Em7 -> Am7 -> F#m7b5 -> B7 -> DEAD STOP)
      Bar 11     (23.47–25.60s): 2.45s comedic deadpan hold — ensemble drop-out + dry pit-trip & anvil "tink!"
      Bars 12–13 (25.60–29.87s): Giant enterprise blueprints (Cmaj7 -> G/B -> Am9 -> E7sus4 -> E7 pivot)
      Bars 14–15 (29.87–34.13s): +2 semitone Touhou Dawn to A Major! 5 armor beams snap on + brief Flute/Violin shimmer
      Bars 16–17 (34.13–38.40s): 5-slot transparent toolbox (0 / 5) with 5 crystal slot blinks -> title pickup
      Bars 18–20 (38.40–43.20s): 《五十年造墙史》 title reveal (Dmaj9 -> Eadd9 -> radiant Amaj9) + Flute main motif
"""
from __future__ import annotations

import sys
from pathlib import Path

# Allow standalone execution even if PYTHONPATH is omitted
_REPO_ROOT = Path(__file__).resolve().parents[4]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from tools.touhou_kit import TouhouBand, midi_note as N

BPM = 112.5


def _chord(root: str, tones: list[str]) -> tuple[int, list[int]]:
    return (N(root), [N(t) for t in tones])


def compose(out_mid: Path) -> float:
    band = TouhouBand(bpm=BPM)

    # ------------------------------------------------------------------
    # Global Chamber-Balance Expression (CC11)
    # Keep the entire ensemble velvety, transparent, and comfortably beneath speech.
    # ------------------------------------------------------------------
    band.cc("piano",   0, 11, 84)
    band.cc("harp",    0, 11, 80)
    band.cc("celesta", 0, 11, 76)
    band.cc("strings", 0, 11, 64)
    band.cc("bass",    0, 11, 76)
    band.cc("drums",   0, 11, 64)
    band.cc("timpani", 0, 11, 68)
    band.cc("flute",   0, 11, 84)
    band.cc("violin",  0, 11, 58)

    # ------------------------------------------------------------------
    # Harmonic Palette (Warm mid-low voicings, zero upper-register clutter)
    # ------------------------------------------------------------------
    # Key I: E minor / G Major (1947 Sepia -> 2026 Tokyo Starlight -> Blueprint Giants)
    Em9        = _chord("E2",  ["B3", "E4", "F#4", "G4"])
    Cmaj7      = _chord("C3",  ["G3", "B3", "C4", "E4"])
    D7sus4     = _chord("D3",  ["A3", "C4", "D4", "G4"])
    Gmaj9      = _chord("G2",  ["A3", "B3", "D4", "F#4"])
    Dadd9_Fsh  = _chord("F#2", ["A3", "D4", "E4", "F#4"])
    G_B        = _chord("B2",  ["G3", "B3", "D4", "G4"])
    Am9        = _chord("A2",  ["G3", "B3", "C4", "E4"])
    D6         = _chord("D3",  ["A3", "B3", "D4", "F#4"])
    Cmaj9_sh11 = _chord("C3",  ["G3", "B3", "D4", "F#4"])
    Bm7        = _chord("B2",  ["F#3", "A3", "B3", "D4"])
    B7sus4     = _chord("B2",  ["F#3", "A3", "B3", "E4"])
    B7         = _chord("B2",  ["F#3", "A3", "B3", "D#4"])
    Dadd9      = _chord("D3",  ["A3", "D4", "E4", "F#4"])
    Em7        = _chord("E2",  ["G3", "B3", "D4", "E4"])
    Am7        = _chord("A2",  ["G3", "A3", "C4", "E4"])
    Fshm7b5    = _chord("F#2", ["A3", "C4", "E4", "F#4"])
    E7sus4     = _chord("E2",  ["A3", "B3", "D4", "E4"])
    E7         = _chord("E2",  ["G#3", "B3", "D4", "E4"])

    # Key II: +2 Semitone Touhou Dawn — A Major / F# minor (Bars 14–20)
    Amaj9      = _chord("A2",  ["A3", "B3", "C#4", "E4"])
    Eadd9_Gsh  = _chord("G#2", ["B3", "E4", "F#4", "G#4"])
    Fshm9      = _chord("F#2", ["A3", "C#4", "E4", "G#4"])
    Dmaj9      = _chord("D3",  ["A3", "C#4", "E4", "F#4"])
    Bm9        = _chord("B2",  ["A3", "C#4", "D4", "F#4"])
    Cshm7      = _chord("C#3", ["G#3", "B3", "C#4", "E4"])
    Eadd9      = _chord("E2",  ["B3", "E4", "F#4", "G#4"])

    # 20 Bars @ 112.5 BPM (Bars 0–19 = 0.00s–42.67s, plus gentle 4-step bloom to 43.20s)
    bars: list[list[tuple[int, int, tuple[int, list[int]]]]] = [
        # --- Section 1: 1947 Sepia Relay Room & Time Portal (0.00s - 4.27s) ---
        [(0, 16, Em9)],                                            # Bar 0:  p01_1947 (0.00-2.09s) moth taped in logbook
        [(0, 8, Cmaj7), (8, 8, D7sus4)],                           # Bar 1:  1947 hold -> 3.73s harp portal sweep into 2026

        # --- Section 2: 2026 Tokyo Starlight Desk & 5 Clones (4.27s - 8.53s) ---
        [(0, 8, Gmaj9), (8, 8, Dadd9_Fsh)],                        # Bar 2:  p02_2026 (4.04-5.90s) 5 AI clones light up!
        [(0, 8, Cmaj7), (8, 8, G_B)],                              # Bar 3:  clones & coffee hold -> Beat 4 p03 pickup

        # --- Section 3: 10 Glowing Hands + Gibberlink Pocket (8.53s - 12.80s) ---
        [(0, 8, Am9), (8, 8, D7sus4)],                             # Bar 4:  p03_chatter + steps 9-15 GIBBERLINK POCKET!
        [(0, 8, Em9), (8, 8, D6)],                                 # Bar 5:  post-Gibberlink chuckle & cozy hold

        # --- Section 4: Dispelling the "Magic" Myth (12.80s - 17.07s) ---
        [(0, 8, Cmaj9_sh11), (8, 8, Bm7)],                         # Bar 6:  p04_myth (12.71-14.67s) magic hat shimmer
        [(0, 8, Am9), (8, 4, B7sus4), (12, 4, B7)],                # Bar 7:  brush away illusion -> Beat 4 p05 pickup

        # --- Section 5: 50-Year Ledger & Amber Boomerang (17.07s - 21.33s) ---
        [(0, 8, Em9), (8, 8, Cmaj7)],                              # Bar 8:  p05_boomerang (16.57-18.61s) ledger flips open
        [(0, 8, Am9), (8, 4, Dadd9), (12, 4, B7)],                 # Bar 9:  1947->2026 boomerang arc -> Beat 4 p06 pickup

        # --- Section 6: Deadpan Pitfalls & 2.45s Comedic Drop-Out (21.33s - 25.60s) ---
        [(0, 6, Em7), (6, 4, Am7), (10, 2, Fshm7b5), (12, 2, B7)], # Bar 10: p06_pain -> DEAD STOP at step 14 (23.20s)!
        [],                                                        # Bar 11: 23.32-25.77s COMEDIC DROP-OUT & gag chimes!

        # --- Section 7: Giant Enterprise Blueprints (25.60s - 29.87s) ---
        [(0, 8, Cmaj7), (8, 8, G_B)],                              # Bar 12: p07_giants (25.77-27.77s) wide server hall
        [(0, 8, Am9), (8, 4, E7sus4), (12, 4, E7)],                # Bar 13: blueprint hold -> E7 pivot to A Major Dawn!

        # --- Section 8: +2 Semitone Twist — Solo Starlight Armor (29.87s - 34.13s) ---
        [(0, 8, Amaj9), (8, 8, Eadd9_Gsh)],                        # Bar 14: p08_twist (29.82-31.50s) 5 beams snap on!
        [(0, 8, Fshm9), (8, 8, Dmaj9)],                            # Bar 15: starlight armor admiration hold

        # --- Section 9: 5-Slot Transparent Toolbox 0 / 5 (34.13s - 38.40s) ---
        [(0, 8, Bm9), (8, 8, E7sus4)],                             # Bar 16: p09_toolbox (34.00-36.18s)
        [(0, 8, Cshm7), (8, 4, Fshm9), (12, 4, E7sus4)],           # Bar 17: 5 dashed slots blink -> title harp pickup

        # --- Section 10: Main Title 《五十年造墙史》 Overture Sign-Off (38.40s - 43.20s) ---
        [(0, 8, Dmaj9), (8, 8, Eadd9)],                            # Bar 18: p10_launch (38.43-40.21s) Flute motif enters!
        [(0, 16, Amaj9)],                                          # Bar 19 (+4-step tail): 40.53-43.20s radiant Amaj9 bloom
    ]

    def add_notes(inst: str, bar: int, items: list[tuple[float, float, str, int]]) -> None:
        b = bar * 16
        for st, dur, pitch, vel in items:
            band.add(inst, b + st, dur, pitch, vel)

    # ==================================================================
    # 1. RESTRAINED SIGNATURE TOUHOU PHRASES (ONLY 2 SPOTLIGHT MOMENTS!)
    # ==================================================================
    # Moment #1 — Bars 14–15a (29.87s – 32.80s): Solo Starlight Armor Twist
    # Brief, glowing Touhou pentatonic shimmer tucked gently beneath p08_twist.
    add_notes("flute", 14, [
        (0,  4.0, "E5",  72),
        (4,  2.0, "F#5", 68),
        (6,  2.0, "A5",  74),
        (8,  4.0, "B5",  76),
        (12, 2.0, "A5",  70),
        (14, 2.0, "F#5", 68),
    ])
    add_notes("flute", 15, [
        (0,  6.0, "E5",  70),
    ])
    add_notes("violin", 14, [
        (0,  8.0, "C#5", 58),
        (8,  4.0, "E5",  60),
        (12, 4.0, "D5",  56),
    ])
    add_notes("violin", 15, [
        (0,  6.0, "C#5", 54),
    ])
    band.cc("flute",  14 * 16,      11, 78)
    band.cc("flute",  15 * 16 + 3,  11, 66)
    band.cc("flute",  15 * 16 + 6,  11, 44)
    band.cc("violin", 14 * 16,      11, 56)
    band.cc("violin", 15 * 16 + 5,  11, 36)

    # Moment #2 — Bars 18–20a (38.40s – 43.13s): 《五十年造墙史》 Main Title Motif
    # First gentle statement of the series theme: airy Flute shadowed by warm Violin,
    # breathing out unhurriedly over the radiant Amaj9 title card.
    add_notes("flute", 18, [
        (0,  4.0, "F#5", 72),
        (4,  2.0, "E5",  68),
        (6,  2.0, "D5",  66),
        (8,  4.0, "E5",  74),
        (12, 2.0, "G#5", 72),
        (14, 2.0, "B5",  76),
    ])
    add_notes("flute", 19, [
        (0,  4.0, "A5",  80),
        (4,  2.0, "E5",  72),
        (6,  2.0, "F#5", 74),
        (8, 11.5, "A5",  76),  # Ends cleanly at step 323.5 = 43.13s
    ])
    add_notes("violin", 18, [
        (0,  6.0, "D5",  58),
        (6,  2.0, "B4",  54),
        (8,  4.0, "B4",  58),
        (12, 4.0, "E5",  60),
    ])
    add_notes("violin", 19, [
        (0,  6.0, "E5",  64),
        (6,  2.0, "C#5", 60),
        (8, 11.5, "E5",  64),  # Ends cleanly at step 323.5 = 43.13s
    ])
    band.cc("flute",  18 * 16,       11, 80)
    band.cc("flute",  19 * 16,       11, 88)
    band.cc("flute",  19 * 16 + 13,  11, 66)
    band.cc("flute",  19 * 16 + 19,  11, 24)
    band.cc("violin", 18 * 16,       11, 58)
    band.cc("violin", 19 * 16,       11, 64)
    band.cc("violin", 19 * 16 + 13,  11, 46)
    band.cc("violin", 19 * 16 + 19,  11, 18)

    # ==================================================================
    # 2. STORYBOOK HARP GLIDES & SPARSE CELESTA PUNCTUATION
    # ==================================================================
    # Bar 0: Soft sepia curtain-rise harp welcome (1947 logbook opens)
    for i, p in enumerate(["E3", "B3", "F#4", "G4"]):
        band.add("harp", i * 1.1, 4.5, p, 58 + i * 3)

    # Bar 1: Tiny mint-cyan relay LED blinks (2.80s & 3.20s) + Time Portal harp sweep (3.73s–4.20s)
    add_notes("celesta", 1, [(5.0, 2.2, "B5", 48), (8.0, 2.4, "F#6", 44)])
    for i, p in enumerate(["D4", "E4", "G4", "A4", "B4", "D5", "F#5"]):
        band.add("harp", 1 * 16 + 12.0 + i * 0.55, 3.0, p, 56 + i * 3)

    # Bar 2: 5 AI clones light up ("亮起五个AI分身！" @ 5.16–5.66s = Bar 2 steps 6.7–10.4)
    for i, p in enumerate(["G5", "A5", "B5", "D6", "G6"]):
        band.add("celesta", 2 * 16 + 7.0 + i * 0.9, 2.4, p, 52 + i * 2)

    # Bar 4b -> Bar 5a: Two tiny cheeky celesta reply chimes right after Gibberlink (10.50s = Bar 4 step 14.8)
    band.extend("celesta", [
        (4 * 16 + 15.5, 2.0, "E6", 52),
        (5 * 16 + 1.5,  2.4, "B5", 48),
    ])

    # Bar 6: Soft "magic hat" stardust shimmer ("出来的魔法" @ 14.06–14.43s = Bar 6 steps 9.5–12.2)
    add_notes("celesta", 6, [(9.5, 2.2, "F#6", 52), (11.0, 2.2, "D6", 50), (12.5, 2.6, "B5", 46)])

    # Bar 7: Gentle wry descending brush-away dispelling the "magic" illusion (15.33–15.87s)
    add_notes("celesta", 7, [(3.0, 2.0, "E6", 48), (5.0, 2.0, "C6", 44), (7.0, 2.4, "A5", 40)])

    # Bar 8b: Amber-gold boomerang sweep ("回旋镖——" @ 18.17–18.61s = Bar 8 steps 8.3–11.6)
    for i, p in enumerate(["C4", "E4", "G4", "B4", "D5", "E5"]):
        band.add("harp", 8 * 16 + 8.5 + i * 0.75, 3.2, p, 56 + i * 2)

    # Bar 9: 5 historical era starlight breadcrumbs along the boomerang (19.20–20.40s)
    for i, p in enumerate(["E5", "G5", "A5", "B5", "D6"]):
        band.add("celesta", 9 * 16 + i * 2.2, 2.0, p, 46 + i * 2)

    # Bar 11 (23.47s – 25.60s): COMEDIC DROP-OUT — two dry miniature anvil "tink!" glints after pitfall
    add_notes("celesta", 11, [(9.0, 2.0, "B5", 54), (12.0, 2.4, "E6", 50)])

    # Bar 13b: Rising harp pivot (29.33s–29.73s) launching the +2 semitone A Major twist!
    for i, p in enumerate(["E4", "G#4", "B4", "D5", "E5"]):
        band.add("harp", 13 * 16 + 12.0 + i * 0.75, 3.0, p, 56 + i * 3)

    # Bar 14: 5 miniature starlight beams snapping onto the creator ("全扣在了..." @ 30.45–31.26s = steps 4.4–10.5)
    for i, p in enumerate(["A5", "B5", "C#6", "E6", "A6"]):
        band.add("celesta", 14 * 16 + 5.0 + i * 1.0, 2.2, p, 52 + i * 2)

    # Bar 17: 5 dashed slots blinking in the 0 / 5 transparent toolbox (36.40–37.47s) + title harp glide
    for i, p in enumerate(["A5", "B5", "C#6", "E6", "F#6"]):
        band.add("celesta", 17 * 16 + 1.0 + i * 2.0, 2.0, p, 48 + i * 2)
    for i, p in enumerate(["A3", "C#4", "E4", "F#4", "A4", "B4"]):
        band.add("harp", 17 * 16 + 12.0 + i * 0.65, 3.2, p, 56 + i * 3)

    # Bar 19 (40.53s – 43.20s): Radiant Amaj9 Title Card harp cascade + serene stardust sign-off!
    t0 = 19 * 16  # Step 304 = 40.533s
    for i, p in enumerate(["A3", "E4", "A4", "B4", "C#5", "E5", "G#5", "A5"]):
        band.add("harp", t0 + i * 0.85, 6.0, p, 60 + i * 2)
    band.extend("celesta", [
        (t0 + 8.0,  3.2, "C#6", 58),
        (t0 + 10.0, 3.5, "E6",  56),
        (t0 + 12.0, 8.0, "A6",  52),  # Ends cleanly at step 324 = 43.200s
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
        is_star     = bar in (2, 3)
        is_gibber   = bar == 4
        is_post_gib = bar == 5
        is_myth     = bar in (6, 7)
        is_ledger   = bar in (8, 9)
        is_deadpan  = bar == 10
        is_gag_void = bar == 11
        is_giants   = bar in (12, 13)
        is_twist    = bar in (14, 15)
        is_toolbox  = bar in (16, 17)
        is_title_in = bar == 18
        is_finale   = bar == 19

        # --------------------------------------------------------------
        # A. Warm Storybook Piano (Gentle 8th-note broken chords, mid-low register)
        # --------------------------------------------------------------
        if is_gag_void:
            pass  # Complete breathing silence during the 2.45s comedic hold
        elif is_finale:
            # Bar 19 (40.53s -> 43.20s): Radiant Amaj9 roll + lingering warm velvet cushion
            for i, p in enumerate(["A2", "E3", "A3", "B3", "C#4", "E4"]):
                band.add("piano", b + i * 1.0, 14.0 - i * 0.5, p, 66 - i)
            for p in ("A2", "E3", "A3", "B3", "C#4", "E4"):
                band.add("piano", b + 8.0, 12.0, p, 60)  # Ends cleanly at step 324 = 43.200s
            band.cc("piano", b + 0.0,  11, 84)
            band.cc("piano", b + 13.0, 11, 62)
            band.cc("piano", b + 19.5, 11, 24)
        elif is_deadpan:
            # Cheeky, dry detached chamber bounce; stops DEAD at step 14 (23.20s)!
            for s in range(0, 14, 2):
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
        elif is_gibber:
            # Bar 4: Nimble coding 8ths on beats 1-2 -> COMPLETELY CLEAR steps 9-15 (9.73-10.53s) for Gibberlink!
            for i in range(4):
                s = i * 2
                ch = chord_at(s)
                if not ch:
                    continue
                r, notes = ch
                pat = [notes[0], notes[2], notes[1], notes[3]]
                band.add("piano", b + s, 1.5, pat[i], 60 if i % 2 == 0 else 52)
                if s == 0:
                    band.add("piano", b + s, 3.6, r, 62)
            # One soft chord touch right on Beat 3 (9.60s) fading immediately before 9.89s Gibberlink
            ch = chord_at(8)
            if ch:
                band.add("piano", b + 8, 1.2, ch[0], 56)
                band.add("piano", b + 8, 1.2, ch[1][1], 50)
        elif is_giants:
            # Spacious, grounded industrial blueprint voicings (quarter/half breath, unhurried)
            for s0, sd, ch in segs:
                r, notes = ch
                band.add("piano", b + s0, min(sd - 0.3, 7.6), r, 66)
                for off in range(0, sd, 4):
                    idx = (off // 4) % 2
                    band.add("piano", b + s0 + off, 3.2, notes[idx], 58)
                    band.add("piano", b + s0 + off + 2, 1.8, notes[idx + 2], 52)
        else:
            # Cozy Touhou broken-chord cradle (Intro, Starlight, Post-Gibberlink, Myth, Ledger, Twist, Toolbox, Title)
            vel_hi = 64 if (is_twist or is_title_in) else (60 if (is_star or is_ledger or is_toolbox) else 56)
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
                    band.add("piano", b + s, 3.8, r, vel_hi + 2)

        # --------------------------------------------------------------
        # B. Gentle Harp Thread Plucks (Sparse harmonic shimmer on chord changes)
        # --------------------------------------------------------------
        if is_star or is_post_gib or is_myth or is_ledger or is_twist or is_toolbox or is_title_in:
            for s0, _, ch in segs:
                _, notes = ch
                band.add("harp", b + s0,       3.2, notes[1], 54)
                band.add("harp", b + s0 + 2.0, 3.2, notes[3], 50)

        # --------------------------------------------------------------
        # C. Velvet Symphonic Strings (Low-mid cushion strictly under C5, shaped via CC11)
        # --------------------------------------------------------------
        if is_deadpan or is_gag_void or is_gibber:
            pass  # Step out cleanly for Gibberlink clarity & comedic air
        elif is_finale:
            # Bar 19 (40.53s -> 43.20s): Radiant warm Amaj9 strings halo
            for p in ("A3", "C#4", "E4", "B4"):
                band.add("strings", b, 20.0, p, 70)
            band.cc("strings", b + 0.0,  11, 74)
            band.cc("strings", b + 6.0,  11, 80)
            band.cc("strings", b + 13.5, 11, 52)
            band.cc("strings", b + 19.5, 11, 18)
        elif is_intro or is_star or is_myth or is_ledger or is_giants or is_twist or is_title_in:
            base_cc = (
                74 if (is_twist or is_title_in)
                else (70 if (is_giants or is_ledger) else (56 if is_intro else 62))
            )
            band.cc("strings", b, 11, base_cc)
            if bar == 13:
                band.cc("strings", b + 8, 11, 74)  # Gentle swell into the +2 semitone twist
            for s0, sd, ch in segs:
                tri = ch[1]
                for n in (tri[0], tri[2]):
                    band.add("strings", b + s0, sd - 0.35, n, 62 if (is_twist or is_title_in) else 56)

        # --------------------------------------------------------------
        # D. Warm Grounded Electric Bass (Unhurried half/quarter heartbeat)
        # --------------------------------------------------------------
        if bar == 0:
            pass  # Let 1947 opening float softly on piano + harp + whisper strings
        elif bar == 1:
            band.add("bass", b + 8, 6.5, "D2", 58)
        elif is_gibber:
            # Gentle anchor on beat 1, then feather-soft sustained root holding the Gibberlink pocket
            band.add("bass", b + 0, 5.5, "A2", 62)
            band.add("bass", b + 8, 5.5, "D2", 54)
        elif is_deadpan:
            # Dry detached bass stops cleanly right on Beat 4 ("法器。") at step 12 -> silent by 23.20s!
            band.extend("bass", [
                (b + 0,  3.2, "E2",  64),
                (b + 6,  2.6, "A2",  62),
                (b + 10, 1.6, "F#2", 62),
                (b + 12, 1.8, "B2",  66),
            ])
        elif is_gag_void:
            # Bar 11 (23.47–25.60s): Sly cartoon pitfall stumble in the comedic silence!
            band.extend("bass", [
                (b + 2, 2.0, "B2", 52),
                (b + 5, 2.0, "A2", 48),
                (b + 7, 2.0, "E2", 46),
            ])
        elif is_finale:
            band.add("bass", b, 18.0, "A2", 76)  # Warm Amaj9 closing anchor
            band.cc("bass", b + 0.0,  11, 76)
            band.cc("bass", b + 14.0, 11, 42)
        else:
            for s0, sd, ch in segs:
                r = ch[0] if ch[0] <= 45 else ch[0] - 12
                vel = 72 if (is_twist or is_giants or is_title_in) else 64
                if sd >= 8:
                    band.extend("bass", [
                        (b + s0,     4.5, r,     vel),
                        (b + s0 + 6, 1.8, r + 7, vel - 10),
                    ])
                else:
                    band.add("bass", b + s0, sd - 0.35, r, vel)

        # --------------------------------------------------------------
        # E. Sparse Orchestral Timpani (Tasteful comedic & noble weight only)
        # --------------------------------------------------------------
        if is_gag_void:
            # Soft cartoon pitfall thump matching bass stumble
            band.extend("timpani", [(b + 2, 1.8, "B2", 48), (b + 7, 2.0, "E2", 52)])
        elif bar == 12:
            # Dignified wide-shot weight for 100-person enterprise blueprints
            band.extend("timpani", [(b + 0, 2.8, "C3", 66), (b + 8, 2.8, "G2", 62)])
        elif is_finale:
            # Warm storybook closing bloom right on Bar 19 (40.53s)
            band.add("timpani", b, 9.0, "A2", 70)

        # --------------------------------------------------------------
        # F. Light Chamber Percussion (Brushed/side-stick cozy bounce, CC11 = 64)
        # --------------------------------------------------------------
        if is_intro or is_gag_void:
            pass
        elif is_gibber:
            # Crisp beats 1-2 typing pulse -> single soft step-8 touch -> SILENT across 9.73–10.53s!
            band.extend("drums", [
                (b + 0, 0.4, 36, 62), (b + 4, 0.35, 37, 58), (b + 8, 0.35, 36, 54),
                (b + 0, 0.3, 42, 50), (b + 2, 0.3, 42, 40), (b + 4, 0.3, 42, 50),
                (b + 6, 0.3, 42, 42), (b + 8, 0.3, 42, 44),
            ])
        elif is_deadpan:
            # Dry detached punctuation on beats 1-3.5 -> DEAD STOP before step 14 (23.20s)!
            band.extend("drums", [
                (b + 0,  0.4,  36, 64),
                (b + 4,  0.35, 37, 62),
                (b + 8,  0.4,  36, 62),
                (b + 12, 0.35, 37, 66),
                (b + 0,  0.3,  42, 50), (b + 2, 0.3, 42, 40), (b + 4, 0.3, 42, 48),
                (b + 6,  0.3,  42, 40), (b + 8, 0.3, 42, 50), (b + 12, 0.3, 42, 54),
            ])
        elif is_finale:
            # Single soft kick + warm ride cymbal shimmer at 40.53s, then open starlight sky!
            band.extend("drums", [
                (b + 0, 0.6, 36, 68),
                (b + 0, 0.8, 51, 64),
            ])
        else:
            # Cozy chamber groove: soft kick (1, 3), warm side-stick (2, 4), whisper 8th hi-hat
            k_vel = 70 if (is_twist or is_title_in) else (64 if is_giants else 62)
            s_vel = 68 if (is_twist or is_title_in) else 60
            band.extend("drums", [
                (b + 0,  0.4,  36, k_vel),
                (b + 4,  0.35, 37, s_vel),
                (b + 8,  0.4,  36, k_vel - 6),
                (b + 12, 0.35, 37, s_vel + 2),
            ])
            if is_star or is_twist or is_title_in:
                band.add("drums", b + 6, 0.35, 36, k_vel - 14)  # Gentle syncopated bounce
            for h in range(0, 16, 2):
                band.add("drums", b + h, 0.3, 42, 52 if h % 4 == 0 else 42)
                if is_twist and h % 4 == 2:
                    band.add("drums", b + h, 0.3, 54, 44)  # Feather-light tambourine sparkle on A Major twist
            if bar in (2, 14):
                # Subtle warm ride touch marking 2026 Time Portal & A Major Twist
                band.add("drums", b + 0, 0.8, 51, 64)

    dur = band.save(out_mid)
    print(f"[compose] saved Act 0 prologue Touhou chamber score: {out_mid} ({dur:.3f}s @ {BPM:.1f} BPM)")
    return dur


if __name__ == "__main__":
    out = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).resolve().parents[2] / "out" / "act0_prologue" / "music.mid"
    )
    compose(out)
