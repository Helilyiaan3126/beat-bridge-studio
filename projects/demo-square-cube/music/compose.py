#!/usr/bin/env python3
"""
Bespoke Touhou 14 (Shining Needle Castle / Little Princess) score vibed directly
from projects/demo-square-cube/rhythm.md + the rendered video.
Uses only the thin TouhouBand soundbank helper (zero song-structure framework).
"""
from __future__ import annotations

import sys
from pathlib import Path

from tools.touhou_kit import TouhouBand


def compose(out_mid: Path) -> None:
    band = TouhouBand(bpm=170)

    # 28-bar custom emotional arc vibed straight from rhythm.md:
    #  0- 3: Crystalline intro (Em - C - D - B7)
    #  4- 7: Agile violin wind-tunnel verse (Em - C - D - Bm)
    #  8-11: Heroic 3D cube build (C - D - Em - B7)
    # 12-15: First E-minor chorus (C - D - G - Em)
    # 16-19: Miracle Mallet music-box breakdown (Am - Em - F#dim - B7) — drums & bass drop out!
    # 20-21: Timpani march + C7 pivot modulation (C - C7)
    # 22-25: F-minor (+1 semitone!) Scale-of-Life climax (Db - Eb - Ab - Fm)
    # 26-27: Golden leaf finale & harp flourish (C7 - Fm)
    Em, C, D, Bm, B7 = (40, [64, 67, 71]), (48, [60, 64, 67]), (50, [62, 66, 69]), (47, [59, 62, 66]), (47, [59, 63, 66])
    G, Am, Fsh_dim = (43, [55, 59, 62]), (45, [57, 60, 64]), (42, [57, 60, 66])
    C7_piv = (48, [60, 64, 70])
    up = lambda c: (c[0] + 1, [n + 1 for n in c[1]])
    Db, Eb, Ab, Fm, C7 = up(C), up(D), up(G), up(Em), up(B7)

    chords = [
        Em, C, D, B7,
        Em, C, D, Bm,
        C, D, Em, B7,
        C, D, G, Em,
        Am, Em, Fsh_dim, B7,
        C, C7_piv,
        Db, Eb, Ab, Fm,
        C7, Fm,
    ]

    # Bespoke hand-crafted melody phrases matching each scene's emotional contour
    melody = {
        # Intro fanfare pickup (bars 2-3)
        2: ("zunpet", [(0,3,74,102),(3,1,76,96),(4,2,78,106),(6,2,81,110),(8,6,78,108),(14,2,76,100)]),
        3: ("zunpet", [(0,3,75,112),(3,1,76,106),(4,2,78,114),(6,2,81,118),(8,4,83,122),(12,2,81,114),(14,2,78,114)]),
        # Wind-tunnel agile Solo Violin (bars 4-7)
        4: ("violin", [(0,3,76,112),(3,1,78,102),(4,2,79,110),(6,2,83,116),(8,3,79,110),(11,1,78,102),(12,2,76,108),(14,2,74,104)]),
        5: ("violin", [(0,3,72,110),(3,1,74,102),(4,2,76,110),(6,2,79,114),(8,6,76,112),(14,2,74,102)]),
        6: ("violin", [(0,3,74,112),(3,1,76,104),(4,2,78,112),(6,2,81,116),(8,4,78,112),(12,2,76,106),(14,2,74,104)]),
        7: ("violin", [(0,6,71,108),(6,2,74,104),(8,4,78,112),(12,2,76,104),(14,2,74,104)]),
        # 3D Cube heroic build (bars 8-11)
        8: ("build", [(0,6,79,118),(6,2,76,110),(8,4,79,118),(12,2,81,114),(14,2,83,118)]),
        9: ("build", [(0,6,81,120),(6,2,78,112),(8,4,81,120),(12,2,83,118),(14,2,86,122)]),
        10: ("build", [(0,6,83,122),(6,2,79,114),(8,2,83,120),(10,2,84,122),(12,4,83,120)]),
        11: ("build", [(0,3,78,124),(3,1,79,118),(4,2,81,124),(6,2,83,126),(8,4,87,127),(12,4,83,124)]),
        # First E-minor Chorus (bars 12-15)
        12: ("chorus", [(0,6,84,127),(6,2,83,120),(8,2,79,122),(10,2,76,120),(12,2,79,118),(14,2,83,122)]),
        13: ("chorus", [(0,6,86,126),(6,2,83,120),(8,2,81,120),(10,2,78,118),(12,4,74,118)]),
        14: ("chorus", [(0,3,79,124),(3,1,81,118),(4,2,83,124),(6,2,86,127),(8,4,88,127),(12,2,86,122),(14,2,83,120)]),
        15: ("chorus", [(0,6,83,126),(6,2,81,120),(8,4,79,122),(12,2,76,116),(14,2,79,118)]),
        # Miracle Mallet Music-Box Breakdown (bars 16-19)
        16: ("breakdown", [(0,6,84,96),(6,2,83,90),(8,4,81,94),(12,4,76,88)]),
        17: ("breakdown", [(0,6,79,94),(6,2,78,88),(8,4,76,92),(12,4,71,86)]),
        18: ("breakdown", [(0,4,72,92),(4,4,76,96),(8,4,81,100),(12,4,79,96)]),
        19: ("breakdown", [(0,6,78,98),(6,2,79,94),(8,4,78,96),(12,4,75,94)]),
        # March & C7 Modulation Launch (bars 20-21)
        20: ("march", [(0,4,76,112),(4,4,79,116),(8,4,83,120),(12,4,84,122)]),
        21: ("pivot", [(0,4,84,124),(4,4,86,125),(8,4,88,126),(12,4,91,127)]),
        # F-minor (+1 semitone!) Climax Chorus (bars 22-25)
        22: ("chorus", [(0,6,85,127),(6,2,84,122),(8,2,80,124),(10,2,77,122),(12,2,80,120),(14,2,84,124)]),
        23: ("chorus", [(0,6,87,127),(6,2,84,122),(8,2,82,122),(10,2,79,120),(12,4,75,120)]),
        24: ("chorus", [(0,3,80,126),(3,1,82,120),(4,2,84,126),(6,2,87,127),(8,4,89,127),(12,2,87,124),(14,2,84,122)]),
        25: ("chorus", [(0,6,84,127),(6,2,82,122),(8,4,80,124),(12,2,77,118),(14,2,80,120)]),
        # Finale C7 -> Radiant Fm (bars 26-27)
        26: ("chorus", [(0,3,82,127),(3,1,84,122),(4,2,85,127),(6,2,88,127),(8,4,91,127),(12,4,88,126)]),
        27: ("chorus", [(0,16,89,127)]),
    }

    for bar, (root, tri) in enumerate(chords):
        b = bar * 16
        is_intro = bar < 4
        is_verse = 4 <= bar <= 7
        is_build = 8 <= bar <= 11
        is_breakdown = 16 <= bar <= 19
        is_march = bar in (20, 21)
        is_chorus = (12 <= bar <= 15) or (22 <= bar <= 27)
        is_last = bar == 27

        # 1. Lead voices
        if bar in melody:
            role, notes = melody[bar]
            for st, dur, n, v in notes:
                if role == "zunpet":
                    band.add("zunpet", b + st, dur, n, v)
                elif role == "violin":
                    band.add("violin", b + st, dur, n, v)
                    if bar % 2 == 1 and st >= 8:
                        band.add("zunpet", b + st, dur, n, int(v * 0.88))
                    if st in (10, 12, 14):
                        band.add("flute", b + st, dur, min(96, n + 12), int(v * 0.65))
                elif role == "build":
                    band.add("zunpet", b + st, dur, n, v)
                    band.add("synth_brass", b + st, dur, n - 12 if n >= 84 else n, int(v * 0.70))
                    if st in (0, 8, 12):
                        band.add("violin", b + st, dur, n, int(v * 0.84))
                elif role == "breakdown":
                    band.add("violin", b + st, dur, n, v)
                elif role in ("march", "pivot"):
                    band.add("violin", b + st, dur, n, v)
                    band.add("zunpet", b + st, dur, n, v)
                    if role == "pivot":
                        band.add("synth_brass", b + st, dur, n - 12, 92)
                elif role == "chorus":
                    band.add("zunpet", b + st, dur, n, v)
                    band.add("synth_brass", b + st, dur, n - 12 if n >= 84 else n, int(v * 0.75))
                    band.add("violin", b + st, dur, n, int(v * 0.92))
                    band.add("flute", b + st, dur, min(98, n + 12), int(v * 0.72))

        # 2. Piano
        if is_last:
            for i, n in enumerate([65, 68, 72, 77, 80, 84, 89, 92, 96, 101]):
                band.add("piano", b + i * 0.5, 2.0, n, 104 + i * 2)
            for n in (53, 65, 72, 77, 80, 89):
                band.add("piano", b + 6, 10, n, 122)
        elif bar < 2:
            arp = [tri[0], tri[1], tri[2], tri[0] + 12, tri[2], tri[1], tri[2], tri[0] + 12]
            for i in range(16):
                band.add("piano", b + i, 1.5, arp[i % 8], 84 if i % 4 == 0 else 68)
            band.extend("piano", [(b, 8, root + 12, 82), (b + 8, 8, root + 12, 78)])
        elif is_breakdown:
            arp = [tri[0], tri[1], tri[2], tri[0] + 12, tri[2], tri[1], tri[2], tri[1]]
            for i in range(8):
                band.add("piano", b + i * 2, 2.6, arp[i], 76 if i % 4 == 0 else 62)
            band.add("piano", b, 14, root + 12, 74)
        elif is_march:
            for i in range(8):
                for n in tri:
                    band.add("piano", b + i * 2, 1.4, n + 12, 102 + (bar - 20) * 10)
                band.add("piano", b + i * 2, 1.4, root + 12, 100 + (bar - 20) * 8)
        else:
            arp = [tri[0], tri[1], tri[2], tri[0] + 12, tri[1] + 12, tri[2] + 12, tri[1] + 12, tri[0] + 12]
            oct_up = 12 if is_chorus else 0
            for i in range(16):
                band.add("piano", b + i, 1.25, arp[i % 8] + oct_up, min(124, (100 if i % 4 == 0 else 80) + (12 if is_chorus else 0)))
            for beat in ([0, 3, 6, 8, 12] if is_chorus else [0, 4, 8, 12]):
                band.add("piano", b + beat, 2.4, root + 12, 102 if is_chorus else 90)

        # 3. Symphonic Strings with CC11 breathing swells
        if is_last:
            for n in (53, 65, 72, 77, 80, 89):
                band.add("strings", b, 16, n, 122)
        elif is_breakdown:
            for n in (tri[0], tri[2]):
                band.add("strings", b, 15.6, n, 64)
            band.cc("strings", b, 11, 76); band.cc("strings", b + 8, 11, 90)
        elif is_verse:
            for s in (0, 3, 6, 8, 12):
                for n in (tri[0], tri[2]):
                    band.add("strings", b + s, 1.8, n, 88)
        else:
            voicing = (tri[0], tri[1], tri[2], tri[0] + 12, tri[2] + 12) if is_chorus else (tri[0], tri[1], tri[2])
            for n in voicing:
                band.add("strings", b, 15.6, n, 110 if is_chorus else 96)
            band.cc("strings", b, 11, 104 if is_chorus else 96); band.cc("strings", b + 6, 11, 124 if is_chorus else 114)

        # 4. Celesta, Harp & Harpsichord crystal textures
        if is_last:
            band.extend("celesta", [(b, 12, 89, 116), (b + 2, 10, 96, 118), (b + 4, 8, 101, 120)])
        elif bar < 2 or is_breakdown:
            pat = [tri[2] + 12, tri[1] + 12, tri[0] + 24, tri[2] + 12, tri[1] + 12, tri[0] + 12, tri[2] + 12, tri[0] + 24]
            for i in range(8):
                band.add("celesta", b + i * 2, 2.2, pat[i], 96 if is_breakdown else 88)
        elif is_chorus:
            band.extend("celesta", [(b, 4, tri[2] + 24, 100), (b + 6, 2, tri[1] + 24, 90), (b + 8, 4, tri[0] + 24, 102)])

        if bar in (0, 11, 15, 21, 26):
            scale_h = [tri[0], tri[1], tri[2], tri[0] + 12, tri[1] + 12, tri[2] + 12, tri[0] + 24, tri[1] + 24]
            off = 0 if bar == 0 else 8
            for i, n in enumerate(scale_h):
                band.add("harp", b + off + i, 3.0, n, 92 + i * 3)
        elif is_breakdown:
            for beat in (0, 8):
                for i, n in enumerate([tri[0], tri[1], tri[2], tri[0] + 12]):
                    band.add("harp", b + beat + i * 1.5, 3.5, n, 84)

        if (is_verse or is_build or is_chorus) and not is_last:
            for i in range(0, 16, 2):
                band.add("harpsi", b + i, 1.0, tri[(i // 2) % 3] + (12 if i % 4 == 2 else 0), 84 if is_chorus else 72)

        # 5. Bouncy Bass, Timpani, Subtle Chorus Guitar
        if not is_breakdown and bar >= 2:
            r = root if root <= 44 else root - 12
            if is_last:
                band.add("bass", b, 16, r, 120)
            elif is_intro or is_march:
                for i in range(8):
                    band.add("bass", b + i * 2, 1.6, r + (12 if i % 4 == 3 else 0), 108)
            else:
                nxt = chords[(bar + 1) % len(chords)][0]
                nr = nxt if nxt <= 44 else nxt - 12
                for i, n in enumerate([r, r + 12, r, r + 12, r + 7, r + 12, r + 5, nr - 1 if nr > r else nr + 1]):
                    band.add("bass", b + i * 2, 1.6, n, (116 if i % 2 == 0 else 104) if is_chorus else 102)

        rt = root if root <= 48 else root - 12
        if bar in (3, 11, 21):
            for i in range(8, 16):
                band.add("timpani", b + i, 0.9, rt, 80 + (i - 8) * 6)
        elif bar == 20:
            for beat in (0, 6, 8, 12):
                band.add("timpani", b + beat, 2.0, rt, 102)
        elif bar in (12, 22, 26):
            band.extend("timpani", [(b, 2.5, rt, 114), (b + 8, 2.5, rt, 108)])
        elif is_last:
            band.add("timpani", b, 8.0, rt, 124)

        if is_chorus:
            rg = root if root >= 43 else root + 12
            if is_last:
                for n in (rg, rg + 7, rg + 12):
                    band.add("guitar", b, 14, n, 96)
            else:
                for s in (0, 6, 8, 12, 14):
                    for n in (rg, rg + 7):
                        band.add("guitar", b + s, 1.6, n, 86 if s in (0, 8) else 74)

        # 6. Touhou 14 DDC Drums
        if is_breakdown:
            if bar == 16:
                band.add("drums", b, 1.0, 49, 90)
        elif bar == 0:
            band.add("drums", b, 1.0, 49, 74)
        elif bar == 2:
            band.extend("drums", [(b, 0.5, 36, 92), (b + 8, 0.5, 36, 96), (b + 12, 0.5, 45, 88)])
        elif bar == 3:
            for i in range(8):
                band.add("drums", b + i, 0.4, 38 if i % 2 == 1 else 36, 96 + i * 3)
            for off, d in [(8,50),(9,50),(10,48),(11,48),(12,47),(13,45),(14,43),(15,38)]:
                band.add("drums", b + off, 0.4, d, 118)
        elif bar == 20:
            band.extend("drums", [(b, 0.5, 36, 104), (b + 8, 0.5, 36, 108)])
            for s in (0, 2, 4, 6, 8, 10, 12, 13, 14, 15):
                band.add("drums", b + s, 0.35, 38, 106 if s % 4 == 0 else 86)
        elif bar == 21:
            for i in range(16):
                band.add("drums", b + i * 0.5, 0.3, 38, min(125, 96 + i * 2))
            for idx_f, (off, d) in enumerate([
                (8,38),(8.5,38),(9,50),(9.5,50),(10,48),(10.5,48),(11,47),(11.5,47),
                (12,45),(12.5,45),(13,43),(13.5,43),(14,38),(14.5,38),(15,38),(15.5,36),
            ]):
                band.add("drums", b + off, 0.28, d, min(127, 108 + idx_f))
        elif is_last:
            band.extend("drums", [(b, 1, 36, 126), (b, 1, 49, 126), (b, 1, 57, 122), (b, 1, 38, 118)])
        elif bar >= 4:
            if bar in (4, 8, 12, 22, 26):
                band.extend("drums", [(b, 0.5, 49, 122 if is_chorus else 112), (b, 0.5, 57, 108 if is_chorus else 96)])
            kicks = [0, 2, 6, 8, 10, 11, 14] if is_chorus else ([0, 3, 6, 8, 10, 14] if is_build else [0, 6, 8, 14])
            for k in kicks:
                band.add("drums", b + k, 0.4, 36, 118 if (is_chorus and k in (0, 8)) else 102)
            band.extend("drums", [(b + 4, 0.45, 38, 120 if is_chorus else 110), (b + 12, 0.45, 38, 122 if is_chorus else 112)])
            for g in ((3, 7, 15) if is_chorus else (7, 15)):
                band.add("drums", b + g, 0.3, 38, 58)
            is_fill = bar in (7, 11, 15, 25, 26)
            for h in range(0, 16, 2):
                if is_fill and h >= 8:
                    continue
                if is_chorus:
                    band.add("drums", b + h, 0.4, 53 if h % 4 == 0 else 51, 96 if h % 4 == 0 else 78)
                    band.add("drums", b + h, 0.35, 54, 88 if h % 4 == 2 else 64)
                else:
                    band.add("drums", b + h, 0.38, 46 if h in (6, 14) else 42, 90 if h % 4 == 0 else 68)
            if is_fill:
                for idx_f, (off, d) in enumerate([
                    (8,38),(8.5,38),(9,50),(9.5,48),(10,48),(10.5,47),(11,47),(11.5,45),
                    (12,38),(12.5,36),(13,50),(13.5,47),(14,45),(14.5,43),(15,38),(15.5,38),
                ]):
                    band.add("drums", b + off, 0.28, d, min(127, 102 + idx_f * 2))

    dur = band.save(out_mid)
    print(f"[compose] saved bespoke Little Princess score: {out_mid} ({dur:.2f}s @ 170 BPM)")


if __name__ == "__main__":
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "out" / "music.mid"
    compose(out)
