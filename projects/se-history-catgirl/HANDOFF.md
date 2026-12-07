# 跨线程无损交接单：`se-history-catgirl`（《五十年造墙史》完整长片）

本文记录 M3 交接时的状态。七幕完成情况见[项目总账](../../STATE.md)。

- **冻结时间**：2026-12-06
- **仓库目录**：`.`
- **冻结基线**：纯本地 Git `main` 分支，基线提交 `a64c2aa`（无 Git remote，暂不推送 GitHub）
- **当前阶段**：**M3 第三幕 `left-pad` 垂直切片黄金母版已定妆** → 下一线程进入 **M4 其余 6 幕量产与 6–8 分钟完整长片总装**

---

## 一、用户原话与已拍板边界（客观记录，不增删）

1. **成片形态**：做成**一条完整长片（6–8 分钟）**，保留全稿 7 段（序幕 + 第一至五幕 + 终幕五件法器入透明工具箱合体）。
2. **伪人声与配乐路线**：
   - **伪人声**：锁定 `tools/voice_blip.py` 的 **1 号预设 `eve_catgirl`**（《机器人总动员》EVE 清亮电流共振峰 + 克制中文四声连读 + 声母微瞬态 + 彩蛋处插入 **Gibberlink** 双音电报声），同步字幕与口播。
   - **配乐**：走 **东方风**，但必须是**退居背景、简约不抢戏的科普背景乐**（4N 在第三幕已验证 116 BPM 零铜管轻室乐路线，三轨混音 `bgm_gain=0.56` + `1.45 kHz -3 dB` 让位槽 + `2.3:1` 侧链闪避）。
3. **视觉、文案与节奏拍板**：
   - **配色方案**：锁定 **方案 A「东京星夜（Tokyo Night Editorial）」**，色板见 `projects/se-history-catgirl/shared/palette.md`；拒绝高饱和电玩霓虹，也拒绝偏灰偏闷的莫兰迪灰调。
   - **主讲人资产与名牌**：对话框名牌全片统一为 **`Hajimi`**；使用已调至 `0.82` 清透饱和度的 7 张透明底 16-bit 像素精灵（`assets/sprites/*.png`）。
   - **清晰度**：中文与代码文字走主画布 **1× 原生清晰绘制**（避免半尺寸抗锯齿再 2× 放大发糊）；录屏走 `tools/capture.mjs` 默认无损 PNG 管道 + `crf 15`。
   - **文案与阅读节奏**：文案须通俗亲和、讲清因果（不堆黑话）；发声轻快但必须给观众留足看画与理解空间（第三幕已调至每卡 15–25 字短句 + 每句后 1.65–3.20 秒停留，整幕 65.7s）。
4. **艺术家分工与反指令经济铁律（用户原话重点）**：
   - **前端 / SVG / 像素视觉舞台**：委派 **MiniMax-M4**（T3 `delegate_task` → `providerInstanceId: "claudeAgent"`, `model: "minimax/MiniMax-M4[1m]"`, `options: {"effort": "high"}`）。
   - **东方风配乐**：委派 **4N**（T3 `delegate_task` → `providerInstanceId: "antigravity"`, `model: "gemini-4-neon"`, `options: {"thought_level": "high"}`）。
   - **创作方式**：写讲究的艺术委托书，给足故事意象、情绪弧、色彩圣经与时间锚点，**严禁对两位艺术家搞指令经济或微操写死**，让艺术家自由发挥。
5. **暂缓与红线**：
   - 暂不发布/推送到 GitHub（未获用户明示严禁添加 Git remote 或 `git push`）。
   - 外部源目录（`外部原画素材包` 与 `外部立绘工作目录`）100% 只读禁改。

---

## 二、文件清单（相对于仓库根目录）

