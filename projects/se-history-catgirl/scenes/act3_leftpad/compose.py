#!/usr/bin/env python3
"""
Original Touhou-style chamber interlude / storybook BGM (v3 — 65.7s Relaxed Expansion)
for Act 3 of "50 Years of Building Walls":
  《删了 11 行代码，半个互联网瘫痪》 (The 2016 left-pad Collapse & Lockfile Reversal)

Composer Notes (v3 — Unhurried Breathing Expansion of v2 Velvet Cushion):
  - Tempo: 116 BPM (1 bar = 2.0690s, 1 beat = 0.5172s, 1 sixteenth = 0.1293s)
  - Total Duration: ~65.75s (aligned to v3 cues.json 65.717s across 32 bars: Bars 0–31)
  - Philosophy: Preserve 100% of v2's transparent, unhurried Touhou dialogue / interlude
    aesthetic (Piano + Harp + Celesta + Soft Strings + Warm Bass + Light Chamber Percussion;
    ZUNpet, synth brass, harpsichord, and electric guitar remain strictly tacet).
  - Restrained Signature Melodies: Airy Flute (shadowed gently by warm mid-register Violin)
    enters ONLY twice — once for the Lockfile Dawn modulation (47.59s) and once for the
    radiant Dmaj9 Toolbox Sign-Off (63.10s).
  - Harmonic & Dramatic Arc (aligned to 15-card v3 cues.json):
      Bars 0–2   (0.00–6.21s)   : Gentle storybook Cm9 opening -> l01–l02 hook & reading holds
      Bars 3–6   (6.21–14.48s)  : Pastel Eb Major Lego Supermarket & tower build (l03–l04)
      Bars 7–10  (14.48–22.76s) : Underground A->B->C dependency chain descending toward Cm (l05–l06)
      Bars 11–13 (22.76–28.97s) : Deadpan wink bounce (l07) -> 26.32–28.97s comedic drop-out & foundation wobble
      Bars 14–19 (28.97–41.38s) : 2016 rage-quit (l08) & 11-line left-pad gray brick showcase (l09–l10)
      Bars 20–21 (41.38–44.48s) : Controlled domino suspense (l11) -> muted collapse impact (~44.0–44.4s)
      Bar 21b–22 (44.48–47.59s) : 3.11s breathless collapse vacuum + faint pebble chimes + harp dawn pickup
      Bars 23–26 (47.59–55.86s) : +2 semitone Touhou Dawn to Dm/F (l12–l13), Flute signature phrase & 53.02s weld glint
      Bars 27–28 (55.86–60.00s) : AI Watchdog (l14) + Bar 28 steps 0–7 (57.93–58.84s) Gibberlink crystal pocket
      Bars 29–30a(60.00–63.10s) : Warm IV->bVI->V7 cadence ushering l15_toolbox into the Picardy bloom
      Bar 30b–31 (63.10–65.75s) : Radiant Dmaj9 Toolbox Finale (3 / 5) with tender 4-note Touhou sign-off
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
    # Keep the entire ensemble velvety, warm, and comfortably beneath speech.
    # ------------------------------------------------------------------
    band.cc("piano",   0, 11, 86)
    band.cc("harp",    0, 11, 82)
    band.cc("celesta", 0, 11, 78)
    band.cc("strings", 0, 11, 68)
    band.cc("bass",    0, 11, 78)
    band.cc("drums",   0, 11, 68)
    band.cc("timpani", 0, 11, 72)
    band.cc("flute",   0, 11, 90)
    band.cc("violin",  0, 11, 64)

    # ------------------------------------------------------------------
    # Harmonic Palette (Warm low-saturation storybook voicings, mid-low register)
    # ------------------------------------------------------------------
    # Key I: C minor / Pastel Eb Major (Bars 0–21)
    Cm9      = _chord("C3",  ["G3", "C4", "D4", "Eb4"])
    Abmaj7   = _chord("Ab2", ["G3", "C4", "Eb4", "G4"])
    G7sus4   = _chord("G2",  ["G3", "C4", "D4", "F4"])
    G7       = _chord("G2",  ["G3", "B3", "D4", "F4"])
    Ebmaj7   = _chord("Eb3", ["G3", "Bb3", "D4", "Eb4"])
    Bb6      = _chord("Bb2", ["F3", "Bb3", "D4", "G4"])
    Cm7      = _chord("C3",  ["G3", "Bb3", "C4", "Eb4"])
    Eb_G     = _chord("G2",  ["G3", "Bb3", "Eb4", "G4"])
    Fm7      = _chord("F2",  ["F3", "Ab3", "C4", "Eb4"])
    Bb7sus4  = _chord("Bb2", ["F3", "Ab3", "C4", "Eb4"])
    Cm_Bb    = _chord("Bb2", ["G3", "C4", "Eb4", "G4"])
    Fm9      = _chord("F2",  ["G3", "Ab3", "C4", "Eb4"])
    Dm7b5    = _chord("D3",  ["F3", "Ab3", "C4", "D4"])
    Cm_taut  = _chord("C3",  ["G3", "C4", "Eb4", "G4"])
    Ab_taut  = _chord("Ab2", ["Ab3", "C4", "Eb4", "Ab4"])
    Fsh_dim7 = _chord("F#2", ["A3", "C4", "Eb4", "F#4"])

    # Key II: +2 semitone Touhou Dawn — D minor / F Major warmth (Bars 23–30a)
    Bbmaj7   = _chord("Bb2", ["A3", "D4", "F4", "A4"])
    Cadd9    = _chord("C3",  ["G3", "D4", "E4", "G4"])
    Dm9      = _chord("D3",  ["A3", "D4", "E4", "F4"])
    C6       = _chord("C3",  ["G3", "A3", "C4", "E4"])
    Fmaj7_C  = _chord("C3",  ["A3", "C4", "E4", "F4"])
    Gm7      = _chord("G2",  ["G3", "Bb3", "D4", "F4"])
    C7sus4   = _chord("C3",  ["G3", "Bb3", "C4", "F4"])
    A7sus4   = _chord("A2",  ["G3", "A3", "D4", "E4"])
    A7       = _chord("A2",  ["G3", "A3", "C#4", "E4"])

    # Key III: Radiant Dmaj9 Picardy Toolbox Finale (Bar 30b–31)
    Dmaj9    = _chord("D3",  ["A3", "D4", "E4", "F#4"])

    # 32 Bars @ 116 BPM (Bar 0..31 -> 0.00s..65.75s)
    bars: list[list[tuple[int, int, tuple[int, list[int]]]]] = [
        # --- Section 1: Gentle Storybook Opening (0.00s - 6.21s) ---
        [(0, 16, Cm9)],                                # Bar 0:  l01_hook (0.00-1.38s) "今天讲个计算机史上最离谱的真事——"
        [(0, 8, Abmaj7), (8, 8, G7sus4)],              # Bar 1:  hold -> l02_hook2 (3.03s) "有人删了十一行小代码，"
        [(0, 8, Cm9), (8, 8, Bb7sus4)],                # Bar 2:  "半个互联网当场瘫痪。" + reading hold -> turn to Eb

        # --- Section 2: Pastel Lego Supermarket & Tower Build (6.21s - 14.48s) ---
        [(0, 16, Ebmaj7)],                             # Bar 3:  l03_lego (7.09s) "现在做网站，早就不自己从零造砖了。"
        [(0, 8, Bb6), (8, 8, Cm7)],                    # Bar 4:  l03 reading hold (8.74-10.49s) + Lego click chime
        [(0, 8, Abmaj7), (8, 8, Eb_G)],                # Bar 5:  l04_lego2 (10.49s) "大家像逛免费乐高超市一样，借别人写好的零件拼大楼。"
        [(0, 8, Fm7), (8, 8, Bb7sus4)],                # Bar 6:  l04 tower-build hold (12.74-15.09s)

        # --- Section 3: Underground A->B->C Dependency Chain (14.48s - 22.76s) ---
        [(0, 8, Ebmaj7), (8, 8, Cm7)],                 # Bar 7:  l05_chain1 (15.09s) "你借了A零件，A背后又偷偷借了B，"
        [(0, 8, Abmaj7), (8, 8, Eb_G)],                # Bar 8:  "B下面还垫着C。" + underground cutaway hold (17.29-19.84s)
        [(0, 8, Fm7), (8, 8, Bb7sus4)],                # Bar 9:  l06_chain2 (19.84s) "几百层叠下来，"
        [(0, 8, Abmaj7), (8, 4, G7sus4), (12, 4, G7)], # Bar 10: "谁也不清楚地基里藏着谁。" + hold -> turnaround

        # --- Section 4: Deadpan Wink + Comedic Drop-Out (22.76s - 28.97s) ---
        [(0, 8, Cm7), (8, 8, Fm7)],                    # Bar 11: hold -> l07_latest (23.91s) "更离谱的是，清单只写"
        [(0, 8, Dm7b5), (8, 4, G7)],                   # Bar 12: "‘自动拿最新版’，压根不留备份。" -> Beat 4 (26.38s) DEAD STOP!
        [],                                            # Bar 13: 26.32-28.97s COMEDIC DROP-OUT & shy foundation wobble!

        # --- Section 5: 2016 Rage-Quit & 11-Line Gray Brick (28.97s - 41.38s) ---
        [(0, 16, Cm9)],                                # Bar 14: l08_ragequit (29.07s) "2016年，一位程序员跟平台闹翻，一气之下删光了所有零件。"
        [(0, 8, Cm_Bb), (8, 8, Abmaj7)],               # Bar 15: l08 dramatic hold (31.30-33.70s)
        [(0, 16, Fm9)],                                # Bar 16: l09_leftpad (33.70s; "left-pad" @ 34.10s = step 8!)
        [(0, 8, Eb_G), (8, 8, Cm7)],                   # Bar 17: 11-line source code reading hold (35.51-37.46s)
        [(0, 8, Fm9), (8, 8, Dm7b5)],                  # Bar 18: l10_leftpad_joke (37.46s) "功能简单到好笑，就是帮文字左边补几个空格。"
        [(0, 8, Abmaj7), (8, 8, G7)],                  # Bar 19: sly chuckle hold (39.58-41.93s) -> suspense pickup

        # --- Section 6: Controlled Domino Suspense & Collapse Impact (41.38s - 45.52s) ---
        [(0, 8, Cm_taut), (8, 8, Ab_taut)],            # Bar 20: l11_collapse (41.93s) "可无数大项目底层都垫着它！它一消失，"
        [(0, 2, Fm7), (2, 2, Fsh_dim7), (4, 3, Cm_taut)],  # Bar 21: "三秒全线塌房！" -> 43.97-44.40s IMPACT -> 44.48s VACUUM!

        # --- Section 7: Breathless Collapse Void -> Harp Dawn Pickup (45.52s - 47.59s) ---
        [],                                            # Bar 22: 44.48-47.59s (3.11s) rubble vacuum + pebble chimes + harp pickup

        # --- Section 8: Lockfile Dawn — +2 Semitone Warm Touhou Turn (47.59s - 55.86s) ---
        [(0, 16, Bbmaj7)],                             # Bar 23: l12_lockfile (47.68s) "吃过这次大亏，行业立了条铁律叫‘锁文件’——"
        [(0, 8, Cadd9), (8, 8, Dm9)],                  # Bar 24: l12 X-ray blueprint hold (49.26-51.11s) -> l13 start
        [(0, 8, Bbmaj7), (8, 8, Cadd9)],               # Bar 25: l13_lockfile2 "把每块零件的版本和指纹全焊死。" (53.02s weld glint!)
        [(0, 8, Dm9), (8, 8, C6)],                     # Bar 26: l13 calm blueprint admiration hold (53.37-55.97s)

        # --- Section 9: AI Watchdog + Gibberlink Pocket + Toolbox Finale (55.86s - 65.75s) ---
        [(0, 8, Dm9), (8, 8, Fmaj7_C)],                # Bar 27: l14_ai_watchdog (55.97-57.81s) "今天它还专门盯着AI助手…"
        [(0, 8, Gm7), (8, 8, C7sus4)],                 # Bar 28: Steps 0-7 GIBBERLINK POCKET (57.93-58.84s) -> reply & hold
        [(0, 8, Fmaj7_C), (8, 8, Bbmaj7)],             # Bar 29: hold -> Beat 3 (61.03s) l15_toolbox "好啦，十一行的灰砖和锁链，"
        [(0, 4, A7sus4), (4, 4, A7), (8, 8, Dmaj9)],   # Bar 30: "稳稳收进我们的保命工具箱！" -> Beat 3 (63.10s) Dmaj9 BLOOM!
        [(0, 12, Dmaj9)],                              # Bar 31: 63.10-65.75s (2.65s) warm Picardy glow & storybook sign-off
    ]

    def add_notes(inst: str, bar: int, items: list[tuple[float, float, str, int]]) -> None:
        b = bar * 16
        for st, dur, pitch, vel in items:
            band.add(inst, b + st, dur, pitch, vel)

    # ==================================================================
    # 1. RESTRAINED SIGNATURE TOUHOU PHRASES (ONLY 2 MOMENTS IN THE PIECE!)
    # ==================================================================
    # Moment #1 — Bars 23–24 (47.59s – 51.72s): Lockfile Dawn
    # Unhurried, luminous Touhou flute phrase shadowed softly by warm mid-register Violin.
    # Long breathing values cradle l12_lockfile and bloom calmly across the blueprint hold.
    add_notes("flute", 23, [
        (0, 6.0, "D5", 78),
        (6, 2.0, "E5", 74),
        (8, 5.5, "F5", 82),
        (14, 2.0, "E5", 72),
    ])
    add_notes("flute", 24, [
        (0, 4.0, "G5", 80),
        (4, 2.0, "E5", 74),
        (6, 2.0, "C5", 70),
        (8, 7.5, "D5", 78),
    ])
    add_notes("violin", 23, [
        (0, 8.0, "A4", 66),
        (8, 8.0, "D5", 70),
    ])
    add_notes("violin", 24, [
        (0, 8.0, "C5", 68),
        (8, 7.5, "A4", 64),
    ])
    band.cc("flute",  23 * 16,      11, 88)
    band.cc("flute",  24 * 16 + 8,  11, 84)
    band.cc("flute",  24 * 16 + 15, 11, 60)
    band.cc("violin", 23 * 16,      11, 64)
    band.cc("violin", 24 * 16 + 14, 11, 44)

    # Moment #2 — Bar 30 Beat 3 through Bar 31 (63.10s – 65.75s): Storybook Toolbox Sign-Off (3 / 5)
    # Tender 4-note Touhou ending cadence over radiant Dmaj9, breathing out cleanly to 65.75s.
    f0 = 30 * 16 + 8  # Step 488 = 63.103s (matches 63.117s toolbox click!)
    band.extend("flute", [
        (f0 + 0.0,  4.0, "F#5", 78),
        (f0 + 4.0,  2.0, "E5",  74),
        (f0 + 6.0,  2.0, "D5",  72),
        (f0 + 8.0, 11.5, "A5",  76),
    ])
    band.extend("violin", [
        (f0 + 0.0,  6.0, "D5",  66),
        (f0 + 6.0,  2.0, "B4",  62),
        (f0 + 8.0, 11.5, "F#5", 66),
    ])
    band.cc("flute",  f0 + 0.0,  11, 86)
    band.cc("flute",  f0 + 13.0, 11, 68)
    band.cc("flute",  f0 + 19.0, 11, 28)
    band.cc("violin", f0 + 0.0,  11, 62)
    band.cc("violin", f0 + 13.0, 11, 48)
    band.cc("violin", f0 + 19.0, 11, 20)

    # ==================================================================
    # 2. SPARSE STORYBOOK CELESTA & HARP ACCENTS (BREATHABLE PUNCTUATION)
    # ==================================================================
    # Bar 0: Soft curtain-rise harp welcome
    for i, p in enumerate(["C4", "G4", "D5", "Eb5"]):
        band.add("harp", i * 1.0, 4.5, p, 64 + i * 3)

    # Bar 1: Tiny 2-note celesta glint during l01 reading hold (2.59s & 3.10s)
    add_notes("celesta", 1, [(4, 2.8, "G5", 56), (7.5, 2.8, "D6", 52)])

    # Bar 4: Playful 3-note "Lego click" chime in l03 reading hold (~9.57s)
    add_notes("celesta", 4, [(10, 1.8, "G5", 58), (11.5, 1.8, "Bb5", 62), (13, 2.8, "Eb6", 60)])

    # Bar 6: Gentle upward 3-note "tower completed" shimmer in l04 reading hold (~13.71s)
    add_notes("celesta", 6, [(10, 1.8, "Ab5", 54), (11.5, 1.8, "C6", 58), (13, 2.8, "F6", 56)])

    # Bar 8: Quiet downward A->B->C 3-step celesta peek in l05 underground hold (~17.84s)
    add_notes("celesta", 8, [(10, 2.0, "Eb6", 52), (12, 2.0, "C6", 48), (14, 2.6, "G5", 44)])

    # Bar 13 (26.90s – 28.97s): COMEDIC DROP-OUT — dry descending sigh during foundation wobble!
    add_notes("celesta", 13, [(3.5, 2.2, "Eb6", 54), (6.5, 2.2, "D6", 48), (9.5, 2.6, "Db6", 42)])

    # Bar 16 step 8 (34.14s = exact "left-pad" cue @ 34.10s!): Wry 3-note "tiny gray brick" blink
    add_notes("celesta", 16, [(8, 2.2, "C6", 62), (10.5, 2.0, "Ab5", 56), (13, 2.8, "G5", 52)])

    # Bar 18 step 14 (39.05s = "空格"): Two feather-light "spacebar tap" glints
    add_notes("celesta", 18, [(14, 1.6, "D6", 48), (15.5, 2.0, "Eb6", 44)])

    # Bar 21b–22 (44.48s – 47.59s): 3.11s COLLAPSE VACUUM — three lonely faint rubble pebbles + harp dawn pickup!
    add_notes("celesta", 21, [(12, 3.2, "Eb5", 44)])                      # 45.00s pebble #1
    add_notes("celesta", 22, [(2, 3.4, "C5", 36), (7, 3.4, "G4", 30)])    # 45.78s & 46.42s pebbles #2–3
    # Warm harp dawn pickup (47.13s – 47.52s) ushering Lockfile Dawn at 47.59s
    for i, p in enumerate(["A3", "D4", "E4", "A4", "C#5"]):
        band.add("harp", 22 * 16 + 12.5 + i * 0.6, 3.2, p, 58 + i * 4)

    # Bars 23 & 25: Lockfile blueprint shimmer + exact "焊死" (53.02s = Bar 25 step 10) weld chime
    add_notes("celesta", 23, [(0, 3.5, "A5", 60), (8, 3.5, "F6", 58)])
    add_notes("celesta", 25, [(10, 3.2, "A5", 64), (12, 4.0, "D6", 62)])

    # Bar 28 (57.93s – 58.84s GIBBERLINK POCKET): Two feather-light celesta replies right after chirp (~58.90s)!
    add_notes("celesta", 28, [(7.5, 2.0, "F6", 54), (9.5, 2.4, "D6", 50)])

    # Bar 30 steps 2–7 (62.33s – 62.97s): Warm upward harp glide ushering "稳稳收进我们的保命工具箱！"
    for i, p in enumerate(["A3", "C#4", "E4", "G4", "A4", "E5"]):
        band.add("harp", 30 * 16 + 2.0 + i * 1.0, 3.2, p, 58 + i * 3)

    # Bar 30 Beat 3 through Bar 31 (63.10s – 65.75s): Radiant Dmaj9 harp bloom + toolbox "click" starlight echo!
    for i, p in enumerate(["D3", "A3", "D4", "E4", "F#4", "A4", "D5", "F#5"]):
        band.add("harp", f0 + i * 0.9, 6.0, p, 62 + i * 2)
    band.extend("celesta", [
        (f0 + 8.0,  3.2, "F#6", 62),
        (f0 + 10.0, 3.5, "A6",  58),
        (f0 + 12.0, 8.5, "D7",  54),   # Ends cleanly at step 508.5 = 65.75s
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

        is_intro    = bar <= 2
        is_pastel   = 3 <= bar <= 6
        is_chain    = 7 <= bar <= 10
        is_deadpan  = bar in (11, 12)
        is_gag_void = bar == 13
        is_cellar   = 14 <= bar <= 19
        is_suspense = bar in (20, 21)
        is_void     = bar == 22
        is_lockfile = 23 <= bar <= 26
        is_watchdog = bar in (27, 28)
        is_cadence  = bar == 29
        is_split_fin = bar == 30
        is_finale_tail = bar == 31

        # --------------------------------------------------------------
        # A. Warm Storybook Piano (Gentle 8th-note broken chords, mid-low register)
        # --------------------------------------------------------------
        if is_gag_void or is_void or is_finale_tail:
            pass  # Complete breathing silence in voids; Bar 31 sustained from Bar 30 Beat 3 bloom
        elif is_split_fin:
            # Bar 30 Beats 1–2 (steps 0–7): Gentle cadence cradle leading into 63.10s bloom
            for i in range(4):
                s = i * 2
                ch = chord_at(s)
                if not ch:
                    continue
                r, notes = ch
                pat = [notes[0], notes[1], notes[2], notes[3]]
                band.add("piano", b + s, 1.8, pat[i], 64 if i % 2 == 0 else 54)
                if s in (0, 4):
                    band.add("piano", b + s, 3.6, r, 66)
            # Bar 30 Beat 3 (step 8 = 63.10s) -> Bar 31 (65.75s): Radiant Dmaj9 arpeggio + lingering cushion
            for i, p in enumerate(["D3", "A3", "E4", "F#4", "A4", "D5"]):
                band.add("piano", f0 + i * 1.0, 14.0 - i * 0.6, p, 68 - i)
            for p in ("D3", "A3", "D4", "E4", "F#4"):
                band.add("piano", f0 + 8.0, 12.5, p, 62)
            band.cc("piano", f0 + 0.0,  11, 86)
            band.cc("piano", f0 + 13.0, 11, 64)
            band.cc("piano", f0 + 19.5, 11, 26)
        elif is_deadpan:
            # Cheeky, dry detached chamber bounce; stops DEAD after Bar 12 step 10 (26.25s)!
            end_step = 12 if bar == 12 else 16
            for s in range(0, end_step, 2):
                ch = chord_at(s)
                if not ch:
                    continue
                r, notes = ch
                if s % 4 == 0:
                    band.add("piano", b + s, 1.4, r, 64)
                    band.add("piano", b + s, 1.2, notes[1], 56)
                else:
                    for n in (notes[1], notes[2], notes[3]):
                        band.add("piano", b + s, 1.0, n, 54)
        elif is_suspense:
            if bar == 20:
                # Controlled tense 8th-note pulse (no frantic boss-fight 16ths!)
                for i in range(8):
                    s = i * 2
                    ch = chord_at(s)
                    if not ch:
                        continue
                    r, notes = ch
                    pat = [notes[0], notes[1], notes[2], notes[3]]
                    band.add("piano", b + s, 1.6, pat[i % 4], 68 if i % 2 == 0 else 58)
                    if s in (0, 8):
                        band.add("piano", b + s, 3.6, r, 72)
            else:
                # Bar 21 Beats 1–2: Quick descending dominoes into muted impact on Beat 2 (43.97s = "全线塌"!)
                # Stops cleanly before Beat 3 (44.48s) so the 3.11s collapse vacuum is crystal pure!
                domino = [(0, "C4"), (1, "Ab3"), (2, "F#4"), (3, "Eb4")]
                for st, p in domino:
                    band.add("piano", b + st, 1.2, p, 68)
                band.add("piano", b + 0, 1.8, "F2", 74)
                band.add("piano", b + 2, 1.8, "F#2", 78)
                # Beat 2 (43.97s): Resonant low collapse impact + subtle sub-hit at step 5 (44.10s "塌")
                for p in ("C2", "G2", "C3", "Eb3"):
                    band.add("piano", b + 4, 2.8, p, 92)
                band.add("piano", b + 5, 2.0, "C2", 78)
        elif is_watchdog:
            # Bar 27: crisp gentle loop; Bar 28 steps 0–7 (57.93–58.84s): Gibberlink clear pocket!
            for i in range(8):
                s = i * 2
                if bar == 28 and s < 8:
                    continue  # Leave Bar 28 beats 1–2 completely open for 57.95-58.75s Gibberlink SFX!
                ch = chord_at(s)
                if not ch:
                    continue
                r, notes = ch
                pat = [notes[0], notes[2], notes[1], notes[3]]
                band.add("piano", b + s, 1.8, pat[i % 4], 60 if i % 2 == 0 else 52)
                if s in (0, 8):
                    band.add("piano", b + s, 3.8, r, 64)
        else:
            # Cozy signature 8th-note storybook cradle (Intro, Pastel, Chain, Cellar, Lockfile, Cadence)
            vel_hi = 64 if (is_lockfile or is_cadence) else (62 if (is_pastel or is_chain) else 58)
            vel_lo = vel_hi - 10
            for i in range(8):
                s = i * 2
                ch = chord_at(s)
                if not ch:
                    continue
                r, notes = ch
                # Gentle Touhou broken-chord contour: low -> mid -> high -> mid
                pat = [notes[0], notes[1], notes[2], notes[3], notes[2], notes[1], notes[2], notes[3]]
                band.add("piano", b + s, 1.9, pat[i], vel_hi if i % 2 == 0 else vel_lo)
                if s in (0, 8):
                    band.add("piano", b + s, 4.0, r, vel_hi + 2)

        # --------------------------------------------------------------
        # B. Gentle Harp Thread Plucks (Sparse harmonic shimmer on bar/half-bar changes)
        # --------------------------------------------------------------
        if is_pastel or is_chain or is_cellar or is_lockfile or (bar == 27) or is_cadence:
            for s0, _, ch in segs:
                _, notes = ch
                band.add("harp", b + s0,       3.2, notes[1], 56)
                band.add("harp", b + s0 + 2.0, 3.2, notes[3], 52)

        # --------------------------------------------------------------
        # C. Velvet Symphonic Strings (Low-mid cushion, shaped with CC11)
        # --------------------------------------------------------------
        if is_deadpan or is_gag_void or is_void or is_finale_tail:
            pass  # Step out cleanly for comedic air & collapse silence
        elif is_split_fin:
            # Bar 30 Beats 1–2: Warm cadence swell into 63.10s Dmaj9 bloom
            band.cc("strings", b, 11, 72)
            for s0, sd, ch in segs:
                if s0 < 8:
                    for n in (ch[1][0], ch[1][2]):
                        band.add("strings", b + s0, sd - 0.2, n, 60)
            # Bar 30 Beat 3 (63.10s) -> 65.75s: Radiant warm Dmaj9 strings cushion
            for p in ("D3", "A3", "D4", "F#4", "A4"):
                band.add("strings", f0, 20.5, p, 72)
            band.cc("strings", f0 + 0.0,  11, 74)
            band.cc("strings", f0 + 6.0,  11, 82)
            band.cc("strings", f0 + 13.5, 11, 54)
            band.cc("strings", f0 + 20.0, 11, 18)
        elif is_suspense:
            if bar == 20:
                for s0, sd, ch in segs:
                    for n in (ch[1][0], ch[1][1], ch[1][2]):
                        band.add("strings", b + s0, sd - 0.3, n, 74)
                band.cc("strings", b,     11, 76)
                band.cc("strings", b + 8, 11, 86)
            else:
                for s0, sd, ch in segs:
                    if s0 < 4:
                        for n in (ch[1][0], ch[1][1], ch[1][2]):
                            band.add("strings", b + s0, sd - 0.15, n, 78)
                # Beat 2 muted low cutoff before 44.48s silence
                for p in ("C3", "G3", "Eb4"):
                    band.add("strings", b + 4, 2.4, p, 82)
                band.cc("strings", b,     11, 88)
                band.cc("strings", b + 3, 11, 94)
        elif bar == 28:
            # Pause strings during Gibberlink pocket (steps 0–7), softly re-enter on beats 3–4
            ch = chord_at(8)
            if ch:
                for n in (ch[1][0], ch[1][2]):
                    band.add("strings", b + 8, 7.6, n, 58)
            band.cc("strings", b + 8, 11, 64)
        elif is_intro or (bar in (6, 8, 9, 10)) or is_cellar or is_lockfile or (bar == 27) or is_cadence:
            base_cc = 76 if is_lockfile else (72 if is_cadence else (70 if bar == 19 else 64))
            band.cc("strings", b, 11, base_cc)
            if bar == 19:
                band.cc("strings", b + 8, 11, 74)
            for s0, sd, ch in segs:
                tri = ch[1]
                # Sparse 2-note warm pad strictly under C5
                for n in (tri[0], tri[2]):
                    band.add("strings", b + s0, sd - 0.4, n, 64 if is_lockfile else 58)

        # --------------------------------------------------------------
        # D. Warm Grounded Electric Bass (Unhurried half/quarter heartbeat)
        # --------------------------------------------------------------
        if is_void or is_finale_tail:
            pass
        elif bar == 0:
            pass  # Let opening bar float gently on piano + harp alone
        elif bar == 1:
            band.add("bass", b + 8, 6.0, "G2", 62)
        elif bar == 12:
            # Bar 12: Dry landing on Beat 3 ("备份。") -> DEAD STOP before Beat 4 (26.38s)!
            band.extend("bass", [
                (b + 0, 3.5, "D2", 64),
                (b + 4, 2.5, "D2", 60),
                (b + 8, 2.2, "G2", 68),
            ])
        elif is_gag_void:
            # Bar 13 (26.90–28.97s): Sly, dry foundation wobble in the comedic silence!
            band.extend("bass", [
                (b + 2,  2.2, "G2",  56),
                (b + 6,  2.4, "F#2", 50),
                (b + 10, 2.2, "G2",  46),
            ])
        elif bar == 21:
            band.extend("bass", [
                (b + 0, 1.8, "F2",  74),
                (b + 2, 1.8, "F#2", 78),
                (b + 4, 2.6, "C2",  90),  # Collapse thud, dead silent before 44.48s
            ])
        elif bar == 28:
            # Gentle root anchor during Gibberlink pocket, zero busy movement
            band.add("bass", b + 0, 6.0, "G2", 60)
            band.add("bass", b + 8, 7.0, "C3", 66)
        elif is_split_fin:
            band.extend("bass", [
                (b + 0, 3.6, "A2", 68),
                (b + 4, 3.6, "A2", 72),
                (f0,   18.5, "D2", 78),   # Warm Dmaj9 closing anchor
            ])
            band.cc("bass", f0 + 0.0,  11, 78)
            band.cc("bass", f0 + 14.0, 11, 44)
        else:
            for s0, sd, ch in segs:
                r = ch[0] if ch[0] <= 46 else ch[0] - 12
                vel = 74 if (is_lockfile or is_suspense) else 66
                if sd >= 16:
                    # Spacious Touhou interlude pulse: 1, 2.5, 3, 4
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
                    band.add("bass", b + s0, sd - 0.4, r, vel)

        # --------------------------------------------------------------
        # E. Sparse Orchestral Timpani (Tasteful dramatic punctuation only)
        # --------------------------------------------------------------
        if is_gag_void:
            # Soft comedic foundation creaks during 26.32-29.07s wobble
            band.extend("timpani", [(b + 2, 2.0, "G2", 52), (b + 6, 2.0, "F#2", 44)])
        elif bar == 20:
            band.extend("timpani", [(b + 0, 2.5, "C3", 68), (b + 8, 2.5, "Ab2", 72)])
        elif bar == 21:
            band.extend("timpani", [(b + 0, 1.8, "F2", 74), (b + 2, 1.8, "F#2", 80), (b + 4, 2.8, "C3", 96)])
        elif is_split_fin:
            band.add("timpani", f0, 9.0, "D3", 74)  # Soft warm storybook closing bloom at 63.10s

        # --------------------------------------------------------------
        # F. Light Chamber Percussion (Brushed/side-stick cozy bounce, CC11 = 68)
        # --------------------------------------------------------------
        if is_gag_void or is_void or is_finale_tail or bar in (0, 1):
            pass
        elif bar == 2:
            # Feather-light closed-hat pickup into the Pastel Lego Supermarket
            band.extend("drums", [(b + 12, 0.3, 42, 48), (b + 14, 0.3, 42, 54)])
        elif bar == 12:
            # Cheeky beat 1–3 dry punctuation -> complete silence from Beat 4 (26.38s)!
            band.extend("drums", [
                (b + 0, 0.4, 36, 66), (b + 4, 0.35, 37, 64), (b + 8, 0.4, 36, 68),
                (b + 0, 0.3, 42, 54), (b + 2, 0.3, 42, 42), (b + 4, 0.3, 42, 52),
                (b + 6, 0.3, 42, 42), (b + 8, 0.3, 42, 58),
            ])
        elif bar == 21:
            # Rapid domino tom ripple on Beat 1 -> clean muted collapse impact on Beat 2 (43.97s & 44.10s)
            band.extend("drums", [
                (b + 0, 0.3, 50, 68), (b + 1, 0.3, 48, 72), (b + 2, 0.3, 47, 76), (b + 3, 0.3, 45, 80),
                (b + 4, 0.6, 36, 94), (b + 4, 0.5, 38, 86),
                (b + 5, 0.5, 36, 76),  # Subtle low follow-through right on "塌" (44.10s)
            ])
        elif bar == 28:
            # Feather-light Gibberlink pocket (steps 0–7): just soft kick/hat on step 0, resume beats 3–4
            band.add("drums", b + 0, 0.4, 36, 60)
            for h in (0, 8, 10, 12, 14):
                band.add("drums", b + h, 0.3, 42, 48 if h % 4 == 0 else 40)
            band.add("drums", b + 12, 0.35, 37, 62)
        elif is_split_fin:
            # Bar 30 Beats 1–2 gentle cadence groove -> Beat 3 (63.10s) single soft ride shimmer, then open sky!
            band.extend("drums", [
                (b + 0, 0.4, 36, 66), (b + 4, 0.35, 37, 64),
                (b + 0, 0.3, 42, 54), (b + 2, 0.3, 42, 44), (b + 4, 0.3, 42, 54), (b + 6, 0.3, 42, 46),
                (f0, 0.6, 36, 72), (f0, 0.8, 51, 66),
            ])
        else:
            # Cozy chamber groove: soft kick (1, 2.5/3), warm side-stick (2, 4), whisper 8th hi-hat
            k_vel = 74 if (is_lockfile or is_suspense) else 66
            s_vel = 72 if is_lockfile else 64
            band.extend("drums", [
                (b + 0, 0.4, 36, k_vel),
                (b + 4, 0.35, 37, s_vel),
                (b + 12, 0.35, 37, s_vel + 2),
            ])
            if not is_deadpan:
                band.add("drums", b + 8, 0.4, 36, k_vel - 6)
            if is_pastel or is_lockfile:
                band.add("drums", b + 6, 0.35, 36, k_vel - 14)  # Gentle syncopated bounce
            # Whisper 8th-note closed hi-hat (plus gentle tambourine shimmer ONLY on Lockfile Dawn bars 23–24)
            for h in range(0, 16, 2):
                band.add("drums", b + h, 0.3, 42, 56 if h % 4 == 0 else 44)
                if bar in (23, 24) and h % 4 == 2:
                    band.add("drums", b + h, 0.3, 54, 46)
            if bar == 23:
                # Subtle warm ride cymbal touch marking the Lockfile Dawn
                band.add("drums", b + 0, 0.8, 51, 68)

    dur = band.save(out_mid)
    print(f"[compose] saved Act 3 left-pad v3 Touhou chamber score: {out_mid} ({dur:.2f}s @ {BPM:.0f} BPM)")
    return dur


if __name__ == "__main__":
    out = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).resolve().parents[2] / "out" / "act3_leftpad" / "music.mid"
    )
    compose(out)
