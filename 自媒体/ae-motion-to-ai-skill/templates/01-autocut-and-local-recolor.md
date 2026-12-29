# 01｜高速航拍 / 穿越机自动选镜 + 局部框选改色

> **适用定位**：让 AI 剪辑台从多镜高速航拍或穿越机素材池里按 BPM 小节线自动挑镜燃剪，并在结尾标题先落统一纯白基线，再用本机 Agent 停在清晰帧框选单个数字精准改色、收干净笔画描边，不牵连任何背景、切点与音轨。
>
> **以前用 AE 怎么做、烦在哪 → 现在怎么解决**：以前得先按音乐波形在时间线上逐个打标记点（Markers），通看几十秒原始素材手动设入出点卡拍切剪，做急推拉还得进时间重映射（Time Remapping）拉速度曲线；片尾大字只想单改一个数字颜色、去掉粗描边，得回文字图层拆字符或改属性再整段重渲。现在把无字素材池和 130 BPM 配乐导入 Koda，切 Claude Opus 5.6 一句话自动挑出 5 段踩拍并落纯白基线标题，再停在第 11.2 秒框选数字「4」单独改橙色并收净描边，背景、切点和音轨纹丝未动。

## 要准备什么素材与参考

- **多镜候选素材池（必填）**：一段包含多个高速穿越、俯冲、过弯与收尾开阔景的原始素材池（例如单次实测用 21.27 秒 1080p / 30fps 多镜素材），提前标清需要避开的片段（如带机身微小标的纯白棚段或穿帮帧），避免品牌字混入成片。
- **卡点节拍配乐（必填或本地合成）**：一段节拍清晰的纯器乐（例如 130 BPM 电子/摇滚节拍曲），提前测出精确小节线秒数写进指令。本次升级测试使用了外部 AI 作曲模型（如 Lyria 4）生成的定制卡点配乐（费用另计，不是剪辑台自带曲库）；日常亦可改用剪辑台内置免费曲库或本地合成。
- **片尾落字与改色目标**：提前定好片尾大标题（如 `4 镜破风`）、初版基线色（冷峻纯白 `#F5F7FA`）以及第二轮局部框选要改的目标字符与色值（例如数字 `4` 改灼热霓虹橙 `#FF5A1F`）。

## 初版指令（中文）

> 按最新高推理视觉模型（Claude Opus 5.6）实测指令整理，把方括号里的内容换成你自己的：

```text
只使用项目内已导入的 [素材池文件名]（[21.27秒]）与配乐 [配乐文件名]（[130 BPM]），制作一条 16:9、1920×1080、30fps、总时长精确为 [12.93 秒]（踩满 [7] 个完整小节）的 [高速穿越机高能燃剪] 时间线。禁止联网搜索、禁止调用任何付费或外部生成服务、不要导出视频，做好后直接打开时间线并简短汇报。

【一、选镜与节拍精准卡点】
配乐 [配乐文件名] 为 [130 BPM]，第 0 帧即起势，精确小节线为：[0.01s、1.86s、3.70s、5.55s、7.39s、9.24s、11.09s、12.93s]。
- 严禁使用 [素材池文件名] 中 [需避开的时间段，例如带机身微标的纯白棚段]，整片严禁出现任何清晰品牌字。
- 精选 [暗棚蓄势开场 + 4 段最具视觉冲击力的户外高速穿越镜头]，全部严丝合缝踩在强拍/小节线上（每处切点落整帧，零闪帧、零黑边、零白边）：
  1. [0.00s–1.86s]（蓄势起势）：取 [暗棚微距直推与扣扳机蓄势段]。
  2. [1.86s–4.63s]（第 1 镜）：踩 [1.86s] 强拍切入 [穿隧道激流与贴水穿拱桥高速段]。
  3. [4.63s–7.39s]（第 2 镜）：踩 [4.63s] 拍点切入 [峡谷窄缝与 90° 侧滚冲刺段]。
  4. [7.39s–9.24s]（第 3 镜）：踩 [7.39s] 小节强拍切入 [瀑布悬崖垂直倒扣俯冲段]（可轻微缓速填满区间，绝不穿帧）。
  5. [9.24s–12.93s]（第 4 镜）：踩 [9.24s] 小节强拍冲入 [低空穿金色松林光束段]（平滑放慢至约 0.5x 推进至结尾，严禁越过素材边界导致黑屏或定格破绽）。
- 镜间切点以干净利落的硬切或极短（2–3 帧）动感速度推拉衔接，严禁黑场过渡或廉价转场模板。

【二、极简大片标题（初版统一纯白，供下一轮局部框选改色）】
- 在 [10.16s–12.93s]（踩拍点登场，0.25s 内干脆砸定并稳定停留），于画面黄金视觉中心（不遮挡主体，背景加极克制暗角保证高对比）呈现大号极简中文主标：「[4 镜破风]」。
- 排版风格：超粗硬朗无衬线黑体，字号大、手机端一眼冲击、字距有呼吸感。
- 颜色特别要求：本轮全部字符统一保持冷峻纯白（[#F5F7FA]）配克制暗部投影，不要提前改色，留作下一轮局部框选改色的原色基线。
- 严禁出现英文、副标题、任何第三方品牌词、装饰边框或多余小字。

【三、音频规范】
- 主配乐 [配乐文件名] 从 0.00s 对齐零点播放，在 [12.10s–12.93s] 平滑淡出收净，避免尾端硬切咔哒声。
- 可按需叠加极克制的本地过弯风啸/低频冲击转场点缀，但不得盖过主拍。整片综合响度约 -17.0 LUFS，音频峰值 <= -1.2 dBTP，零爆音零咔哒声。

【四、自检】
建好时间线后抽帧自检首尾帧、每个镜间切点和片尾标题帧，确认零黑边、零闪帧、零品牌字、标题居中清晰可读。
```

