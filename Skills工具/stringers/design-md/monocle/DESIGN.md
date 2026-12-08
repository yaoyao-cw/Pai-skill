---
version: v3.1
name: Monocle (inspired) — Briefing Paper
description: "An independent design-language study inspired by Monocle: a printed briefing on warm uncoated stock. Ink-black type, hairline and double rules, lettered section tabs, numbered entries, sturdy old-style serif numerals, and exactly one hit of yellow per screen. Feels like a well-edited magazine page, not an app template."
inspired_by: Monocle (magazine, radio, shop) — study only, no logo, no photography, no font files
colors:
  paper: "#F2EEE4"
  paper-deep: "#E7E1D3"
  ink: "#151515"
  ink-2: "#4D4A44"
  ink-3: "#7A756B"
  rule: "#151515"
  rule-soft: "#CFC7B7"
  yellow: "#FFD21F"
typography:
  masthead: { fontFamily: PingFang SC, fontSize: 26px, fontWeight: 600, letterSpacing: 0px }
  kicker: { fontFamily: Helvetica Neue / PingFang SC, fontSize: 11px, fontWeight: 700, letterSpacing: 1.4px, case: upper }
  name: { fontFamily: Charter Bold (Hangul → Apple SD Gothic Neo), fontSize: 19px, fontWeight: 700, note: "product name before the first colon; 34px on detail" }
  deck: { fontFamily: PingFang SC, fontSize: 15px, fontWeight: 500, lineHeight: 1.45, note: "descriptor after the colon; 19px semibold on detail" }
  headline: { fontFamily: Charter Bold → PingFang SC Semibold fallback, fontSize: 21px, fontWeight: 600, lineHeight: 1.35 }
  title: { fontFamily: Charter Bold → PingFang SC Semibold fallback, fontSize: 16px, fontWeight: 600, lineHeight: 1.4 }
  body: { fontFamily: PingFang SC, fontSize: 15px, fontWeight: 400, lineHeight: 1.55 }
  figure-xl: { fontFamily: Charter (Plantin stand-in), fontSize: 60px, fontWeight: 900, note: "× sign set separately at 0.55× in Roman" }
  figure: { fontFamily: Charter, fontSize: 22px, fontWeight: 700 }
  folio: { fontFamily: Charter Italic, fontSize: 13px, fontWeight: 400 }
rounded:
  everything: 0px
  roundel: 9999px
  icon: 3px
spacing:
  margin: 20px
  rule-heavy: 2px
  rule: 0.5px
  row-gap: 16px
---

# Monocle (inspired) — Briefing Paper · v3.1

All dimensions are iOS points. Reference device iPhone 17 Pro (402 × 874 pt). Light appearance only: Monocle is print.

## 1. 灵魂(遮住 Logo 也认得出的东西)

Monocle 不是「米色 + 衬线」。它的辨识度来自**编辑秩序**:
1. **纸,不是屏幕。** 暖白无涂布纸(`paper #F2EEE4`),墨黑字,没有阴影、没有圆角、没有渐变。层级只靠字重、字号、线。
2. **线是骨架。** 2pt 粗墨线开栏、0.5pt 细线分条、粗细双线收尾。所有分隔都是线,不是卡片。
3. **字母分栏。** 杂志按 A/B/C/D/E 分版(Affairs/Business/Culture/Design/Entertaining);我们把五个频道直接映射成 A–E 方块字母标签。
4. **编号与页码。** 条目编号 01–06,用粗壮的旧式衬线数字;详情页右上角「01 / 06」像页码。
5. **一抹黄。** 黄色只在每屏出现一次,像荧光笔或店里的黄绳:选中态、领头数字的底块、登录块。超过一处就俗了。
6. **双语排印。** Plantin + Helvetica 的二元组合 → 中文 PingFang SC(Helvetica 的位置),拉丁字母与数字 Charter(Plantin 的位置)。小号英文 kicker 用 Helvetica Neue Bold 大写加字距,只做点缀。

## 2. 色彩

