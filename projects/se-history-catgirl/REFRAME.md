# $reframe：把《五十年造墙史》放进 Beat Bridge Studio，我们到底在造什么？

> 基于真实代码与素材起草：[studio.py](../../studio.py)、[tools/capture.mjs](../../tools/capture.mjs)、[tools/synth.py](../../tools/synth.py)、[tools/mux.py](../../tools/mux.py)、[projects/demo-square-cube/video/index.html](../demo-square-cube/video/index.html)、[script.md](script.md)、[assets/gemini-catgirl.png](assets/gemini-catgirl.png)。

---

## 先辨清：你这句话可能指的三种不同问题

把原定喂给视频生成模型的 6000 字《五十年造墙史》+ 猫娘主讲人搬进 `beat-bridge-studio`，可能对应三种完全不同的工程形态：

1. **节拍锁定动态图解（Beat-Locked Motion Graphic）**
   - **区分信号**：单集压在 60–90 秒内、无口播人声轨、画面完全按固定 BPM 小节线硬切，单文件 `video/index.html` 从头播到尾——也就是仓库里现有 `demo-square-cube`（42.13 秒、170 BPM、纯字幕卡片）的原样放大。
2. **声音锚定型多幕代码制片管线（Audio-Driven Programmatic Show Pipeline）**
   - **区分信号**：剧本有 7 个段落、大量故事叙事与 1 秒反差冷幽默（猫娘半眯眼无语、11 行砖块塌楼、贝索斯拍桌），必须由口播人声或明确台词节拍决定时长，分幕独立渲染后总装，并把人声、8-bit 音效与配乐分母线混音。
3. **混合精灵资产的分集短剧产线（Hybrid Sprite-Backed Episodic Series）**
   - **区分信号**：把 5 幕拆成 5–6 条独立短视频（每条讲一件“保命法器”），角色与年代背景靠图像模型生成固定像素精灵图集，工坊只负责逐集轻量合图、动画舞台、配乐与字幕渲染，避免维护长片级非编总装器。

**本次选定：第 2 种——声音锚定型多幕代码制片管线（兼容拆分为 5–6 集）。**  
理由直接来自磁盘实情：`script.md` 有 25 KB、7 幕连续母题（每幕道具飞进透明工具箱、终幕合体）、4 套年代色调、大量“笑点停顿 + 8-bit 音效 + 升级反转”；而当前工坊 `tools/mux.py` 只接 1 条音频流、`capture.mjs` 按固定总时长单次录 1 个 HTML、`demo-square-cube` 里 `CHAPTERS` 全是手写秒数（`t0: 5.647`）。哪怕拆成 6 集，单集也绕不开“语音定节奏、分轨混音、像素精灵表演、喜剧停顿”这几道真问题。

---

## 一、10 个最能改变架构与做法的核心术语（按影响从大到小排序）

