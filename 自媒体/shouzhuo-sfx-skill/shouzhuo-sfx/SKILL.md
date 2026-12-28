---
name: shouzhuo-sfx
description: 给固定时间轴的代码动画视频搭配同步动作音效。读取 HTML/CSS、GSAP、Three.js、Canvas 或已导出 MP4 的时间轴、缓动曲线与运动速度，识别关键动作并对齐波峰，渲染立体声 WAV 混音并按需合入成片。
---

# Shouzhuo SFX Skill

本 Skill 面向**固定时间轴的代码动画视频**（HTML/Three.js 本地预览或最终导出的 MP4），不用于交互式网页的实时点击触发。内置 Click、Type、Select、Whoosh 四个零依赖 Python 程序化合成引擎，按真实运动曲线与波峰实时合成立体声音效。

## 核心配音原则：基底骨架 vs 高频中和

四个引擎**不是平级四选一**，而是按频段与听感职能分为两层：

- **主力基底层（偏暗、偏厚、有实体感，承担常规动画约 70%–85% 动作）**：
  - `whoosh`：运镜、位移、转场与空气动量；
  - `click`（`click` / `soft_click` / `press` / `release` / `double_click`）：一切干脆的物理触发、卡片弹出、元素落位与轻碰，**不限于字面鼠标光标点击**；
  - `type`：逐字输入、回车与退格节奏。
- **高频中和层（偏高音、清脆颗粒感，克制点睛，切忌堆砌）**：
  - `select` 引擎（`select` / `hover` / `toggle_on` / `toggle_off` / `drag_select`）的核心作用是**中和基底层的低频厚重感**，只在真正的状态确认、焦点锁定、开场定调或最终定格帧少量提亮。
  - 非纯 UI 选中/开关演示视频中，`select` 引擎占比应控制在总动作的 **≤ 25%–30%**，避免连续 `>= 3` 个主动作都使用 `select`；**禁止用已降级的旧别名 `expand`** 为常规卡片弹出或元素出现配音。

## 工作流

1. **提取真实时间轴、缓动与速度曲线**
   阅读动画源码、分镜时间轴或用 `ffprobe` 确认成片总时长 `duration_sec`。按 [代码动画动作提取与曲线采样手册](references/motion-extraction.md) 精确换算每个关键动作的全片秒数、时长、缓动（`easing` / `cubic-bezier(...)`），对 Three.js 阻尼/相机路径/弹簧等非贝塞尔运动优先采样生成 `velocity_curve` 或算出最快帧 `peak_at_sec`，避免凭感觉估算。

2. **动作选音、波峰对齐与听觉留白**
   对照 [动作与时间轴](references/actions.md) 编写 `actions.json`：
   - 先用 `whoosh` / `click` / `soft_click` / `type` 搭出偏厚实的实体骨架，再在极少数关键转折或里程碑定格点放入 `select` 做高频中和与提亮；
   - 只给推进叙事或有明确物理/状态变化的主动作配音；背景循环漂浮、高频装饰、密集 Stagger 列表保持听觉留白；
   - 切镜用 `match_cut`（波峰撞切点）；扫风/运镜已知起止与最快帧时同时填 `at_sec` + `duration_sec` + `peak_at_sec` 让合成器自动重塑曲线；关键定格确认若需脆响刚好落在定格帧，可对 `select` 使用 `peak_at_sec`；
   - 逐字打字优先复用源码里每字的实际出现时间 `key_times_sec`；连续退格可直接用 `backspace` 的 `key_times_sec` 或 `count`。

3. **渲染并校验时间表、引擎配比与听感**
   运行：
   ```bash
   python3 <skill-dir>/scripts/render_sfx.py actions.json --out sfx.wav
   ```
   检查终端输出与生成的 `sfx.cues.json`：
   - 核对 `engine_summary` 与 `warnings`：若触发 `select` 占比偏高、连续 `select` 堆叠或使用旧别名 `expand` 的 `[warn]` 预警（且当前并非纯 UI 选中/开关演示），**必须先将常规元素弹出/落位改回 `click` / `soft_click` 并重渲染**，确认消除预警后再交付；
   - 核对每条动作的 `at_sec`、`start_sec`、`model_peak_sec`、`gain_db` 与 `peak_dbfs_before_limiter`。若成片自带人声旁白或 BGM，按手册的混音分层压低 SFX 增益，优先保证对白清晰。

4. **交付 WAV / 时间表 / 成片**
   把输出写入动画项目约定的目录。若已有导出视频需要一步合片，追加 `--video visual.mp4 --out-video visual-sfx.mp4`（需本机安装 FFmpeg 与 FFprobe，原视频第一条音轨会自动参与混音并做安全限幅）。若用户仍在 HTML/Three.js 本地预览阶段，交付 `sfx.wav` 与 `sfx.cues.json` 供时间轴同步试听或待导出 MP4 后合片。

可用 [示例时间轴](examples/ui-actions.json) 快速验证完整链路。
