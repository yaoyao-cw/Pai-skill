# 07｜前景遮挡文字穿透（带朱砂印「光影」）

> **适用定位**：人物或建筑横移镜头里，背景墙上的大字随前景大柱划过逐步露出，切近景后在人物左侧亮墙落一枚朱砂小印「光影」；入稿版采用 Claude Opus 5.6 一轮直出（148 分），零片尾白屏、自带柔和羽化且朱砂印一次落稳。
>
> **以前用 AE 怎么做、烦在哪 → 现在怎么解决**：以前得先用 3D Camera Tracker 或 Mocha AE 把墙上大字钉稳在背景墙面，再给前景横移的大黑柱画遮罩（Mask）逐帧 K 路径（Mask Path）或用动态笔刷（Roto Brush）抠出柱子做轨道遮罩（Track Matte），最后按景深虚焦手动调遮罩羽化（Mask Feather）。最容易翻车的是柱子移进暗部、或后面刚好叠着细门框——自动跟踪和笔刷很容易吸偏，只能放大画面一帧帧手拉贝塞尔节点。现在直接把无字底片喂进 Koda，切 Claude Opus 5.6 并在指令里给出 3 个关键柱缘横坐标防误认门框，3 分 21 秒一轮直出定稿，片尾零白屏、自带约 31px 柔和羽化，人物左侧亮墙的朱砂小印「光影」也一次落稳。

## 要准备什么素材与参考

- **人先挑好的无字横移底片（必填）**：前景遮挡物（如黑柱、墙角、车体）与背景墙面有明显横移视差（例如单次实测用 10 秒两镜：0–5.5 秒前景黑柱左移露人物 → 5.5–10 秒人物近景，1080p / 30fps）。
- **3 个关键时间点的柱缘位置（强烈建议）**：开工前先量出几个关键时刻（如 2 秒、2.5 秒、3 秒）前景柱缘在 1920 宽画面里的横向 `x` 坐标写进初版指令，防止模型把后面叠着的细门框误认成大柱右缘。
- **遮挡示意参考（仅快剪模型可选）**：本次入稿的 Claude Opus 5.6 版**仅喂纯底片、未喂遮罩参考样片**即一轮直出；如改用快剪模型（如 GPT-6.3 Astra）且遮罩容易认偏，可再补充一张简易遮挡示意参考（参考与底片分开提交，严禁参考画面入片）。

## 初版指令（中文）

> 按 Flova Koda `1.0.0-preview.41` · Claude Opus 5.6 入稿版一轮直出原文整理（未喂参考样片），把方括号里的内容换成你自己的：

```text
[10秒] [古风人物片《光影》]。完全只用 [底片文件名]：[0–5.5秒] 前景黑柱向左移、人物露出，固定在墙上的浅金宋体「[光影]」二字（横排位置约 [x=625–1025, y=430–630]），不动不淡入，只用贴着前景大黑柱右缘的遮罩从右向左逐渐露字。务必跟踪大柱右缘，不要认成后面的细门框；[2秒] 柱缘约 [1090]，[2.5秒] 约 [815]，[3秒] 约 [590]（1920 坐标）。[5.5秒] 切人物近景，淡出落一枚朱砂小印「[光影]」。古琴与细腻竹风卡点，不要测试字条。[底片文件名] 原速全长，横屏 1080p 30fps。优先内置免费配乐，无离线素材则本地合成 120BPM 器乐及同步音效。仅项目与内置技能，禁全盘搜索、外部应用、联网生成、付费。直接做可编辑时间线，不用问方案，无需审片与导出，简短回复。
```

## 初版指令（English）

> 说明：以下英文版为上方中文实测指令的译文，便于英文环境使用；实际跑片时发送的是中文版。

```text
[10s] [period portrait film "Light & Shadow"]. Use ONLY [footage file]: during [0–5.5s], as the dark foreground pillar moves left revealing the person, anchor pale-gold serif characters "[Light & Shadow]" onto the background wall (horizontal position approx. [x=625–1025, y=430–630]); keep the text static with no fade-in, revealing it strictly from right to left with a mask hugging the right edge of the large dark foreground pillar. Be sure to track the right edge of the main pillar rather than the thin doorframe behind it; pillar edge is around [1090] at [2s], [815] at [2.5s], and [590] at [3s] (on a 1920px width). At [5.5s], cut to the close-up portrait and fade out with a small vermilion seal "[Light & Shadow]". Sync guqin and gentle bamboo wind SFX, with no test bars. Keep [footage file] full length at native speed, landscape 1080p 30fps. Prefer built-in free music; if no offline track is available, synthesize 120 BPM instrumental music and synced SFX locally. Use only project files and built-in skills; no disk-wide search, external apps, online generation, or paid tools. Build an editable timeline directly without asking for plan approval, skip review and export, and reply briefly.
```

