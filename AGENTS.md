# Beat Bridge Studio — 项目协作与工程边界

## 核心定位
零框架、纯本地的「节奏桥接 → 代码动画录屏 → MIDI/音频合成 → FFmpeg 合流」科普视频工坊。  
不要轻易引入重型前端框架、强制 YAML Schema 或复杂模板枚举；新增工具脚本保持薄封装、可单测、零外部云服务强依赖。

## 目录约定
- `studio.py`：统一命令行入口（`new` / `capture` / `synth` / `mux`）。
- `tools/`：底层单职责工具（虚拟时钟 CDP 录屏 `capture.mjs`、东方音色库 `touhou_kit.py`、FluidSynth 母带渲染 `synth.py`、FFmpeg 合流 `mux.py`）。
- `projects/<project-id>/`：每个节目的独立制作目录（纯 ASCII 目录名）：
  - `script.md`：原始科普文案 / 剧本底稿
  - `rhythm.md`：自然语言节奏桥接案 / 定音点位表
  - `assets/`：角色母版图、精灵图集、外部配音/音效素材
  - `video/`：可双击独立播放的网页动画源码
  - `music/`：配乐编曲脚本
  - `out/`：渲染成品与中间媒体（已进 `.gitignore`，不入库）
- `vendor/`：便携 FluidSynth 与 SoundFont（已进 `.gitignore`，不入库）
- `STATE.md`：跨线程项目总账与里程碑进度（每次阶段推进同步更新）

## Git 与安全红线
1. **默认纯本地 Git**：未获用户明确指令，**严禁自动添加 Git remote、创建远端仓或执行 `git push`**。
2. **未来推 GitHub 前必过安检**：按维护者授权的可见性发布；提交邮箱使用 GitHub 官方 noreply 地址；推送前检查 `.gitignore`、`git status` 并运行密钥扫描，确认零 API Key、零私密信息、零超大渲染成品。
3. **跨目录只读红线**：从外部导出目录引入素材时只做拷贝，严禁反向改写源目录。

## 验收基线
改动工具链后必跑：
```powershell
python -m unittest discover -s tests -v
```