| 角色 | 值 | 用法 |
|---|---|---|
| paper | #F2EEE4 | 全部背景 |
| paper-deep | #E7E1D3 | 事实框、输入区底 |
| ink | #151515 | 字、粗线、方块标签 |
| ink-2 | #4D4A44 | 正文次级(纸上 ≈8:1) |
| ink-3 | #7A756B | 仅限非关键注记、未选中 tab |
| rule-soft | #CFC7B7 | 列表内细线 |
| yellow | #FFD21F | 每屏一处 |

## 3. 字体

- 中文一律 PingFang SC(iOS 无简体衬线;Hiragino Mincho 缺大量简体字,禁止用)。标题 Semibold,正文 Regular,行距放宽。
- 数字、拉丁:Charter(开源替代:Source Serif 4 / Crimson Pro;理想原型 Plantin 不随附)。倍数、编号用 Charter Black/Bold。
- Kicker:Helvetica Neue Bold 11pt 大写 +1.4 字距;中文 kicker 用 PingFang Semibold 11pt +1 字距。

## 4. 标志性组件

- **Masthead**:顶部细字 folio 行 + 2pt 粗线 + 大号刊名「什么值得做」+ 右侧日期两行。
- **Section tabs**:18pt 方块字母 + 频道名;选中 = 黄底墨字,未选 = 墨框墨字。
- **Lead entry**:编号 01,超大 Charter 倍数,数字下半压一条黄色荧光底;标题、原因、数据行、柱状图。
- **Numbered rows**:左编号、中标题+原因、右 44pt 方形图标(3pt 圆角 + 0.5pt 墨框),下方一行数据。
- **Fact box**:粗线开头的表格,左 kicker 右 Charter 数值,行间细线。
- **Roundel**:唯一允许的圆形——1pt 墨线圆环(镜片),内含 Charter 数字;只有当它是该屏唯一的黄色时才填黄。
- **Tab bar**:纯文字,顶部 0.5pt 墨线;选中项下方 2pt 墨条(不用黄,黄色留给内容)。

## 5. 版式

- 边距 20,纵向节奏 8 的倍数。
- 不用卡片、不用阴影、不用 SF Symbols 装饰(只允许箭头 →、‹ 这种排印符号)。

## 6. Do / Don't

- Do:让排印做所有的事;让数字大而硬。
- Don't:圆角卡片、渐变、毛玻璃、彩色图标、黄色到处撒。

## 7. v2 修订(看过 iter1 真机图后)

iter1 的问题:整体**太重太大**,像中文海报,不像 Monocle 那种「密、细、从容」的页。修订:

1. **降一档声量。** 刊名 36→26,详情标题 28→24,列表标题 17→16。Monocle 的力度来自对比(一个硬数字 vs 一片细字),不是全部加粗加大。
2. **去掉 navy。** 深蓝柱 + 黑色末柱读起来像配错色。图表只用墨:细柱(间距 ≥3pt)、1pt 基线;「跳点」那一根柱子用黄色(见 3)。
3. **黄色 = 「今天这一下」。** 黄色只有一个含义:暴涨的那个瞬间。可以同时出现在倍数荧光底和它对应的末柱上(同一含义、同一视线),除此之外一律不用。Ask 的发送键与 Me 的登录块是那两屏唯一的黄色。
4. **倍数排印。** 「×」单独用 Charter Roman、0.55 倍字号、基线对齐;数字用 Charter Black。iter1 的大号 × 显得笨。
5. **Section tabs 轻一点并且一行装下。** 14pt 方块字母;选中 = 墨底纸色字,未选 = 无框 ink-3 字母。五项必须一行放下,不许被裁切。
6. **列表行重排成 briefing 条。** 第一行:编号(Charter Bold)· 22pt 小图标 · 来源 kicker ……右端倍数(Charter Black 22)。下面标题、原因(两行)、数据行 + 迷你柱图。倍数与右边距对齐,不再悬空。
7. **标题用 Charter Bold 打头。** 标题里的拉丁品名(Kiku、SprayClarity)走 Charter,中文自动回落 PingFang 粗体——一行里出现衬线品名,是 Monocle 双语排印的味道。(待 iter2 真机验证回落字重。)
8. **不说三遍。** 同一信息一屏只出现一次(iter1 详情里 Google Play 出现 3 次;Me 页「我的」出现 3 次)。
9. **印刷收尾符。** 正文最后一段后加实心小方块 ■(杂志文末符);页底加 folio 行「什么值得做 · 11 月 25 日 · 01」,用 Charter Italic + PingFang 小字。
10. **Me 页像订阅卡。** 登录块 = 黄色卡,0.5pt 墨框,内含 kicker、「登录」、说明、右侧墨色圆形箭头 roundel;版本信息与 colophon 紧接列表,不让下半屏空成一张白纸。

