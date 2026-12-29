# 09｜招牌改字（框选实操 + 发丝遮挡验收）

> **适用定位**：镜头运镜、雨夜灯光和表演都好，偏偏背景店招出了乱码字，不想整条重拍或重抽；直接在清晰帧框住这块招牌，改成可读的中文店招，同时保住前景头发遮挡、脑后重现与原声。
>
> **以前用 AE 怎么做、烦在哪 → 现在怎么解决**：以前在 AE 里修这种「带前景发丝遮挡的移动招牌」，得拆成三条硬工序——① 先送进 Mocha AE 做平面跟踪（Planar Tracking）钉死黄纸四角透视；② 建预合成擦掉旧乱码、写上新字、补绿灯反光和运动模糊；③ 最折磨人的是男主头发划过招牌那几十帧，必须开动态笔刷（Roto Brush）加调整边缘（Refine Edge）一帧帧抠出晃动的发丝盖回新字上面，头发移开后再把招牌重新露出来，稍有偏差就会额头穿字或发丝泛白边。现在不用来回切软件，在 Koda 预览窗口停在第 9 帧画框框住招牌、输入一句改字要求即可直接修补：GPT-6.3 Astra 4 分 12 秒（148 分）就能出片，切 Claude Opus 5.6（18 分 54 秒、304 分）笔锋更饱满、发丝缝隙遮挡与脑后重现更稳且框外平均误差仅 `0.40/255`。

## 要准备什么素材与参考

- **单镜待修原片（必填）**：保留原始分辨率、帧率与原声的单镜头素材（例如单次实测用雨夜跟拍镜头，1664×928、24fps、158 帧，背景绿灯下有一块黄色竖店招乱码，前景有男主头发和雨伞划过）。
- **先用本机 Agent 0 平台分建原版时间线**：开工前先切本机 Agent，按原画幅、原帧率、原声建一条不做任何调色缩放的原版时间线，再在这条时间线上框选改字，方便修完后同帧对照前后差异。
- **Koda 框选操作步骤（照这 4 步做）**：
  1. 在建好的零加工原版时间线上，把预览播放头停在招牌完整清晰、尚未被前景头发遮住的一帧（本次实测停在**第 9 帧**，约 `0.4 秒`）。
  2. 点击预览窗口的**框选标注工具**，紧贴目标招牌四边拖出选框（本次实测紧贴绿灯下的黄纸竖店招，归一化坐标约 `(0.5725, 0.0346)` 到 `(0.6768, 0.3218)`），切忌把大片人脸或无关背景框进去。
  3. 确认选框位置无误后，输入下方「框选改字指令」（写明新字样式、透视跟踪、保留反光/运动模糊/前景头发遮挡、禁止盖人脸、原声和其余画面不动），发送执行。
  4. 如需复现操作录屏或核对选框位置（例如在 `1.0.0-preview.45` 中回到原片第 9 帧按原坐标重新拖选并核对原指令），确认后取消提交并切回上次生成结果即可，不会重复扣分。

## 初版指令（中文）

> 下面两条均按实际发送原文整理，把方括号里的内容换成你自己的：

**前置步骤：建零加工原版时间线（切本机 Agent 执行，0 平台分）：**

```text
仅建 [待修原片文件名] 的原版时间线，完整单镜原速，保留原始画幅 [1664×928]、[24fps]、[158帧] 及原声，第一帧对齐零点。禁止调色、缩放、裁剪、字幕、生成和任何包装。只用项目和内置技能，直接打开时间线，无需审片导出，简短回复。
```

**框选改字指令（切 AI 剪辑台，停在第 9 帧清晰画面框住乱码店招后发送；Astra 148 平台分 / Opus 5.6 304 平台分）：**

```text
只把框选区域里 [绿灯下的黄色竖店招] 乱码改成可读的 [暗红手写「宵夜」] 两字，逐帧跟踪这张牌从开头到被前景 [头发] 遮住及再出现直至出画，保留 [绿色反光]、运动模糊和前景遮挡，别盖在人脸上，禁止联网或付费生成，用本地局部修补直接改时间线，原声和其余画面不动，不导出。
```

