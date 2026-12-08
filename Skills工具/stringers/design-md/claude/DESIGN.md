---
version: alpha
name: Claude (v2)
revision: iter3
description: "Claude on a phone: a warm ivory page that reads like a thoughtful answer written to you. Serif for anything Claude 'says', a quiet sans for chrome, near-black for every action, and one clay spark that marks the single thing worth your attention."
colors:
  light:
    canvas: "#FAF9F5"
    surface: "#FFFFFF"
    surface-sunk: "#F0EEE6"
    ink: "#141413"
    secondary: "#5E5D59"
    tertiary: "#8A8880"
    hairline: "#E6E3DA"
    clay: "#D97757"
    cta: "#141413"
    cta-ink: "#FAF9F5"
typography:
  display: { fontFamily: STSongti-SC-Regular, fontSize: 34px, lineHeight: 44px }
  title: { fontFamily: STSongti-SC-Bold, fontSize: 25px, lineHeight: 34px }
  voice: { fontFamily: STSongti-SC-Regular, fontSize: 17px, lineHeight: 27px }
  figure: { fontFamily: New York, fontSize: 64px, fontWeight: 400, letterSpacing: -1.5px }
  row-title: { fontFamily: PingFang SC, fontSize: 16px, fontWeight: 600, lineHeight: 22px }
  body: { fontFamily: PingFang SC, fontSize: 15px, fontWeight: 400, lineHeight: 22px }
  meta: { fontFamily: PingFang SC, fontSize: 13px, fontWeight: 400 }
rounded: { icon: 10px, card: 18px, composer: 28px, chip: 9999px }
spacing: { margin: 20px, section-gap: 32px, row-gap: 22px }
---

# Claude (v2) · 手机端设计规范

> 第 3 轮(iter3,定稿)。每轮真机截图暴露的问题都改写进了正文:标 **[iter2]** 的来自 iter1 截图,标 **[iter3]** 的来自 iter2 截图。

## 1. 灵魂(先读这个)

Claude 的产品不是 dashboard,是**一封写给你的回答**。2026-11 iOS 改版后的真实界面极其克制:近白画布、回答不加气泡直接排在页面上、
用户的话才装进浅色气泡、底部一只白色胶囊输入框(+、麦克风、一颗**黑色**圆形主按钮)、一排只有图标的 tab。品牌色(clay 陶土橘)
几乎不出现在操作上,只属于那颗星芒 spark。品牌站是暖象牙底 + 衬线大标题 + 无衬线正文。

所以在一个**没有宣传图、全是中文文字与数字**的 App 上,Claude 味来自四件事:

1. **衬线 = Claude 在说话。** 凡是「解读、判断、标题」用宋体;凡是「界面、按钮、标签、数据单位」用苹方。读者一眼分得出哪里是"有人在跟我讲",哪里是工具。
   **[iter2] 这是整套规范的承重墙:宋体没渲染出来,整屏就退化成普通 iOS 模板(iter1 正是如此)。** iOS 不会自动加载 `Supplemental/Songti.ttc`,
   App 启动时必须 `CTFontManagerRegisterFontsForURL` 注册;正式包内置一款中文衬线(思源宋体 / Noto Serif SC)。拍图前先确认日期那行是宋体。
2. **暖象牙纸面 + 发丝线,不靠卡片堆层级。** 层级靠字号、字体切换和留白;白色表面只给"可以交互的东西"(输入框、artifact、设置组)。
3. **一颗 spark,一处 clay。** clay 只出现在 spark 和"spark 指着的那一个东西"上(今日第一名的倍数、图上最后一根柱)。其他一切是墨黑与暖灰。
4. **[iter2] 对话就是版式。** 详情页不是"字段表",是你问 Claude 两句、它答两段:右侧浅色用户气泡(问题),下方无气泡的宋体回答。这是 Claude 最可辨认的瞬间,哪怕产品本身不是聊天。
5. **[iter3] 回答要像回答,不是字段。** Claude 的回答末尾有出处(引用芯片)和一排灰色操作图标(复制 / 分享 / 赞 / 踩 / 重答);把来源芯片挪到「为什么涨」那段回答的末尾当引用,把操作行放在最后一段回答下面。这两样比任何配色都更像 Claude。

## 2. 颜色