## 初版指令（English）

> 说明：以下英文版为上方中文实测指令的译文，便于英文环境使用；实际跑片时发送的是中文版。

```text
Use ONLY the imported [footage pool file] ([21.27s]) and music track [music file] ([130 BPM]) in this project to build a 16:9, 1920x1080, 30fps, [12.93s] exact-duration ([7] full bars) [high-speed FPV action] timeline. No web search, no paid or external generation, and do not export; open the timeline directly when finished and report briefly.

[1. Shot Selection & Beat-Locked Cuts]
[music file] is at [130 BPM], starting on frame 0 with exact bar lines at [0.01s, 1.86s, 3.70s, 5.55s, 7.39s, 9.24s, 11.09s, 12.93s].
- Strictly avoid [excluded ranges in footage pool, e.g., studio shots with micro brand marks]; zero legible brand text anywhere in the cut.
- Select [dark-studio tension opener + 4 high-impact outdoor high-speed shots], locking every cut cleanly to strong beats/bars (whole-frame cuts, zero flash frames, zero black/white borders):
  1. [0.00s–1.86s]: [dark-studio macro push-in and trigger-pull build-up].
  2. [1.86s–4.63s] (Shot 1): hit [1.86s] into [tunnel rapids and low bridge fly-through].
  3. [4.63s–7.39s] (Shot 2): hit [4.63s] into [canyon slot and 90-degree roll dive].
  4. [7.39s–9.24s] (Shot 3): hit [7.39s] into [vertical waterfall cliff dive] (slight slow-down if needed to fill cleanly with no overrun).
  5. [9.24s–12.93s] (Shot 4): hit [9.24s] into [golden pine-forest light-beam fly-through] (smoothly slowed around 0.5x to the end, never exceeding source bounds).
- Use crisp hard cuts or ultra-short (2–3 frame) speed push/pull transitions only; no black fades or cheesy templates.

[2. Minimalist Hero Title (Pure White Baseline for Round-2 Recolor)]
- From [10.16s–12.93s] (land sharply within 0.25s on the beat and hold steady), place a large minimalist headline "[4 Shots Break the Wind]" at the visual center (not blocking the subject, subtle vignette for contrast).
- Heavy bold sans-serif display type with strong mobile readability and clean tracking.
- Color requirement: keep ALL characters uniform cool pure white ([#F5F7FA]) with subtle shadow—do NOT pre-color the digit, keeping it as a clean baseline for next-round boxed recoloring.
- No English, subtitles, third-party brand names, frames, or extra small text.

[3. Audio]
- Start [music file] at 0.00s and fade out smoothly over [12.10s–12.93s] with no ending click.
- Subtle local whoosh/sub-impact accents allowed without overpowering the beat. Target integrated loudness around -17.0 LUFS, peak <= -1.2 dBTP, zero clipping or clicks.

[4. Self-Check]
Inspect opening/closing frames, every cut point, and the title frames to confirm zero borders, zero flash frames, zero brand text, and crisp title legibility.
```

## 常见毛病

1. **初版大字带过粗外描边，笔画边缘显毛刺**：实测中初版白字自带约 5px 粗描边，大屏能看清，细看字腔略显发毛；第二轮用本机 Agent 局部改色时顺手收干净描边，标题立刻像发布会级排版。
2. **素材池里隐藏微小品牌标或片尾叠画**：高速航拍与设备演示素材常在白棚镜头、服饰标签或片尾数帧里带出微小标识，必须在指令里明写避开区间并在成片后抽帧排查。
3. **尾部慢放越过原素材边界**：把最后一段拉慢铺到精确拍点时，若入点算错容易在最后 2–3 帧定格或黑屏，需核对出点余量。
4. **未给初版声明纯白基线**：若不提前约定初版统一纯白、下轮只改框选数字，两版做同帧前后对照时容易出现版式漂移。

## 精修指令示例（中文）

> 做法：留好初版，切到本机 Agent（如 Codex / Claude Code），停在标题稳定清晰帧（例如 `11.20s` / 第 336 帧）用框选标注工具框住目标数字后发送（0 平台分；按实际用过的指令整理，方括号换成你自己的）：

