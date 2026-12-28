# 动作与时间轴

输入 JSON 统一使用**全片秒数**。`duration_sec` 是成片总时长，`seed`（整数，默认 `42`）保证可复现输出。每条动作可加 `label` 标注画面语义、`gain_db` 微调单条音量（`-60` 到 `+18`），也可通过全局或单条 `profile` 微调合成器音色。

## 频段分工与引擎角色

配音时先建基底、再点亮色：

- **基底主力（偏暗/偏厚/实体感）**：`whoosh`（空气/运镜）、`click`（各类干脆触发、卡片弹出、物理落点/轻碰，不只限鼠标点击）、`type`（打字/退格/回车）。常规动画应由这三者承担约 **70%–85%** 动作。
- **高频中和点缀（偏亮/清脆颗粒感）**：`select` 引擎用于**中和低频厚重感**，在关键确认、焦点锁定、里程碑定格帧画龙点睛。常规非纯选中演示建议将 `select` 系控制在总动作 **≤ 25%–30%**，避免连续 `>= 3` 个主动作堆叠 `select`。

## 动作总表

| 画面动作 | `action` | 引擎 | 选音、对齐与关键参数 |
| --- | --- | --- | --- |
| 鼠标点击、卡片干脆弹出、物理落点/轻碰 | `click`、`press`、`release`、`double_click`、`soft_click` | `click`（主力基底） | 各类离散触发与实体落位的首选骨架（不限于鼠标光标）。对齐按下/出现起点；`click` 可填 `duration_sec` 表示按住时长；支持 `pan`（`-1..1`）。`soft_click` 保持自然轻点响度，适合密集节奏后半段或辅助落位 |
| 打字、回车或退格 | `typing`、`key`、`backspace`、`enter` | `type`（主力基底） | `typing` 填 `text`，优先给每字绝对秒数 `key_times_sec`（文本中 `\b` 表示退格、`\n` 表示回车），仅知起止时长时填 `duration_sec`；单键 `key` 可填 `char`；`backspace` 支持单次，也支持连删 `key_times_sec` 或 `count` + `duration_sec`（自动保留轻柔液态退格响度与 3 声道轮换） |
| 掠过、运镜、转场或吸入 | `swipe`、`whoosh`、`match_cut`、`reverse_in` | `whoosh`（主力基底） | 默认按时长自动选气浪变体（也可手动设 `variant`: `short` / `mid` / `long` / `reverse_in`）。支持 `duration_sec`（`0.10–6.0s`）、`easing`、`velocity_curve`、`peak_ratio`、`peak_at_sec`、`direction` / `pan_from` / `pan_to` |
| 关键确认、焦点锁定、状态高光、开关切换 | `select`、`hover`、`toggle_on`、`toggle_off` | `select`（高频中和） | **偏高音颗粒点缀，用于中和 `whoosh`/`click`/`type` 的低频厚重**，严控频次，勿用于常规卡片逐一弹出。`select` 确认主音在起始后约 `135ms`：填 `at_sec` 从起势滚入，填 `peak_at_sec` 把确认脆响精准锁在关键定格帧。（兼容说明：旧别名 `expand` 仅作历史脚本向后兼容，已降级弃用，新方案统一按语义选用 `click`/`soft_click` 或克制使用 `select`） |
| 框选、拖选或连续滚动扫过 | `drag_select` | `select`（高频中和） | 仅用于真正的框选、拖拽扫过或连续滚动条，不要拿来替代离散卡片/刚体撞击节奏。支持 `duration_sec`（`0.18–5.0s`）、`easing`、`velocity_curve`、`peak_at_sec`、`direction` / `pan_from` / `pan_to`。默认末尾带确认锁止音；纯滚动不需要锁止音时可传 `"profile": { "drag_lock": 0 }` |

## 缓动、速度曲线与波峰对齐规则

`whoosh` 系列与 `drag_select` 共用同一套运动曲线引擎：

- **`easing`**：支持以下 11 种命名曲线及任意 CSS `cubic-bezier(x1, y1, x2, y2)`（`x1, x2 ∈ [0, 1]`，`y1, y2` 允许超调如回弹曲线）：
  - `linear`、`ease`、`ease-in`、`ease-out`、`ease-in-out`
  - `sine-in-out`、`cubic-in-out`、`quart-in-out`、`expo-out`、`expo-in-out`
  - `spring`
