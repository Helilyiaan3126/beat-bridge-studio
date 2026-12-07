"""
Ultra-thin Touhou 14 (Shining Needle Castle / Little Princess) 11-Piece MIDI Soundbank Toolkit.
NO song-structure framework, NO mood enums — just pre-tuned Roland GS / GeneralUser-GS instruments,
authentic ZUNpet / Solo Violin delayed vibrato, and clean MIDI export so any composer can vibe freely.
"""
from __future__ import annotations

from pathlib import Path

import mido

TPB = 480
S16 = TPB // 4  # 120 ticks per 16th note

_NOTE_PC = {
    "C": 0, "C#": 1, "Db": 1, "D": 2, "D#": 3, "Eb": 3,
    "E": 4, "F": 5, "F#": 6, "Gb": 6, "G": 7, "G#": 8,
    "Ab": 8, "A": 9, "A#": 10, "Bb": 10, "B": 11,
}

# Pre-tuned Touhou 14 DDC orchestral band patch & stereo stage presets
# (channel, gm_program, pan, reverb, chorus, volume, label)
INSTRUMENTS: dict[str, tuple[int, int | None, int, int, int, int, str]] = {
    "zunpet":      (0,  56, 62, 70, 44, 122, "ZUNpet Trumpet"),
    "synth_brass": (1,  62, 68, 74, 52,  74, "ZUNpet Synth Brass Layer"),
    "violin":      (2,  40, 48, 78, 38, 112, "Solo Violin"),
    "piano":       (3,   1, 82, 60, 24, 104, "Touhou Bright Piano"),
    "strings":     (4,  48, 30, 88, 54,  90, "Symphonic Strings"),
    "celesta":     (5,   8, 96, 94, 42,  92, "Celesta Crystal Chimes"),
    "harp":        (6,  46, 38, 90, 36,  94, "Orchestral Harp"),
    "harpsi":      (7,   6, 90, 52, 26,  66, "Baroque Harpsichord"),
    "bass":        (8,  33, 64, 18, 10, 112, "Bouncy Electric Bass"),
    "drums":       (9, None, 64, 48, 16, 118, "Touhou DDC Drums"),
    "flute":       (10, 73, 28, 84, 40,  78, "Airy Flute"),
    "timpani":     (11, 47, 56, 80, 18, 102, "Orchestral Timpani"),
    "guitar":      (12, 29, 102, 42, 32,  68, "Subtle Chorus Guitar"),
}


def midi_note(name: str | int) -> int:
    """Convert 'E5', 'F#6', 'Bb3' or an integer directly into a clamped MIDI note."""
    if isinstance(name, int):
        return max(0, min(127, name))
    s = name.strip()
    pc = s[:-1]
    octv = int(s[-1])
    return max(0, min(127, (octv + 1) * 12 + _NOTE_PC[pc]))


def auto_vibrato_ccs(notes: list[tuple[float, float, int, int]], threshold: float = 3.5, depth: int = 74) -> list[tuple[float, int, int]]:
    ccs: list[tuple[float, int, int]] = []
    for st, dur, _, _ in sorted(notes, key=lambda x: x[0]):
        if dur >= threshold:
            ccs.extend([
                (st, 1, 0),
                (st + 1.0, 1, int(depth * 0.55)),
                (st + 2.0, 1, depth),
                (max(st + dur - 0.25, st + 2.1), 1, 0),
            ])
        else:
            ccs.append((st, 1, 0))
    return ccs


class TouhouBand:
    """Lightweight multi-track container for vibing Touhou 14 orchestral MIDI scores."""

    def __init__(self, bpm: float = 170.0):
        self.bpm = float(bpm)
        self.tracks: dict[str, list[tuple[float, float, int, int]]] = {k: [] for k in INSTRUMENTS}
        self.ccs: dict[str, list[tuple[float, int, int]]] = {k: [] for k in INSTRUMENTS}

    def add(self, inst: str, step16: float, dur16: float, note: int | str, vel: int = 100) -> None:
        self.tracks[inst].append((float(step16), float(dur16), midi_note(note), int(vel)))

    def extend(self, inst: str, items: list[tuple[float, float, int | str, int]]) -> None:
        for st, dur, n, v in items:
            self.add(inst, st, dur, n, v)

    def cc(self, inst: str, step16: float, controller: int, value: int) -> None:
        self.ccs[inst].append((float(step16), int(controller), max(0, min(127, int(value)))))

    def save(self, out_mid: Path | str, auto_vibrato: bool = True) -> float:
        out_path = Path(out_mid)
        mid = mido.MidiFile(ticks_per_beat=TPB)
        tm = mido.MidiTrack()
        tm.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(self.bpm), time=0))
        tm.append(mido.MetaMessage("time_signature", numerator=4, denominator=4, time=0))
        mid.tracks.append(tm)

        for key, (ch, prog, pan, rev, cho, vol, label) in INSTRUMENTS.items():
            notes = self.tracks[key]
            if not notes:
                continue
            tr = mido.MidiTrack()
            tr.append(mido.MetaMessage("track_name", name=label, time=0))
            evs = []
            if prog is not None:
                evs.append((0, 0, mido.Message("program_change", channel=ch, program=prog)))
            evs.append((0, 1, mido.Message("control_change", channel=ch, control=10, value=pan)))
            evs.append((0, 2, mido.Message("control_change", channel=ch, control=91, value=rev)))
            evs.append((0, 3, mido.Message("control_change", channel=ch, control=93, value=cho)))
            evs.append((0, 4, mido.Message("control_change", channel=ch, control=7, value=vol)))
            evs.append((0, 4, mido.Message("control_change", channel=ch, control=11, value=120)))
            evs.append((0, 4, mido.Message("control_change", channel=ch, control=1, value=0)))

            cc_list = list(self.ccs[key])
            if auto_vibrato and key in ("zunpet", "violin"):
                cc_list.extend(auto_vibrato_ccs(notes, depth=78 if key == "zunpet" else 68))

            for st, ctrl, val in cc_list:
                evs.append((max(0, int(round(st * S16))), 5, mido.Message("control_change", channel=ch, control=ctrl, value=max(0, min(127, val)))))

            for st, dur, n, v in notes:
                t0 = max(0, int(round(st * S16)))
                t1 = int(round((st + dur) * S16))
                if t1 <= t0:
                    t1 = t0 + 15
                evs.append((t0, 7, mido.Message("note_on", channel=ch, note=max(0, min(127, n)), velocity=max(1, min(127, v)))))
                evs.append((t1, 6, mido.Message("note_off", channel=ch, note=max(0, min(127, n)), velocity=0)))

            evs.sort(key=lambda x: (x[0], x[1]))
            cur = 0
            for t, _, msg in evs:
                tr.append(msg.copy(time=max(0, t - cur)))
                cur = t
            mid.tracks.append(tr)

        out_path.parent.mkdir(parents=True, exist_ok=True)
        mid.save(str(out_path))
        return float(mid.length)
