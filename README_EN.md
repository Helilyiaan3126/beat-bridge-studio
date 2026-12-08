# Beat Bridge Studio

[简体中文](README.md)

Beat Bridge Studio makes educational videos from web animation and MIDI scores. Start with a `rhythm.md` describing pauses, transitions and musical entrances, then build the visuals and score against that timing. The recorder advances a regular web page one frame at a time using a virtual clock. The page needs no SDK.

## Examples

- [demo-square-cube](projects/demo-square-cube/) explains why a fall affects an ant and an elephant differently. A 42.13-second Canvas animation and a 170 BPM score illustrate the square–cube law.
- [se-history-catgirl](projects/se-history-catgirl/) tells *Fifty Years of Building Walls*, hosted by the pixel-art character Hajimi. The [seven acts](projects/se-history-catgirl/scenes/) cover the moth and five doubles, Git worktree, Docker, left-pad, APIs and MCP, continuous integration, and a finale that brings the five tools together. Each act includes dialogue, caption timings, a rhythm brief, a web page and a score script. The assembled film runs at 1280×720 and 30 fps. Its audio and video tracks both run 7 min 10.47 s. The repository contains the production sources. Rendered media stays local.

## Setup

Run the commands from the repository root on Windows using PowerShell.

1. Install Python 3.10 or later and run `python -m pip install mido numpy scipy pypinyin`.
2. Install Node.js 24 and Chrome or Edge. For a custom browser installation, set `BEAT_BRIDGE_BROWSER` to the full path of the executable.
3. Install FFmpeg and add both `ffmpeg` and `ffprobe` to PATH.
4. Obtain the Windows build of FluidSynth (production used 2.6.3). Place `fluidsynth.exe` and its runtime DLLs in `vendor/fluidsynth/bin/`. Obtain the GeneralUser GS soundfont separately and save it as `vendor/soundfonts/GeneralUser-GS.sf2`.

## Render the first example

```powershell
python studio.py capture projects/demo-square-cube --duration 42.13
python studio.py synth projects/demo-square-cube --stems
python studio.py mux projects/demo-square-cube
```

Capture writes `out/video_silent.mp4`. The synthesizer runs the project's `music/compose.py` and renders the master to the duration of the video. The `--stems` option also exports four grouped tracks. The final mix is written to `projects/demo-square-cube/out/final.mp4`.

Run `python studio.py new my-video` to start a project. Fill in the rhythm brief, create the animation in `video/index.html` and write the score in `music/compose.py`. Pass an existing MIDI file with `synth --midi`. Pass dialogue and effects WAV files with `mux --voice` and `--sfx`. The mixer lowers the score during dialogue. See `python studio.py <command> --help` for all options.

## Assemble the seven acts

First render each act to `out/<scene-directory>/final.mp4` inside the project. These commands order the clips from prologue to finale and re-encode them into `out/assembled_final.mp4`.

```powershell
$project = 'projects/se-history-catgirl'
$clips = Get-ChildItem "$project/scenes" -Directory | Sort-Object Name | ForEach-Object { "out/$($_.Name)/final.mp4" }
python studio.py assemble $project @clips --reencode
```

## Verification

```powershell
python -m unittest discover -s tests -v
python scripts/check_hygiene.py --root .
```

The integration tests exercise browser capture, MIDI synthesis, Chinese voice blips, mixing and assembly, including short soundtracks and video-only acts. They require the tools above. The local hygiene check covers tracked files and new files that Git does not ignore.

[Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md) · [MIT license](LICENSE)
