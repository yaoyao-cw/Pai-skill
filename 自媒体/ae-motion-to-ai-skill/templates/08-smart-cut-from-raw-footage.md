# 08｜自动挑镜重剪（无对白动作素材）

> **适用定位**：手里攒了一堆没剪过的运动、户外或旅拍无对白原始素材，不想人肉一条条翻看搭粗剪，先让 AI 剪辑台按动作动势与音乐重拍网格跨镜头交叉重剪，再用本机 Agent 精修单镜入点、替换去标净版画面、配齐独立风声与逐镜原声音量平衡。
>
> **以前用 AE / 传统剪辑怎么做、烦在哪 → 现在怎么解决**：14 段长短不一的原始运动素材，以前得逐条导入通看、记动作点，再按 150 BPM 鼓点手切 23 个镜头把每次腾空和落地对齐拍点，每镜留原声还要手动加 40 毫秒淡变交叠防咔哒声，最后配片名、统一响度——中途一旦想换叙事顺序，整条时间线的切点基本推倒重排。现在把 14 段无对白滑雪素材和 150 BPM 配乐导入 Koda，用 GPT-6.3 Astra 两轮搭出 23 镜 22.4 秒预告骨架（采用轮写死禁后台审片防多扣 93 分），再用本机 Agent 2 轮收尾换净版镜、调逐镜音量和去噪点粒子，0 闪帧、0 咔哒声。

## 要准备什么素材与参考

- **整批无对白、自带环境原声的动作原始素材（必填）**：**核心经验——自动挑镜重剪优先选无对白、自带环境原声的动作素材**（如滑雪、冲浪、骑行、越野、极限运动；单次实测用 14 段 1080p / 30fps 高清滑雪原片，最终剪出 22.40 秒 / 672 帧 / 23 镜短片《向下》）。带密集人声对白的短剧极易在自动重剪里切掉尾字、串进下一句，反复修对白静音口的返工成本极高；无对白动作素材则能充分发挥 AI 的跨镜动作蒙太奇优势，同时保留风雪、刮刃、落地炸雪等物理环境声。
- **素材内部换镜表与关键动作时刻表（强烈建议）**：开工前花几分钟标出哪些原始素材内部本身有换镜点（禁止跨过）、以及核心动作的秒数（如起跳、空中翻转、落地、炸雪浪），写进指令里可直接避免 2–5 帧闪帧，也让 AI 精准把动作对到重拍上。
- **外挂定制节拍配乐（推荐）或本地曲库**：如需外挂外部 AI 作曲模型生成的定制配乐（本次实测使用了外部 Google Gemini API 的 Lyria 4 生成 3 首候选，费用约 `$0.30` 另计，**不是剪辑台自带曲库**），务必先量出精确 BPM 与拍点网格（例如 150 BPM、30fps 下每拍正好 12 帧、每小节 1.6 秒），按「起势 → 起鼓 → 起跳收空 → 落地爆发 → 片名终击」裁齐网格后再喂给剪辑台。
- **独立清亮版原声分轨与可选风声轨**：把每段视频的环境原声单独抽成清亮音频文件，与视频相同入点和时长同步铺轨（首尾加 40ms 交叠淡变防断口），并在腾空或大远景段另铺独立风声轨托底。

## 初版指令（中文）

> 本次重剪在 AI 剪辑台云端实际发了两轮：首轮 v1 盲剪出初稿（主剪 239 分 + 剪辑台后台自补审片 93 分 = **332 分**，节奏偏慢且只盯单人镜头），随后按观众视角指出毛病并给出节拍网格与动作时刻发第二轮 v2 破局重剪（16 + 116 = **132 分**），两轮云端合计 **464 分**。下面按采用轮次（v2）的实际发送原文整理，把方括号里的内容换成你自己的：