## 8. v3 修订(看过 iter2 真机图后)

iter2 证实:**Charter Bold 打头 + PingFang 回落**是这套语言最「Monocle」的一笔(Kiku、SprayClarity 以衬线粗体出现在中文行里,立刻有杂志味)。把它从偶然升级为结构:

1. **品名 / 题解 拆两层(核心改动)。** 标题在第一个半角冒号处拆开:冒号前是**品名**(Charter Bold,列表 19pt、详情 34pt),冒号后是**题解**(PingFang Medium 15pt;详情 Semibold 19pt)。这正是杂志的 headline + standfirst 结构,也顺手消灭了「修/图App」这种孤字折行。没有冒号时整句当品名。
2. **荧光笔只划数字。** 黄色底只铺在倍数的数字上(不含 ×),高度 = 字号 30%,位置贴近基线;并且被计入布局(数字左右各让 3pt 内边距),绝不越出页边距。iter2 的黄块冲出了左右边距。
3. **列表行不再重复来源。** 六条都是 Google Play,每行再写一遍就是噪音。行首:编号 · 品名 ……倍数;第二行题解;第三行原因(ink-2,两行);末行:20pt 图标 + 指标 起→止 + 迷你柱图。来源只在详情页出现一次。
4. **Ask 页用字号撑起版面。** 主标题 30→40pt、行距 +8,做成封面式大字;下方编号问题保持;输入框贴底。空白是排出来的,而不是剩下的。
5. **Me 页加「今日刊」小封面。** 用真实数据(日期、星期、24 条、今日最高倍数)排一枚 paper-deep 小封面:2pt 顶线、kicker、刊名、Charter Black 大数字、「去榜单 →」。它是这一页的物件感来源,替代空白。colophon 落到页底。
6. **黄色计数复核。** 榜单:领头倍数荧光笔 + 对应末柱(同义);详情:同上;Ask:发送键;Me:登录卡。每屏仍只有一个「黄色时刻」。

## 9. v3.1 收尾(看过 iter3 真机图后)

iter3 达标:品名/题解拆层让榜单和详情第一次有了杂志 headline + standfirst 的骨架;荧光笔只划数字、不越界;「今日刊」小封面给 Me 页带来物件感。剩余问题与定案:

1. **colophon 不重复版本号。** iter3 的 Me 页把「1.0.1」在「关于」行和页底 colophon 各写一次——违反 §7.8。colophon 只留圆环 + 「什么值得做 · Stringers」。(已在 iter3 定稿修正。)
2. **Ask 页的留白是允许的上限。** 17 Pro 上问题列表与输入框之间约 250pt 空白;更小的机型会自然收拢。下一步若要再收,把输入框挪到问题列表正下方(版面式表单),而不是往空白里塞装饰。
3. **两根等高末柱。** 当最后两个数据点相等(如 31、31),黄柱只标最后一根,含义仍是「今天」;不要为了好看改成标最大值。
4. **iOS 无简体衬线是硬约束。** 中文永远不进衬线;衬线只承担拉丁品名、数字、编号、页码。若将来能随包 OFL 字体,可试 Noto Serif SC 做详情页品名之外的中文大标题,但须先真机比对,不默认启用。

## 10. 一页速记(给下一个实现者)

纸 #F2EEE4 · 墨 #151515 · 黄 #FFD21F(每屏一个「今天这一下」)· 0 圆角 · 2pt 粗线开栏 / 0.5pt 细线分条 / 双线收尾 · A–E 方块字母分栏 · 01–06 Charter 编号悬挂 · 品名 Charter Bold + 题解 PingFang · 倍数 = 小号 Roman × + Charter Black 数字 · 柱图纯墨、末柱黄 · 文末 ■ · 页底 folio · 无阴影、无渐变、无毛玻璃、无装饰图标。
