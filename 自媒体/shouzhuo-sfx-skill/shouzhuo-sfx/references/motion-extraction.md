# 代码动画动作提取与曲线采样手册

本手册帮助 Agent 从 **HTML/CSS、GSAP、Framer Motion、Three.js、Canvas、Remotion** 等固定时间轴代码动画中，准确提取动作时间点、缓动曲线、速度包络与最快帧，避免靠肉眼或直觉估算导致声画脱节。

---

## 一、HTML / CSS 动画提取

1. **展开绝对秒数**：
   - 单段动画：`at_sec = animation_delay`，`duration_sec = animation_duration`。
   - `@keyframes` 内部关键动作段（例如 `20% -> 55%` 发生位移）：
     - `at_sec = delay + total_dur * 0.20`
     - `duration_sec = total_dur * (0.55 - 0.20)`
   - CSS 变量或 JS 常量（如 `const T_HERO = 1200`）先统一换算成秒，保留 3 位小数。
2. **直接透传缓动**：
   - CSS `cubic-bezier(x1, y1, x2, y2)` 原样填入 `easing`（支持 `y1`/`y2` 超出 `[0, 1]` 的回弹曲线）。
   - `ease`、`ease-in`、`ease-out`、`ease-in-out`、`linear` 直接填入 `easing`。
3. **逐字打字与回删**：
   - 优先从源码的逐字时间表、累积延迟函数或固定步长算出每个字符的精确秒数，写入 `key_times_sec`。
   - 若打字过程中穿插回删，可在 `text` 里用 `\b` 配合等长 `key_times_sec`，或拆成 `typing` + `backspace`（连续退格传 `key_times_sec` 或 `count` + `duration_sec`）。

---

## 二、GSAP / Anime.js / Framer Motion 映射

### 1. Timeline 偏移展开

遇到 GSAP `tl.to(..., "+=0.2")`、`"-=0.3"`、`"<"`、`"<0.15"` 或带 label 的编排时，按时间轴游标逐步累加算出绝对 `at_sec`；段落超过 5 个时，建议写一段几行的 Node/Python 小脚本按源码常量直接打印绝对秒数表，不要心算。

### 2. 常用缓动对照表

| 动画库写法 | 推荐填入 `easing` | 说明 |
| --- | --- | --- |
| `none` / `linear` | `"linear"` | 匀速扫过 |
| `power1.inOut` / `sine.inOut` | `"sine-in-out"` | 柔和正弦加减速 |
| `power2.inOut` / `cubic.inOut` | `"cubic-in-out"` | 标准三次平滑运镜 |
| `power3.inOut` / `power4.inOut` / `quart.inOut` | `"quart-in-out"` | 明显中段高速冲刺 |
| `expo.out` / `power3.out` / `power4.out` | `"expo-out"` | 极速起势 + 长尾缓停 |
| `expo.inOut` | `"expo-in-out"` | 极窄高能中段波峰（极适合 `match_cut`） |
| `power2.out` | `"ease-out"` | 轻快前冲缓停 |
| `power2.in` / `expo.in` | `"ease-in"` | 蓄力加速吸入（可搭配 `reverse_in`） |
| `back.out(1.7)` | `"cubic-bezier(0.34, 1.56, 0.64, 1)"` | 带轻微过冲回弹的弹出 |
| `spring`（未给参数） | `"spring"` | 通用阻尼弹簧 |
| 精确 `stiffness/damping/mass` 弹簧 | 采样生成 `velocity_curve` | 见下文数值采样法 |

---

## 三、Three.js / Canvas / 物理阻尼的 `velocity_curve` 采样

Three.js 动画很少写 CSS 贝塞尔，常见的是：
- 指数阻尼：`pos.lerp(target, 1 - Math.exp(-k * dt))`
- 平滑阶跃：`THREE.MathUtils.smoothstep(t, t0, t1)`
- 曲线轨迹：`CatmullRomCurve3.getPoint(u)` 相机飞行或物体沿路径掠过
- 显式弹簧：`a = -k * (x - target) - c * v`

**不要把这些都笼统写成 `"ease-in-out"`。** 只要能看到位置/角度/缩放的更新公式，按下面 3 步提取真实速度包络：