```text
我把 v1 当观众看了一遍，抓不住人，请重剪成 v2，v1 保留。素材还是这 [14] 段，选哪些镜、怎么排仍由你决定。

v1 的问题：1）开场近景太短马上接小人远景，劲泄了。2）平均每镜太慢。3）只用了单一人物，最强的画面（[雪崩追人、落日空中剪影、悬崖后空翻、雪浪扑镜头、林间跳雪柱]）都没用。4）配乐几乎听不见。5）片名是角落里一行静止小白字。

v2 要做成「[几个滑雪者在不同的山上，同时向下]」：一路冲、一起腾空、一起落地。总长 [22.4 秒]，30fps 共 [672 帧]。配乐已做好，[150 BPM]，每拍正好 [12 帧]，直接用 [配乐文件名]，从 0 秒铺到底，不变速。
- [0–1.6 秒]：几乎没有音乐，一个最惊艳的画面，第 0 帧就要让人停下来，人已经在空中。
- [1.6 秒] 起鼓：接冲击力最强的雪浪或撞击，到 [3.2 秒] 前至少再给一个大景别反差。
- [3.2–9.6 秒]：越来越快的冲刺，在几个主角之间交替，每镜 [0.6–1.2 秒]，运动方向顺着接，近景、跟拍、远景交替，最后一两镜都冲向跳台或悬崖边。
- [9.6 秒] 起跳：音乐收空只剩风。[9.6–12.8 秒] 全部是空中画面，2–3 镜，悬崖后空翻是最高潮，给足时间看清翻转。
- [12.8 秒] 落地：音乐爆发。[12.8–19.2 秒] 连续落地、炸雪、大回转，每镜 [0.6–1.2 秒]，头三下落地对准 [12.8、13.6、14.4 秒] 附近的拍点。
- [19.2 秒] 最后一击：切到站在高处看云海或落日的背影，片名《[向下]》同时砸下来，停到 [22.4 秒]。

各段动作时刻（素材秒数），把它们对到上面的拍点：起跳 [素材编号与秒数列表]；落地 [素材编号与秒数列表]；雪浪炸开 [素材编号与秒数列表]；空中段落 [素材编号与区间列表]。

镜头规则：沿用素材内部换镜表，不许跨过换镜点，入点出点各留 [0.05 秒]，不短于 [0.6 秒]，同一画面不重复用，切点落在整帧，尽量落在 [12 帧] 的倍数或半拍（[6 帧]）上。画面铺满 16:9。人物朝向和速度要接得上，不要连着两个小人远景。

声音：每镜用它自己的清亮版原声文件（[原声文件01] 到 [原声文件14]），和对应视频时间完全相同。把视频自带声音关掉，在单独原声轨上放对应文件、同样入点和时长，与画面同步；每段头尾 [40 毫秒] 淡变并和下一段略微交叠，不许断口。落地和炸雪的原声要比配乐突出，[9.6–12.8 秒] 以风声为主。整片约 -17 LUFS，音频峰值不高于 -1.5 dBTP。

片名：大字，每个字约 [400 像素] 高，粗而有力。「[向]」在人物左边，「[下]」在人物右边，不挡人。两个字从画面上方快速下坠，[19.2 秒] 那一击同时砸到位，带一点回弹，然后「[下]」字再缓慢往下滑一小段呼应片名。字要干净，不加副标题，不加英文。

本机不要运行重型编解码命令。不生成画面，不联网，不付费生成。不导出，不审片。存成 v2。最后简短回答：从哪条原片的哪秒开场、为什么、故事线，并列出采用的文件顺序、每镜入点和时长。
不要启动任何后台审片、回放检查或混音检测，做完就结束这一轮，检测由我来做。
```

## 初版指令（English）

> 说明：以下英文版为上方中文采用轮次（v2）实测指令的译文，便于英文环境使用；实际跑片时发送的是中文版。

