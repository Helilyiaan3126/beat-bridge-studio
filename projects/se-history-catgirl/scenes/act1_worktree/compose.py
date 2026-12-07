#!/usr/bin/env python3
"""
Original Touhou-style velvet chamber BGM for Act 1 of "50 Years of Building Walls":
  《抢红笔与折叠桌》 (git worktree · Relic 1 / 5)

Composer Notes:
  - Tempo: 116 BPM (1 bar = 2.0690s, 1 beat = 0.5172s, 1 sixteenth = 0.1293s)
  - Total Duration: ~67.37s (aligned to cues.json 67.1494s across Bars 0–32, ending at step 521)
  - Original Key & Harmonic World (distinct from Act 3's Cm/Eb -> Dm/F -> Dmaj9):
      * Key I  (Bars 0–25,  0.00–53.79s): E minor / G Major — playful storybook chamber clockwork
        for 1972 red-pen tug-of-war, 1990s SVN merge clashes, 2005 Linus forging Git, and the
        first bright breeze of 2015 git worktree.
      * Key II (Bars 26–30, 53.79–64.14s): +2 semitone Touhou Dawn to F# minor / A Major —
        five glowing folding desks snapping open in parallel harmony (with a crystal-clear pocket
        carved around the 55.25–55.90s Gibberlink chirp).
      * Finale (Bars 31–32, 64.14–67.37s): Radiant Amaj9 opening-chapter bloom right on the
        64.13s "稳稳入箱！" click (Relic 1 / 5).
  - Velvet Chamber Discipline (never competes with eve_catgirl narration):
      * Core cushion: Piano + Harp + Celesta + Soft Strings + Warm Bass + Light Chamber Percussion
        (plus feather-light timpani accents on key beats).
      * Strictly tacet: ZUNpet, synth brass, harpsichord, electric guitar.
      * Airy Flute + Warm Mid-Register Violin enter ONLY at the three signature highlights:
          1. Bars 17–18 (35.17–39.31s): 2015 git worktree folding desk debut motif
          2. Bar 26a (53.79–54.96s) -> Gibberlink silence -> Bar 27b–28 (56.38–60.26s):
             2026 five-desk parallel awakening & counter-melody
          3. Bars 31–32 (64.14–67.37s): Warm Amaj9 Toolbox 1 / 5 sign-off
  - Three Surgical Breathing / Comedic Pockets:
      1. 14.90–17.60s (Bar 7b–8a): Deadpan freeze after "老张周五下班忘了还锁" (dry clockwood ticks + sighing chimes)
      2. 42.28–45.03s (Bar 20b–21b): Ten years of dust & "人类只有一双手" (cobweb celesta dust + shy bass shrug)
      3. 55.25–55.90s (Bar 26 step 11.3 – Bar 27 step 0.3): Full mid/high clear-out from 55.02s to 56.06s
         so the 0.65s Gibberlink telegraph sings in pristine open air.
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
    # Warm, breathable, and comfortably tucked underneath eve_catgirl speech.
    # ------------------------------------------------------------------
    band.cc("piano",   0, 11, 84)
    band.cc("harp",    0, 11, 82)
    band.cc("celesta", 0, 11, 78)
    band.cc("strings", 0, 11, 66)
    band.cc("bass",    0, 11, 76)
    band.cc("drums",   0, 11, 64)
    band.cc("timpani", 0, 11, 70)
    band.cc("flute",   0, 11, 88)
    band.cc("violin",  0, 11, 62)

    # ------------------------------------------------------------------
    # Harmonic Palette (Mid-low storybook voicings, clear of catgirl formants)
    # ------------------------------------------------------------------
    # Key I: E minor / G Major (Bars 0–25)
    Em9      = _chord("E2",  ["G3", "B3", "D4", "F#4"])
    Em7      = _chord("E2",  ["G3", "B3", "D4", "E4"])
    Em_D     = _chord("D3",  ["G3", "B3", "E4", "G4"])
    Cmaj7    = _chord("C3",  ["G3", "B3", "C4", "E4"])
    Cmaj7s11 = _chord("C3",  ["F#3", "B3", "C4", "E4"])
    Am9      = _chord("A2",  ["G3", "B3", "C4", "E4"])
    Am7      = _chord("A2",  ["G3", "A3", "C4", "E4"])
    B7sus4   = _chord("B2",  ["F#3", "A3", "B3", "E4"])
    B7       = _chord("B2",  ["F#3", "A3", "B3", "D#4"])
    Gmaj7    = _chord("G2",  ["F#3", "B3", "D4", "G4"])
    D_Fsh    = _chord("F#2", ["A3", "D4", "E4", "F#4"])
    D6       = _chord("D3",  ["A3", "B3", "D4", "F#4"])
    Dadd9    = _chord("D3",  ["A3", "D4", "E4", "F#4"])
    Bm7      = _chord("B2",  ["F#3", "A3", "B3", "D4"])
    Fshm7b5  = _chord("F#2", ["A3", "C4", "E4", "F#4"])
    G_B      = _chord("B2",  ["G3", "B3", "D4", "G4"])
    C6       = _chord("C3",  ["G3", "A3", "C4", "E4"])
    Em_taut  = _chord("E2",  ["G3", "B3", "E4", "G4"])
    Csh7sus4 = _chord("C#3", ["G#3", "B3", "C#4", "F#4"])
    Csh7     = _chord("C#3", ["G#3", "B3", "C#4", "F4"])  # E#4 enharmonic

    # Key II: +2 Semitone Touhou Dawn — F# minor / A Major (Bars 26–30)
    Dmaj7    = _chord("D3",  ["A3", "C#4", "D4", "F#4"])
    Eadd9    = _chord("E2",  ["G#3", "B3", "E4", "F#4"])
    Fshm9    = _chord("F#2", ["A3", "C#4", "E4", "G#4"])
    E6       = _chord("E2",  ["G#3", "B3", "C#4", "E4"])
    Amaj7_E  = _chord("E2",  ["A3", "C#4", "E4", "G#4"])
    Bm9      = _chord("B2",  ["A3", "C#4", "D4", "F#4"])
    E7sus4   = _chord("E2",  ["A3", "B3", "D4", "E4"])
    E7       = _chord("E2",  ["G#3", "B3", "D4", "E4"])
    Cshm7    = _chord("C#3", ["G#3", "B3", "C#4", "E4"])

    # Finale: Radiant Amaj9 Opening-Chapter Bloom (Bars 31–32)
    Amaj9    = _chord("A2",  ["E3", "A3", "B3", "C#4"])

    # 33 Bars @ 116 BPM (Bar 0..32 -> 0.00s..67.37s)
    # Each bar holds (start_step16, dur_step16, chord)
    bars: list[list[tuple[int, int, tuple[int, list[int]]]]] = [
        # --- Section 1: Coral Red-Pen Curtain & 1972 Bell Labs (0.00s – 12.41s) ---
        [(0, 16, Em9)],                                # Bar 0  (0.00–2.07s):  a1_01_hook "第一件法器，要从一支全屋疯抢的红笔说起。"
        [(0, 8, Cmaj7), (8, 8, B7sus4)],               # Bar 1  (2.07–4.14s):  hook hold -> a1_02_1972 (3.61s)
        [(0, 8, Em7), (8, 8, Gmaj7)],                  # Bar 2  (4.14–6.21s):  "1972年，全组人挤在同一台主机、同一个文件夹改代码。"
        [(0, 8, Am9), (8, 8, D6)],                     # Bar 3  (6.21–8.28s):  1972 hold -> a1_03_redpen (8.00s)
        [(0, 8, Gmaj7), (8, 8, Cmaj7)],                # Bar 4  (8.28–10.34s): "老工具给文件上锁，像全屋共用一支红笔。"
        [(0, 8, Am7), (8, 4, B7sus4), (12, 4, B7)],    # Bar 5  (10.34–12.41s): red-pen queue hold -> mischievous turnaround

        # --- Section 2: Friday 18:00 Deadpan Freeze (12.41s – 17.59s) ---
        [(0, 8, Em7), (8, 8, Am7)],                    # Bar 6  (12.41–14.48s): a1_04_friday (12.48s) "老张周五下班要是忘了还锁，全组整个周末只能—"
        [(0, 2, B7)],                                  # Bar 7  (14.48–16.55s): "干瞪眼！" crisp punch at Beat 1 -> COMEDIC FREEZE VOID!
        [(8, 8, Em9)],                                 # Bar 8  (16.55–18.62s): steps 0–7 stay FROZEN; Beat 3 (17.59s) wakes a1_05_svn (17.60s)!

        # --- Section 3: 1990s SVN Clash & 2005 Linus Forging Git (18.62s – 26.90s) ---
        [(0, 8, Cmaj7), (8, 8, Fshm7b5)],              # Bar 9  (18.62–20.69s): "各拷一份干活，合代码却满屏撞红。"
        [(0, 8, B7sus4), (8, 4, B7), (12, 4, Em_taut)],# Bar 10 (20.69–22.76s): SVN conflict hold -> Beat 4 (22.24s) a1_06_linus (22.26s)!
        [(0, 4, Em_D), (4, 4, Cmaj7), (8, 8, Dadd9)],  # Bar 11 (22.76–24.83s): "林纳斯暴怒两周，亲手搓出了—" Beat 3 (23.79s) "Git！" amber spark!
        [(0, 8, Gmaj7), (8, 8, D_Fsh)],                # Bar 12 (24.83–26.90s): Git badge hold -> a1_07_dotgit (26.51s)

        # --- Section 4: 0.1s Magic Desk Flip & 89% Compile Wipeout (26.90s – 35.17s) ---
        [(0, 8, Em7), (8, 8, C6)],                     # Bar 13 (26.90–28.97s): "Git把整座档案柜搬进本机，切分支只要零点一秒！"
        [(0, 8, G_B), (8, 8, Am7)],                    # Bar 14 (28.97–31.03s): smooth flip hold -> a1_08_compile (30.57s)
        [(0, 8, Fshm7b5), (8, 8, B7sus4)],             # Bar 15 (31.03–33.10s): "可大项目编译要等半小时，切去修急Bug，桌面瞬间白编。"
        [(0, 8, Cmaj7), (8, 8, D6)],                   # Bar 16 (33.10–35.17s): progress bar wiped -> breezy lift into 2015!

        # --- Section 5: 2015 git worktree Debut Highlight (35.17s – 39.31s) ---
        [(0, 8, Gmaj7), (8, 8, D_Fsh)],                # Bar 17 (35.17–37.24s): a1_09_worktree (35.29s) — Flute & Violin Moment #1!
        [(0, 8, Em9), (8, 8, Cmaj7)],                  # Bar 18 (37.24–39.31s): dual desks side-by-side sharing .git cabinet

        # --- Section 6: Ten Years of Dust & Comedic Shrug Void (39.31s – 45.52s) ---
        [(0, 8, Am9), (8, 8, D6)],                     # Bar 19 (39.31–41.38s): a1_10_dust (39.67s) "结果这神器积灰十年——人类只有一双手，"
        [(0, 4, Fshm7b5), (4, 2, B7)],                 # Bar 20 (41.38–43.45s): "根本写不来两份！" dry cadence stop at Beat 2 -> DUSTY VOID!
        [(12, 4, Em9)],                                # Bar 21 (43.45–45.52s): steps 0–11 STAY SILENT (42.28–45.03s hold); Beat 4 wakes 2026 AI!

        # --- Section 7: 2026 Five AI Agents Arrive & Clash (45.52s – 53.79s) ---
        [(0, 8, Cmaj7), (8, 8, Dadd9)],                # Bar 22 (45.52–47.59s): a1_11_2026ai "突然多了五个同时狂敲代码的AI分身！"
        [(0, 8, Em7), (8, 4, G_B), (12, 4, Em_taut)],  # Bar 23 (47.59–49.66s): five desks light up -> Beat 4 (49.14s) a1_12_clash (49.03s)!
        [(0, 8, Cmaj7s11), (8, 8, Fshm7b5)],           # Bar 24 (49.66–51.72s): "五个AI挤进同一个文件夹，一秒钟就把代码改得稀巴烂。"
        [(0, 6, B7), (6, 6, Csh7sus4), (12, 4, Csh7)], # Bar 25 (51.72–53.79s): tension coiled -> Beat 4 (53.28s) a1_13_unfold & +2 modulation!

        # --- Section 8: Awakening +2 Dawn & Gibberlink Crystal Pocket (53.79s – 62.07s) ---
        [(0, 6, Dmaj7), (6, 4, Eadd9)],                # Bar 26 (53.79–55.86s): 5 desks snap open! Steps 10–15 CLEAR FOR GIBBERLINK (55.25–55.90s)!
        [(2, 6, Fshm9), (8, 8, E6)],                   # Bar 27 (55.86–57.93s): Step 0–1 clear tail -> 56.06s celesta reply -> Parallel Flute/Violin!
        [(0, 8, Dmaj7), (8, 8, Eadd9)],                # Bar 28 (57.93–60.00s): a1_14_harvest (58.46s) "每个AI各占一桌互不打架，"
        [(0, 8, Cshm7), (8, 8, Fshm9)],                # Bar 29 (60.00–62.07s): "干完活一秒优雅撤桌。" crisp fold-away poise

        # --- Section 9: Relic 1 / 5 Toolbox Finale (62.07s – 67.37s) ---
        [(0, 8, Bm9), (8, 4, E7sus4), (12, 4, E7)],    # Bar 30 (62.07–64.14s): a1_15_toolbox (62.62s) "第一件保命法器，稳稳入—"
        [(0, 16, Amaj9)],                              # Bar 31 (64.14–66.21s): Beat 1 (64.14s = exact "箱！" 64.13s) Radiant Amaj9 Bloom!
        [(0, 9, Amaj9)],                               # Bar 32 (66.21–67.37s): Warm lingering storybook tail (ends cleanly at step 521 = 67.37s)
    ]

    def add_notes(inst: str, bar: int, items: list[tuple[float, float, str, int]]) -> None:
        b = bar * 16
        for st, dur, pitch, vel in items:
            band.add(inst, b + st, dur, pitch, vel)

    # ==================================================================
    # 1. RESTRAINED SIGNATURE TOUHOU PHRASES (ONLY 3 STORY HIGHLIGHTS)
    # ==================================================================

    # Moment #1 — Bars 17–18 (35.17s – 39.31s): 2015 git worktree Debut
    # Original airy G-Major/E-Dorian unfolding motif — crisp, feather-light, like a clean desk popping open.
    add_notes("flute", 17, [
        (0.0, 2.0, "B5", 72),
        (2.0, 2.0, "D6", 76),
        (4.0, 4.0, "E6", 80),
        (8.0, 2.0, "D6", 74),
        (10.0, 2.0, "B5", 72),
        (12.0, 4.0, "A5", 76),
    ])
    add_notes("flute", 18, [
        (0.0, 2.0, "G5", 72),
        (2.0, 2.0, "A5", 74),
        (4.0, 4.0, "B5", 78),
        (8.0, 6.5, "E5", 70),
    ])
    add_notes("violin", 17, [
        (0.0, 8.0, "G4", 58),
        (8.0, 8.0, "F#4", 60),
    ])
    add_notes("violin", 18, [
        (0.0, 8.0, "E4", 58),
        (8.0, 6.5, "G4", 54),
    ])
    band.cc("flute",  17 * 16,      11, 86)
    band.cc("flute",  18 * 16 + 10, 11, 56)
    band.cc("violin", 17 * 16,      11, 60)
    band.cc("violin", 18 * 16 + 10, 11, 40)

    # Moment #2 — Bar 26a (53.79s – 54.96s) & Bar 27b–28 (56.38s – 60.26s):
    # 2026 Folding Desk Awakening (+2 semitone modulation to A Major / F# minor!)
    # Part 2A: Bright rising call right as the 5 desks snap open — cuts CLEANLY at step 425 (54.96s)
    #          leaving a pristine 1.04s clear air pocket for the 55.25–55.90s Gibberlink telegraph!
    add_notes("flute", 26, [
        (0.0, 2.0, "C#6", 76),
        (2.0, 2.0, "E6",  80),
        (4.0, 4.5, "F#6", 82),  # Ends cleanly at Bar 26 step 8.5 (54.89s), well before 55.25s!
    ])
    add_notes("violin", 26, [
        (0.0, 4.0, "A4",  62),
        (4.0, 4.5, "B4",  64),  # Ends cleanly at 54.89s!
    ])
    band.cc("flute",  26 * 16,     11, 90)
    band.cc("flute",  26 * 16 + 8, 11, 62)
    band.cc("violin", 26 * 16,     11, 64)
    band.cc("violin", 26 * 16 + 8, 11, 44)

    # Part 2B: Immediately after Gibberlink finishes (55.90s), Flute + Violin weave a joyful
    #          parallel two-voice harmony representing five desks working side-by-side in peace.
    add_notes("flute", 27, [
        (4.0,  4.0, "E6",  80),
        (8.0,  2.0, "C#6", 76),
        (10.0, 2.0, "B5",  74),
        (12.0, 4.0, "A5",  78),
    ])
    add_notes("flute", 28, [
        (0.0,  4.0, "F#5", 74),
        (4.0,  2.0, "A5",  76),
        (6.0,  2.0, "B5",  78),
        (8.0,  6.5, "C#6", 80),
    ])
    add_notes("violin", 27, [
        (4.0,  4.0, "A4",  64),
        (8.0,  4.0, "G#4", 62),
        (12.0, 4.0, "E5",  66),
    ])
    add_notes("violin", 28, [
        (0.0,  4.0, "D5",  64),
        (4.0,  4.0, "E5",  66),
        (8.0,  6.5, "E5",  62),
    ])
    band.cc("flute",  27 * 16 + 4,  11, 88)
    band.cc("flute",  28 * 16 + 11, 11, 56)
    band.cc("violin", 27 * 16 + 4,  11, 64)
    band.cc("violin", 28 * 16 + 11, 11, 42)

    # Moment #3 — Bars 31–32 (64.14s – 67.37s): Toolbox Finale Sign-Off (Relic 1 / 5)
    # Tender 4-note Touhou storybook cadence over radiant Amaj9 right on "稳稳入箱！" (64.13s).
    f0 = 31 * 16  # Step 496 = 64.138s (locked to 64.13s "箱！" click!)
    band.extend("flute", [
        (f0 + 0.0,  4.0, "C#6", 76),
        (f0 + 4.0,  2.0, "B5",  72),
        (f0 + 6.0,  2.0, "A5",  70),
        (f0 + 8.0, 15.5, "E6",  74),  # Soft breath out through step 519.5 (67.18s)
    ])
    band.extend("violin", [
        (f0 + 0.0,  6.0, "A4",  62),
        (f0 + 6.0,  2.0, "B4",  60),
        (f0 + 8.0, 15.5, "C#5", 64),
    ])
    band.cc("flute",  f0 + 0.0,  11, 86)
    band.cc("flute",  f0 + 14.0, 11, 66)
    band.cc("flute",  f0 + 22.0, 11, 24)
    band.cc("violin", f0 + 0.0,  11, 62)
    band.cc("violin", f0 + 14.0, 11, 46)
    band.cc("violin", f0 + 22.0, 11, 18)

    # ==================================================================
    # 2. SPARSE STORYBOOK HARP & CELESTA PUNCTUATION
    # ==================================================================

    # Bar 0: Luminous coral red-pen curtain-rise harp roll
    for i, p in enumerate(["E3", "B3", "F#4", "G4", "D5"]):
        band.add("harp", i * 0.85, 4.5, p, 60 + i * 3)

    # Bar 1: Tiny red-pen shimmer during hook hold (~2.59s)
    add_notes("celesta", 1, [(4.0, 2.4, "B5", 54), (6.5, 2.8, "E6", 50)])

    # Bar 4: Playful brass padlock "click-clack" during red-pen queue (~9.83s)
    add_notes("celesta", 4, [(12.0, 1.4, "B5", 56), (13.5, 1.4, "D6", 58), (15.0, 2.0, "G6", 54)])

    # Bar 7 (14.48s – 16.55s) & Bar 8a (16.55s – 17.59s): COMEDIC FREEZE #1 ("干瞪眼！")
    # Three dry, quizzical descending pixel-statue chimes hovering over empty air
    add_notes("celesta", 7, [
        (6.0,  2.2, "B5",  48),   # 15.26s (?)
        (10.0, 2.2, "Bb5", 44),   # 15.78s (??)
        (14.0, 2.6, "A5",  38),   # 16.29s (???)
    ])

    # Bar 11 Beat 3 (23.79s = exact "Git！" @ 23.82s!): Amber forge spark harp + celesta glint!
    for i, p in enumerate(["D4", "A4", "D5", "E5", "F#5"]):
        band.add("harp", 11 * 16 + 8.0 + i * 0.55, 3.6, p, 62 + i * 3)
    add_notes("celesta", 11, [(8.0, 2.6, "A5", 62), (10.0, 3.2, "F#6", 58)])

    # Bar 13: Crisp 0.1s magic card-flip shimmer ("零点一秒" ~28.1s = Bar 13 step 9)
    add_notes("celesta", 13, [(9.0, 1.6, "G5", 56), (10.2, 1.6, "B5", 58), (11.5, 2.4, "E6", 56)])

    # Bar 15: Quiet compile-bar wipeout sigh (~32.8s = Bar 15 step 13.5)
    add_notes("celesta", 15, [(13.5, 1.8, "E6", 50), (15.0, 2.2, "B5", 42)])

    # Bar 17: Crisp "pop-open" sparkle when the 2015 folding desk appears ("折叠桌" @ 36.80s = step 12.6)
    add_notes("celesta", 17, [(12.0, 2.2, "D6", 58), (13.5, 2.6, "F#6", 56)])

    # Bar 20b–21 (42.28s – 45.03s): COMEDIC FREEZE #2 ("积灰十年 / 人类只有一双手")
    # Faint drifting dust-mote chimes in the cobweb corner, then a feather-light harp wake-up into 2026!
    add_notes("celesta", 20, [(10.0, 2.4, "F#5", 44), (14.5, 2.6, "E5", 36)])
    add_notes("celesta", 21, [(3.5, 2.8, "B4", 30)])
    # Short warm harp lift (44.61s – 44.96s) launching 2026 AI arrival at 45.03s
    for i, p in enumerate(["B3", "E4", "G4", "B4"]):
        band.add("harp", 21 * 16 + 9.0 + i * 0.7, 2.8, p, 54 + i * 4)

    # Bar 22: Five bright AI-avatar arrival pings (subtle pentatonic cascade across reading hold)
    add_notes("celesta", 22, [
        (8.0,  1.6, "E5", 52),
        (9.5,  1.6, "G5", 54),
        (11.0, 1.6, "B5", 56),
        (12.5, 1.6, "D6", 58),
        (14.0, 2.4, "E6", 56),
    ])

    # Bar 26 Beats 1–2 (53.79s – 54.83s): Five folding desks snapping open ("啪啪啪啪啪")!
    # Ends cleanly before step 10 (55.09s) so the Gibberlink pocket is 100% spotless.
    for i, p in enumerate(["D4", "A4", "C#5", "E5", "F#5"]):
        band.add("harp", 26 * 16 + 3.5 + i * 0.8, 2.6, p, 60 + i * 3)
    add_notes("celesta", 26, [(0.0, 2.4, "F#5", 58), (4.0, 1.8, "A5", 56), (6.0, 2.0, "C#6", 58)])

    # Bar 27 Step 1.5 (56.05s): Playful 2-note crystal reply RIGHT AFTER Gibberlink ends (55.90s)!
    add_notes("celesta", 27, [(1.5, 2.0, "C#6", 54), (3.5, 2.4, "E6", 50)])

    # Bar 29: Four crisp green-check completion glints as extra desks gracefully fold away
    add_notes("celesta", 29, [(6.0, 1.8, "E6", 52), (8.0, 1.8, "C#6", 50), (10.0, 2.2, "A5", 48)])

    # Bar 30 Beats 3–4 (63.10s – 64.01s): Warm upward harp sweep carrying the relic into the toolbox
    for i, p in enumerate(["E3", "B3", "D4", "E4", "G#4", "B4"]):
        band.add("harp", 30 * 16 + 9.0 + i * 1.1, 3.2, p, 56 + i * 3)

    # Bars 31–32 (64.14s – 67.37s): Radiant Amaj9 Harp Cascade + Toolbox "Click!" Starlight Echo
    for i, p in enumerate(["A2", "E3", "A3", "B3", "C#4", "E4", "G#4", "B4", "E5"]):
        band.add("harp", f0 + i * 0.85, 7.0, p, 60 + i * 2)
    band.extend("celesta", [
        (f0 + 8.0,  3.2, "E6",  58),
        (f0 + 10.5, 3.6, "G#6", 54),
        (f0 + 13.0, 12.0, "A6", 50),  # Ends cleanly at step 521.0 = 67.37s!
    ])

    # ==================================================================
    # 3. VELVET CHAMBER ACCOMPANIMENT LOOP (BAR BY BAR)
    # ==================================================================
    for bar, segs in enumerate(bars):
        b = bar * 16

        def chord_at(step: int) -> tuple[int, list[int]] | None:
            for s0, sd, ch in segs:
                if s0 <= step < s0 + sd:
                    return ch
            return None

        is_intro    = bar <= 1
        is_redpen   = 2 <= bar <= 5
        is_friday   = bar == 6
        is_freeze1  = bar == 7
        is_wake1    = bar == 8
        is_svn      = bar == 9
        is_linus    = bar in (10, 11)
        is_dotgit   = 12 <= bar <= 14
        is_compile  = bar in (15, 16)
        is_wt2015   = bar in (17, 18)
        is_dust_in  = bar == 19
        is_freeze2  = bar == 20
        is_wake2    = bar == 21
        is_ai_rise  = bar == 22
        is_clash    = bar in (23, 24, 25)
        is_gib_bar  = bar == 26
        is_gib_out  = bar == 27
        is_harvest  = bar in (28, 29)
        is_cadence  = bar == 30
        is_fin_main = bar == 31
        is_fin_tail = bar == 32

        # --------------------------------------------------------------
        # A. Storybook Chamber Piano (Playful mid-low rhythmic pulse)
        # --------------------------------------------------------------
        if is_fin_tail:
            pass  # Sustained transparently from Bar 31 bloom
        elif is_fin_main:
            # Bar 31 (64.14s) -> Bar 32 (67.37s): Warm radiant Amaj9 arpeggio & velvety hold
            for i, p in enumerate(["A2", "E3", "B3", "C#4", "E4", "A4"]):
                band.add("piano", f0 + i * 1.1, 16.0 - i * 0.7, p, 66 - i)
            for p in ("A2", "E3", "A3", "B3", "C#4"):
                band.add("piano", f0 + 9.0, 16.0, p, 58)  # Ends cleanly at step 521.0 = 67.37s
            band.cc("piano", f0 + 0.0,  11, 84)
            band.cc("piano", f0 + 15.0, 11, 60)
            band.cc("piano", f0 + 23.0, 11, 22)
        elif is_freeze1:
            # Bar 7 Beat 1 (14.48s = "干瞪眼！"): Single cheeky staccato B7 punch -> TOTAL SILENCE!
            band.add("piano", b + 0, 1.3, "B2", 68)
            for p in ("F#3", "A3", "D#4"):
                band.add("piano", b + 0, 1.1, p, 62)
        elif is_wake1:
            # Bar 8 steps 0–7 stay FROZEN; resume warmly at Beat 3 (17.59s = a1_05_svn)
            for i in range(4):
                s = 8 + i * 2
                ch = chord_at(s)
                if not ch:
                    continue
                r, notes = ch
                pat = [notes[0], notes[1], notes[2], notes[3]]
                band.add("piano", b + s, 1.8, pat[i], 60 if i % 2 == 0 else 50)
                if s == 8:
                    band.add("piano", b + s, 3.8, r, 64)
        elif is_freeze2:
            # Bar 20 Beats 1–2 (41.38–42.16s): Dry playful shrug into dead stop on Beat 2 ("两份！")
            for s in (0, 2):
                ch = chord_at(s)
                if ch:
                    r, notes = ch
                    band.add("piano", b + s, 1.2, r if s == 0 else notes[1], 60)
                    band.add("piano", b + s, 1.0, notes[2], 54)
            # Beat 2 (41.90s) dry detached cadence stop -> total silence from 42.16s onward!
            band.add("piano", b + 4, 1.4, "B2", 66)
            for p in ("F#3", "A3", "D#4"):
                band.add("piano", b + 4, 1.2, p, 58)
        elif is_wake2:
            # Bar 21 steps 0–11 stay silent for dust gag; crisp Beat 4 (45.00s) wake-up into 2026 AI!
            ch = chord_at(12)
            if ch:
                r, notes = ch
                band.add("piano", b + 12, 3.6, r, 64)
                band.add("piano", b + 12, 1.6, notes[0], 58)
                band.add("piano", b + 14, 1.6, notes[2], 54)
        elif is_gib_bar:
            # Bar 26 Beats 1–2 (53.79–54.83s): Bright awakening pulse -> CUTS CLEANLY at step 9.5 (55.02s)!
            for i in range(5):
                s = i * 2
                ch = chord_at(s)
                if not ch:
                    continue
                r, notes = ch
                dur = 1.4 if i == 4 else 1.7
                band.add("piano", b + s, dur, notes[i % 4], 64 if i % 2 == 0 else 56)
                if s in (0, 6):
                    band.add("piano", b + s, 3.0 if s == 0 else 3.2, r, 66)
        elif is_gib_out:
            # Bar 27 steps 0–1 stay OPEN for Gibberlink tail; softly re-enter on step 2 (56.12s)!
            for i in range(1, 8):
                s = i * 2
                ch = chord_at(s)
                if not ch:
                    continue
                r, notes = ch
                pat = [notes[0], notes[2], notes[1], notes[3], notes[0], notes[2], notes[1], notes[3]]
                band.add("piano", b + s, 1.8, pat[i], 62 if i % 2 == 0 else 52)
                if s in (2, 8):
                    band.add("piano", b + s, 3.8, r, 64)
        elif is_redpen or is_friday:
            # Playful detached "red-pen queue" chamber bounce (staccato alternating bass + upper dyads)
            for i in range(8):
                s = i * 2
                ch = chord_at(s)
                if not ch:
                    continue
                r, notes = ch
                if i % 2 == 0:
                    band.add("piano", b + s, 1.3, r, 62)
                    band.add("piano", b + s, 1.1, notes[0], 54)
                else:
                    band.add("piano", b + s, 1.0, notes[1], 52)
                    band.add("piano", b + s, 1.0, notes[2], 50)
        elif is_linus or is_clash:
            # Tightened, crisp rhythmic drive (Linus furious typing / 5 AI file clash) — mid-low register!
            for i in range(8):
                s = i * 2
                ch = chord_at(s)
                if not ch:
                    continue
                r, notes = ch
                # Subtle syncopated 16th typewriter flick on Beat 2.5 & 4.5 during Bar 11 / Bar 24
                pat = [notes[0], notes[2], notes[1], notes[3]]
                band.add("piano", b + s, 1.4, pat[i % 4], 66 if i % 2 == 0 else 56)
                if (bar in (11, 24)) and s in (4, 12):
                    band.add("piano", b + s + 1, 0.9, notes[(i + 1) % 4], 48)
                if s in (0, 8) or (bar == 25 and s in (6, 12)):
                    band.add("piano", b + s, 3.4, r, 70)
        else:
            # Warm airy Touhou chamber accompaniment (Intro, SVN, DotGit, Compile, Worktree 2015, Dust-in, AI rise, Harvest, Cadence)
            vel_hi = 64 if (is_wt2015 or is_harvest or is_cadence) else 60
            vel_lo = vel_hi - 10
            for i in range(8):
                s = i * 2
                ch = chord_at(s)
                if not ch:
                    continue
                r, notes = ch
                # Original airy broken contour: 0 -> 2 -> 1 -> 3 (lighter, bouncier than Act 3)
                pat = [notes[0], notes[2], notes[1], notes[3], notes[0], notes[2], notes[3], notes[1]]
                band.add("piano", b + s, 1.8, pat[i], vel_hi if i % 2 == 0 else vel_lo)
                if s in (0, 8):
                    band.add("piano", b + s, 3.8, r, vel_hi + 2)

        # --------------------------------------------------------------
        # B. Gentle Harp Thread Plucks (Airy harmonic shimmer)
        # --------------------------------------------------------------
        if is_redpen or is_dotgit or is_wt2015 or is_ai_rise or is_harvest or is_cadence:
            for s0, _, ch in segs:
                _, notes = ch
                band.add("harp", b + s0,       3.0, notes[1], 54)
                band.add("harp", b + s0 + 2.0, 3.0, notes[3], 50)
        elif is_gib_out:
            # Soft harp re-entry on Beat 3 after Gibberlink pocket
            ch = chord_at(8)
            if ch:
                band.add("harp", b + 8,  3.2, ch[1][1], 56)
                band.add("harp", b + 10, 3.2, ch[1][3], 52)

        # --------------------------------------------------------------
        # C. Velvet Symphonic Strings (Low-mid cushion strictly under C5)
        # --------------------------------------------------------------
        if is_friday or is_freeze1 or is_dust_in or is_freeze2 or is_wake2 or is_fin_tail:
            pass  # Step out cleanly for dry comedic air & pauses
        elif is_fin_main:
            # Radiant warm Amaj9 strings cushion fading smoothly to 67.37s
            for p in ("A2", "E3", "A3", "C#4", "E4"):
                band.add("strings", f0, 25.0, p, 68)  # Ends cleanly at step 521.0 = 67.37s
            band.cc("strings", f0 + 0.0,  11, 72)
            band.cc("strings", f0 + 8.0,  11, 80)
            band.cc("strings", f0 + 16.0, 11, 50)
            band.cc("strings", f0 + 24.0, 11, 16)
        elif is_gib_bar:
            # Brief warm awakening bloom on Beats 1–2 -> CUTS CLEANLY at step 9.0 (54.96s) for Gibberlink!
            band.cc("strings", b,     11, 74)
            band.cc("strings", b + 8, 11, 46)
            for p in ("D3", "A3", "F#4"):
                band.add("strings", b + 0, 5.8, p, 62)
            for p in ("E3", "B3", "G#4"):
                band.add("strings", b + 6, 3.0, p, 60)
        elif is_gib_out:
            # Stay out through step 3; re-enter tenderly at step 4 (56.38s) with parallel Flute/Violin
            ch = chord_at(4)
            if ch:
                band.cc("strings", b + 4, 11, 70)
                for n in (ch[1][0], ch[1][2]):
                    band.add("strings", b + 4, 3.8, n, 60)
            ch2 = chord_at(8)
            if ch2:
                for n in (ch2[1][0], ch2[1][2]):
                    band.add("strings", b + 8, 7.6, n, 62)
        elif is_clash:
            band.cc("strings", b, 11, 74 if bar == 24 else 70)
            if bar == 25:
                band.cc("strings", b + 10, 11, 82)
            for s0, sd, ch in segs:
                for n in (ch[1][0], ch[1][1], ch[1][2]):
                    band.add("strings", b + s0, sd - 0.3, n, 66)
        elif is_intro or is_wake1 or is_svn or is_linus or is_compile or is_wt2015 or is_harvest or is_cadence:
            base_cc = 72 if (is_wt2015 or is_harvest or is_cadence) else 64
            band.cc("strings", b, 11, base_cc)
            for s0, sd, ch in segs:
                tri = ch[1]
                for n in (tri[0], tri[2]):
                    band.add("strings", b + s0, sd - 0.35, n, 62 if is_wt2015 or is_harvest else 56)

        # --------------------------------------------------------------
        # D. Warm Grounded Electric Bass (Gentle chamber heartbeat)
        # --------------------------------------------------------------
        if is_fin_tail or bar == 0:
            pass  # Let opening bar float lightly on piano + harp
        elif is_fin_main:
            band.add("bass", f0, 23.0, "A2", 74)
            band.cc("bass", f0 + 0.0,  11, 76)
            band.cc("bass", f0 + 16.0, 11, 42)
        elif is_freeze1:
            # Bar 7: Crisp B2 stop on Beat 1 ("干瞪眼！"), then total silence!
            band.add("bass", b + 0, 1.6, "B2", 68)
        elif is_wake1:
            # Bar 8: Gentle pickup at step 6 (17.33s) into Beat 3 (17.59s = a1_05_svn)
            band.extend("bass", [
                (b + 6,  1.6, "B2", 52),
                (b + 8,  4.5, "E2", 64),
                (b + 14, 1.8, "B2", 56),
            ])
        elif is_freeze2:
            # Bar 20: Dry half-cadence landing at Beat 2 -> one soft shrugging sigh during cobweb hold
            band.extend("bass", [
                (b + 0,  3.2, "F#2", 62),
                (b + 4,  1.8, "B2",  66),
                (b + 12, 2.2, "B2",  46),  # Quiet comedic shrug (42.93s)
            ])
        elif is_wake2:
            # Bar 21: One faint concluding shrug at step 2 (43.71s), then clean wake-up on Beat 4 (45.00s)
            band.extend("bass", [
                (b + 2,  2.2, "F#2", 42),
                (b + 12, 3.6, "E2",  64),
            ])
        elif is_gib_bar:
            # Bar 26: Warm low anchor — stays softly grounded on low E2 during Gibberlink pocket (zero interference!)
            band.extend("bass", [
                (b + 0,  5.5, "D2", 70),
                (b + 6,  4.0, "E2", 68),
                (b + 10, 5.5, "E2", 52),  # Gentle low pillow under 55.25–55.90s high-freq chirp
            ])
        elif is_gib_out:
            band.extend("bass", [
                (b + 2,  5.0, "F#2", 68),
                (b + 8,  4.5, "E2",  68),
                (b + 14, 1.8, "B2",  60),
            ])
        elif bar == 1:
            band.add("bass", b + 8, 6.0, "B2", 60)
        else:
            for s0, sd, ch in segs:
                r = ch[0] if ch[0] <= 46 else ch[0] - 12
                vel = 72 if (is_linus or is_clash or is_wt2015 or is_harvest) else 64
                if sd >= 16:
                    band.extend("bass", [
                        (b + 0,  4.2, r,     vel),
                        (b + 6,  1.8, r + 7, vel - 10),
                        (b + 8,  4.2, r,     vel - 4),
                        (b + 12, 3.0, r + 5, vel - 8),
                    ])
                elif sd >= 8:
                    band.extend("bass", [
                        (b + s0,     4.2, r,     vel),
                        (b + s0 + 6, 1.8, r + 7, vel - 10),
                    ])
                else:
                    band.add("bass", b + s0, sd - 0.35, r, vel)

        # --------------------------------------------------------------
        # E. Sparse Orchestral Timpani (Tasteful dramatic punctuation only)
        # --------------------------------------------------------------
        if bar == 11:
            # 23.79s "Git！" amber anvil strike
            band.add("timpani", b + 8, 3.5, "D3", 74)
        elif bar == 24:
            # Subtle tension heartbeat during 5-AI clash
            band.extend("timpani", [(b + 0, 2.2, "C3", 66), (b + 8, 2.2, "F#2", 68)])
        elif bar == 25:
            # Coiled pickup into +2 dawn
            band.extend("timpani", [(b + 0, 2.0, "B2", 68), (b + 12, 2.5, "C#3", 74)])
        elif bar == 26:
            band.add("timpani", b + 0, 3.0, "D3", 74)
        elif is_fin_main:
            # Soft warm closing bloom right on 64.14s "箱！"
            band.add("timpani", f0, 9.0, "A2", 72)

        # --------------------------------------------------------------
        # F. Light Chamber Percussion (Brushed bounce + clockwork woodblock)
        # --------------------------------------------------------------
        if is_fin_tail or bar == 0:
            pass
        elif bar == 1:
            # Feather-light closed-hat pickup into 1972 Bell Labs
            band.extend("drums", [(b + 12, 0.3, 42, 46), (b + 14, 0.3, 42, 52)])
        elif is_freeze1:
            # Bar 7: Dry Beat 1 stop -> three faint, funny office-clock woodblock ticks in the deadpan freeze!
            band.extend("drums", [
                (b + 0,  0.4, 36, 66), (b + 0, 0.35, 37, 64),
                (b + 6,  0.2, 76, 42),   # tick (15.26s)
                (b + 10, 0.2, 77, 38),   # tock (15.78s)
                (b + 14, 0.2, 76, 36),   # tick (16.29s)
            ])
        elif is_wake1:
            # Stay frozen through Beat 2 -> soft kick + hat wake-up at Beat 3 (17.59s = a1_05_svn)
            band.extend("drums", [
                (b + 8,  0.4, 36, 64), (b + 12, 0.35, 37, 60),
                (b + 8,  0.3, 42, 50), (b + 10, 0.3, 42, 40),
                (b + 12, 0.3, 42, 50), (b + 14, 0.3, 42, 42),
            ])
        elif is_freeze2:
            # Bar 20: Dry punch at Beat 2 ("两份！") -> complete percussion silence for cobweb dust!
            band.extend("drums", [
                (b + 0, 0.4, 36, 62), (b + 2, 0.3, 42, 42),
                (b + 4, 0.4, 36, 66), (b + 4, 0.35, 37, 64),
            ])
        elif is_wake2:
            # Stay silent through Beat 3 -> feather pickup at Beat 4 (45.00s) into 2026 AI!
            band.extend("drums", [(b + 12, 0.3, 42, 48), (b + 14, 0.3, 42, 54)])
        elif is_gib_bar:
            # Bar 26 Beats 1–2: Bright dawn touch + 5 crisp desk-snap ticks -> DEAD QUIET from step 9 (54.96s) for Gibberlink!
            band.extend("drums", [
                (b + 0, 0.5, 36, 72), (b + 0, 0.7, 51, 64),
                (b + 4, 0.35, 37, 64),
                (b + 0, 0.3, 42, 52), (b + 2, 0.3, 42, 42),
                (b + 4, 0.3, 42, 50), (b + 6, 0.3, 42, 42),
                (b + 8, 0.3, 42, 44),
            ])
        elif is_gib_out:
            # Stay clear on steps 0–1; softly glide back on step 4 (56.38s) with light tambourine air
            band.extend("drums", [
                (b + 4,  0.35, 37, 62), (b + 8, 0.4, 36, 66), (b + 12, 0.35, 37, 66),
                (b + 4,  0.3,  42, 48), (b + 6, 0.3, 42, 40), (b + 8,  0.3, 42, 52),
                (b + 10, 0.3,  42, 42), (b + 12, 0.3, 42, 52), (b + 14, 0.3, 42, 44),
                (b + 6,  0.3,  54, 42), (b + 14, 0.3, 54, 44),
            ])
        elif is_fin_main:
            # Single warm kick + ride shimmer on 64.14s "箱！", then completely open sky!
            band.extend("drums", [(f0, 0.6, 36, 70), (f0, 0.8, 51, 64)])
        else:
            # Light storybook chamber groove: soft kick, warm side-stick, whisper 8th closed hi-hat
            k_vel = 72 if (is_linus or is_clash or is_wt2015 or is_harvest) else 64
            s_vel = 68 if (is_wt2015 or is_harvest) else 62
            band.extend("drums", [
                (b + 0,  0.4,  36, k_vel),
                (b + 4,  0.35, 37, s_vel),
                (b + 12, 0.35, 37, s_vel + 2),
            ])
            if not is_friday and not is_dust_in:
                band.add("drums", b + 8, 0.4, 36, k_vel - 6)
            if is_redpen or is_wt2015 or is_harvest:
                band.add("drums", b + 6, 0.35, 36, k_vel - 14)  # Light bouncy syncopation
            # Whisper 8th closed hi-hat
            for h in range(0, 16, 2):
                band.add("drums", b + h, 0.3, 42, 54 if h % 4 == 0 else 42)
                # Subtle playful woodblock touch during 1972 red-pen queue (Bars 2–4)
                if bar in (2, 3, 4) and h == 10:
                    band.add("drums", b + h, 0.2, 76, 44)
                # Gentle tambourine sparkle ONLY on 2015 Worktree debut & 2026 Harvest
                if bar in (17, 28) and h % 4 == 2:
                    band.add("drums", b + h, 0.3, 54, 44)
            if bar == 17:
                band.add("drums", b + 0, 0.7, 51, 62)  # Warm ride sheen on 2015 Worktree debut

    dur = band.save(out_mid)
    print(f"[compose] saved Act 1 worktree Touhou chamber score: {out_mid} ({dur:.4f}s @ {BPM:.0f} BPM)")
    return dur


if __name__ == "__main__":
    out = (
        Path(sys.argv[1])
        if len(sys.argv) > 1
        else Path(__file__).resolve().parents[2] / "out" / "act1_worktree" / "music.mid"
    )
    compose(out)