## 初版指令（English）

> 说明：以下英文版为上方两条中文实测指令的译文，便于英文环境使用；实际跑片时发送的是中文版。

**Step 0 — Build an untouched baseline timeline (run with local Agent, 0 platform credits):**

```text
Build only a baseline timeline for [source clip] as the complete single shot at native speed, preserving original resolution [1664x928], [24fps], [158 frames], and original audio, with frame 0 aligned to zero. No color grading, scaling, cropping, subtitles, generation, or any overlays. Use only project files and built-in skills; open the timeline directly without review or export, and reply briefly.
```

**Boxed sign replacement (run in the AI editing studio after drawing a tight box on frame 9; Astra 148 credits / Opus 5.6 304 credits):**

```text
Replace ONLY the garbled text on the [yellow vertical shop sign under the green light] inside the selected box with readable [dark-red handwritten "宵夜"], tracking this sign frame by frame from the start through being occluded by the foreground [hair] and reappearing until it leaves the frame; preserve [green light spill], motion blur, and foreground occlusion, never bleed onto the person's face, prohibit online or paid generation, edit the timeline directly using local patch repair, keep original audio and all other regions untouched, and do not export.
```

## 常见毛病

1. **后段失焦帧新字锐度偏高**：在 3 倍放大下，发丝移开后及招牌移向画面边缘明显虚焦时（如第 50–75 帧），Opus 5.6 新写的「宵夜」边缘锐度仍比周围虚焦黄纸略偏锐；Astra 后段虚化反而更接近失焦黄纸，但清晰帧笔锋偏细淡。
2. **只修框住的这一块，旁边没框到的乱码牌还在**：单次框选只处理一块店招；如果同镜头里还有第二块显眼乱码，需要再开一轮补修。
3. **剪辑台直出可能放大分辨率并重压音轨**：本次实测发现直出视频会被放大分辨率并重编音轨，对音质有要求时要拿原片音轨无损重新封装回去。
4. **快捷键切换前后对比未必生效**：如果按住界面快捷键没切回原版，直接在版本列表里切「原版 / 修复版」，或者导出同步并排对比图肉眼核对。

## 精修指令示例（中文）

> **说明**：本次招牌改字只用了前置本机建底（0 平台分）和云端单轮框选改字（Astra 148 分 / Opus 5.6 加测 304 分；`1.0.0-preview.45` 框选演示复现 0 分），没有对同一块招牌跑二次本机精修，因此不附挂实测分数的二次精修指令。
>
> - 如果同一镜头里还有**第二块乱码招牌**要继续修，可直接切本机 Agent，按 [10｜霓虹去乱码](10-neon-gibberish-removal.md) 里实际跑通的「第二轮本机补修」写法接力修另一块（0 平台分）。
> - 如果觉得后段失焦帧新字笔画偏锐、想把边缘柔化到接近原片模糊度，可参考下面这句（**建议写法，未实测**）：

```text
[建议写法，未实测] 只微调 [框选招牌区域] 内新替换文字的边缘锐度与噪点，给文字叠加极轻的运动模糊和与周围一致的颗粒，让笔画融入原片质感；遮罩跟踪、前景头发遮挡、其余画面和原声全部不动，仅限本项目本地处理，不导出。
```

## 精修指令示例（English）

> 说明：以下为上方中文「建议写法，未实测」的译文，同样**未实测**，不对应任何实测分数。

```text
[Suggested wording, untested] Adjust ONLY the edge sharpness and grain of the newly replaced text inside the [selected signboard area], adding subtle motion blur and matching film grain so the strokes blend naturally into the original footage; leave tracking, foreground hair occlusion, all other regions, and original audio untouched; local in-project processing only, do not export.
```

## 实测成色与积分

> 以下为单次实测记录（以本机 Codex 0 分建原版时间线 + Flova Koda `1.0.0-preview.41` 下 GPT-6.3 Astra 单轮框选修补与 Claude Opus 5.6 同题一轮直出加测，外加 `1.0.0-preview.45` 下原位置框选操作复现 0 分 为例），**不代表固定价格**；本机建底消耗自有本机订阅额度。