```text
I watched v1 as a viewer and it does not hold attention—please recut it as v2 while keeping v1 intact. Use the same [14] clips; you still decide which shots to pick and how to sequence them.

Problems in v1: 1) The opening close-up cuts too quickly to a tiny wide shot and loses momentum. 2) Average shot length is too slow. 3) It only follows one rider, skipping the strongest shots ([avalanche chase, sunset airborne silhouette, cliff backflip, snow-wave spray into lens, forest pillow drops]). 4) Music is barely audible. 5) The title is tiny static corner text.

Build v2 around "[multiple riders on different mountains descending together]": charging, launching into the air, and landing together. Total length [22.4s] at 30fps ([672 frames]). Use the prepared [150 BPM] track [music file] (exactly [12 frames] per beat) from 0s to the end at native speed:
- [0–1.6s]: almost no music, open on frame 0 with the most arresting mid-air shot to stop the scroll immediately.
- [1.6s] drum hit: cut to the heaviest snow wave or impact, with at least one bold scale contrast before [3.2s].
- [3.2–9.6s]: accelerating sprint cutting across riders, [0.6–1.2s] per shot, matching motion direction and alternating close-ups, tracking shots, and wide shots, ending with shots charging toward cliffs or kickers.
- [9.6s] launch: music drops out leaving mostly wind. [9.6–12.8s] is all airborne shots (2–3 cuts), giving the cliff backflip room to read clearly as the climax.
- [12.8s] landing: music explodes back in. [12.8–19.2s] continuous landings, snow explosions, and carves ([0.6–1.2s] each), with the first three landings locked near [12.8s, 13.6s, 14.4s].
- [19.2s] final hit: cut to a ridge-top back-view overlooking clouds/sunset as the title "[Downward]" slams in and holds to [22.4s].

Action timestamps in source clips to lock onto the beats above: launches [clip/timestamp list]; landings [clip/timestamp list]; snow waves [clip/timestamp list]; airborne windows [clip/range list].

Editing rules: follow the internal shot-change table and never cross an internal cut; leave [0.05s] handles at in/out points; keep every shot >= [0.6s]; never reuse the exact same clip window; land every cut on whole frames, preferably multiples of [12 frames] or half-beats ([6 frames]). Fill 16:9 cleanly. Match subject direction and speed; never chain two tiny distant wide shots back to back.

Audio: mute embedded video audio and place each clip's cleaned original sound file ([audio 01]–[audio 14]) on a separate track at the exact same in-point and duration, with [40ms] crossfade overlaps so there are no gaps. Make landings and snow blasts punch above the music; let wind dominate [9.6–12.8s]. Target approx. -17 LUFS, peak <= -1.5 dBTP.

Title: bold large characters ~[400px] tall, flanking the rider on left and right without blocking the subject. Both drop rapidly from above to lock on the [19.2s] hit with slight rebound, then the second character glides slightly downward. Clean type only—no subtitles, no English.

Do not generate footage, search the web, or call paid tools. Do not export or review. Save as v2 and briefly report the opening clip/timecode, rationale, narrative arc, and full ordered shot list with in-points and durations.
Do NOT launch any background review, playback inspection, or mix check—stop immediately when editing finishes; I will run QA myself.
```

## 常见毛病

1. **只给一堆素材不给节拍网格与动作时刻，首剪容易松散且漏掉最强镜头**：v1 盲剪只盯单一人物、平均 1.7 秒一镜且漏掉了雪崩、悬崖后空翻与雪浪扑镜；v2 给出观众视角问题、精确 BPM 网格和动作秒数后，23 镜交叉剪辑立刻成形。
2. **忘记关掉后台自动审片/混音检测，白白多扣积分**：本次 v1 主剪扣 239 分后，剪辑台后台自动补跑了 2 步回放与混音检测额外扣了 **93 分**；在 v2 指令末尾显式写死「不要启动任何后台审片、回放检查或混音检测」后彻底杜绝额外扣分。
3. **腾空段音乐压不住或发空，没做逐镜「三问声画验收」**：如果只看全片综合响度不爆音，容易忽略「人在半空该听风声却没风声」「重踏落地却听不到炸雪冲击」。必须逐镜问一遍 **「画面在干什么 → 此刻该听到什么 → 实际有没有」**，在腾空段单独铺风声轨并压低配乐、在落地段让原声与配乐重拍双轨齐发。
4. **代码生成的粒子特效看着像噪点、近景装备残留品牌皮牌**：v2 片名带了 canvas 画的圆点雪粉，实看像画面噪点；另外两段近景雪镜绑带上有微小品牌皮牌。这两类收尾细节直接切本机 Agent（0 平台分）去粒子、换净版镜头并精调三轨音量，又快又省分。
5. **交叠声轨或切点没对齐会产生咔哒声**：v3 曾检出 5 处咔哒声，v4 通过换装对齐重拍网格的外挂配乐与重调 23 镜原声/交叠轨音量表后降至 **0 处咔哒声**。