1. 在动作区间 `[t0, t1]` 内均匀取 `N = 25`（建议 17–33）个时间点，按源码里的数学公式算出每个时刻的状态向量 `p[i]`（位置、缩放倍率或相机朝向）。
2. 计算相邻步的瞬时速率 `speed[i] = |p[i+1] - p[i]|`，除以最大值 `max(speed)` 归一化到 `[0, 1]`，作为 `velocity_curve` 传入 `whoosh` 或 `drag_select`。
3. 顺手记录 `argmax(speed)` 对应的秒数作为视觉最快帧参考；由于 `velocity_curve` 已经直接驱动合成器能量和滤波扫频，声音波峰会自动锁死在最快帧。

**3D 画面方向 → 立体声像（`pan_from` / `pan_to`）**：
- 把物体或画面重心在起止时刻的屏幕水平位置映射到 `[-1, +1]`（左负右正），再乘 `0.45 ~ 0.55` 作为 `pan_from` / `pan_to`（例如从屏幕左侧滑向右侧：`-0.45 -> +0.45`）。
- 仅在画面纵深推拉（Z 轴缩放、居中放大）时保持居中或微弱收束（如 `pan_from: -0.1, pan_to: 0.1` 或留空）。

---

## 四、已有 MP4 时的核对手段

当源码复杂（如多层嵌套 `requestAnimationFrame`）或同时拿到导出的成片 MP4 时：

1. 用 `ffprobe` 读取真实时长与帧率，确保 `actions.json` 的 `duration_sec` 与成片严格一致：
   ```bash
   ffprobe -v error -show_entries format=duration -of csv=p=0 visual.mp4
   ```
2. 对切镜点（`match_cut`）或疑似偏移的关键帧，可在局部时间窗内用 `ffmpeg` 抽几帧确认精确切点，再将切点秒数填入 `match_cut` 的 `at_sec`。

---

## 五、声画映射、频段平衡与听觉留白

### 1. 频段分工与 `select` 中和铁律（先搭骨架，再点高光）

四大引擎的听感频段有明确主次，配音前先确立“**低中频基底 + 高频中和**”的分层思路：

- **主力基底层（偏暗、偏厚、有实体感）**：
  - `whoosh`（低频气压与柔和空气动量）、`click`（低中频固体微动壳体触感）、`type`（暖暗闷击节奏）。
  - **常规动画的 70%–85% 动作都应由这三者承担**。尤其是没有鼠标光标的动效里，卡片干脆弹出、模块落位、刚体轻碰优先使用 `click` / `soft_click`，而不是因为“没看到鼠标”就逃避 `click`。
- **高频中和层（偏亮、偏晶体颗粒感）**：
  - `select` 引擎（`select` / `toggle_on` / `toggle_off` / `hover` / `drag_select`）带有明显的高频微颗粒与清脆确认峰，其设计初衷是**用来搭配并中和 `whoosh` / `click` / `type` 的低频厚重感**，防止整段声音发闷。
  - **克制红线**：非纯 UI 选中/开关演示中，`select` 引擎建议控制在总动作的 **≤ 25%–30%**，**不要连续 3 个以上主动作都放 `select`**，也**不要使用已降级旧别名 `expand`** 去给每张卡片的出现配音。
  - **正反例对照**（以“多张卡片依次弹出并最终满屏定格”为例）：
    - ❌ 反例：卡片 #1、#2、#3、#4、#5、满屏定格、大字揭示全用 `expand`/`select` —— 高频颗粒持续轰炸，听感发尖发飘，失去低频骨架。
    - ✅ 正例：卡片 #2–#13 用 `click` / `soft_click`（配合声像与音量渐变）建立扎实实体感，相机追焦与大动作给 `whoosh`，**仅在开场定调或最终满屏封口这 1–2 个高光转折点用 `select`** 提亮中和。

### 2. 常见代码动画行为 → 推荐动作

