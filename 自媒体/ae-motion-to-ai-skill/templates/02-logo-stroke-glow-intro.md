# 02｜Logo 线条描边与光轨片头

> **适用定位**：在实景底片上叠出「细线勾轮廓 → 光点带拖尾加速绕行 → 收拢为金属立体标 → 宽字距落字与末拍掠光」的品牌或工作室片头，同时保留底片原本的水光或环境光，不用廉价纯黑底。
>
> **以前用 AE 怎么做、烦在哪 → 现在怎么解决**：以前得先拿钢笔工具沿 Logo 轮廓手描或导入矢量转形状图层（Shape Layer），给修剪路径（Trim Paths）打关键帧勾边，再把发光光点绑到路径上运动，叠 Glow 或第三方粒子插件调星尘拖尾与混合模式，还要反复压暗角防底片水光吞掉线条；只要改一下弧度或节奏，路径和粒子发射器就得同步重调。现在把无字底片与轮廓参考分开喂进 Koda，写死四个时间段即可先出完整骨架，发现 3–5.8 秒光点偏碎时只局部微调这不到 3 秒重做成金青双层彗尾，底片水光完整保留。

## 要准备什么素材与参考

- **人先拼好的无字底片（必填）**：提前选好两段有场景递进的无字底片并定好切点（例如单次实测用 10 秒两镜：0–4 秒海面灯塔 → 4–10 秒水下潜游，1080p / 30fps），让光轨绕行跨过切点自然接住两镜。
- **轮廓与字标参考（必填，与底片分开提交）**：一张清晰的 Logo 轮廓图或动态参考短片（如鲸尾轮廓和字标版式），只用于对齐造型与节奏，**严禁参考画面入片**。
- **阶段时间码与配色**：提前拆好 4 个时间段（如 `0–3 秒` 勾线、`3–5 秒` 绕行、`5–7 秒` 收拢亮银、`7–10 秒` 落字定格）与主辅光色。

## 初版指令（中文）

> 按实际发送给 AI 剪辑台的指令整理，把方括号里的内容换成你自己的：

```text
[10秒] [ORCA LAB] [海洋工作室] 片头。[底片文件名]（[灯塔→水下]），两镜全长不改。按 [参考文件名] 的 [鲸尾] 形状和字标，在画面上 [0–3秒] 用发光青白细线从无到有勾轮廓，[3–5秒] 金白光点沿刃形轮廓加速绕行拖出渐灭星尘，[4秒] 第二镜入点，[5–7秒] 线条收拢成有厚薄变化的亮银标识，[7秒] [ORCA LAB] 宽字距落字，末拍一束掠光定格。局部暗角，保留底片原本的水光，水滴和低频击打卡点，别用黑底。[底片文件名] 原速全长，横屏 1080p 30fps。先看 [参考文件名] 仅学风格，严禁入片。优先内置免费配乐，无离线素材则本地合成 120BPM 器乐及同步音效。仅项目与内置技能，禁全盘搜索、外部应用、联网生成、付费。直接做可编辑时间线，不用问方案，无需审片与导出，简短回复。
```

## 初版指令（English）

> 说明：以下英文版为上方中文实测指令的译文，便于英文环境使用；实际跑片时发送的是中文版。

```text
[10s] [ORCA LAB] [ocean studio] intro. Keep [footage file] ([lighthouse -> underwater]) intact for the full length of both shots. Following the [whale-tail] shape and wordmark in [reference file], from [0–3s] draw the outline from scratch over the footage with a glowing cyan-white fine line; from [3–5s] accelerate a gold-white spark along the sharp contour trailing fading stardust; cut to the second shot at [4s]; from [5–7s] converge the lines into a bright silver emblem with varied thickness; at [7s] land "[ORCA LAB]" with wide letter spacing and hold on a final light sweep. Apply a subtle local vignette, preserve the original water shimmer in the footage, sync water-drop and low-end hit SFX, and do not use a black background. Keep [footage file] full length at native speed, landscape 1080p 30fps. Inspect [reference file] for style only and never insert it into the cut. Prefer built-in free music; if no offline track is available, synthesize 120 BPM instrumental music and synced SFX locally. Use only project files and built-in skills; no disk-wide search, external apps, online generation, or paid tools. Build an editable timeline directly without asking for plan approval, skip review and export, and reply briefly.
```

