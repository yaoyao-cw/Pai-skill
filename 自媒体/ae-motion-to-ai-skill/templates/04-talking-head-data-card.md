# 04｜动态数据图卡（配字幕 / 口播）

> **适用定位**：在科技或产品讲解片里，往同一硬件主题的示意底片上叠带进度音效的动态数据横条和同步原生字幕，把数字与口径边界一次讲清，同时保留剪映和达芬奇里的字幕可改能力。
>
> **以前用 AE 怎么做、烦在哪 → 现在怎么解决**：以前得先搭底板、标题和刻度线，再给每条数据柱建形状图层、把锚点挪到左端调缩放关键帧；要让数字随柱条同步滚到终值，还得挂滑块控制（Slider Control）写 `linear()` 或取整表达式，再单独对齐底部字幕和进度音效。最磨人的是后期改数——哪怕只改一个数字或调大单位字号，都得钻进预合成（Pre-comp）改滑块和文字层再重新渲染整条。现在把连续 GPU 芯片示意底片导入 Koda，切 Claude Opus 5.6 把常驻标题、三个入场秒数、三条口径与读数及底部字幕一次写进指令，2 分 35 秒一轮直出定稿。

## 要准备什么素材与参考

- **同一主题的无字示意底片（必填）**：选用与数据主题一致、光线稳定且不挡文字区的科技画面（例如本次实测用 12 秒从 GPU 芯片、晶圆到铜互连的连续硬件画面，1080p / 30fps），避免与内容割裂的无关画面。**务必注明：这段 GPU 芯片底片是视觉示意画面，不是测试设备的现场实拍。**
- **排版参考图（可选，与底片分开提交）**：1 张静态科技排版参考图，**指令里必须明文禁止抄参考图里的数据，也禁止参考图入片**。
- **核对无误的数据表（核心）**：提前准备好每一行的标签、准确数值、单位、对应字幕，以及口径声明（如果几组数字测法不同，画面上必须醒目标注「三种测试口径，不可直接比较」）。

## 初版指令（中文）

> 按 Flova Koda `1.0.0-preview.45` · Claude Opus 5.6 一轮直出指令整理，把方括号里的内容换成你自己的：

```text
[12秒] 动态数据口播卡，字幕代口播。[GPU芯片示意底片文件名] 原速，底片画面可见且全程保持同一硬件示意主题，[参考文件名] 只学蓝黑科技排版，禁抄图中数据。常驻标题「[双卡 V100 × Qwen4-35B-A3B]」、单位 [tok/s]、醒目「[三种测试口径，不可直接比较]」。[0.5、4、7.5秒] 依次进三行，标签、数值与横条同步滚入，长度严格同比，终值保留到片尾：「[单路续写 · 解码峰值 509.3]」「[256 路 · 墙钟合计 1,351.8]」「[双路独立 · 解码合计 2,208.5]」。底部字幕随三拍依次说「[一个对话续写]」「[256 路并发，按总耗时算]」「[两张卡各跑一路，出字速度相加]」。大字不重叠，独立进度音效。[底片文件名] 原速全长，横屏 1080p 30fps。先看 [参考文件名] 仅学风格，严禁入片。优先内置免费配乐，无离线素材则本地合成 120BPM 器乐及同步音效。仅项目与内置技能，禁全盘搜索、外部应用、联网生成、付费。直接做可编辑时间线，不用问方案，无需审片与导出，简短回复。
```

## 初版指令（English）

> 说明：以下英文版为上方中文实测指令的译文，便于英文环境使用；实际跑片时发送的是中文版。

```text
[12s] animated data talking-head card with subtitles standing in for voiceover. Keep [GPU chip visual-illustration footage file] at native speed with the background footage visible and maintaining the same hardware-illustration theme throughout; inspect [reference file] only for dark-blue tech layout styling and never copy any numbers from it. Persistent header: "[Dual V100 x Qwen4-35B-A3B]", unit [tok/s], and a prominent note "[Three test scopes, not directly comparable]". Reveal three rows in sequence at [0.5s, 4s, 7.5s], syncing labels, rolling numbers, and strictly proportional horizontal bars that hold through the end: "[Single-stream continuation · decode peak 509.3]", "[256 concurrent · wall-clock total 1,351.8]", "[Dual independent · combined decode 2,208.5]". Bottom subtitles appear on the three beats: "[One conversation continuing]", "[256 concurrent streams counted by total elapsed time]", "[Each card runs one stream, speeds summed]". Large text with no overlap and dedicated progress SFX. Keep [footage file] full length at native speed, landscape 1080p 30fps. Inspect [reference file] for style only and never insert it into the cut. Prefer built-in free music; if no offline track is available, synthesize 120 BPM instrumental music and synced SFX locally. Use only project files and built-in skills; no disk-wide search, external apps, online generation, or paid tools. Build an editable timeline directly without asking for plan approval, skip review and export, and reply briefly.
```