## 精修指令示例（中文）

> 做法：v2 搭好 23 镜骨架后，切到本机 Agent（如 Codex）跑了 **2 轮精修（v3 `2 分 39 秒` + v4 `1 分 27 秒`，合计 `4 分 06 秒`，全部 0 平台分）**。下面把两轮收尾精修的关键动作合并整理为通用模板，把方括号里的内容换成你自己的即可：

```text
把上一版时间线复制成新版本 [新版本文件名]（旧版本全部保留不动）。只改本机时间线和本地文件，不调用云端、不付费、不联网，不要启动后台审片或混音检测，不导出。没提到的镜头、切点、入点、时长全部不变：

1）单镜画面替换与微调：把第 [7] 镜（[6.2–7.0 秒]）和第 [8] 镜（[7.0–7.8 秒]）画面替换为已抹净装备品牌标的净版文件（[净版素材07]、[净版素材08]），保持对应入点、时长、静音铺满与原声同步；微调第 [14] 镜（[12.0–12.8 秒]）画面与原声入点至 [精确秒数]，同步调整交叠原声入点。
2）外挂定制配乐与独立风声轨：把配乐换成已按起跳/落地/片名节拍网格裁好的 [外挂配乐文件名]，从 0 秒铺到 [22.4 秒]、原速、音量设 [0.634]（不加多余淡变）；新增/保留独立风声轨 [风声文件名]（只在腾空段与片尾出声），音量设 [0.972]。
3）逐镜原声与交叠轨音量精调：按逐镜实测音量表更新全部 [23] 段原声轨与 [22] 段 40ms 交叠轨音量（滑行段原声与配乐平衡、腾空段风声领先配乐、落地三击原声突出），避免爆音和咔哒声。
4）片名清理：复制一份片名组件给新版用，去掉像噪点的圆点雪粉粒子效果，只保留大字下坠、回弹和缓慢下滑动作。

存好后只回答：是否全部完成、改动的属性原值与新值、有没有偏差。
```

## 精修指令示例（English）

> 说明：以下英文版为上方中文精修模板的译文；实际跑片时发送的是中文版。

```text
Duplicate the previous timeline to a new version [new timeline file] (keep all earlier versions untouched). Edit local timeline and project files only—no cloud calls, no paid generation, no internet access, no background review or mix checks, and do not export. Leave all unmentioned shots, cuts, in-points, and durations unchanged:

1) Clean-shot swaps & micro-trim: swap Shot [7] ([6.2–7.0s]) and Shot [8] ([7.0–7.8s]) to the logo-cleaned source files ([clean clip 07], [clean clip 08]) while keeping in-points, durations, muted cover fill, and synced sound; nudge Shot [14] ([12.0–12.8s]) video, audio, and crossfade-overlap in-points to [exact seconds].
2) Beat-aligned external music & dedicated wind track: swap the music track to [beat-aligned music file] from 0s to [22.4s] at native speed, volume [0.634] (no extra fades); add/keep the dedicated wind track [wind file] (active only during airborne shots and finale) at volume [0.972].
3) Per-shot SFX & overlap gain table: update all [23] original-sound clips and [22] 40ms overlap clips using the measured per-shot gain table (balanced during riding, wind leading during jumps, heavy impacts punching through on landings) with zero clipping or clicks.
4) Title cleanup: clone the title component for the new version and remove noisy canvas snow-dot particles while keeping the drop-in, rebound, and slow downward slide.

When saved, reply briefly stating whether every item is complete, the old vs. new attribute values, and any deviations.
```