| 动画视觉行为 | 推荐 `action` | 对齐与参数要点 |
| --- | --- | --- |
| 镜头快速切镜 / 遮罩划屏转场 | `match_cut` | `at_sec` 填切镜帧；给实际转场 `duration_sec`、`easing` 与 `direction` |
| 3D 相机推拉 / 摇移 / 大体量物体掠过 | `whoosh` | 时长 `>= 1.2s` 自动选深沉 `long`；传 `easing` 或 `velocity_curve` + 声像方向 |
| 轻快卡片飞入 / 面板滑出 | `swipe` 或 `whoosh` (`short`) | 已知起点与最快帧时同时填 `at_sec` + `duration_sec` + `peak_at_sec` |
| 元素被吸入中心 / 蓄力收束到切点 | `reverse_in` | 尾端收束感强；若以收束点为准可设 `peak_at_sec` |
| 光标点击、卡片干脆弹出、元素落位或轻碰 | `click` / `soft_click` | **离散触发的默认主力**。对齐按下或出现帧；次要卡片、连续涌出后半段或辅助落位用 `soft_click` |
| 光标按住拖拽起点与终点、物体松脱 | `press` / `release` | 分别对齐按下与松开/松脱帧，中间若为真实框选可叠轻度 `drag_select` |
| 关键状态确认 / 焦点锁定 / 里程碑定格（高频点睛） | `select` | **克制用于关键高光帧**，中和低频基底。渐进滚入填 `at_sec`；瞬间锁定时填 `peak_at_sec` 让 135ms 后的确认脆响正撞定格帧（不要用旧别名 `expand` 替代常规卡片弹出） |
| 框选区域 / 进度条或列表连续扫过 | `drag_select` | 仅用于连续拖拽/扫过手势；填 `duration_sec` + `easing` + `direction`；纯滚动无确认时加 `"profile": { "drag_lock": 0 }` |
| 列表逐项扫过 / 轻提示跳动 | `hover` | 音量轻、不刺耳，适合做 3–5 项的轻扫过渡 |
| 开关切换 / Tab 启闭 | `toggle_on` / `toggle_off` | 开启用升调 `toggle_on`，关闭用降调 `toggle_off` |
| 文本逐字出现 / 终端输入 / 回删 | `typing` / `backspace` / `enter` | 优先传 `key_times_sec`；连续退格传一次 `backspace` + `key_times_sec` 或 `count` |

### 3. 听觉留白与密度红线

- **不是动了就要响**：背景漂浮粒子、呼吸缩放、光标空闲闪烁、纯装饰辅助线一律静音。
- **Stagger（错峰列表 / 连续卡片涌出）处理**：例如 6–10 张卡片每 60ms 依次弹出，**绝不要给每张都放 `select`（或旧名 `expand`）**（每条 166ms 高频颗粒会叠成尖锐噪音）。改为：
  - **方案 A（推荐用于离散卡片/刚体涌出）**：按最小间距节流，用 `click` 过渡到渐弱的 `soft_click`（配合声像与增益递减）铺出有实感的脉冲节奏，**只在最后一张落定封口帧补 1 个 `select`** 做高频提亮收尾；
  - **方案 B（仅用于连续列表刷屏/进度条扫过）**：用一条覆盖总时长的 `drag_select`（`drag_lock: 0`，低增益 `-12 dB`）表现平滑成组扫过，必要时末尾再补 1 个 `select`；
  - **方案 C（极简留白）**：只给第 1 张和最后 1 张配音（如首张 `click`、末张 `select`），中间留白，或每隔 2–3 项给极轻的 `hover`（`-14 dB`）并配合声像从左到右过渡。
- **单秒事件密度**：除逐字打字、连续退格和渐弱刚体轻点外，普通画面尽量控制在每秒不超过 2–3 个主动作音效，保证每次重要视觉转折都有呼吸感。

### 4. 混音分层基准

- **纯视觉代码动画（无人声）**：直接使用脚本默认增益即可（`click -5 dB`、`whoosh -6 dB`、`select -7 dB`、`type -8 dB`、`hover -9 dB`）。
- **带人声旁白 / 讲解的视频**：在默认增益基础上整体再降 `6 ~ 10 dB`（例如主转场 `-12 ~ -14 dB`、打字/点击 `-13 ~ -16 dB`、悬停 `-16 ~ -18 dB`），确保人声始终处于最前景。
- **风格边界**：本 Skill 专注“精致 UI 触感 + 空气感运镜转场”四大程序化合成引擎（Click / Type / Select / Whoosh）。若画面出现重型物体砸地、玻璃碎裂、金属撞击、爆炸、科幻激光或长环境氛围音，应如实告知用户此类音效超出本 Skill 合成范围，不要强行用 `whoosh` 或 `click` 凑数。
