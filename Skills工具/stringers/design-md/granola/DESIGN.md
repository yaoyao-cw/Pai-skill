---
version: iter3-final
name: Granola v2 — Oat Paper Notes
description: "Inspired by Granola (AI notepad for meetings). A warm oat-paper page, notes written in near-black ink, one olive-green pen for the things that matter, a yellow highlighter for the single fact worth remembering, and a human hand-drawn loop around the day's one number. Calm, no pressure, a bit rough around the edges, sharp enough to be a serious tool."
colors:
  primary: "#292929"
  accent: "#5B6F00"
  light:
    canvas: "#F7F7F2"        # oat paper, the page floor; never pure white
    sunken: "#F2F2EC"        # wells, input floor
    paper: "#FFFFFF"         # raised note tile
    hairline: "#47432A33"    # warm olive-tinted 20% line, never grey
    hairline-soft: "#47432A1F"
    soft-fill: "#625A220F"   # chips, pressed rows
    ink: "#292929"
    ink-strong: "#1E1E1E"
    ink-2: "#4E4D4B"         # secondary-strong: body that is not the headline
    ink-3: "#72726E"         # meta
    ink-4: "#9E9E99"         # tertiary, decorative only
    olive: "#5B6F00"         # the pen: CTA, multipliers, hand-drawn marks
    olive-mid: "#788C15"
    olive-soft: "#B2C248"
    lime: "#D1E043"          # only in tiny live marks (bars), never text
    olive-tint: "#E5EACD"    # selected chip, badge
    olive-wash: "#F2F6E1"
    highlighter: "#FFEAA6"   # yellow marker behind ONE phrase per screen
typography:
  display: { fontFamily: "Quadrant → Charter (iOS) + PingFang SC Light", fontSize: 32px, fontWeight: 300, lineHeight: 1.18, letterSpacing: -0.2px }
  figure-xl: { fontFamily: "Charter", fontSize: 76px, fontWeight: 400, lineHeight: 1.0, letterSpacing: -2px }
  times: { fontFamily: "Charter", fontSize: "0.45 × figure", fontWeight: 400, color: ink-3 }   # the × sign is always half size, grey
  figure: { fontFamily: "Charter", fontSize: 20px, fontWeight: 400, lineHeight: 1.0 }
  title: { fontFamily: "Melange → SF Pro + PingFang SC", fontSize: 17px, fontWeight: 600, lineHeight: 1.3 }
  body: { fontFamily: "SF Pro + PingFang SC", fontSize: 16px, fontWeight: 400, lineHeight: 1.5 }
  meta: { fontFamily: "SF Pro + PingFang SC", fontSize: 13px, fontWeight: 400, lineHeight: 1.3 }
  eyebrow: { fontFamily: "SF Pro + PingFang SC", fontSize: 12px, fontWeight: 500, letterSpacing: 0.4px }
rounded:
  mark: 4px
  icon: 10px
  tile: 12px
  pill: 9999px
spacing:
  margin: 20px
  tile-padding: 18px
  row-v: 14px
  section-gap: 28px
---

# Granola v2 · 燕麦纸笔记（iOS 设计规范）

> 独立设计语言研究，inspired by Granola。不使用 Granola 的 Logo、手写字体文件、插画或摄影；字体只写族名与系统替代。
> 参考设备 iPhone 17 Pro（402pt 宽），主模式 **浅色**。

## 1. 灵魂：遮掉 Logo 也认得出的东西

Granola 不是「AI 产品」的长相。别家 AI 用渐变、发光、深色、紫色；它用**燕麦色的纸、黑墨水、一支橄榄绿的笔、一支黄色荧光笔**，以及一只**人的手**。认出它的五个证据：

1. **燕麦纸底**：页面是 `#F7F7F2`，不是白。白（`#FFFFFF`）只给"抬起来的那张便签"。
2. **暖发丝线**：所有线是带橄榄黄调的 20% 透明墨（`#47432A33`），不是灰线。纸上铅笔线的感觉。
3. **衬线只说大话，而且不加粗**：大标题、大数字用 Quadrant 式的机械感衬线，**永远 Regular 400**。粗衬线会把它的性格压扁。
4. **一支橄榄绿的笔**：`#5B6F00` 是唯一的动作色——按钮、倍数、手绘圈。亮柠檬绿 `#D1E043` 只出现在极小的"正在听"条形里，从不做文字。
5. **人的手迹**：每屏最多一处手绘记号（一圈、一条下划线），微微歪、首尾交叠，像开会时用笔圈住的那个数。这是品牌"不完美、像人"的核心。

## 2. 色彩