## 实测成色与积分

> 以下为单次实测记录（14 段无对白滑雪素材重剪 23 镜成片《向下》，以 Flova Koda `1.0.0-preview.41` · GPT-6.3 Astra 跑两轮 + 本机 Codex 精修 2 轮为例），**不代表固定价格**；本机精修消耗自有本机订阅额度；外挂定制配乐（如 Lyria 4）费用另计。

| 项目 | 本次实测结果 |
| --- | --- |
| 软件版本与模型 | Flova Koda `1.0.0-preview.41` · GPT-6.3 Astra 两轮 + 本机 Codex 精修 2 轮 |
| 实测表现 | `22.400 秒 / 672 帧 / 23 镜`、最短 `0.6 秒`、0 闪帧、0 黑白边、0 咔哒声、`-17.2 LUFS / -3.5 dBTP`、`<120 Hz` 低频占比 13.2% 不压风雪声；起跳 `9.6s`、落地 `12.8s`、片名 `19.2s` 与音乐重音误差控在 `0–48 ms`（落地 `+5 ms`、片名 `0 ms`） |
| 云端首轮 v1（含后台检测） | **332 平台分**（主剪 239 分 `7 分 24 秒` / 47 步 + 后台自补检测 93 分 `14 秒` / 2 步，节奏偏慢且只盯单人，弃用） |
| 云端第二轮 v2（采用） | **132 平台分**（首轮中断 16 分 `23 秒` / 3 步 + 主剪 116 分 `1 分 52 秒` / 10 步） |
| 云端两轮合计 | **464 平台分** · 界面计时 `9 分 53 秒`（62 步） |
| 本机收尾精修 | **2 轮 · 0 平台分**（走自有本机订阅）· 界面计时 `4 分 06 秒`（v3 `2 分 39 秒` / 20 步 + v4 `1 分 27 秒` / 12 步） |
| 外部配乐说明 | 外挂 Google Gemini API 的 Lyria 4 生成 3 首候选（采用 A 曲按节拍网格拼剪），费用共约 `$0.30`，另计，非剪辑台自带曲库 |
| 适用边界 | **非常擅长无对白动作素材的初遍看片、跨镜交叉粗剪与卡点骨架**；带密集人声对白的短剧自动重剪极易切坏句尾或张嘴无声，不适用；逐镜声画三问验收、抹微小装备标与人耳听感把关仍需人工把控 |

## 哪里还得人工

- **选材第一原则：优先无对白、自带环境原声的动作素材**：若原片含密集对话，自动重剪极易切坏句尾或串声，返工远高于手剪；动作、运动、旅拍、风光类原片最适合走这条流程。
- **逐镜必走「声画三问」验收**：每一镜都按顺序问自己——**① 画面在干什么 → ② 此刻应该听到什么 → ③ 实际有没有**。检查滑行段刮雪声、腾空段风声是否压住音乐、落地重击是否与配乐强拍咬合、相邻段 40ms 交叠有没有咔哒声。
- **外挂定制配乐务必锁死重拍网格**：外部 AI 作曲模型生成的音乐不是剪辑台自带曲库，导进前先量准 BPM、按起跳/落地/片名节点裁好，再要求所有视频切点落整帧或半拍，声画才严丝合缝。
- **逐切点查闪帧、四边黑白边与微小装备标**：每处切点拉前后连帧查 2–5 帧残帧，逐镜查四条边有无白边/黑边，放大近景查雪镜/头盔/衣服上是否残留品牌皮牌。
- **导出前核对时间线版本 + 发布前人工回听**：多版本并存时（v1/v2/v3/v4），导出前确认当前预览与导出指向最新终版；仪器测完响度、互相关与咔哒声后，发布前务必戴耳机或扬声器完整听一遍。