## 常见毛病

1. **快剪模型在门框与柱子重合时容易硬裁穿帮**：同题对照中，GPT-6.3 Astra 一轮直出为 `0–1 px` 硬边、细门框经过时比柱缘提前约 `17 px` 露字，且片尾拖出 24 帧纯白场把人物吞掉；切 Claude Opus 5.6 后上述问题一轮全部消掉。
2. **暗部宽羽化偶有极轻柔光渗出**：Opus 5.6 自带约 31px 柔和羽化，第 80 帧遮罩中线误差仅 `−1 px`，但在个别暗部帧（如第 79 帧）羽化最左端低透明度拖尾仍有极轻微提前渗出，追求像素级严丝合缝时仍可用本机喂逐帧坐标锁边。
3. **亮墙上的浅金字对比偏弱**：浅色字落在大面积亮墙上时容易发淡，缩到手机宽度看要额外留意对比度。
4. **复杂飘动前景边缘仍难全自动搞定**：像大风里飘动的长发或细碎树叶这类交错前景，仍需回 AE 精抠。

## 精修指令示例（中文）

> **说明**：本次入稿的 **Claude Opus 5.6 版（148 分）一轮直出定稿（0 轮本机精修）**，片尾无白屏且朱砂小印「光影」一次落稳。如果你改用更省分的快剪模型（如 GPT-6.3 Astra，104 分）出初版遇到硬边穿帮和片尾白屏，或者想在暗部重合帧做像素级坐标锁边，可切本机 Agent（0 平台分）分两轮只修对应时段（下方两轮指令均已在 Astra 基线上实测跑通，方括号换成你自己的）：

**第 1 轮精修（只修 2–3 秒柱缘逐帧羽化）：**

```text
只改 [2–3秒] 标题的遮挡边缘。原先是硬裁，细门框经过时比大柱估测边缘提前约 [17px]。按从 [底片文件名] 前景量出的坐标锁定遮罩，0基帧号 [60到90] 每帧 x 依次是 [1092,1071,1071,1052,1027,986,962,962,941,919,899,878,878,853,831,813,797,797,783,768,738,714,714,689,668,640,618,618,605,594,586]。每帧以 x 为 50% 透明度线，在 x-9 到 x+9 像素间做细腻平滑羽化，左边全遮右边全露，匹配前景虚焦，不能整字淡入。字形位置和其他时段、音乐完全不动。仅限本项目，禁全盘搜索、外部应用、联网生成、付费工具。直接改，完成后跑一次内置审片，简报结果，不导出。
```

> 注：「0 基帧号」即从第 0 帧开始计数；上面这串逐帧坐标是从实测底片前景柱缘量出来的，实操时请换成你底片里自己量出的坐标。

**第 2 轮精修（只修 8.5–10 秒片尾白场与印章）：**

```text
只改片尾 [8.5–10秒]。现在全幅淡到白底，丢了人物。取消白场，人物近景保留到片尾，亮度平顺降约 [25%]，朱砂「[光影]」印在右侧暗部放大到原来 [1.6倍]，落稳停留，不能裁边。[0–8.5秒]（包括前面修好的遮罩）、原音和时长全部别变。仅限本项目，禁全盘搜索、外部应用、联网生成、付费工具。直接改，完成后跑一次内置审片，简报结果，不导出。
```

## 精修指令示例（English）

> 说明：以下英文版为上方两轮中文实测精修指令的译文；本次入稿的 Opus 5.6 新版一轮直出，未执行这两轮精修。

**Round 1 (2–3s frame-by-frame feathered edge):**