## 常见毛病

1. **光点绕行在手机上像散掉的小黄点**：初版粒子太散、拖尾太短，缩到手机屏幕宽度几乎看不出贴着轮廓走的轨迹。
2. **光点绕到尖端时局部偏亮**：亮核与拖尾叠加在尖角处容易略过曝。
3. **片尾字标略小**：为了留白，AI 常把 7 秒后的品牌字标做得偏小，手机横屏看气场偏弱。
4. **内置审片提示周期性声音先别急着当杂音**：实测中本条审片曾提示 1.2 kHz 附近的周期性声音，拆开分轨核实后确认是配乐本身的拨弦音符（并非杂音），直接保留即可。遇到这类提示，先分轨核实是音符还是杂音，不要盲目降噪。

## 精修指令示例（中文）

> 做法：留好初版，在手机宽度下预览确认 3–5.8 秒光点太散后，切本机 Agent 只修这一段（按实际用过的指令整理，方括号换成你自己的）：

```text
只精修 [3–5.8秒] 的光点绕行。现在只像小黄点，手机看不清轨迹。让热白主光点带金青双层彗尾，沿 [鲸尾] 轮廓加速绕行，拖尾长度约轮廓四分之一，有逐渐熄灭的细颗粒，最后收至 [尾根] 发一次短促冷白闪光，标识形状和后续落字、其他画面声音不动。仅限本项目，禁全盘搜索、外部应用、联网生成、付费工具。直接改，完成后跑一次内置审片，简报结果，不导出。
```

## 精修指令示例（English）

> 说明：以下英文版为上方中文实测精修指令的译文；实际跑片时发送的是中文版。

```text
Refine ONLY the orbiting spark in [3–5.8s]. Right now it looks like small yellow dots and the trail is hard to read on mobile. Make a hot-white main spark with a dual-layer gold-and-cyan comet tail accelerate along the [whale-tail] contour, with a tail about one quarter of the contour length and fading fine particles, converging at the [tail base] for one short cool-white flash; leave the emblem shape, subsequent wordmark, all other visuals, and audio untouched. Stay strictly within this project; no disk-wide search, external apps, online generation, or paid tools. Apply directly, run one built-in review afterward, report the result briefly, and do not export.
```

## 实测成色与积分

> 以下为单次实测记录（以 Flova Koda `1.0.0-preview.41` · GPT-6.3 Astra 出初版 + 本机 Codex 精修为例），**不代表固定价格**；本机精修消耗自有本机订阅额度。

| 项目 | 本次实测结果 |
| --- | --- |
| 软件版本与模型 | Flova Koda `1.0.0-preview.41` · GPT-6.3 Astra 初版 + 本机 Codex 精修 |
| 实测表现 | 海面接水下切点顺畅，精修后 3–5.8 秒重做为热白主光点与金青双层彗尾、5.53 秒收回冷白闪光，手机宽度也能看清轨迹；光点到尾尖时略偏亮，片尾字标稍小 |
| 初版消耗与耗时 | **107 平台分** · 界面计时 `2 分 14 秒` |
| 本机精修消耗与耗时 | **1 轮 · 0 平台分**（走自有本机订阅）· 界面计时 `2 分 46 秒` |
| 适用边界 | **平面标识与常规工作室片头可替代 AE 路径描边与粒子发光流程**；导出剪映后图标与字标均为透明视频层，无法再调路径曲线 |

## 哪里还得人工

- **缩到手机宽度看轨迹与字标**：检查拖尾有没有变清晰、尖端亮核有没有偏亮、品牌字标需不需要再放大一点。
- **审片提示周期性声音先分轨核实**：遇到审片提示周期性声音或窄频峰值时，先拆开配乐与音效分轨核实是配乐音符还是杂音（本次实测已查实为配乐拨弦音符，直接保留），确认属于杂音再降噪或换配乐。
- **进剪映后不能直接改路径**：导出到剪映或达芬奇后，图标和字标都会变成透明视频层，想改品牌名或路径得回原剪辑台或本机代码。