- 画布 `#FAF9F5` 暖象牙;表面 `#FFFFFF`;下沉面 `#F0EEE6`(用户气泡、选中芯片、图标按钮底)。
- 文字:墨 `#141413` / 次 `#5E5D59` / 三级 `#8A8880`;发丝线 `#E6E3DA`。
- Clay `#D97757`:spark + 它指向的那一个数字/那一根柱。不作按钮底、不作链接色、不作分类色。
- 主操作 = 墨黑实心;但**[iter2] 一屏只允许一个墨黑实心块**(composer 的发送钮,或登录按钮)。分段选中态不用黑底(iter1 黑色"动态"胶囊太重,一眼就是模板)。
- 不用蓝、绿、红表示涨跌。

## 3. 字体

| 角色 | 字体 | 字号/行高 | 用途 |
|---|---|---|---|
| Display | 宋体 Regular | 34/44 | 屏幕首句:日期、问一问的大问句、"我的" |
| Title | 宋体 Bold | 25/34 | 详情页产品名 |
| Voice | 宋体 Regular | 17/29 | Claude 的解读:导语、为什么涨、它是什么、列表里的一句话理由 |
| Figure | New York Regular | 56–80 | 倍数等唯一的大数字,字距 −1.5 |
| Num | New York Regular | 17–22 | 行内倍数、起止值 |
| Row title | 苹方 Semibold | 16/22 | 列表行标题 |
| Body/Meta | 苹方 Regular | 15 / 13 / 12 | 标签、单位、来源 |

宋体只用 Regular 与 Bold(Songti SC 没有 Medium/Semibold)。

**[iter3] 拆开「名字」和「一句话」。** Fixture 的标题都是「专名:中文一句话」。专名(Loquelo、희담필터、HIRKA)是数据,用苹方 Semibold;冒号后的那句是描述,用宋体。iter2 把整条标题塞进一种字体:列表里苹方粗体整行压过下面的宋体理由,层级倒挂;详情页宋体 Bold 遇到韩文回退成粗黑体,半行黑体半行宋体很难看。

**[iter3] 行距收紧。** iter2 宋体段落 lineSpacing 10–11 像双倍行距,读起来松散、像排版事故;正文 17pt 行高 27(约 1.6),大标题 34–38pt 行高 ≈ 1.25。

**[iter3] 回答用墨色,不用次灰。** 导语是 Claude 在说今天的结论,用墨 `#141413`;次灰留给辅助信息。数字统一用 New York;**[iter2] iter1 的 New York ×489 是全套最好的一笔,保留并放大。**

## 4. 组件

- **Spark**:12 道圆头辐条的星芒,clay;16–30pt。每屏一枚。
- **Composer**:白色胶囊高 56、发丝边、极淡暖影;`+` 与麦克风在下沉面圆里,墨黑圆形发送钮。**[iter3]** 浮在滚动内容上时,下方垫一块 ≥ 90pt 的画布色实底 + 40pt 渐隐,不能让正文半截字透出来(iter2 详情页底部就露了半行)。
- **Artifact 卡**:白底 r18、发丝边、无阴影。顶部一行"类型标签"(苹方 12 三级灰,如「单日安装 · 近 14 天」)。
- **[iter2] 柱状 sparkline**:数据流的标准图形改成 14 根细柱(宽 = 间距 × 0.55,r2),历史柱下沉面色 `#E6E3DA`,今天那根 clay;不画轴,只在最高柱上方写数值。
  理由:iter1 的折线在"长期平、最后一天暴涨"的数据上只剩一条贴底横线 + 一根斜杠,artifact 卡 2/3 面积是空的。柱子能让"突然"这件事一眼看懂。
  **[iter3] 柱图只在宽度 ≥ 200pt 的地方用。** iter2 列表行里 64pt 宽的小柱图缩成一串虚点 + 一根黑竖线,像渲染 bug;列表行不画图,改成右侧一列 New York 倍数(账本式右对齐),图形只留给 artifact。
- **[iter2] 用户气泡**:下沉面 `#F0EEE6`、r18、右对齐、苹方 16 墨色,最大宽 75%。
- **引用芯片**:下沉面胶囊高 22,苹方 12 次灰,左侧 5pt 圆点。
- **[iter2] 分段**:纯文字,选中 = 下沉面胶囊 + 墨色 Semibold,未选 = 三级灰 Regular,没有描边。
- **[iter2] Tab 栏**:只有图标;实底画布色 + 顶部 1pt 发丝线,上方 24pt 渐隐。iter1 只用渐隐,内容穿过图标,难看。
  **[iter3]** 选中态不换实心图标(iter2 实心报纸图标太笨重),只把颜色从三级灰换成墨色、字重从 Regular 换成 Semibold。