### 仓库级工具与管理文件
- 总入口 CLI：`studio.py`（支持 `new` / `capture` / `synth` / `mux` / `assemble`）
- 虚拟时钟无损录屏器：`tools/capture.mjs`（默认 PNG 管道 + `crf 15`）
- 伊娃中文四声拟声合成器：`tools/voice_blip.py`（`eve_catgirl` 预设 + `cues.json` 导出）
- 东方音色库 / 渲染器 / 三轨闪避与拼接：`tools/touhou_kit.py`、`tools/synth.py`、`tools/mux.py`
- 单测套件：`tests/test_toolkit.py`
- 项目规范与总账：`AGENTS.md`、`STATE.md`

### `se-history-catgirl` 项目真源与资产
- 原始剧本底稿：`projects/se-history-catgirl/script.md`
- 术语重塑档案：`projects/se-history-catgirl/REFRAME.md`
- 全片色彩圣经（方案 A 东京星夜 + 5 格工具箱槽位表）：`projects/se-history-catgirl/shared/palette.md`
- 7 张透明底 16-bit 像素 Hajimi 精灵（`512×512` RGBA，`0.82` 饱和度）：
  - `projects/se-history-catgirl/assets/sprites/neutral.png`
  - `projects/se-history-catgirl/assets/sprites/blink.png`
  - `projects/se-history-catgirl/assets/sprites/explaining.png`
  - `projects/se-history-catgirl/assets/sprites/cheerful_point.png`
  - `projects/se-history-catgirl/assets/sprites/surprised.png`
  - `projects/se-history-catgirl/assets/sprites/wave_hello.png`
  - `projects/se-history-catgirl/assets/sprites/wink_deadpan.png`
- 原始未抠图备份（已进 `.gitignore`，本地留存）：`projects/se-history-catgirl/assets/sprites_raw/`

### 已完成标杆幕：第三幕 `act3_leftpad`（`65.7s` 黄金母版）
- 剧本短句卡与毫秒时间表：`projects/se-history-catgirl/scenes/act3_leftpad/dialogue.json`、`projects/se-history-catgirl/scenes/act3_leftpad/cues.json`
- 艺术手记：`projects/se-history-catgirl/scenes/act3_leftpad/rhythm.md`
- MiniMax-M4 视觉源码（方案 A 东京星夜 + 1× 锐利字 + `Hajimi` 名牌）：`projects/se-history-catgirl/scenes/act3_leftpad/index.html`
- 4N 简约东方配乐源码（116 BPM，`65.75s`）：`projects/se-history-catgirl/scenes/act3_leftpad/compose.py`
- 已渲染黄金母版（`.gitignore` 忽略，本地实盘存在）：
  - `projects/se-history-catgirl/out/act3_leftpad/final.mp4`（`1280×720` · 30fps · `v=65.63s / a=65.73s` · `10.53 MB`）
  - 对应音频轨：`voice.wav`、`sfx.wav`、`music_master.wav`

---

## 三、已验证 vs 未验证（硬切割）

### 已在真实磁盘与运行面验证
- `python -m unittest discover -s tests -v` **4/4 通过**（涵盖虚拟时钟录屏、FluidSynth 渲染、`voice_blip` 中文四声与 Gibberlink、三轨侧链闪避混音及 `assemble_scenes` 拼接）。
- 第三幕 `act3_leftpad` 完整跑通「`dialogue.json` → `eve_catgirl` 声轨与 `cues.json` → 8-bit 音效 → MiniMax-M4 视觉 + 4N 简约东方配乐 → 无损 PNG 录屏 → 三轨合流 `final.mp4`」，并已抽 1:1 原尺寸帧目视确认 1× 锐利字体、`Hajimi` 名牌、方案 A 东京星夜配色与 `0.82` 精灵表现正常。
- T3 跨引擎委派路径已实测跑通：`claudeAgent` / `minimax/MiniMax-M4[1m]` 与 `antigravity` / `gemini-4-neon` 均稳定完工。

