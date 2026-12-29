# 06｜实时折射液态熔融大字排版

> **适用定位**：电影预告片或视觉短片里的三幕式大字排版，在高速巨浪/激流等高动态实拍底片上，由代码逐帧实时驱动底片折射、冷银/深海蓝液态水银质感、冰白锐利高光边与笔画底部流动熔流拉丝，同时死守汉字骨架可读性底线。
>
> **以前用 AE 怎么做、烦在哪 → 现在怎么解决**：在 AE 里做「文字折射底片水波 + 液态垂丝」工序很碎——得先给文字套湍流置换（Turbulent Displace）和粗糙边缘（Roughen Edges）造液态形变，再挂置换图（Displacement Map）绑定底片水浪层做折射，叠 CC Glass 或 Bevel Alpha 出水银高光，拉丝还得靠液化（Liquify）或粒子配合 Simple Choker 控边缘（阈值多偏一点字腔就会糊成白团），三组大字还要分别建预合成调演化关键帧。现在把无字海蚀洞巨浪底片和 100 BPM 配乐喂进 Koda，切 Claude Opus 5.6 把三幕出入秒数、实时折射、冰白高光边缘和严禁糊团写死，10 分 38 秒一轮直出定稿。

## 要准备什么素材与参考

- **高动态水景 / 激流满幅底片（必填）**：画面有丰富高光与暗部层次的实拍或航拍底片（例如单次实测用 10.90 秒 / 327 帧、1080p / 30fps：0–6.5 秒穿海蚀洞巨浪慢放 → 6.5–10.9 秒冲隧道激流慢放），零黑边、零闪帧。
- **带明确高潮重击点的卡点配乐（必填或本地合成）**：例如 100 BPM 史诗节拍纯器乐，提前测出全部小节线与终极高潮砸落点（如 `0.09s、2.49s、4.88s、7.28s、9.68s`）。本次升级测试使用了外部 AI 作曲模型（如 Lyria 4）生成的定制配乐（费用另计，非剪辑台自带曲库）；日常亦可改用剪辑台内置免费曲库或本地合成。
- **极简两字三幕文案**：每幕控制在 **2 个高张力汉字**（如「破浪 → 穿洞 → 破界」）；字数越精炼、字号越大，实时水波折射和底部垂丝越显电影质感且绝不糊成白团。
- **公开风格参考（可选，严禁入片）**：如需找液态熔流思路，可浏览 [Liquid Melt Blur Text Effect（Envato Elements 公开预览页）](https://elements.envato.com/liquid-melt-blur-text-effect-HF5F6TK)；本仓库不打包任何付费模板文件。

## 初版指令（中文）

> 按最新高推理视觉模型（Claude Opus 5.6）一轮直出定稿指令整理，把方括号里的内容换成你自己的：

```text
只使用项目内已导入的 [水景底片文件名]（[10.90秒]、[327帧]，[前段穿海蚀洞巨浪慢放、后段冲隧道激流慢放]）与配乐 [配乐文件名]（[100 BPM]），制作一条 16:9、1920×1080、30fps、总时长精确为 [10.90 秒]（[327 帧]）的「电影预告片级液态流体熔融大字排版」时间线。禁止联网搜索、禁止调用任何付费或外部生成服务、不要导出视频，做好后直接打开时间线并简短汇报。

【一、画面与时长规范】
- 底片 [水景底片文件名] 全片原速满幅 1080p 30fps（[0.00s–10.90s]，[327 帧]），零黑边、零白边、零闪帧、绝不裁切丢内容。

【二、三幕液态流体熔融中文大字（精准踩小节与高潮重击）】
配乐 [配乐文件名] 的精确小节线为：[0.09s、2.49s、4.88s、7.28s、9.68s]（其中 [9.68s] 为高潮重击砸落点）。
设计三幕极简中文大字，随画面巨浪与激流推进，不加英文、不加副标、绝不出现测试字条或任何品牌词：
1. 第一幕「[破浪]」（[0.90s–3.80s]）：
   - 位于画面上方偏中黄金视觉区（不挡主体与亮光中心），[0.90s] 起由水雾波动凝聚成字，[2.49s] 小节线达全盛清晰态，[3.45s–3.80s] 随浪花拉丝溶解消散。
2. 第二幕「[穿洞]」（[4.88s–8.10s]）：
   - 精准踩 [4.88s] 小节线在场景切换进入暗部区域时凝聚浮现，在 [6.50s–7.60s] 暗石顶部阴影区呈现高对比液态冷银质感，[7.70s–8.10s] 随飞溅水雾熔流散开。
3. 第三幕终极主标「[破界]」（[9.00s–10.90s]，高潮砸落点精准锁定 [9.68s]）：
   - [9.00s–9.68s] 液态水流极速向画面中心汇聚拉满张力；
   - [9.68s] 精准踩音乐高潮重击瞬间砸定大号「[破界]」全盛形态（配极克制 2–3 帧微幅冲击缩放与冷银水光掠过），[9.75s–10.85s] 保持稳固清晰、流动液态边缘拉丝与细腻水波折射，直至 [10.90s] 电影感收束。

【三、液态流体大字视觉工艺硬标准】
- 必须具备电影片头级「实时底片水波折射 + 边缘熔流拉丝 + 冷银/海蓝高光边缘」质感：
  - 字体选用厚重粗黑体/电影标题体（大字号、宽呼吸感字距，手机端一眼震撼）。
  - 质感层次：半透明深海青蓝/冷银液态金属水感字心（实时折射底片当下帧画面）+ 顶部与折角处锐利冷白/冰蓝高光边缘 + 笔画底部自然下垂的细腻液态熔流拉丝、水滴与微幅水波起伏动画（由 SVG filter / Canvas 逐帧实时驱动，丝滑连贯）。
  - 可读性底线：绝不允许糊成一团白雾或廉价外发光 PPT 字！笔画骨架必须清晰锐利、一眼可读，文字背后配极克制柔和的局部暗部渐变衬托（无生硬黑框），在亮色浪花与强光斑上依旧层次分明。

【四、音频规范】
- 主配乐 [配乐文件名] 从 0.00s 对齐零点播放，在 [10.15s–10.90s] 平滑淡出收净，避免尾端硬切爆音。
- 可在 [9.68s] 高潮砸落点叠加一道极克制、干净的本地低频水浪冲击/次低音点缀增强影院冲击感，但绝不盖过原曲弦乐与铜管。
- 整片综合响度约 -17.0 LUFS，音频峰值 <= -1.2 dBTP，零爆音零咔哒声。

【五、自检】
建好后重点抽帧自检三幕大字全盛帧（[2.50s、7.20s、9.70s/10.20s/10.60s]）与局部放大细节，确认液态拉丝清晰不糊、笔画锐利可读、零黑边、零闪帧、零多余文字。
```

## 初版指令（English）

> 说明：以下英文版为上方中文实测指令的译文，便于英文环境使用；实际跑片时发送的是中文版。

```text
Use ONLY the imported [water footage file] ([10.90s], [327 frames], [sea-cave slow-mo waves into tunnel rapids]) and music track [music file] ([100 BPM]) in this project to build a 16:9, 1920x1080, 30fps, exact [10.90s] ([327 frames]) "film-trailer liquid-melt kinetic typography" timeline. No web search, no paid or external generation, and do not export; open the timeline directly when finished and report briefly.

[1. Footage & Duration]
- Keep [water footage file] full-frame 1080p 30fps at native speed ([0.00s–10.90s], [327 frames]) with zero black/white borders, zero flash frames, and zero content-losing crop.

[2. Three-Act Liquid-Melt Display Titles (Locked to Bars & Climax Hit)]
[music file] exact bar lines: [0.09s, 2.49s, 4.88s, 7.28s, 9.68s] (with [9.68s] as the epic climax hit).
Design three minimalist high-impact display titles following the waves and rapids—no English, no subtitles, no test bars, no brand names:
1. Act 1 "[Break the Wave]" ([0.90s–3.80s]): positioned in the upper-center golden zone (not blocking the main light/subject), condensing from water mist at [0.90s], reaching full clarity on the [2.49s] bar, and dissolving into liquid streaks over [3.45s–3.80s].
2. Act 2 "[Pierce the Cave]" ([4.88s–8.10s]): locking onto the [4.88s] bar as the shot enters the dark rock arch, presenting high-contrast cool-silver liquid typography against the dark upper shadow over [6.50s–7.60s], then melting into spray over [7.70s–8.10s].
3. Act 3 Hero Title "[Break the Bounds]" ([9.00s–10.90s], climax hit locked at [9.68s]): liquid streams surge inward over [9.00s–9.68s]; slam into full crisp form right on the [9.68s] hit (subtle 2–3 frame impact scale + cool-silver glint sweep), holding clear with flowing lower drips and fine water refraction through [10.85s] into a cinematic finish at [10.90s].

[3. Visual Craft Hard Standards]
- Film-title level "live footage refraction + melting lower drips + cool-silver/ice-blue specular rims":
  - Heavy bold display typeface with generous tracking and immediate mobile readability.
  - Translucent deep-sea cyan/cool-silver liquid-mercury letter body refracting the live underlying video frame, razor-sharp ice-white highlights along top strokes and corners, and delicate animated lower drips/threads driven frame by frame via SVG filter / Canvas.
  - Legibility floor: never blur into white fog or cheap glowing slide text; stroke skeletons must stay crisp and instantly readable, backed by a very restrained soft local dark gradient scrim (no hard black box).

[4. Audio]
- Start [music file] at 0.00s and smoothly fade out over [10.15s–10.90s] with no ending pop.
- Optional restrained local sub-bass water impact accent on [9.68s] without overpowering strings/brass.
- Target integrated loudness around -17.0 LUFS, peak <= -1.2 dBTP, zero clipping or clicks.

[5. Self-Check]
Inspect peak frames of all three acts ([2.50s, 7.20s, 9.70s/10.20s/10.60s]) and zoomed-in details to confirm clean liquid drips, crisp legible strokes, zero borders, zero flash frames, and zero extra text.
```

## 常见毛病

1. **快剪/轻量模型容易把汉字内孔糊白或拉变形**：常规高档快剪模型（如 Astra）跑液态熔流大字时，极简独体字容易垂出多余分支、笔画密的汉字内孔容易被内发光填死，即使再补本机精修整体仍偏糊；切高推理视觉模型（Claude Opus 5.6）后，字心折射与骨架可读性一次到位。
2. **底片局部过亮导致液态字淹没**：亮白色浪花与强光洞口背景容易吃掉冷银高光，需要在指令里提前规划好每幕大字落在暗石阴影区或配极克制局部暗部渐变衬托。
3. **单幕字数过多导致拉丝互相打架**：液态拉丝与折射滤镜在 2–3 字大标题上效果最炸；若一句话塞进 6–8 个小字，笔画间距太窄，垂丝会黏连成一团。

## 精修指令示例（中文）

> **说明**：本次升级版由 Claude Opus 5.6 **一轮直出定稿（0 轮本机精修）**。如果你改用更省分的快剪模型出初版，遇到某一幕汉字变形、内孔被发光填白或背景过亮，可切本机 Agent（0 平台分）锁定单幕时段局部精修（方括号换成你自己的）：

```text
只改 [第一幕 0.90–3.80 秒] 的「[破浪]」。现在笔画内孔发光偏重、下沿拉丝略乱。减弱字面过曝与内发光，给复杂汉字内孔留出深色间隙，保住清晰笔画骨架，只在笔画底部保留细腻自然的流动液态拉丝与微幅水滴，背后局部暗部渐变略加深约 10% 保证亮浪花上高对比。其余两幕、底片画面、剪辑和音轨完全不动。仅限本项目，禁全盘搜索、外部应用、联网生成、付费工具。直接改，完成后跑一次内置审片，简报结果，不导出。
```

## 精修指令示例（English）

> 说明：以下英文版为上方中文精修示例的译文；本次 Opus 5.6 终版一轮直出，未执行本轮精修。

```text
Refine ONLY "[Break the Wave]" during [Act 1, 0.90–3.80s]. Currently the inner counters are slightly washed out by glow and the lower drips are cluttered. Tone down face overexposure and inner glow to keep dark separation inside complex counters, preserve crisp stroke skeletons, keep delicate flowing liquid drips only along the lower stroke edges, and deepen the soft local dark gradient behind the text by ~10% for high contrast against bright waves. Leave the other two acts, footage, cuts, and audio completely untouched. Stay strictly within this project; no disk-wide search, external apps, online generation, or paid tools. Apply directly, run one built-in review afterward, report the result briefly, and do not export.
```

## 实测成色与积分

> 以下为单次实测记录（以 Flova Koda `1.0.0-preview.41` · Claude Opus 5.6 一轮直出为例），**不代表固定价格**；相比此前常规快剪模型容易字腔填白糊团的表现，复杂液态中文大字是切高推理视觉模型回报很高的场景。外部定制配乐（如 Lyria 4）费用另计。

| 项目 | 本次实测结果 |
| --- | --- |
| 软件版本与模型 | Flova Koda `1.0.0-preview.41` · Claude Opus 5.6 一轮直出 |
| 实测表现 | 一轮直出定稿：字心实时折射底片当下帧画面、冷银配深海蓝水银质感、冰白高光边锐利、底部悬垂细腻流动液态拉丝，三幕踩 100 BPM 小节与 `9.68s` 高潮砸定「破界」；`-16.68 LUFS / -1.44 dBTP`、0 黑场、0 咔哒声 |
| 初版消耗与耗时 | **347 平台分**（Claude Opus 5.6 一轮直出，62 步）· 界面计时 `10 分 38 秒` |
| 本机精修消耗与耗时 | **0 轮 · 0 平台分**（一轮直出定稿） |
| 外部配乐说明 | 本次使用外部 AI 作曲模型（Lyria 4）生成的 100 BPM 纯器乐（费用另计，非剪辑台自带曲库） |
| 适用边界 | **预告片级 2–4 字大标题液态熔融可省掉 AE 多层置换、液化与三组预合成调试**；但单轮 347 分、跑 10 分多钟，更适合开篇或高潮大字；超长句小字或三维液体动力学仍回 AE / 三维软件 |

## 哪里还得人工

- **逐幕放大抽帧查笔画骨架与内孔**：机器审片判不了中文液态滤镜有没有把字糊团，必须人眼放大看每幕全盛帧并缩到手机宽度确认一眼可读。
- **核对高潮帧卡点**：确认第三幕主标砸定帧与配乐高潮重击严丝合缝，没有提前或晚半拍。
- **跨软件修改边界**：导出到剪映或达芬奇后，实时折射液态字会转为视频层，改文案、字号或拉丝强度须回原剪辑台或本机代码。
