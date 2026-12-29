# 05｜液态铬银 / 立体金属大标题

> **适用定位**：科技新品或视觉短片 10 秒片头，在暗调实拍底片上做「发光细线手写勾出标题 → 立体银铬大字落定 → 窄亮带沿笔画从左到右接力扫过 → 踩低频重音弹开」的高对比大字。
>
> **以前用 AE 怎么做、烦在哪 → 现在怎么解决**：以前得先做前 2.7 秒的细线笔迹勾勒过渡（Trim Paths 或路径遮罩），再到 3 秒切主标题；想做出厚实的立体金属挤出和倒角，要么开 Cinema 4D 渲染器做文字 Extrusion 和 Bevel，要么挂第三方三维插件（如 Element 3D）贴环境反光图；之后还得另建扫光层挂 CC Light Sweep 或斜向遮罩关键帧，让窄亮带挨个擦过笔画。3D 挤出本身渲染就慢，调一次反光角度就得等预览重算。现在喂一段 Envato 液态铬字公开预览，切 Claude Opus 5.6 在 Koda 里把唯一主标设为 `FLOVA KODA`、写清手写起笔与立体扫光节奏，8 分 48 秒一轮直出定稿。

## 要准备什么素材与参考

- **人先拼好并定死切点的暗调底片（必填）**：选雨夜隧道、夜景光束、深色棚拍等与银铬反差大的无字底片并定好切点（例如单次实测用 10 秒暗调实拍底片，切点在 `3 秒、7 秒`，1080p / 30fps），把 3–7 秒留给立体大字。
- **AE 模板公开预览参考（仅作风格参考，与底片分开提交）**：
  - 公开预览参考思路：[Liquid Chrome Titles for After Effects（Envato Elements 公开预览页）](https://elements.envato.com/liquid-chrome-titles-for-after-effects-8PAHYS2)
  - 注意：只看公开预览的光泽质感与扫光节奏；**不打包、不分发任何付费模板文件，参考画面严禁入片**。
- **标题文案**：英文建议 1–3 个短词（如 `FLOVA KODA`），中文建议 2–6 个粗体大字；字越短，倒角厚度和笔画内孔越清楚。

## 初版指令（中文）

> 按 Flova Koda `1.0.0-preview.45` · Claude Opus 5.6 一轮直出指令整理，把方括号里的内容换成你自己的：

```text
[10秒] [科技新品片头]，唯一大标题「[FLOVA KODA]」，[底片文件名]，[3秒、7秒] 切点不变。[0–2.7秒] 参考 [参考文件名] 飘逸细线勾出标题，[3秒] 落成粗黑体立体银铬大字，横占八成，立体挤出厚度、边缘倒角、随笔画弯曲的明暗反射，局部冷蓝与暖色高光倒影，[4–6s] 有清楚的左到右窄亮带沿笔画接力扫过，别洗白。[7秒] 随低频重音弹开，末尾留画面。手机能读清、冲击音同步。[底片文件名] 原速全长，横屏 1080p 30fps。先看 [参考文件名] 仅学风格，严禁入片。优先内置免费配乐，无离线素材则本地合成 120BPM 器乐及同步音效。仅项目与内置技能，禁全盘搜索、外部应用、联网生成、付费。直接做可编辑时间线，不用问方案，无需审片与导出，简短回复。
```

## 初版指令（English）

> 说明：以下英文版为上方中文实测指令的译文，便于英文环境使用；实际跑片时发送的是中文版。

```text
[10s] [tech product launch intro], single hero title "[FLOVA KODA]", using [footage file] with fixed cuts at [3s and 7s]. From [0–2.7s], trace the title with a flowing fine line inspired by [reference file]; at [3s], lock into bold heavy 3D silver-chrome lettering spanning 80% of the width, with solid extruded depth, beveled edges, light-and-dark reflections curving along the strokes, and localized cool-blue and warm highlight reflections; from [4–6s], run a clear narrow left-to-right highlight band relaying along the strokes without washing the letters out to white. At [7s], pop the title off on a low-end impact and leave the closing shot clean. Keep it legible on mobile with synced impact SFX. Keep [footage file] full length at native speed, landscape 1080p 30fps. Inspect [reference file] for style only and never insert it into the cut. Prefer built-in free music; if no offline track is available, synthesize 120 BPM instrumental music and synced SFX locally. Use only project files and built-in skills; no disk-wide search, external apps, online generation, or paid tools. Build an editable timeline directly without asking for plan approval, skip review and export, and reply briefly.
```

## 常见毛病

1. **下沿融进夜色、厚度不明显**：用轻量/快剪模型出初版时，暗背景上常把立体侧壁做得太暗，缩到手机宽度看像平面字；切 Claude Opus 5.6 后手写轨迹、倒角和侧壁层次更稳。
2. **扫光是一道横平竖直的亮条**：初版扫光容易平推过去、不沿笔画和字母内孔弯折，强光还会把字面刷白；指令里写清「窄亮带沿笔画接力扫过、别洗白」，并抽帧核对高光峰值是否依次从首字流向尾字。
3. **边缘比专业三维模板略硬，复杂彩色环境倒影较少**：网页合成很难做出三维软件里丰富的多色环境反光，短片开场够用，高要求商业三维主视觉不够。
4. **压暗高光时要防小屏变暗**：如果二次微调为了层次把字面压太暗，大屏看着细腻，缩到手机宽反而难认，务必并排对比。

## 精修指令示例（中文）

> **说明**：本次新版由 Claude Opus 5.6 **一轮直出定稿（0 轮本机精修）**，前段隧道发光手写起笔与后段立体铬字扫光均已一次到位。如果你改用更省分的快剪模型出初版后发现 3–7 秒侧壁发暗或扫光太平，可切本机 Agent（0 平台分）只修这一段金属材质（方括号换成你自己的）：

```text
只精修 [3.0–7.0秒] 「[FLOVA KODA]」银铬字的金属材质。初版下沿融进夜色，横向亮带太平，手机上厚度不明显。保留清楚字形和字距，在右下增加约 [14px] 的深蓝抛光挤出侧壁与暖色高光细轮廓，主反射改成沿各字笔画、倒角和内孔弯折流动的暖白窄带，[4–6秒] 依次从首字到尾字接力，不刷成白板。其余时段、运动、背景、声音不动。仅限本项目，禁全盘搜索、外部应用、联网生成、付费工具。直接改，完成后跑一次内置审片，简报结果，不导出。
```

## 精修指令示例（English）

> 说明：以下英文版为上方中文精修示例的译文；本次 Opus 5.6 新版一轮直出，未执行本轮精修。

```text
Refine ONLY the metallic material of the "[FLOVA KODA]" silver-chrome title in [3.0–7.0s]. In the first pass the bottom edge melts into the night background, the horizontal highlight is too flat, and the thickness is hard to see on mobile. Keep the clean letterforms and spacing, add an ~[14px] polished deep-blue extruded sidewall toward the lower right with a fine warm highlight rim outline, and change the main reflection to a narrow warm-white band curving along each letter's strokes, bevels, and inner counters, relaying sequentially from the first letter to the last during [4–6s] without washing out to flat white. Leave all other segments, motion, background, and audio untouched. Stay strictly within this project; no disk-wide search, external apps, online generation, or paid tools. Apply directly, run one built-in review afterward, report the result briefly, and do not export.
```

## 实测成色与积分

> 以下为单次实测记录（以 Flova Koda `1.0.0-preview.45` · Claude Opus 5.6 一轮直出为例），**不代表固定价格**。

| 项目 | 本次实测结果 |
| --- | --- |
| 软件版本与模型 | Flova Koda `1.0.0-preview.45` · Claude Opus 5.6 一轮直出 |
| 实测表现 | 一轮直出定稿：前段在雨夜隧道里流畅写出霓虹发光手写体 `FLOVA KODA`，随后切入实心立体液态铬字；高光亮带依次从首字母 `F` 扫到末尾 `A`（9 个字母高亮峰值按序递增），笔画厚度、字内孔、蓝紫反射和暖色高光在手机宽度上都很清楚；边缘仍比专业三维模板略硬，复杂彩色环境倒影少于三维渲染 |
| 初版消耗与耗时 | **300 平台分**（Claude Opus 5.6，50 步）· 界面计时 `8 分 48 秒` |
| 本机精修消耗与耗时 | **0 轮 · 0 平台分**（一轮直出定稿） |
| 适用边界 | **短片与科技新品开场大标题可省掉 AE 路径勾勒 + C4D/E3D 三维挤出与扫光重渲**；高要求商业三维主视觉仍回 AE 配三维软件；导出剪映/达芬奇后标题转为透明视频层，改字要回 Koda 或本机代码 |

## 哪里还得人工

- **手机宽度检查手写与立体两阶段清晰度**：把预览缩到手机屏幕宽度并排检查前段手写笔画亮度和后段立体字厚度，确认没有暗成一片或洗白。
- **抽帧检查扫光是否依次从首字流向尾字**：在 4–6 秒间抽看连续帧，确认窄亮带顺着每个字母接力扫过，没有闪烁或刷成白板，并留意斜画字母（如 `K`）的倒角与内孔是否干净。
- **高要求主视觉与改字边界**：商业级三维环境反射主视觉仍需用 AE 配三维软件；导出剪映或达芬奇后标题会变成透明视频层，改标题文案要回原剪辑台或本机代码。
