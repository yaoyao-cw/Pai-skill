# 10｜霓虹去乱码

> **适用定位**：镜头里不止一块乱码霓虹牌，招牌还会滑出画面再从另一侧重新入画；先用 AI 剪辑台框修第一块牌，再直接切本机 Agent 补修第二块牌（0 平台分），把乱码换成无字灯管并保住人物与前景碎玻璃遮挡。
>
> **以前用 AE 怎么做、烦在哪 → 现在怎么解决**：子弹时间环绕镜头里左右各有一块乱码霓虹牌，还会先滑出画再从另一侧入画。以前在 AE 里每块牌都要单独进 Mocha AE 分段做平面跟踪，再擦掉乱码做干净底板（Clean Plate）、补发光灯管和光晕；前景飞溅的碎玻璃、人物衣摆和腿部全要拿动态笔刷（Roto Brush）或手绘遮罩抠出来盖回最顶层，镜头一转角度跟踪点就容易丢。现在在 Koda 里分两次框选解决：先框左侧青色乱码牌 3 分 45 秒（154 分）换成双道青色灯管，再切本机入口 4 分 03 秒（0 平台分）框选右侧橙黄乱码牌换成暖橙折线灯管，片尾再入画也能接上。

## 要准备什么素材与参考

- **单镜待修原片（必填）**：保留原始画幅、帧率与原声的单镜头素材（例如单次实测用环绕运动镜头，1664×928、24fps、158 帧，左右各有一块青色和橙黄色乱码霓虹牌，前景有人物衣摆、腿部和碎玻璃划过）。
- **先用本机 Agent 0 平台分建原版时间线**：和 09 卡一样，先用本机 Agent 建一条不做任何处理的原版时间线，再分两轮往里修两块牌，方便每一轮对照版本变化。
- **分两次各框一块牌**：一次只框一块乱码霓虹牌，分别停在对应招牌完整清晰露出的一帧画框（例如第一轮在画面中央框青牌，第二轮在片头画面右侧框橙牌）。

## 初版指令（中文）

> 下面两条均按实际发送原文整理，把方括号里的内容换成你自己的：

**前置步骤：建零加工原版时间线（切本机 Agent 执行，0 平台分）：**

```text
仅建 [待修原片文件名] 的原版时间线，完整单镜原速，保留原始画幅 [1664×928]、[24fps]、[158帧] 及原声，第一帧对齐零点。禁止调色、缩放、裁剪、字幕、生成和任何包装。只用项目和内置技能，直接打开时间线，无需审片导出，简短回复。
```

**第一轮：框选修第一块乱码牌（切 AI 剪辑台执行，154 平台分）：**

```text
仅用本地处理把框选区域中的 [青色乱码招牌] 在整个镜头出现期间跟踪替换成 [两道无字青色霓虹灯管]，保留光晕、玻璃和人物在前的遮挡与原声，禁止改动其他区域、重绘整片、联网或付费生成，直接修改时间线不导出。
```

## 初版指令（English）

> 说明：以下英文版为上方两条中文实测指令的译文，便于英文环境使用；实际跑片时发送的是中文版。

**Step 0 — Build an untouched baseline timeline (run with local Agent, 0 platform credits):**

```text
Build only a baseline timeline for [source clip] as the complete single shot at native speed, preserving original resolution [1664x928], [24fps], [158 frames], and original audio, with frame 0 aligned to zero. No color grading, scaling, cropping, subtitles, generation, or any overlays. Use only project files and built-in skills; open the timeline directly without review or export, and reply briefly.
```

**Round 1 — Replace the first garbled neon sign (run in the AI editing studio, 154 platform credits):**

```text
Using local processing only, track and replace the [cyan garbled signboard] inside the selected box throughout its entire appearance in the shot with [two textless cyan neon light tubes], preserving the glow, glass and foreground character occlusion, and original audio; do not alter other areas, repaint the whole clip, or use online/paid generation; modify the timeline directly without exporting.
```

## 常见毛病