| 角色 | 色值 | 用法 |
|---|---|---|
| canvas | `#F7F7F2` | 全部页面底 |
| paper | `#FFFFFF` | 抬起的便签（今日要点、详情数据卡、设置组） |
| sunken | `#F2F2EC` | 输入框、内凹井 |
| ink | `#292929` | 标题、正文 |
| ink-2 | `#4E4D4B` | 次一级正文 |
| ink-3 | `#72726E` | 元信息（日期、来源） |
| olive | `#5B6F00` | 唯一动作色 |
| olive-tint | `#E5EACD` | 选中胶囊底 |
| lime | `#D1E043` | 只用于 ≤ 4pt 宽的竖条 |
| highlighter | `#FFEAA6` | 一屏一处荧光笔 |

禁止：纯黑、纯灰线、蓝色链接、渐变、发光、毛玻璃以外的大面积半透明。

## 3. 字体

- **Display（替代 Quadrant）**：iOS 内置 `Charter-Roman`，Regular。中文自动回落 PingFang SC，**中文标题用 PingFang Regular/Light，不加粗**，让衬线数字与中文同重量。
- **UI（替代 Melange）**：SF Pro + PingFang SC。标题 Semibold 17，正文 Regular 16 行高 1.5（笔记的呼吸感），元信息 13。
- **数字**：所有倍数、安装量用 Charter——像钢笔写在纸上的数，而不是仪表盘。
- 不引入任何商业字体文件。

## 4. 版式与组件

- **页边 20pt**，大量留白，单列，从不并排卡片网格。
- **笔记列表行**：无卡片，行间暖发丝线；左 40pt 图标（10pt 圆角），中间标题+一行原因，右侧 Charter 倍数（olive）。
- **便签 tile**：白底、1pt 暖发丝线、12pt 圆角、几乎无阴影（`0 1 2 #47432A0D`）。
- **分段**：未选中纯文字 ink-3；选中 = olive-tint 胶囊 + `#434625` 字。元信息胶囊才用 soft-fill 底。
- **荧光笔**：`#FFEAA6` 背景只覆盖一个短语（一个数字+单位），每屏 ≤ 1 处。
- **手绘圈**：olive 1.8pt 圆头描边，椭圆半径带 ±4% 扰动，起止交叠 25°。每屏 ≤ 1 处，只圈当天最重要的那个数。
- **"正在听"条**：3–4 根 2.5pt 宽竖条，lime/olive，作为 AI/实时的唯一符号（替代 sparkle ✨）。
- **数据序列**：只在详情页画成竖条（像录音电平），不画折线；历史条 olive-soft 45%，最后一根 olive。列表里不画。
- **按钮**：olive 实心小胶囊，白字 15 Medium，高 36，只包住文字。
- **输入**：有 Tab 栏的页面用页内便签纸输入；无 Tab 栏的页面（详情）用底部浮动白胶囊。发送钮恒为 olive 圆。

## 4b. iter1 → iter2 审美发现（看真机图后写回）

1. **灰胶囊一排 = AI 模板**。分段改为"纸上的字"：未选中是纯文字 ink-3，只有选中项有 olive-tint 胶囊。五项必须一行放下，不允许被屏幕边缘切掉。
2. **衰减数据画成电平条会变成一串虚点**（6,6,6…2935）。电平条只在详情页的大数据便签里出现（那里有足够高度和"14 天前 / 今天"刻度）；列表行和要点便签里**不画迷你图**，用 `3 → 31` 小字代替。
3. **"×" 是噪音**：Charter 的乘号又大又黑，抢走数字。乘号恒为数字的 0.45 倍、ink-3 色，数字本身才是主角。
4. **手迹要有呼吸**：手绘圈外沿与任何文字至少 20pt；数字后的说明放在圈的下方而不是右侧。
5. **中文大标题用 PingFang Light**：Regular 在 30pt+ 显得厚、像公告；Light 才接近 Quadrant 的轻机械感，与 Charter 数字同灰度。
6. **系统 Tab 栏的实心黑图标太硬**：未选中图标/文字压到 ink-3，选用线性感强的符号（`list.bullet`、`bubble.left`、`person`）。
7. **两条浮动胶囊上下叠（输入条 + Tab 栏）很笨**：问一问页把输入做成**页内一张便签纸**（"问点什么…"写在纸上，olive 发送钮在纸的右下角），不再浮动；浮动输入条只留给没有 Tab 栏的详情页。
8. **整宽 olive 大按钮太绿太重**：Granola 的 CTA 是小胶囊。按钮高 36、只包住文字，靠右。
9. **"我的"缺品牌时刻**：Granola 的实体物料是**柠檬绿印刷纸 + 衬线大字**（笔记本封面、海报）。全 App 只允许一处"封面纸"：在"我的"页底部放一张 lime `#D1E043` 封面卡，深橄榄 `#313225` Charter/Light 大字写产品名，配一笔手绘波浪。这是唯一允许 lime 大面积出现的地方。