| 项目 | GPT-6.3 Astra（入稿基线） | Claude Opus 5.6（同题一轮直出加测） |
| --- | --- | --- |
| 软件版本 | 生成：`1.0.0-preview.41`；框选演示复现：`1.0.0-preview.45`（0 分） | 生成：`1.0.0-preview.41`；框选演示复现：`1.0.0-preview.45`（0 分） |
| 实测表现 | 黄色竖店招改成暗红手写竖排「宵夜」，男主头发遮挡与再露出自然、额头无穿字；清晰帧笔画偏细淡，脑后第 36 帧重现略虚 | 手写「宵夜」笔锋饱满、旧乱码清得更干净；单轮内主动放大自查并返修发丝边缘提亮与开头残影；第 17–22 帧（停第 19 帧）发丝缝隙自然遮住笔画，第 36–42 帧（停第 42 帧）脑后连贯重现；原生分辨率逐帧像素差分实测**框外平均误差仅 `0.40/255`**，人脸与雨伞几乎零误改 |
| 前置本机建底 | **1 次 · 0 平台分** · 界面计时 `1 分 18 秒` | **1 次 · 0 平台分** · 界面计时 `1 分 56 秒`（16 步） |
| 云端框选改字 | **148 平台分** · 界面计时 `4 分 12 秒` | **304 平台分**（49 步）· 界面计时 `18 分 54 秒`（约 **2.05 倍扣分、4.5 倍耗时**） |
| 仍有瑕疵 / 边界 | 笔画偏细淡，清晰帧视觉冲击力弱于 Opus 5.6 | 3 倍放大下，发丝移开后及第 50–75 帧招牌移向画边失焦时，新字锐度仍比周围虚焦黄纸略偏锐；耗时与扣分代价显著更高 |
| 适用边界 | **常规单牌改字与发丝遮挡可替代 Mocha AE + Roto Brush 繁琐流程**，速度快、扣分低，适合日常批量快修 | **核心镜头对笔锋清晰度与复杂发丝遮挡要求高、且愿付约 2× 积分与 4.5× 等待时间时优先选** |

## 哪里还得人工

- **发丝遮挡怎么检查（4 步验收法，别只按原速扫一遍）**：
  1. **原片与成片同步并排 + 局部同位置放大 3 倍**：把原片和修复版按源帧号对齐后，两边在招牌位置各裁同一区域（例如实测各裁 `320×360` 放大到 `960×1080`）顺放关键区段（如第 9–47 帧）。
  2. **停在遮挡中段帧（如第 17–22 帧，重点停第 19 帧）**：紧盯晃动的发丝缝隙有没有自然盖住新字笔画，检查发丝边缘有无白边、额头和侧脸有无穿字沾色。
  3. **停在脑后重现帧（第 36–42 帧，重点停第 42 帧）**：核对头发移开后新字是否连贯重新露出、有没有缺笔、残影或单帧跳闪。
  4. **抽查后段失焦帧（第 50–75 帧）与框外差分**：看招牌移向画边明显虚焦时新字会不会显得过锐贴纸感，有条件时用原生分辨率做逐帧像素差分确认框外（人脸、雨伞、背景雨丝）无误改。
- **按工期与镜头重要度选模型**：日常批量快修或远景小招牌选 GPT-6.3 Astra（约 4 分钟 / 148 分）；主打近景且发丝遮挡复杂时切 Claude Opus 5.6（提前预留近 19 分钟和约 300 分预算）。
- **判断是否要顺手补修旁牌**：看一眼画面边缘没框到的其他小纸牌会不会抢戏，决定要不要切本机 Agent 再补修一块。
- **拿原片声音无损重新封装**：剪辑台直出会放大分辨率并重编音轨，对音质敏感的母版，用 FFmpeg 把修好的视频流和原片音轨直接合并成一条，不重压声音。
