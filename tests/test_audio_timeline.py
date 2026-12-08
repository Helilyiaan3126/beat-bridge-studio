import subprocess
import tempfile
import unittest
from pathlib import Path

import numpy as np

from tools.mux import assemble_scenes, mix_buses_and_mux, probe_media


def make_clip(path: Path, duration: float, *, tone: bool = False) -> None:
    cmd = ["ffmpeg", "-v", "error", "-f", "lavfi", "-i",
           f"color=s=64x64:r=25:d={duration}"]
    if tone:
        cmd.extend(["-f", "lavfi", "-i", f"sine=frequency=440:duration={duration}"])
    subprocess.run([*cmd, "-c:v", "libx264", str(path)], check=True)


def decode_audio(path: Path) -> np.ndarray:
    samples = subprocess.check_output([
        "ffmpeg", "-v", "error", "-i", str(path), "-map", "0:a:0",
        "-ac", "1", "-ar", "8000", "-f", "s16le", "-",
    ])
    return np.frombuffer(samples, dtype="<i2")


def peak_between(samples: np.ndarray, start_sec: float, end_sec: float) -> int:
    window = samples[round(start_sec * 8000):round(end_sec * 8000)]
    return int(np.max(np.abs(window)))


class TestAudioTimeline(unittest.TestCase):
    def test_music_only_mux_keeps_picture_after_music_ends(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            video, music, out = root / "silent.mp4", root / "music.wav", root / "out.mp4"
            make_clip(video, 2)
            subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i",
                            "sine=frequency=440:duration=0.25", str(music)], check=True)

            result = mix_buses_and_mux(video, music, out)
            video_stream = next(s for s in probe_media(out)["streams"] if s["codec_type"] == "video")
            self.assertEqual(int(video_stream["nb_frames"]), 50)
            self.assertAlmostEqual(result["audio_duration_sec"], 2, delta=0.025)
            audio = decode_audio(out)
            self.assertGreater(peak_between(audio, 0.05, 0.15), 100)
            self.assertLessEqual(peak_between(audio, 1.0, 1.5), 1)

    def test_reencoded_assembly_keeps_silent_acts_on_the_timeline(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            silent, voiced, out = root / "silent.mp4", root / "voiced.mp4", root / "out.mp4"
            make_clip(silent, 0.8)
            make_clip(voiced, 0.8, tone=True)

            result = assemble_scenes([silent, voiced, silent], out, reencode=True)
            self.assertAlmostEqual(result["video_duration_sec"], 2.4, places=3)
            self.assertAlmostEqual(result["audio_duration_sec"], 2.4, places=3)
            audio = decode_audio(out)
            self.assertLessEqual(peak_between(audio, 0.2, 0.6), 1)
            self.assertGreater(peak_between(audio, 1.0, 1.4), 100)
            self.assertLessEqual(peak_between(audio, 1.8, 2.2), 1)
