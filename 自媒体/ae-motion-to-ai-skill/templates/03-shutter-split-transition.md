# 03｜四向零重复金属机械快门 + 8 瓣光圈转场

> **适用定位**：在人先排好顺序的多镜卡点底片上，于固定 BPM 小节线处做 4 次方向绝不重复的深钛灰拉丝金属机械快门（水平错位分格 → 45° 对角斜切 → 垂直错位百叶 → 8 瓣精密相机光圈绽放），每次全闭 2–3 帧杜绝中心硬切露馅。
>
> **以前用 AE 怎么做、烦在哪 → 现在怎么解决**：4 次方向完全不同的机械快门等于在 AE 里手搓 4 套独立转场——每组都要建多层纯色或形状图层、贴拉丝金属质感、打位移与旋转关键帧，再用轨道遮罩（Track Matte）切开上下镜头；尤其是 45° 对角斜切和 8 瓣光圈，要算清每片扇叶的锚点（Anchor Point）和旋转角度再用父子级或表达式锁同步，只要露 1 帧缝就得放大逐帧挪关键帧。现在把 5 段无字航拍与 120 BPM 配乐导入 Koda，切 Claude Opus 5.6 把 4 个全闭时刻与 4 种方向写死在一条指令里，一轮直出定稿并顺手做好去重慢放与微距去标。

## 要准备什么素材与参考

- **人先挑好并留足余量的 5 段底片（必填）**：自己先选好 5 段景别与明暗反差明显的无字高清镜头（例如单次实测用 1080p / 30fps 五镜：暗棚轮廓光特写 → 纯白极简棚环拍 → 穿海蚀洞巨浪 → 悬崖海岸公路跟拍 → 金色日落返航降落；每段约 2.8–3.0 秒留足转场前后余量，总长 11.50 秒 / 345 帧）。
- **卡点配乐（必填或本地合成）**：一段节拍精准的 120 BPM 纯器乐（每 2 秒一个完整小节，如在 `4.00s` 弦乐涌入）。本次升级测试使用了外部 AI 作曲模型（如 Lyria 4）生成的定制配乐（费用另计，非剪辑台自带曲库）；日常亦可改用剪辑台内置免费曲库或本地合成。
- **质感与方向约定**：初版直接把「深钛灰拉丝金属 + 极细冷银/白金锋线 + 四次方向绝不重复」写进指令，避免出现满屏重复贴纸箭头或四次同向单调的问题。

## 初版指令（中文）

> 按最新高推理视觉模型（Claude Opus 5.6）一轮直出定稿指令整理，把方括号里的内容换成你自己的：