1. **Animatic（动态分镜）**
   - **一句话含义**：在画任何精致像素图和写复杂动画前，先用极粗糙的文字框/草图块配上真实语速的音轨，锁死全片时长、转场和笑点节奏。
   - **对应你的现状**：`script.md` 写了 7 幕，但还没定每幕到底占多少秒；若像 `demo-square-cube` 那样一上来就手绘细节，后面删两句台词就会导致全幕时间轴返工。
   - **真实系统**：传统动画与 Pixar / 电影分镜流程中的 Animatic（[Wikipedia: Storyboard § Animatics](https://en.wikipedia.org/wiki/Storyboard#Animatics)）。
   - **能直接让 Agent 干什么**：“先只用色块、台词字幕和猫娘草图剪一版 Animatic，录出带声轨的粗剪 MP4 验节奏，没锁节奏前不许写精绘像素场景。”

2. **Forced Alignment（语音-文本强制对齐）**
   - **一句话含义**：给定已经录好或合成的口播音频和对应剧本文字，用声学模型自动算出每一句甚至每一个字词的毫秒级起止时间戳。
   - **对应你的现状**：`demo-square-cube/video/index.html` 里用肉眼手算 `t0: 5.647, t1: 11.294`；面对 6000 字长稿，手算时间戳必崩且一改词就全错位。
   - **真实项目**：**WhisperX**（[m-bain/whisperX](https://github.com/m-bain/whisperX)，用 wav2vec 2.0 强制对齐输出词级时间戳）。
   - **能直接让 Agent 干什么**：“把旁白音轨和 `script.md` 跑一遍 Forced Alignment，导出 `cues.json`，所有画面切换和字幕出现只准读这份时间戳文件。”

3. **Time Events（命名时间事件）**
   - **一句话含义**：动画代码里不写死“等 3.2 秒”，而是挂上语义化锚点名（如 `catgirl-squint`、`tower-collapse`），把具体秒数抽离到外部时间表里。
   - **对应你的现状**：你工坊坚持“零框架”，但 `demo-square-cube` 仍把时间点硬编码在场景逻辑里；一旦旁白提速 10%，代码到处要改魔法数字。
   - **真实项目**：**Motion Canvas** 的 Time Events 与 `waitUntil()` 机制（[Motion Canvas Docs: Time Events](https://motioncanvas.io/docs/time-events/)）。
   - **能直接让 Agent 干什么**：“动画里只写事件名（如 `onCue('leftpad_pull')`），秒数统一从外部 cue 表读取，调整旁白语速时严禁改动画源码。”

4. **Edit Decision List / Editorial Timeline（剪辑决策表 / 非线性分幕装配）**
   - **一句话含义**：把整部节目拆成多幕独立渲染的视频片段，用一份轻量的文本剪辑清单记录每幕顺序、入出点与转场，最后自动无损拼装成片。
   - **对应你的现状**：`studio.py capture` 目前把全片塞进单个 `video/index.html`；7 幕全塞一个 HTML 里既难多人/多 Agent 并行，又改 1 幕就得重录 10 分钟。
   - **真实项目**：Pixar 发起、ASWF 维护的 **OpenTimelineIO**（[OpenTimelineIO Documentation](https://opentimelineio.readthedocs.io/en/latest/)）。
   - **能直接让 Agent 干什么**：“按幕拆成 `scenes/act0_prologue.html` 到 `act6_finale.html` 各自独立录屏，再写一份轻量 EDL/拼接清单让 `studio.py assemble` 合并总片。”

5. **Audio Stems & Sidechain Ducking（三轨音频分轨母线与侧链闪避）**
   - **一句话含义**：把声音硬拆成对白（DX）、音效（SFX）、配乐（MX）三条独立母线，并让口播人声一响就自动把配乐压低几个分贝、人声一停配乐立刻顶起。
   - **对应你的现状**：`tools/mux.py` 目前只吃 1 条 `music_master.wav`，`tools/synth.py` 的混音也是全曲推到 `-12.5 LUFS`；直接盖上猫娘口播和 8-bit 警报声一定会严重打架糊成一团。
   - **真实系统**：影视后期分轨标准（[Wikipedia: Stem (audio)](https://en.wikipedia.org/wiki/Stem_(audio))）与 **FFmpeg** `sidechaincompress` 滤镜（[FFmpeg Filters: sidechaincompress](https://ffmpeg.org/ffmpeg-filters.html#sidechaincompress)）。
   - **能直接让 Agent 干什么**：“升级 `tools/mux.py` 支持 DX/SFX/MX 三轨输入，用 FFmpeg `sidechaincompress` 给配乐挂人声侧链闪避，同时保留 8-bit 音效峰值穿透。”

6. **Horizontal Resequencing & Vertical Remixing（水平重排与垂直混音）**
   - **一句话含义**：水平重排是把配乐切成按年代/情绪可自由拼接的乐段块；垂直混音是在同一拍点上按需开关某几件乐器层（如讲冷笑话时瞬间抽掉鼓和贝斯）。
   - **对应你的现状**：`tools/synth.py` 其实已经写了 `STEM_GROUPS` 四组分轨，但 `compose.py` 仍是写死 28 小节的一条直线；你的新片要跨 1947→2026 四种年代氛围且时长随口播浮动。
   - **真实概念**：游戏交互配乐体系（[Wikipedia: Adaptive music](https://en.wikipedia.org/wiki/Adaptive_music)）。
   - **能直接让 Agent 干什么**：“别写一条写死秒数的总谱，改为按 4 个年代写可循环乐段 + 转场过门（水平重排），口播讲到尴尬停顿时用 `STEM_GROUPS` 静音鼓组只留主旋律（垂直混音）。”

7. **Sprite Sheet & Nearest-Neighbor Integer Scaling（精灵图集与整数倍近邻像素缩放）**
   - **一句话含义**：把同一角色的不同动作和表情按固定格子排进一张像素图集，并在低分辨率逻辑画布（如 `320×180` 或 `640×360`）上用关闭插值的整数倍放大（4×/2×）输出到 `1280×720`，杜绝发虚和大小不一的“混杂像素（mixels）”。
   - **对应你的现状**：`assets/gemini-catgirl.png` 目前是 `1024×1536` 高清立绘，直接缩放塞进 Canvas 既不像 16-bit 像素风，也没法切出“挥教鞭 / 半眯眼无语 / 猫耳炸毛”等表情。
   - **真实工具与规范**：**Aseprite** 精灵表规范（[Aseprite Docs: Sprite Sheet](https://www.aseprite.org/docs/sprite-sheet/)）与浏览器 Canvas `imageSmoothingEnabled = false`（[MDN: CanvasRenderingContext2D.imageSmoothingEnabled](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/imageSmoothingEnabled)）。
   - **能直接让 Agent 干什么**：“先用 `320×180` 逻辑画布整数 4 倍放大 + `imageSmoothingEnabled = false` 锁定全局像素网格，再把 `gemini-catgirl.png` 转成统一网格的 4–6 格表情 Sprite Sheet。”

8. **Color Script & Palette Swap（色彩脚本与调色板切换）**
   - **一句话含义**：用一张贯穿全片的色板路线图锁定每一幕的主色调和情绪递进，在像素引擎里直接通过切换色板表实现年代穿越，而不必重写整套美术资产。
   - **对应你的现状**：`script.md` 文末已经勾出了 4 个年代色调（1947 CRT 暖绿 → 1990s 荧光冷蓝 → 2013 集装箱蓝与霓虹 → 2026 暖木+赛博蓝紫），但还没沉淀成所有分幕共用的色值表。
   - **真实系统**：Pixar 动画制作流程中的色彩脚本（[StudioBinder: What is a Color Script?](https://www.studiobinder.com/blog/what-is-a-color-script-definition/)）与复古主机像素游戏的调色板切换（[Wikipedia: Palette swap](https://en.wikipedia.org/wiki/Palette_swap)）。
   - **能直接让 Agent 干什么**：“把 4 个年代的底色、高亮、字幕描边、CRT 扫描线参数抽成共享的 `palettes.js`，每幕开头切一次色板就完成年代视觉定调。”

9. **Spotting & Cue Sheet（定音点检与配乐点位表）**
   - **一句话含义**：对着锁定节奏的动态分镜逐秒过片，专门标出哪里进音乐、哪里必须静音留白、哪里要给 8-bit 警报或升级音效重击，生成一张写给作曲和音效师的精确点位单。
   - **对应你的现状**：`beat-bridge-studio` 的 `rhythm.md` 原本是“假想已有配乐写节奏”；进了带故事与笑点的节目后，应该先过画面和口播，再反推哪些瞬间要配乐、哪些瞬间要刻意静音。
   - **真实流程**：电影配乐后期中的 Spotting Session 与 Cue Sheet（[Wikipedia: Film score](https://en.wikipedia.org/wiki/Film_score)）。
   - **能直接让 Agent 干什么**：“拿粗剪 Animatic 跑一轮 Spotting，把 `rhythm.md` 升级成精确到事件锚点的 Cue Sheet，标清哪些地方留白静音给猫娘破防表情。”

10. **Vertical Slice（垂直切片）**
    - **一句话含义**：先挑全片最有代表性的一小段（20–35 秒），从头到尾完整打通“口播/对齐 → 像素场景与猫娘精灵 → 音效/闪避配乐 → 终版 MP4”全链路，验证风格与工具链靠谱后再批量铺开其余各幕。
    - **对应你的现状**：全稿有 7 幕，如果一口气同时写 7 幕 HTML 和编曲，一旦发现像素颗粒感不对或音画节奏发赶，返工成本乘以 7。
    - **真实概念**：游戏研发里程碑中的垂直切片（[Wikipedia: Vertical slice](https://en.wikipedia.org/wiki/Vertical_slice)）。
    - **能直接让 Agent 干什么**：“先只拿第三幕 `left-pad` 11 行砖块塌楼（约 30 秒）做一块 Vertical Slice，成片验收通过前不碰其他六幕。”

---

## 二、三个相邻领域怎么解决同构问题

### 1. 游戏音频与 2D 独立像素游戏研发（如 Aseprite + Wwise/FMOD）
- **能直接照搬的**：整数倍逻辑分辨率防像素发虚（`320×180` → `1280×720`）、Sprite Sheet 表情状态机、垂直切片先验链路、水平重排/垂直混音适配不定长场景。
- **类比失效之处**：游戏必须保证 60fps 实时响应玩家随机输入；你这里是离线确定性渲染（`capture.mjs` 的虚拟时钟可以慢吞吞一帧一帧拍），不需要做复杂的实时碰撞物理或内存池优化。
- **回流术语**：`Sprite Sheet`、`Palette Swap`、`Vertical Slice`、`Horizontal Resequencing` / `Vertical Remixing`。

### 2. 传统动画制片与电影声音后期（Pixar 流程 / DAW 混音）
- **能直接照搬的**：先锁 Animatic（动态分镜）再进精绘、用 Color Script 统领全片跨年代色调、过片做 Spotting 出 Cue Sheet、严格切分 DX/SFX/MX 三轨音频母线并做闪避。
- **类比失效之处**：传统动画靠几十个工种手工返修；你的单人 + AI 工坊用代码画场景，修改颜色、摄像机推拉、字幕和卡点只要改几行参数重跑脚本，迭代速度比传统片厂快两个量级。
- **回流术语**：`Animatic`、`Color Script`、`Spotting` / `Cue Sheet`、`Audio Stems`、`EDL`。

### 3. 代码驱动科普视频工程（Motion Canvas / Remotion / 语音对齐播客动画）
- **能直接照搬的**：语音驱动而非手写秒数（Forced Alignment + 命名 Time Events）、场景拆模块独立预览与渲染、确定性虚拟时钟截图喂 FFmpeg。
- **类比失效之处**：这类框架往往绑死 React/TypeScript 构建链和复杂插件生态；你坚持的“零 SDK、纯 HTML 双击能播 + 薄 Python/Node 工具”更适合让不同大模型自由 vibe，只需要借用“外部事件表 + 分幕拼接”的思想，不需要引入重型前端框架。
- **回流术语**：`Time Events`、`Forced Alignment`、`Editorial Timeline`。

---

## 三、你没提到、但开工前必须盯紧的 5 个盲区

1. **声轨缺位与总时长爆炸**：`script.md` 有近 6000 个汉字，按正常语速（220–260 字/分）完整念完要 **22–26 分钟**；就算大幅精简到核心梗也有 8–12 分钟。如果不先决定“做 5–6 条 90 秒短视频”还是“删改压缩成 1 条 6 分钟精讲”，以及**谁来配音（真人 / TTS / 无配音纯字幕）**，后面全线节奏无从谈起。
2. **`tools/mux.py` 的单音轨瓶颈**：现有代码只把 `video_silent.mp4` 和 `music_master.wav` 直接封在一起，没有给口播（DX）、8-bit 音效（SFX）留接口，也没有自动闪避；一进实作就会立刻卡在这里。
3. **高清立绘转 16-bit 像素精灵的风格断层**：现有 `assets/gemini-catgirl.png` 是 `1024×1536` 精致二次元插画，若直接缩小贴进 Canvas，会和代码画的 16-bit 像素方块严重割裂（经典 mixels 廉价感）。必须先产出同像素网格的猫娘 4–6 帧像素精灵表（常态/讲课指点/半眯眼无语/猫耳炸毛/眨眼挥手）。
4. **8-bit 音效与复古音色的配器补位**：现有 `tools/touhou_kit.py` 是东方辉针城 11 件套管弦乐音色，适合高燃科普；但本片 1947–1990s 的 CRT 氛围和“警报/塌楼/升级”需要 8-bit 芯片音色或独立 SFX 采样素材，不能全靠交响乐硬撑。
5. **跨幕母题的工程复用**：`script.md` 设计了极其出彩的全片彩蛋——“每幕道具缩小飞进透明工具箱，终幕集体弹出合体”。如果 7 幕各自乱画工具箱位置和大小，终幕合体会对不上号；需要把“透明工具箱坐标、5 件道具像素图标、年代色板”抽成一份极薄的共享常量文件（`shared/theme.js`），既保零框架又保连贯性。

---

## 四、用新术语重写你的项目描述

> 我们要在 `beat-bridge-studio` 里，把《五十年造墙史》建成一套**声音锚定型的多幕 16-bit 像素科普制片管线**：先用 **Color Script（色彩脚本）** 统一 1947–2026 四个年代的 **Palette Swap（调色板切换）** 和共享道具母题，并把 `gemini-catgirl.png` 转译成锁定 `320×180` 整数倍近邻像素网格的 **Sprite Sheet（表情精灵图集）**。  
> 制作上绝不一口气盲画 7 幕，而是先挑第三幕 `left-pad` 做一块 30 秒 **Vertical Slice（垂直切片）**：先出旁白音轨并用 **Forced Alignment（强制对齐）** 生成 **Time Events（命名时间事件）**，做出锁节奏的 **Animatic（动态分镜）**，再对着粗剪做一轮 **Spotting（定音点检）** 写出 **Cue Sheet（点位表）**；配乐采用 **Horizontal Resequencing（分年代乐段重排）+ Vertical Remixing（按需抽空乐器层）**，最终通过轻量 **EDL（分幕装配清单）** 拼合各幕画面，并经 **DX/SFX/MX 三轨音频母线 + Sidechain Ducking（侧链闪避）** 渲染成片。
