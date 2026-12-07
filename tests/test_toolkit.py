"""Real-artifact tests for the zero-framework Beat Bridge Studio toolkit."""
from __future__ import annotations

import subprocess
import tempfile
import unittest
from pathlib import Path

from tools.mux import assemble_scenes, mix_buses_and_mux, probe_media
from tools.synth import render_midi
from tools.touhou_kit import TouhouBand, midi_note
from tools.voice_blip import render_dialogue

REPO_ROOT = Path(__file__).resolve().parent.parent
CAPTURE_MJS = REPO_ROOT / "tools" / "capture.mjs"


class TestZeroFrameworkToolkit(unittest.TestCase):
    def test_touhou_band_midi_and_synth(self) -> None:
        self.assertEqual(midi_note("E5"), 76)
        self.assertEqual(midi_note("F#6"), 90)
        with tempfile.TemporaryDirectory() as td:
            out_dir = Path(td)
            band = TouhouBand(bpm=160)
            band.extend("zunpet", [(0, 4, "E5", 115), (4, 4, "G5", 118), (8, 8, "B5", 122)])
            band.extend("piano", [(0, 2, "E4", 90), (2, 2, "G4", 85), (4, 2, "B4", 92), (6, 2, "E5", 95)])
            band.add("drums", 0, 0.5, 36, 118)
            mid_path = out_dir / "mini.mid"
            dur = band.save(mid_path)
            self.assertGreater(dur, 1.0)

            res = render_midi(mid_path, out_dir, duration_sec=2.0)
            self.assertTrue(Path(res["wav_path"]).exists())
            self.assertTrue(Path(res["mp3_path"]).exists())
            self.assertLess(res["raw_peak"], 0.99)
            self.assertAlmostEqual(res["master"]["duration_sec"], 2.0, delta=0.08)

    def test_virtual_clock_captures_vanilla_raf_html(self) -> None:
        vanilla_html = """<!DOCTYPE html>
<html><body style="margin:0;background:#111;">
<canvas id="c" width="320" height="320"></canvas>
<script>
const ctx = document.getElementById('c').getContext('2d');
let t0 = null;
function tick(now) {
  if (t0 === null) t0 = now;
  const p = ((now - t0) / 1000);
  ctx.fillStyle = '#090d16'; ctx.fillRect(0, 0, 320, 320);
  ctx.fillStyle = '#e8c56b'; ctx.fillRect(20 + p * 180, 120, 60, 60);
  requestAnimationFrame(tick);
}
requestAnimationFrame(tick);
</script></body></html>"""
        with tempfile.TemporaryDirectory() as td:
            tdp = Path(td)
            html_path = tdp / "index.html"
            mp4_path = tdp / "out.mp4"
            html_path.write_text(vanilla_html, encoding="utf-8")
            subprocess.run(
                ["node", str(CAPTURE_MJS), str(html_path), "--duration", "1.0", "--fps", "15", "--width", "320", "--height", "320", "--out", str(mp4_path)],
                check=True,
                capture_output=True,
            )
            self.assertTrue(mp4_path.exists())
            info = probe_media(mp4_path)
            v = next(s for s in info["streams"] if s["codec_type"] == "video")
            self.assertEqual(int(v["width"]), 320)
            self.assertEqual(int(v["height"]), 320)
            self.assertAlmostEqual(float(info["format"]["duration"]), 1.0, delta=0.15)

    def test_voice_blip_chinese_tones_and_cues(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tdp = Path(td)
            wav = tdp / "vo.wav"
            cues = tdp / "vo.cues.json"
            info = render_dialogue(
                [{"id": "t1", "text": "你敢信吗？[gibberlink:0.4]搞定！", "emotion": "excited", "pause_after": 0.1}],
                wav,
                cues,
                preset_name="catgirl_flute",
            )
            self.assertTrue(wav.exists())
            self.assertTrue(cues.exists())
            self.assertGreater(info["duration_sec"], 1.0)
            self.assertEqual(len(info["lines"]), 1)
            self.assertTrue(any(c.get("is_gibberlink") for c in info["lines"][0]["chars"]))

    def test_three_bus_mux_and_assemble(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            tdp = Path(td)
            # 1s synthetic silent video + 1s music + 1s voice -> 3-bus mux + assemble x2
            vid = tdp / "v.mp4"
            subprocess.run(
                ["ffmpeg", "-y", "-f", "lavfi", "-i", "color=c=0x101828:s=320x180:d=1.0:r=15", "-c:v", "libx264", "-pix_fmt", "yuv420p", str(vid), "-loglevel", "error"],
                check=True,
            )
            band = TouhouBand(bpm=150)
            band.add("piano", 0, 8, "E4", 95)
            mid = tdp / "m.mid"
            band.save(mid)
            syn = render_midi(mid, tdp, duration_sec=1.0)
            vo = tdp / "vo.wav"
            render_dialogue([{"id": "a", "text": "测试！", "pause_after": 0.1}], vo, preset_name="eve_catgirl")

            clip1 = tdp / "c1.mp4"
            m1 = mix_buses_and_mux(vid, Path(syn["wav_path"]), clip1, voice_wav=vo, sfx_wav=vo)
            self.assertTrue(clip1.exists())
            self.assertAlmostEqual(m1["video_duration_sec"], 1.0, delta=0.15)

            joined = tdp / "joined.mp4"
            m2 = assemble_scenes([clip1, clip1], joined)
            self.assertTrue(joined.exists())
            self.assertAlmostEqual(m2["video_duration_sec"], 2.0, delta=0.25)

            joined_re = tdp / "joined_re.mp4"
            m3 = assemble_scenes([clip1, clip1], joined_re, reencode=True)
            self.assertTrue(joined_re.exists())
            self.assertLess(m3["av_delta_sec"], 0.05)


if __name__ == "__main__":
    unittest.main()