```text
只使用项目内已导入的 [5] 段 1080p 30fps 素材与配乐 [配乐文件名]（[120 BPM]），制作一条 16:9、1920×1080、30fps、总时长精确为 [11.50 秒]（[345 帧]）的科技发布会级「多向机械快门分格转场」时间线。禁止联网搜索、禁止调用付费外部生成、不要导出视频，做好后直接打开时间线并简短汇报。

【一、镜头顺序与 120 BPM 精准小节卡点】
配乐 [配乐文件名] 为 [120 BPM]，第 0 帧即起势，每 2 秒一个完整小节（[0.01s、2.01s、4.01s、6.01s、8.01s、10.01s]），其中 [4.01s] 弦乐涌入。
按以下顺序编排 [5] 镜，4 次快门转场的全闭中心点必须精准踩在 [2.00s、4.00s、6.00s、8.00s] 四个重拍小节线上（每段底片留足转场前后余量，零黑边、零闪帧、零硬切露馅）：
1. [0.00s–2.00s]：[镜头01文件名]（[暗棚轮廓光特写]）。
2. [2.00s–4.00s]：[镜头02文件名]（[纯白极简棚环拍，强明暗反差]）。
3. [4.00s–6.00s]：[镜头03文件名]（[穿海蚀洞巨浪航拍，4.00s 弦乐涌入瞬间破门而出]）。
4. [6.00s–8.00s]：[镜头04文件名]（[海岸悬崖公路跟拍]）。
5. [8.00s–11.50s]：[镜头05文件名]（[金色日落悬崖返航降落]；若原片为 [3.00s]，先去重帧再平滑放慢至约 0.86x 流畅演完 [3.50s]，严禁定格穿帮或黑屏）。

【二、四次绝不重复的深钛灰拉丝金属机械快门分格转场】
绝对不要重复同一个呆板方向！4 次转场均采用深钛灰拉丝金属质感（微细拉丝纹理、精密接缝阴影、闭合刹那闪过极细冷银/白金高光锋线），每次总时长约 [0.34s–0.40s]（横跨小节线前后各约 0.18s），必须在小节线中心处彻底全闭 2–3 帧、零透缝后再干脆展开亮出下一镜：
- 转场 1（中心 [2.00s]）：【水平错位分格合拢】—— 4–6 道深钛灰拉丝金属横条从左右交错高速合拢锁死，横缝扫过冷白锋线后反向滑开。
- 转场 2（中心 [4.00s]，同步弦乐爆发）：【45° 对角斜切光刃快门】—— 多片倾斜 45° 拉丝金属叶片沿对角高速合拢全闭，斜向冷银高光锋线划过后向两侧裂开。
- 转场 3（中心 [6.00s]）：【垂直错位百叶分格】—— 5–7 道竖向拉丝金属叶片上下/左右错位垂直收合锁死，竖向锋线一闪后干脆拉开。
- 转场 4（中心 [8.00s]）：【精密相机多叶片光圈收合绽放】—— 8 瓣精密相机机械快门叶片环向中心高速旋合全闭（中心闪出锐利光点/光环锋线），随即如镜头开闸般瞬间绽放亮出收尾画面。

【三、片尾极简发布会主标】
- 在 [9.40s–11.50s]（踩 [10.01s] 小节线彻底稳住），于画面上部干净天际（不遮挡主体核心）克制浮现极简细体主标：「[瞬息切换]」（大字距、微弱纯净白/暖银光感、极克制暗影、字距轻收缓入 0.45s）。
- 严禁出现任何机身或镜头品牌名、英文副标或多余文字；如近景素材带微小机身品牌字，请逐帧干净抹除并保住轮廓线。

【四、音频与精密机械快门音效】
- 主配乐 [配乐文件名] 从 0.00s 起播，在 [10.70s–11.50s] 平滑淡出收净。
- 在 [2.00s、4.00s、6.00s、8.00s] 每次快门闭合瞬间叠加清脆、精密、克制的本地合成金属机械快门咔嚓音效，绝不盖过主拍与弦乐。
- 全片综合响度约 -17.0 LUFS，音频峰值 <= -1.2 dBTP，零爆音零咔哒杂音。

【五、自检】
建好后重点抽帧自检 4 次快门转场的「半闭→全闭高光锋线→展开」连帧（分别在 1.90/2.00/2.10s、3.90/4.00/4.10s、5.90/6.00/6.10s、7.90/8.00/8.10s）以及片尾主标帧，确认 4 次方向完全不同、每次彻底闭合无硬切穿帮、零黑边零品牌字。
```

## 初版指令（English）

> 说明：以下英文版为上方中文实测指令的译文，便于英文环境使用；实际跑片时发送的是中文版。