## 常见毛病

1. **底片主题和数据内容割裂**：底片如果混进无关场景（或前后镜头跳主题），会分散观众对数字的注意力；换成连续同一主题的 GPU 芯片/晶圆/铜互连示意底片，观感统一得多，但必须在正文或角标说明「视觉示意、非测试设备实拍」。
2. **手机上看单位偏小，三行容易被当成直接提速对比**：单位只缩在表头角落时，手机观众扫一眼很容易把第三行高数字当成第一行的提速倍数；务必在画面上醒目保留「三种测试口径，不可直接比较」并确保 `tok/s` 清晰可读。
3. **末行单位略挤**：在第三行大数字右侧补大号 `tok/s` 时，如果留白偏紧，数字与单位间距会略显紧凑。
4. **横条比例不严**：部分快剪模型为了视觉饱满会拉长最短条，破坏严格同比；交付前务必量定格条长确认按数值严格同比绘制。
5. **导出后只能改字幕，不能直接改图卡数字**：进剪映或达芬奇后，只有字幕保留为原生文字或独立 `.srt` 字幕文件，数字和柱条全变成视频层。

## 精修指令示例（中文）

> **说明**：本次新版由 Claude Opus 5.6 **一轮直出定稿（0 轮本机精修）**，已直接补齐大号 `tok/s` 单位与条头亮点。如果你用快剪模型出初版后发现 7.5–12 秒手机端单位太小、或想单独加强第三行视觉焦点，可切本机 Agent（0 平台分）只修这一段（方括号换成你自己的）：

```text
只改 [7.5–12秒] 第三组入场后的阅读层次。手机上单位太小，三条又容易被误解成提速对比。保持前两行位置不变、三条等比和全部原文原数值，第三行数字右侧滑出一枚同色大号 [tok/s]，第三条增长时由一个亮点沿条头跑到终点轻闪后停，字幕和表头别动。只调整这一段视觉焦点，别碰音轨和时长。仅限本项目，禁全盘搜索、外部应用、联网生成、付费工具。直接改，完成后跑一次内置审片，简报结果，不导出。
```

## 精修指令示例（English）

> 说明：以下英文版为上方中文精修示例的译文；本次 Opus 5.6 新版一轮直出，未执行本轮精修。

```text
Refine ONLY the reading hierarchy after the third row enters in [7.5–12s]. The unit is too small on mobile and the three bars can easily be misread as a speedup comparison. Keep the first two rows in place, preserve strict bar proportions and all exact text and numbers, slide out a larger matching-color [tok/s] unit to the right of the third row's number, and have a bright dot ride the tip of the third bar as it grows, flashing softly at the end before stopping; do not touch the subtitles or header. Adjust visual focus for this segment only, without touching audio or duration. Stay strictly within this project; no disk-wide search, external apps, online generation, or paid tools. Apply directly, run one built-in review afterward, report the result briefly, and do not export.
```

## 实测成色与积分

> 以下为单次实测记录（以 Flova Koda `1.0.0-preview.45` · Claude Opus 5.6 一轮直出为例），**不代表固定价格**。

| 项目 | 本次实测结果 |
| --- | --- |
| 软件版本与模型 | Flova Koda `1.0.0-preview.45` · Claude Opus 5.6 一轮直出 |
| 实测表现 | 一轮直出定稿：底片全程为连续 GPU 芯片→晶圆→铜互连视觉示意画面（非测试设备实拍）；三条横条严格同比绘制，读数依次定在 `509.3`、`1,351.8`、`2,208.5 tok/s`，完整保留「三种测试口径，不可直接比较」与三句同步字幕，大号 `tok/s` 单位与条头亮点在手机竖屏一眼可读；末行单位略挤 |
| 初版消耗与耗时 | **117 平台分**（Claude Opus 5.6，27 步）· 界面计时 `2 分 35 秒` |
| 本机精修消耗与耗时 | **0 轮 · 0 平台分**（一轮直出定稿） |
| 适用边界 | **规则动态数据图卡可省掉 AE 形状柱条与滑块表达式搭架**；本次以字幕代口播，未测人声语速同步；导出剪映后仅字幕可改，数字和柱条全转为视频层 |

## 哪里还得人工

- **核对数据、口径与底片说明**：每组数字、小数点、单位和「三种测试口径，不可直接比较」声明必须由人逐项核对，不让 AI 编数；若底片采用硬件示意素材，需明确告知观众「视觉示意，不是测试设备实拍」。
- **配实拍口播时的对拍**：本次用字幕代口播，未测人声语速同步；配实拍口播或旁白时，需自行把三行入场时间码对齐说话节奏。
- **导出后的编辑边界**：进剪映后三句字幕保留为原生文字可直接改，达芬奇附带独立 `.srt` 字幕文件；但数字和柱条全变成透明视频层，改数仍要回 Koda 或本机代码。