```text
Change ONLY the title occlusion edge in [2–3s]. Currently it is a hard cut and reveals about [17px] early as the thin doorframe passes the pillar. Lock the mask to the foreground pillar coordinates measured from [footage file]; for 0-based frames [60 to 90], each frame's x position is [1092,1071,1071,1052,1027,986,962,962,941,919,899,878,878,853,831,813,797,797,783,768,738,714,714,689,668,640,618,618,605,594,586]. Use x as the 50% opacity midpoint on each frame with smooth feathering from x-9 to x+9 pixels—fully hidden on the left, fully revealed on the right—matching the foreground blur with no full-word fade-in. Leave typography, position, all other time ranges, and music untouched. Stay strictly within this project; no disk-wide search, external apps, online generation, or paid tools. Apply directly, run one built-in review afterward, report the result briefly, and do not export.
```

**Round 2 (8.5–10s remove whiteout & enlarge seal):**

```text
Change ONLY the ending [8.5–10s]. Currently it fades the entire frame to white and loses the person. Remove the whiteout, keep the close-up portrait through the end with brightness smoothly dimmed by about [25%], scale the vermilion "[Light & Shadow]" seal to [1.6x] in the darker right area, and settle cleanly without clipping the edges. Leave [0–8.5s] (including the repaired mask), original audio, and duration completely untouched. Stay strictly within this project; no disk-wide search, external apps, online generation, or paid tools. Apply directly, run one built-in review afterward, report the result briefly, and do not export.
```

## 实测成色与积分

> 以下为单次实测记录（以 Flova Koda `1.0.0-preview.41` · Claude Opus 5.6 一轮直出带朱砂印「光影」入稿版为主，并附同题 GPT-6.3 Astra 基线对照），**不代表固定价格**；本机精修消耗自有本机订阅额度。

| 项目 | Claude Opus 5.6（入稿版 · 一轮直出） | GPT-6.3 Astra（同题对照基线） |
| --- | --- | --- |
| 软件版本 | Flova Koda `1.0.0-preview.41` | Flova Koda `1.0.0-preview.41` |
| 实测表现 | **一轮直出定稿**：仅喂纯底片、无遮罩参考图，一轮消除片尾 24 帧纯白场，片尾朱砂小印「光影」清晰落在人物左侧亮墙不挡脸；第 65–85 帧自带约 `31 px` 柔和羽化，第 80 帧遮罩中线误差仅 `−1 px` | 一轮直出为 `0–1 px` 硬边且门框处提前约 `17 px` 露字，片尾出现 24 帧纯白场吞掉人物；须再接本机 Codex 2 轮精修（喂 31 帧柱缘坐标做 ±9 px 羽化 + 去白场并放大印章）才能交付 |
| 云端扣分与耗时 | **148 平台分**（22 步）· 界面计时 `3 分 21 秒` | **104 平台分**（17 步）· 界面计时 `2 分 06 秒` |
| 本机精修消耗与耗时 | **0 轮 · 0 平台分**（一轮直出定稿） | **2 轮 · 0 平台分**（走自有本机订阅）· 界面计时 `2 分 11 秒 + 1 分 29 秒` |
| 仍有瑕疵 / 边界 | 亮墙上的浅金字对比度偏弱；第 79 帧暗部 31 px 宽羽化最左端低透明度拖尾有极轻微提前渗出 | 一轮易出硬边穿帮与片尾白场，必须靠本机精修兜底 |
| 适用边界 | **带直边前景柱子的遮罩显字与落印可直接切 Opus 5.6 一轮直出**（多花 44 分与 1 分多钟省掉两轮人工坐标精修）；大风飘发、细碎树叶等复杂边缘仍回 AE 精抠 | 追求最低云端扣分且愿意手量逐帧坐标接本机精修时可选 |

## 哪里还得人工

- **先量 3 个关键柱缘坐标写进指令**：门框和柱子重合处别全靠模型猜，人工量出 `2 秒 / 2.5 秒 / 3 秒` 三个柱缘横坐标写死在指令里，一轮命中率会高得多。
- **优先选 Opus 5.6 避开白场与硬边**：本条仅多 44 分和 1 分 15 秒就能跳过 24 帧白场、硬边穿帮与两轮本机精修，综合效率明显高于快剪基线。
- **肉眼核对亮墙字色对比度与朱砂印位置**：浅金字叠在亮墙上时对比度偏弱，交付前缩到手机宽度确认是否需要压深字色，并核对朱砂印「光影」没有挡脸或裁边。
- **复杂交错边缘与导出边界**：飘动长发、细碎树叶仍需回 AE 手动精抠；导出剪映或达芬奇后，遮罩与印章层会变成透明视频层，想调羽化宽度或印章位置得回 Koda 或本机代码。