```text
只对当前时间线中 [10.17s–12.93s] 的标题做局部精准改色精修（严禁改动视频剪辑切点、画面内容、音轨混音和总时长 [12.933s]，不要导出视频，做好后直接打开时间线并简短汇报）：

1. 【局部精准改色】：把框选区域的数字「[4]」精准改成与主体呼应的灼热霓虹橙（主色 [#FF5A1F]，顶部可带极细微亮橙 [#FF8A3D] 质感高光，并加克制高级的暖橙外发光 glow 增强电影感，绝不糊成脏光团）。
2. 【保持其余文字冷峻纯白并修锐笔画】：其余「[镜破风]」保持冷峻纯白（[#F5F7FA]）配克制暗部柔影；同时把全部字符的外描边/阴影收干净，消除笔画边缘外凸毛刺，让字腔通透锐利，保持与原版完全相同的屏幕位置、字号和进场节奏（[10.17s] 砸定，[10.45s–12.93s] 稳定），以便与初版做同帧精确对照。
3. 完成后抽帧自检 [11.20s] 标题帧，确认「[4]」为鲜明灼热霓虹橙 [#FF5A1F]、其余字为冷峻纯白、背景与主体丝毫未改。
```

## 精修指令示例（English）

> 说明：以下英文版为上方中文实测精修指令的译文；实际跑片时发送的是中文版。

```text
Perform ONLY local precision recoloring on the title during [10.17s–12.93s] in the current timeline (strictly do NOT change any video cuts, footage content, audio mix, or total duration [12.933s]; do not export; open the timeline directly and report briefly when done):

1. [Local Precision Recolor]: Recolor ONLY the digit "[4]" inside the selected box to glowing neon orange matching the subject (primary [#FF5A1F], optional subtle bright-orange [#FF8A3D] top highlight, plus restrained cinematic warm-orange outer glow—never a muddy halo).
2. [Keep Other Characters Crisp Pure White & Clean Strokes]: Keep the remaining characters "[镜破风]" cool pure white ([#F5F7FA]) with subtle soft drop shadow; clean up heavy outer strokes/rough edges on all characters so counters stay crisp and razor-sharp, preserving the exact screen position, font size, and timing ([10.17s] lock-in, [10.45s–12.93s] steady hold) for exact same-frame comparison against v1.
3. Inspect the [11.20s] title frame afterward to confirm "[4]" is crisp [#FF5A1F], remaining text is pure white, and background/subject pixels are completely untouched.
```

## 实测成色与积分

> 以下为单次实测记录（以 Flova Koda `1.0.0-preview.41` · Claude Opus 5.6 出初版 + 本机 Codex 框选改色精修为例），**不代表固定价格**；本机精修不扣平台分，但消耗自有本机订阅额度；外部定制配乐（如 Lyria 4）费用另计。

| 项目 | 本次实测结果 |
| --- | --- |
| 软件版本与模型 | Flova Koda `1.0.0-preview.41` · Claude Opus 5.6 初版 + 本机 Codex 框选改色 |
| 实测表现 | 从 21.27 秒素材池自动挑出 5 段高速穿越镜头，踩满 130 BPM 7 小节，0 黑场、0 闪帧、0 品牌字、0 额外咔哒声，`-17.24 LUFS / -2.74 dBTP`；框选改色后「4」变为灼热霓虹橙并收净 5px 粗描边，背景与音轨零改动 |
| 初版消耗与耗时 | **234 平台分**（Claude Opus 5.6，44 步）· 界面计时 `7 分 49 秒` |
| 本机精修消耗与耗时 | **1 轮 · 0 平台分**（本机 Codex，22 步，走自有本机订阅）· 界面计时 `3 分 18 秒` |
| 外部配乐说明 | 本次使用外部 AI 作曲模型（Lyria 4）生成的 130 BPM 纯器乐（费用另计，非剪辑台自带曲库） |
| 适用边界 | **高速选镜卡点与局部框选改色可直接省掉大量 AE 手工操作**；但导出剪映后标题会变成透明通道视频层，改字改色须回 Koda 或本机代码 |

## 哪里还得人工

- **先标清素材池里的禁区与节拍网格**：提前挑出带微距标识或穿帮的秒数、测出配乐精确小节线写进指令，远比让 AI 盲猜省分且成色稳得多。
- **人眼核验品牌标与收尾帧**：重点抽看所有切点、最后 5 帧以及片尾标题帧，确认零品牌残留、零黑边闪帧，并在手机屏幕宽度下确认橙字与白字都清晰。
- **剪映草稿导出边界**：实测导出的剪映草稿包含 5 条独立轨道——主视频轨保留 18 段可调切点片段、配乐与音效独立分轨，但**标题层会导出为透明通道视频文件**，在剪映里可移动/调时，无法双击改字或改色，要改字面或颜色须回原剪辑台或本机代码。
- **发布前人工回听**：仪器测出零咔哒声与响度达标后，仍建议戴耳机或扬声器完整听一遍确认主观听感。