```text
Use ONLY the [5] imported 1080p 30fps clips and music track [music file] ([120 BPM]) in this project to build a 16:9, 1920x1080, 30fps, exact [11.50s] ([345 frames]) launch-keynote "multi-direction mechanical shutter split transition" timeline. No web search, no paid external generation, and do not export; open the timeline directly when finished and report briefly.

[1. Shot Order & 120 BPM Bar-Locked Cuts]
[music file] is [120 BPM], starting on frame 0 with 2-second bars ([0.01s, 2.01s, 4.01s, 6.01s, 8.01s, 10.01s]) and strings swelling at [4.01s].
Arrange the [5] shots in strict order, locking the full-closure center of all 4 shutter transitions onto [2.00s, 4.00s, 6.00s, 8.00s] (leave pre/post handles on every clip; zero black borders, zero flash frames, zero hard-cut leaks):
1. [0.00s–2.00s]: [clip 01 file] ([dark-studio rim-lit close-up]).
2. [2.00s–4.00s]: [clip 02 file] ([pure-white minimalist studio orbit for sharp light/dark contrast]).
3. [4.00s–6.00s]: [clip 03 file] ([sea-cave wave aerial breaking out on the 4.00s string swell]).
4. [6.00s–8.00s]: [clip 04 file] ([coastal cliff highway tracking shot]).
5. [8.00s–11.50s]: [clip 05 file] ([golden-sunset cliff return and landing]; if source is [3.00s], deduplicate frames first and smoothly slow to ~0.86x across [3.50s] with no freeze-frame glitches or black frames).

[2. Four Non-Repeating Brushed Dark-Titanium Mechanical Shutter Transitions]
Never repeat the same stiff direction! All 4 transitions share brushed dark-titanium texture (fine brushed grain, precision seam shadows, razor-thin cool-silver/platinum highlight streak at full closure), lasting ~[0.34s–0.40s] each and remaining 100% fully closed with zero seam leak for 2–3 frames at the bar center before snapping open:
- Transition 1 (center [2.00s]): [Horizontal staggered slats] — 4–6 brushed titanium horizontal bars interlock from left/right with a cool-white edge glint, then slide open.
- Transition 2 (center [4.00s], synced to string swell): [45° diagonal blade shutter] — angled brushed metallic blades slam shut along a 45° diagonal with a sharp cool-silver slash, then split apart.
- Transition 3 (center [6.00s]): [Vertical staggered louvers] — 5–7 vertical titanium blades interlock top/bottom and left/right, flash a vertical highlight seam, then open cleanly.
- Transition 4 (center [8.00s]): [8-blade precision camera iris] — 8 interlocking mechanical iris leaves spin shut to the center with a crisp pinpoint/ring glint, then bloom open into the golden sunset finale.

[3. Minimalist Closing Title]
- From [9.40s–11.50s] (settled firmly on the [10.01s] bar), gently reveal a minimalist thin-weight headline "[Instant Shift]" in the clean upper sky without blocking the main subject (wide tracking, subtle white/warm-silver glow, subtle shadow, 0.45s easing).
- Strictly no device/lens brand names, English subtitles, or extra text; if close-up shots contain micro body/lens logos, cleanly paint them out frame by frame while preserving edges.

[4. Audio & Mechanical Shutter SFX]
- Start [music file] at 0.00s and smoothly fade out over [10.70s–11.50s].
- Layer crisp, restrained locally synthesized metallic shutter snap SFX at [2.00s, 4.00s, 6.00s, 8.00s] without overpowering the beat or strings.
- Target integrated loudness around -17.0 LUFS, peak <= -1.2 dBTP, zero clipping or clicks.

[5. Self-Check]
Inspect half-closed / fully-closed glint / opening frames for all 4 transitions (1.90/2.00/2.10s, 3.90/4.00/4.10s, 5.90/6.00/6.10s, 7.90/8.00/8.10s) and closing title frames to confirm 4 distinct directions, full closure with zero hard-cut leaks, zero borders, and zero brand text.
```

## 常见毛病

1. **中心格或光圈芯没彻底合拢，露出硬切**：快门和光圈必须写死「小节线中心全闭 2–3 帧、零透缝」，否则在 1080p 下很容易看见画面一闪。
2. **用轻量/快剪模型时容易出现四次同向或满屏贴纸箭头**：早期快剪模型（如 Astra）若表面描述过花，容易铺出重复箭头或四次都走同一对角线；复杂多向机械叶片与 8 瓣光圈更适合直接切高推理视觉模型（如 Claude Opus 5.6）一轮直出。
3. **24→30fps 重复帧放慢后卡顿**：部分航拍或影视素材本身含重复帧，直接 0.86x 慢放会顿挫；本次 Opus 5.6 主动查出重复帧先去重再运动补偿慢放，肉眼非常顺滑。
4. **棚拍微距镜头残留极小品牌字**：暗棚/白棚特写里机身或镜头环上的几像素标识容易漏网，需放大局部逐帧复查。

## 精修指令示例（中文）