- **`velocity_curve`**：直接传入归一化瞬时速度采样数组（至少 2 个点，值在 `0..1`，建议 16–33 点），适合 Three.js 阻尼/相机轨迹/自定义物理曲线。优先级高于 `peak_ratio` 和 `easing`。
- **`peak_ratio`**：归一化波峰位置（`0.08..0.92`），优先级高于 `easing`。
- **`peak_at_sec`（波峰对齐语义）**：
  1. **`match_cut`**：`at_sec`（或 `peak_at_sec`）就是切镜帧，脚本自动将声音起点提前 `peak_offset`，让气浪峰值正撞切点。
  2. **`whoosh` / `swipe` / `reverse_in` / `drag_select` 同时给 `at_sec` 和 `peak_at_sec`**：只要 `peak_at_sec` 落在动作区间内（且未传 `velocity_curve` / `peak_ratio`），脚本会**保持声音从 `at_sec` 开始，自动解算 `peak_ratio` 重塑曲线**，让起点与最快帧双锁定！
  3. **只给 `peak_at_sec`（省略 `at_sec`）或 `peak_at_sec` 在区间外，或用于 `select` / `toggle_*`**：脚本平移 `start_sec = peak_at_sec - peak_offset`，让确认峰/最快峰精准落在 `peak_at_sec`。
- **声像控制**：`direction` 支持 `ltr` 或 `rtl`；需要按画面坐标精细摆位时，直接填 `pan_from` 与 `pan_to`（`-1.0` 极左到 `+1.0` 极右，建议日常画面控制在 `-0.55..+0.55`）。

## 可选音色覆盖（`profile`）

需要更清脆或更厚重的音色时，可在顶层按引擎覆盖默认值，或在单条动作里局部覆盖（数值范围 `0..100`）：

- `whoosh`：`tone`、`weight`、`short_punch`、`short_width`、`mid_depth`、`mid_stereo`、`long_sub`、`long_swell`、`rev_pull`、`rev_cut`
- `select`：`tone`、`body`、`select_snap`、`select_tight`、`drag_density`、`drag_lock`、`hover_level`、`hover_soft`、`toggle_step`、`toggle_crisp`
- `click`：`crisp`、`hardness`、`hold_weight`、`up_level`、`up_dark`、`dbl_speed`、`dbl_accent`、`soft_level`、`soft_muffle`
- `type`：`type_crisp`、`type_hardness`、`bs_pitch`、`bs_level`

## 典型输入示例

```json
{
  "duration_sec": 4.2,
  "seed": 42,
  "actions": [
    { "action": "click", "at_sec": 0.25, "label": "光标点击开始" },
    {
      "action": "whoosh",
      "at_sec": 0.70,
      "duration_sec": 0.85,
      "peak_at_sec": 0.98,
      "direction": "ltr",
      "label": "3D 卡片快速滑入并缓停"
    },
    { "action": "soft_click", "at_sec": 1.38, "pan": -0.25, "label": "辅助信息卡轻触落位" },
    { "action": "soft_click", "at_sec": 1.56, "pan": 0.25, "label": "第二张信息卡轻触落位" },
    {
      "action": "select",
      "peak_at_sec": 1.85,
      "label": "核心弹窗定格锁定（高频提亮中和）"
    },
    {
      "action": "drag_select",
      "at_sec": 2.15,
      "duration_sec": 0.72,
      "easing": "cubic-in-out",
      "direction": "ltr",
      "profile": { "drag_lock": 0 },
      "label": "纯时间轴连续滑动，无结尾锁止音"
    },
    { "action": "match_cut", "at_sec": 3.40, "duration_sec": 0.55, "easing": "expo-in-out", "direction": "rtl" }
  ]
}
```

## 输出说明

- 音频：48 kHz、16-bit 立体声 WAV，时长严格等于 `duration_sec`。混音母线在 `-3.0 dBFS` 以下保持完全透明，瞬态叠加超过 `-3.0 dBFS` 时自动启用平滑软限幅并封顶在 `-1.5 dBFS`。
- 时间表：同路径 `.cues.json`，记录 `peak_dbfs_before_limiter`、`mix_gain_db`、`engine_summary`（四大引擎条数、占比与连续 `select` 峰值）、`warnings`（引擎配比失衡或旧别名提醒），以及每条动作的 `at_sec`、`start_sec`、`model_peak_sec`、`duration_sec`、`gain_db`、`status`。