1. **透过前景碎玻璃时线条会有生硬弯折**：人物衣摆和腿都能自然挡住新灯管，但灯管经过前景透明碎玻璃背后时，折射效果往往偏硬，达不到光学玻璃的柔和扭曲。
2. **地面水洼倒影不会跟着新灯形重算**：招牌改成简洁灯管后，潮湿路面上原来的那一团光斑倒影通常还是老样子，不会自动变成新灯管的倒影。
3. **第二块牌出画再入画容易漏跟**：镜头环绕时如果招牌先滑出右边界、片尾又从左边重新露头，指令里必须把「滑出右边界以及片尾从左边重新露出」写明，否则容易只修前半段。
4. **剪辑台直出同样会重编音轨**：对原片音质有要求时，记得拿原片声音重新封装。

## 精修指令示例（中文）

> 做法：第一轮修完青牌后，切到本机 Agent（如 Codex / Claude Code），停在第二块橙黄乱码牌清晰露出的那一帧画框，接力补修第二块牌（0 平台分；按实际用过的指令整理，方括号换成你自己的）：

```text
只修框选区域里另一块 [橙黄乱码牌]，从片头到滑出右边界以及片尾从左边重新露出时，跟踪换成 [同色暖橙无字折线霓虹灯]，人物和前景保持在前，保留路面反光、已有灯管、原声和时长，只准项目内本地处理，不触碰其他项目、禁止付费与联网生成、不导出。
```

## 精修指令示例（English）

> 说明：以下英文版为上方中文实测补修指令的译文；实际跑片时发送的是中文版。

```text
Repair ONLY the other [orange-yellow garbled sign] inside the selected box, tracking it from the opening until it slides off the right edge and again when it reappears from the left near the end, replacing it with a [matching warm-orange textless angled neon tube]; keep the person and foreground elements in front, preserve road reflections, the existing repaired light tubes, original audio, and duration; use in-project local processing only, do not touch other projects, prohibit paid or online generation, and do not export.
```

## 实测成色与积分

> 以下为单次实测记录（以本机 Codex 0 分建底 + Flova Koda `1.0.0-preview.41` · GPT-6.3 Astra 修第一块青牌 + 本机 Codex 0 分接力补修第二块橙牌为例），**不代表固定价格**；本机操作消耗自有本机订阅额度。

| 项目 | 本次实测结果 |
| --- | --- |
| 软件版本与模型 | Flova Koda `1.0.0-preview.41` · GPT-6.3 Astra 修青牌 + 本机 Codex 建底与补修橙牌 |
| 实测表现 | 青色乱码变成双道无字青色霓虹灯管，橙黄乱码变成暖橙无字折线灯管，片尾从左侧再入画也能接上，人物衣摆和腿都能自然挡在灯管前面；局限：透过前景碎玻璃处青线有生硬弯折，地面水洼倒影未随新灯形重算 |
| 前置本机建底 | **1 次 · 0 平台分**（走自有本机订阅）· 界面计时 `1 分 08 秒` |
| 云端第一轮修青牌 | **154 平台分** · 界面计时 `3 分 45 秒` |
| 本机第二轮补修橙牌 | **1 轮 · 0 平台分**（走自有本机订阅）· 界面计时 `4 分 03 秒` |
| 适用边界 | **常规招牌去乱码与人物遮挡可大幅省掉 AE 分段跟踪与 Roto 抠像**；透过碎玻璃的物理折射与地面水洼倒影重算仍难单步替代 |

## 哪里还得人工

- **逐帧核对人物遮挡与出画再入画接缝**：重点拉看人物衣摆、腿部经过灯管的连续帧，以及片尾橙牌从左边重新露头的那几帧，确认没有跳闪或漏跟。
- **评估玻璃折射与地面倒影是否可接受**：透过碎玻璃处的生硬弯折、以及路面水洼没随新灯管重算的倒影目前很难靠单步局部修补解决，交付前按全片节奏判断是否需要进 AE 精修。
- **套回原片声音**：如果剪辑台导出重编了音轨，用 FFmpeg 把修好的视频流与原片音频直接合并，保住原始音质。