## 4c. iter2 → iter3 审美发现

1. **对齐是纪律**：选中胶囊不得越过 20pt 页边；胶囊左缘 = 页边，文字内缩 12pt。
2. **要点便签右半空着 = 没设计完**。圈住的数字在左，右侧底对齐一个小栈：`单日安装` / Charter `6 → 2,935`，与圈外沿保持 ≥ 20pt。便签整体更紧凑，首屏能露出列表第一行。
3. **电平条的最低高度 = 6pt**：低于这个会被读成虚线/破折号。条宽 10、间距 8、圆头，像一排站着的录音电平，而不是一条断线。
4. **详情头部像纪要的抬头**：图标（48）和产品名（Charter 28）并排，来源作小字；**中文副题升格为笔记标题**（Light 24），下面才是元信息胶囊。不让图标独占一行。
5. **同一个词不说两遍**：me 页登录行的标题不重复"登录"，左侧只写 `手机号 + 验证码`，"登录"只出现在 olive 小胶囊上；封面卡上不再重复版本号。
6. **封面卡是一张放在桌上的纸**：高 150，逆时针 1.5° 微斜，暖色柔影（`#47432A` 12%，r 16，y 8）。手工感来自摆放，而不是更多装饰。
7. **问一问的大问句允许一笔手迹**：在 "直接问。" 下画手绘波浪线（olive），这是该页唯一手迹。
8. **Tab 栏图标强制线性**：`symbolVariants = .none`，未选中 ink-3（`#72726E`），选中 olive。

## 5. 四个页面（iter3 方案）

- **boards**：日期 eyebrow（带"正在听"条）→ Light 大标题 → 文字式分段（单行，胶囊贴齐页边）→ **今日要点便签**：图标+来源，巨大的 Charter `489`（灰色小 ×）被手绘圈住，圈右侧底对齐 `单日安装 / 6 → 2,935`，发丝线下是名字、副题、带荧光笔的原因 → "全部动态"小标题 → 笔记式列表（两行文字 + 右侧 olive 倍数与灰色 `from → to`，无迷你图）。
- **detail**：会议纪要式。返回钮 → [图标 48 + Charter 产品名 + 来源小字] → Light 24 中文副题作笔记标题 → 元信息胶囊；数据便签（`3 → 31`、olive 倍数 + 手绘波浪下划线、电平条、刻度）；`为什么涨` / `这是什么` 两节（圆点列表，荧光笔一处）；底部浮动"问问关于 X 的事…"条（详情页隐藏 Tab 栏）。
- **ask**：eyebrow → Light 三行大问句（"直接问。"下一笔 olive 手绘波浪）→ 灰副文 → **一张便签纸输入区**（高 132，占位"问点什么…"，右下角 olive 发送钮）→ "从这里开始" → 三行 recipe（olive 线性图标、标题、灰说明、↗）。
- **me**：Light "我的" → 登录行（头像井 + `手机号 + 验证码` + 右侧小 olive "登录"胶囊）→ 设置白 tile → 底部 lime 封面卡（全 App 唯一一处，150 高、微斜 1.5°、只写 `什么值得做` 与 `Stringers`）。

## 5b. iter3 复盘（定稿时仍在的问题，留给下一轮）

- **系统 Tab 栏未选中项仍是近黑**：iOS 26 液态玻璃 Tab 栏忽略 `unselectedItemTintColor` / `UITabBarAppearance`；线性图标已生效，颜色压不到 ink-3。要彻底做到，需自绘底栏（燕麦纸 + 发丝线 + 文字标签），代价是失去系统玻璃。
- **电平条低值仍读作一排圆点**：6pt 最低高度让它从"虚线"变成"一排小药丸"，可接受；更好的做法是给 0–10% 的条改用 hairline 色并去掉圆头。
- **"我的"页下半屏留白**：封面卡之后是空纸，属于 Granola 式克制，但若内容更多应把封面卡贴近底栏。
- **衬线中文缺位**：iOS 无内置宋体，中文大字只能用 PingFang Light 去配 Charter 数字；若可随包附带开源字体，优先考虑思源宋体（Source Han Serif / Noto Serif SC，SIL OFL）的 Light 作为中文 display。

## 6. 禁区

- ✗ 渐变、发光、sparkle 图标、紫色 AI 气质。
- ✗ 粗衬线、全大写衬线、衬线小字（< 20pt 不用衬线中文）。
- ✗ 一屏多处荧光笔或多处手绘（手迹稀缺才珍贵）。
- ✗ 卡片套卡片、阴影堆叠、彩色图标底板。