> **说明**：本次升级版由 Claude Opus 5.6 **一轮直出定稿（0 轮本机精修）**。如果你用更省分的快剪模型（如 GPT-6.3 Astra）出初版后出现叶片贴纸感、或想只微调其中某一次快门质感/片尾标题，可切本机 Agent（0 平台分）锁定对应时段精修（下方为过往快剪初版实测验证过的本机局部精修写法，方括号换成你自己的）：

```text
只改 [1.6–8.4秒] 这一段的快门表面设计。把过于花哨的重复装饰纹理全部去掉，改成细腻深钛灰拉丝金属叶片、窄亮银边，闭合瞬间只扫过一道连续冷白/暖白高光锋线。保持四次分格开合运动、中心全闭 2–3 帧、节拍、音效和其他画面不动。仅限本项目，禁全盘搜索、外部应用、联网生成、付费工具。直接改，完成后跑一次内置审片，简报结果，不导出。
```

## 精修指令示例（English）

> 说明：以下英文版为上方中文精修示例的译文；本次 Opus 5.6 终版一轮直出，未执行本轮精修。

```text
Change ONLY the shutter blade surface design during [1.6–8.4s]. Remove any repetitive sticker-like graphics and replace them with finely brushed dark-titanium metallic blades, slim bright silver edges, and a single crisp cool/warm-white highlight streak flashing across the seam at full closure. Keep all four staggered open/close motions, 2–3 frames of full closure, beat timing, SFX, and all other visuals untouched. Stay strictly within this project; no disk-wide search, external apps, online generation, or paid tools. Apply directly, run one built-in review afterward, report the result briefly, and do not export.
```

## 实测成色与积分

> 以下为单次实测记录（以 Flova Koda `1.0.0-preview.41` · Claude Opus 5.6 一轮直出为例），**不代表固定价格**；高推理视觉模型单轮扣分与耗时显著高于常规模型，但能一次搞定四向不重复机械叶片、8 瓣光圈、去重慢放与微距去标。外部定制配乐（如 Lyria 4）费用另计。

| 项目 | 本次实测结果 |
| --- | --- |
| 软件版本与模型 | Flova Koda `1.0.0-preview.41` · Claude Opus 5.6 一轮直出 |
| 实测表现 | 一轮直出定稿：水平分格 → 45° 斜切 → 垂直百叶 → 8 瓣光圈 4 次零重复、每次全闭 3 帧零硬切；主动做 24→30fps 去重慢放并逐帧抹除微距机身小字；`-16.86 LUFS / -1.83 dBTP`、0 黑场、0 咔哒声 |
| 初版消耗与耗时 | **418 平台分**（Claude Opus 5.6 一轮直出，62 步）· 界面计时 `14 分 46 秒` |
| 本机精修消耗与耗时 | **0 轮 · 0 平台分**（一轮直出即定稿；若改用快剪模型出初版，通常需再接 1 轮本机精修压掉贴纸感并调金属材质） |
| 外部配乐说明 | 本次使用外部 AI 作曲模型（Lyria 4）生成的 120 BPM 纯器乐（费用另计，非剪辑台自带曲库） |
| 适用边界 | **发布会级多向机械快门与相机光圈转场可省掉 4 套 AE 手搓转场**；但单条 418 分、近 15 分钟，更适合片头主视觉而非批量每条硬上；导出剪映/达芬奇后底片切点与分轨音频可改，快门层为透明视频层 |

## 哪里还得人工

- **先由人定好镜头顺序与转场余量**：每段底片至少比成片露面时长多留 0.5–1 秒余量，不要把没剪过的原始素材堆直接丢给 AI 边选镜边做多向快门。
- **逐次抽看 4 处转场的 3 帧连图**：分别在每处小节线前后各抽 3 帧（半闭 → 全闭锋线 → 展开），确认每次方向都不同、全闭零透缝、零黑边。
- **放大复核近景微距与片尾天际主标**：检查暗棚/白棚机身及镜头环有无遗漏小字，并缩到手机宽度确认片尾细体主标清晰可读。
- **跨软件修改边界**：导出到剪映或达芬奇后，5 段底片切点与音轨可继续拖动调整，但快门与光圈转场会变为透明视频层，想改叶片质感或改片尾字面须回原剪辑台或本机代码。
