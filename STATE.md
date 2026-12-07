# Beat Bridge Studio — 项目管理总账（STATE）

- **最后更新**：2026-12-06（M4 全片 7 幕杀青与 `7分10秒` 完整长片总装完成）
- **仓库状态**：纯本地 Git（`main` 分支，无 remote，暂不推送 GitHub）
- **最新成品**：`projects/se-history-catgirl/out/50_years_of_walls_full_7m11s.mp4`（`1280×720` · 30fps · `430.47s` 音画零漂移 · `48 kHz` AAC · `-13.9 LUFS` · `78.56 MB`）
- **工具链验证**：`python -m unittest discover -s tests -v`（4/4 通过：虚拟时钟 PNG 无损录屏 + FluidSynth 渲染 + `voice_blip` + 三轨侧链闪避与零漂移 `assemble` 拼接）

---

## 节目清单

| 项目 ID | 主题 | 当前阶段 | 源素材 | 备注 |
| :--- | :--- | :--- | :--- | :--- |
| `projects/demo-square-cube` | 《为什么蚂蚁摔不死，大象却会碎？》 | 已完结（参考样片） | 内置 | 42.13s / 170 BPM / 零配音纯画面+配乐基线 |
| `projects/se-history-catgirl` | 《五十年造墙史》（Gemini 猫娘像素科普长片） | **M4 全长 7 幕杀青 & 完整长片总装完成** | `外部原画素材包` + 7 张 `0.82` 清透 RGBA 精灵（`assets/sprites/`） | 方案 A「东京星夜」统一全片；7 幕均完成目视抽帧与响度体检（`-13.8 ~ -14.0 LUFS`）；总片长 `7分10.47秒` 零漂移 |

---

## `se-history-catgirl` 已拍板口径（M1 锁定）

1. **成片形态**：**一条完整长片（6–8 分钟）**，保留全部 7 幕核心故事与透明工具箱终幕合体，精炼为约 1,800–2,400 字紧凑 RPG 对话体，穿插静音笑点与纯配乐演艺过场。
2. **伪人声路线**：**中文四声驱动的可爱机器拟声（Animalese / 对话嘟嘟音路线）+ 彩蛋瞬间切 Gibberlink（FSK 电子电报音）**，配同步逐字打字机字幕；本地 `pypinyin + numpy + scipy` 确定性合成 WAV 并同步吐出逐字毫秒时间锚点（无需外部 TTS 或 WhisperX）。
3. **猫娘资产与画质规范**：
   - 对话框名牌全片统一为 **`Hajimi`**；
   - 使用已降饱和柔化的 7 张 16-bit 透明底猫娘精灵（`assets/sprites/`），全片走低饱和复古像素美学（莫兰迪灰调，仅在灾变瞬间克制放出醒目色）；
   - 中文与英文字幕/标注采用 **1× 原生清晰绘制**（严禁半尺寸抗锯齿再 2× 放大导致文字发糊），录屏默认走 `capture.mjs` 无损 PNG 管道 + `crf 15`；
   - 阅读节奏守则：每卡短句控制在 **15–26 字**，发声清脆轻快，每卡说完留足 **1.7–2.8 秒**理解与看画空间（整体阅读速率约 **3.5–4.5 字/秒**）。
4. **艺术家分工与反指令经济铁律**：
   - **视觉 / SVG / 像素前端舞台**：委派 **MiniMax-M4**（`claudeAgent` / `minimax/MiniMax-M4[1m]`）自由创作，工单只给高品味意象、故事节奏、色板与资产路径，**严禁微操写死**。
   - **东方风配乐**：委派 **4N（Gemini 4 Neon）** 自由编曲，依托 `tools/touhou_kit.py` 与自然语言情绪桥接案发挥艺术，**严禁指令经济式束缚**。
5. **验收节奏（先听耳、再验切片、再铺全片）**：
   - M2a：先出 `tools/voice_blip.py` 3 版 10 秒中文声调拟声试听（叠东方风配乐侧链闪避）由用户定声线；
   - M2b：补齐 `tools/mux.py` 三轨混音/侧链闪避与分幕 `assemble` 拼接；
   - M3：跑通第三幕 `left-pad` 11 行砖块塌楼（约 35 秒）**Vertical Slice** 成片验收；
   - M4：7 幕分文件并行交 MiniMax-M4 视觉 + 4N 配乐创作，最终总装成片。

---

## `se-history-catgirl` 里程碑看板

- [x] **M0 基线初始化与 `$reframe`**：初始化项目目录、无损导入底稿与母版、补齐管理基线、完成 `$reframe` 并落地本地提交 `5e14f7e`。
- [x] **M1 制片规格与分工拍板**：锁定 6–8 分钟长片、中文声调嘟嘟音 + Gibberlink 彩蛋、RPG 差分立绘、MiniMax-M4 视觉 + 4N 音乐分工与反指令经济原则。
- [x] **M2 资产寻回 + 伪人声试听 + 工具链最小增量**：寻回 7 张 16-bit 像素猫娘差分并抠成透明底 RGBA；锁定 1 号 `eve_catgirl`（伊娃星辉电音猫娘）声线；补齐 `tools/voice_blip.py`、三轨侧链闪避与 `assemble` 分幕拼接（`unittest` 4/4 通过）。
- [x] **M3 第三幕 `left-pad` 垂直切片黄金母版定稿**：锁定方案 A「东京星夜」色彩圣经（`shared/palette.md`）、`0.82` 清透 Hajimi 精灵、`Hajimi` 名牌、1× 锐利字体 + PNG 无损录屏、65.7s 15 卡舒缓节奏、116 BPM 简约东方背景乐，可直接入总装。
- [x] **M4 全长 7 幕量产与总装（`7分10秒` 完整长片）**：
  - 全部 7 幕（`act0_prologue` / `act1_worktree` / `act2_docker` / `act3_leftpad` / `act4_mcp` / `act5_ci` / `act6_finale`）均已完成亲和短句台词、`eve_catgirl` 声轨、`cues.json`、8-bit `sfx.wav`、4N 原创轻室乐东方配乐、像素舞台源码（序/一/二/三/四/终幕由 MiniMax-M4 创作，第五幕因 MiniMax 触达本周 429 上限获用户授权由 4N 接手创作）与逐幕无损 PNG 录屏/三轨混音/关键帧目视验收；
  - `tools/mux.py` 升级零漂移 `assemble_scenes(reencode=True)` 滤镜总装，实片 `out/50_years_of_walls_full_7m11s.mp4` 实测 `v=430.4667s / a=430.4667s`（`delta=0.0000s`）、`48 kHz` AAC、`-13.9 LUFS`（TruePeak `-1.2 dBFS`）。
