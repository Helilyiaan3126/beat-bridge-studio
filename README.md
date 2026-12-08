# Beat Bridge Studio

[English](README_EN.md)

Beat Bridge Studio 用网页动画和 MIDI 配乐制作科普视频。创作者先在 `rhythm.md` 写下画面停顿、转场和音乐进入的时间，再分别制作画面与配乐。录屏器用虚拟时钟逐帧推进普通网页动画，无需在页面中接入 SDK。

## 两个样例

- [demo-square-cube](projects/demo-square-cube/) 用 42.13 秒解释蚂蚁和大象摔落时为何有不同结果。Canvas 动画与 170 BPM 配乐演示平方–立方定律。
- [se-history-catgirl](projects/se-history-catgirl/) 是像素角色 Hajimi 讲述的《五十年造墙史》。[七幕源码](projects/se-history-catgirl/scenes/)依次讲飞蛾与五个分身、Git worktree、Docker、left-pad、API 与 MCP、持续集成，以及五件工具合体的终幕。每幕含台词、字幕时间表、节奏案、网页和配乐脚本。七幕合成后的画面为 1280×720、30 fps，音视频轨均长 7 分 10.47 秒。仓库提供制作源码，渲染文件保存在本地。

## 安装环境

以下命令从仓库根目录运行，使用 Windows 和 PowerShell。

1. 安装 Python 3.10 或更高版本，运行 `python -m pip install mido numpy scipy pypinyin`。
2. 安装 Node.js 24 和 Chrome 或 Edge。浏览器装在自定义目录时，将环境变量 `BEAT_BRIDGE_BROWSER` 设为浏览器可执行文件的完整路径。
3. 安装 FFmpeg，并将 `ffmpeg` 和 `ffprobe` 加入 PATH。
4. 下载 Windows 版 FluidSynth（制作时使用 2.6.3），将程序及其运行所需 DLL 放在 `vendor/fluidsynth/bin/`，确认其中有 `fluidsynth.exe`。另行取得 GeneralUser GS 音色库，保存为 `vendor/soundfonts/GeneralUser-GS.sf2`。

## 渲染第一个样例

```powershell
python studio.py capture projects/demo-square-cube --duration 42.13
python studio.py synth projects/demo-square-cube --stems
python studio.py mux projects/demo-square-cube
```

录屏输出到 `out/video_silent.mp4`。合成器运行项目的 `music/compose.py`，按视频时长渲染母带，`--stems` 额外导出四组分轨。混音结果在 `projects/demo-square-cube/out/final.mp4`。

用 `python studio.py new my-video` 建立项目，然后填写节奏案，在 `video/index.html` 编写动画，在 `music/compose.py` 编写配乐。已有 MIDI 可用 `synth --midi` 指定。混入对白和音效时，用 `mux --voice` 和 `--sfx` 指定 WAV 文件；对白响起时，配乐会自动降低。各命令的完整参数见 `python studio.py <命令> --help`。

## 拼接七幕长片

先将每幕渲染为项目内的 `out/<幕目录名>/final.mp4`。以下命令按序幕至终幕排序，重新编码拼接，并写入 `out/assembled_final.mp4`。

```powershell
$project = 'projects/se-history-catgirl'
$clips = Get-ChildItem "$project/scenes" -Directory | Sort-Object Name | ForEach-Object { "out/$($_.Name)/final.mp4" }
python studio.py assemble $project @clips --reencode
```

## 验证

```powershell
python -m unittest discover -s tests -v
python scripts/check_hygiene.py --root .
```

集成测试实际运行网页录屏、MIDI 合成、中文拟声、混音和拼接，并验证短配乐和无音轨片段的处理，需要上述运行环境。本地卫生检查覆盖 Git 跟踪文件及未被忽略的新文件。

[变更记录](CHANGELOG.md) · [贡献指南](CONTRIBUTING.md) · [MIT 许可证](LICENSE)