- **[iter3] 回答操作行**:5 个 SF Symbols(复制、分享、赞、踩、重答),15pt、三级灰,间距 22,跟在最后一段回答下方 14pt。
- **[iter3] 账本式倍数列**:列表行右侧 New York 24pt 墨色倍数,顶对齐行标题;起止值写在理由下方一行苹方 12 三级灰。
- **列表行**:无卡片;发丝线分隔;图标 40pt r10 带 0.5pt 发丝描边(白底图标在象牙纸上会"消失",iter1 详情页的 heedam 图标就是)。
- **[iter2] 设置组**:白色 r18 圆角组,内部发丝线缩进 16,行高 54。**[iter3]** 每行前加 17pt 三级灰线条图标,缩进对齐文字。
- **[iter3] 落款(colophon)**:「我的」页底部居中:24pt spark、宋体 15「什么值得做」、苹方 12 三级灰「Stringers · 1.0.1」。它代替 iter2 里那行孤零零的页脚,填掉下半屏的空。

## 5. 版式

- 左右边距 20;段间 32;行间 22。
- 每屏开头先有一句"话"(宋体 Display),再给数据。
- **[iter2] 不要通用导航条。** iter1 顶部「什么值得做 + 放大镜」像任何一个 App;改成:小 spark + 「什么值得做」苹方 13 三级灰作页眉(kicker),紧接宋体大日期。
- **[iter2] 竖向平衡:** 问一问页 iter1 头部挤在上半、中间一大片空,建议行贴底——改成大问句放在视觉中线略上,建议与 composer 成一组贴底,中间留白控制在一屏 15% 以内。

## 6. 四屏

- **榜单**:页眉 kicker → 宋体日期 + 星期 → spark 导语(宋体墨色,一句总结今天,点名第一名)→ 文字分段 → 第一名 artifact 卡(图标 + 专名 + 一句话、clay New York 大倍数、起止值、14 柱图)→ 其余按倍数降序的发丝线列表:**[iter3]** 左图标,中间「专名(苹方 Semibold)/ 一句话(宋体 15 次灰)/ 理由(宋体 15 墨,2 行)/ 起止值(苹方 12)」,右侧 New York 倍数列。
- **详情**:玻璃返回/分享圆钮 → **[iter3]** 图标 + 专名(苹方 Semibold)+ 上架时间 → 一句话作宋体 Bold 大标题(28/36)→ artifact 卡(大倍数 + 柱图)→ **对话**:用户气泡「它为什么突然涨?」→ 宋体回答 why + 引用芯片(来源)→ 用户气泡「它是做什么的?」→ 宋体回答 what → 操作行 → 底部 composer「追问这个产品…」。
- **问一问**:spark + 宋体大问句 + 苹方副句(中线略上)→ 三条建议(白色设置组样式)→ composer → tab。
- **我的**:宋体「我的」→ 登录卡(白 r18:宋体「登录」、副句、右侧墨黑圆钮)→ 设置组(带线条图标)→ 落款居于剩余空间的视觉中心。
- **[iter3] 问一问**:大问句 38pt、行高 1.25(iter2 三行间距过大,像三句互不相干的话);建议组保持白色设置组,行首加 16pt 线条图标。

## 7. 不要

- 不要渐变、彩色卡、饱和底色;不要系统蓝。
- 不要 clay 出现在 spark 与它指向的东西之外。
- 不要两个墨黑实心块同屏。
- 不要每条都包卡片;不要通用导航条。
- 不要在宋体没加载时出图。
- **[iter3]** 不要把专名和描述放进同一种字体;不要在窄于 200pt 的地方画图;不要让正文从浮层底下透出。

## 8. iter3 截图后仍未解决(留给下一轮)

- 详情页第二段回答和操作行落在首屏以下(被 composer 盖住);如果首屏必须露出「回答结束」的信号,artifact 卡可以压到 ~150pt 高。
- 问一问页 spark 上方仍有约 15% 的空;可以把大问句再下移,或让建议组上移、与问句成组。
- Tab 图标用的是 SF Symbols 线条图标,不是 Claude 自绘的那套;登录卡的人形头像占位也偏通用。
- 正式包:Songti 是模拟器 / 系统附加字体,上线要内置中文衬线(思源宋体 / Noto Serif SC),并重新校行高。
- 深色外观没有定义也没有拍图(本规范以浅色象牙为准)。