### 尚未验证（新线程推进时须实测，不可假设）
- 第三幕最终的方案 A `final.mp4` 刚渲染完成，**用户尚未点播终审**（新线程开场先确认用户对第三幕终妆 MP4 无异议后再批量开跑其余 6 幕，或按用户指令直接开跑）。
- 其余 6 幕尚未开工：
  - `act0_prologue`（序幕：1947 飞蛾 × 2026 五 AI 分身，约 40s）
  - `act1_worktree`（第一幕：抢红笔与 `git worktree` 折叠桌，入箱 `1 / 5`，约 65s）
  - `act2_docker`（第二幕：粉笔小黑屋与 Docker 蓝集装箱，入箱 `2 / 5`，约 65s）
  - `act4_mcp`（第四幕：大泥球、贝索斯拍桌 API 与 MCP USB-C，入箱 `4 / 5`，约 65s）
  - `act5_ci`（第五幕：1947 胶带飞蛾与 CI 红绿灯、写代码免费尺子最贵，入箱 `5 / 5`，约 65s）
  - `act6_finale`（终幕：透明工具箱弹出五件法器合体 + Hajimi 收官，约 50s）
- 跨 7 幕真实长片 `studio.py assemble` 拼接后的**幕间音画衔接与全片响度一致性**尚未在 7 分钟实片上验证（单测只验了 1s×2 拼接；正式总装时注意检查 `av_delta` 是否累积，必要时加 `--reencode` 或微调幕尾对齐）。
- 8-bit 音效目前是在单次脚本中按第三幕事件合成，尚无独立复用的 `tools/sfx_kit.py`（新线程可按每幕各自轻写短脚本，或抽一个几十行极薄辅助函数，保持零重型框架原则）。

---

## 四、即拷即用的新线程冷启动 Prompt

> 直接把下面整段粘贴到 `Beat Bridge Studio` 项目的新线程开场：

```text
请先按顺序完整读取以下文件，核对磁盘与 Git 真实状态后再动手：
1. AGENTS.md
2. STATE.md
3. projects/se-history-catgirl/HANDOFF.md
4. projects/se-history-catgirl/shared/palette.md
5. projects/se-history-catgirl/script.md

读完后先简短汇报盘点确认（确认当前 Git HEAD、第三幕黄金母版 final.mp4 与 7 张透明底 Hajimi 精灵都在位），然后按以下已锁定的标尺直接推进 M4 全片其余 6 幕制作与 6–8 分钟完整长片总装：
- 标杆参考：projects/se-history-catgirl/scenes/act3_leftpad/（方案 A 东京星夜配色、Hajimi 名牌、1× 原生锐利汉字、320×180×4 硬边像素舞台、无损 PNG 录屏、1 号 eve_catgirl 拟声 + 15–25 字亲和短句 + 每卡 1.7–3.0s 停留阅读空间、4N 116 BPM 简约不抢戏东方背景乐）。
- 推进策略：分两批并行推进——
  - 第一批：act0_prologue（序幕）+ act1_worktree（第一幕，入箱 1/5）+ act2_docker（第二幕，入箱 2/5）；
  - 第二批：act4_mcp（第四幕，入箱 4/5）+ act5_ci（第五幕，入箱 5/5）+ act6_finale（终幕五件法器合体）。
- 艺术家分工与铁律：前端/SVG 像素舞台一律委派 MiniMax-M4（claudeAgent / minimax/MiniMax-M4[1m]，effort: high），东方背景乐一律委派 4N（antigravity / gemini-4-neon，thought_level: high）；只写高品味艺术手记与时间锚点，绝不搞指令经济微操写死。
- 安全红线：保持纯本地 Git，严禁自动添加 Git remote 或 git push；严禁修改 外部只读素材目录。

先从第一批（序幕 + 第一幕 + 第二幕）的亲和短句台词、eve_catgirl 声轨/cues.json/音效和艺术手记起手，准备就绪后直接并行派发 MiniMax-M4 与 4N。
```
