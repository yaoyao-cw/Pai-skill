---
version: v3
name: Penguin Classics · 三段色条
description: "受 Penguin 经典平装书启发的独立设计语言（inspired by Penguin Classics，非官方）。每一屏的顶部就是一本 1935 年式三段色条封面：橙色刊头 / 白色书名带 / 等高的橙色价签带；Gill Sans 排拉丁字母，Baskerville 排所有数字，苹方排中文；唯一的曲线是出版社横椭圆铭牌。"
colors:
  primary: "#1C1A17"
  accent: "#E87722"
  light:
    paper: "#F1EADB"        # 底：旧平装书纸色（详情内页）
    band-white: "#FBF8F1"   # 面：中段白带 / 主内容底
    ink: "#1C1A17"          # 字：暖油墨黑
    secondary: "#6B6358"    # 次级：铅灰褐，≈5.6:1 on band-white
    rule: "#1C1A17"         # 色带交界与标题线，0.75pt
    hairline: "#D8CFBD"     # 条目之间 0.5pt
    orange: "#E87722"       # 企鹅橙 ≈ Pantone 158 C（小说）—— 色带
    orange-deep: "#B9561A"  # 白底上的橙字：书号、铭牌字、小标签
    genre: ["#E87722", "#1F7A4D", "#2C6E9B", "#B8336A", "#5E4B8B"]  # 动态 / App / GitHub / Chrome 插件 / 网页
typography:
  cartouche: { fontFamily: "PingFang SC", fontWeight: 600, fontSize: 17px, letterSpacing: 1.5px }
  cover-title-latin: { fontFamily: "Gill Sans Bold（iOS 预装 GillSans-Bold）", fontSize: 38px, lineHeight: 1.0 }
  cover-title-cjk: { fontFamily: "PingFang SC", fontWeight: 700, fontSize: 30–32px, lineHeight: 1.35 }
  row-title-latin: { fontFamily: "GillSans-SemiBold", fontSize: 19px }
  caps-label: { fontFamily: "GillSans-SemiBold", fontSize: 11px, letterSpacing: 2.2px, case: UPPER }
  figure: { fontFamily: "Baskerville-Bold（iOS 预装）", fontSize: 24–38px, lineHeight: 1.0 }
  figure-sub: { fontFamily: "Baskerville / Baskerville-SemiBold", fontSize: 12–24px }
  book-no: { fontFamily: "Baskerville-Italic", fontSize: 15–24px }
  body: { fontFamily: "PingFang SC", fontWeight: 400, fontSize: 15px, lineHeight: 1.55 }
  blurb: { fontFamily: "PingFang SC", fontWeight: 300, fontSize: 19px, lineHeight: 1.6 }
  label: { fontFamily: "PingFang SC", fontWeight: 600, fontSize: 12.5px, letterSpacing: 0, color: orange-deep }
rounded:
  everything: 0px
  cartouche: "横椭圆 Ellipse（唯一的曲线）"
---

# Penguin Classics · 三段色条（v3）

> 独立设计语言研究，inspired by Penguin Classics，以及 1935 年 Edward Young 的三段式封面、1946–49 年 Jan Tschichold 的《Penguin Composition Rules》。文中只写字体族与系统替代：Gill Sans、Baskerville、PingFang SC 都是 iOS 预装，**不附带任何字体文件**。界面里不画企鹅鸟标，不用官方封面插画或摄影。

## 1. 灵魂：遮掉 Logo 也认得出的是什么

1. **三段色条，上下等高。** 一条纯色带、一条白带、一条同色同高的色带。识别度的七成来自这个比例：上下两条带必须一样厚，中间白带最宽。
2. **颜色就是分类。** 橙＝小说、绿＝犯罪、蓝＝鹈鹕非虚构、樱桃红＝旅行、紫＝随笔。用户看颜色就知道是哪一类。
3. **横椭圆铭牌。** 色带正中一个白色横椭圆，里面写出版社名。整个系统只有这一种曲线。
4. **两种字体的分工。** 封面用人文无衬线（Gill Sans），内页和数字用旧式衬线（Baskerville）。在 App 里：拉丁书名和大写标签用 Gill，**所有数字都用 Baskerville**。
5. **书号。** 每本企鹅书都有编号，秩序感就来自它。榜单排名就是书号，用 Baskerville Italic 写成 *No. 1*。
6. **是纸，不是屏幕。** 纸色、油墨黑、0.75pt 线。没有阴影、毛玻璃、渐变、圆角卡片。

## 2. 转译：没有大图、只有中文和数据的 App

- **每屏顶部就是一本封面。** 刊头＝上色带（状态栏也住在里面）；书名带＝白带；价签带＝下色带。榜单页让头条直接长在刊头下面，**不另做一张带色条的卡片**（iter1 教训：卡片自带色条会让一屏出现四块橙）。
- **底部 Tab＝封底色带。** 一条橙色实带，只排文字，不放图标；选中项用白色横椭圆衬底、橙褐字，看起来就是色带上的铭牌。所以每一屏都是「橙 / 白 / 橙」。
- **倍数是价签。** `×489` 用 Baskerville Bold，放在价签带的白椭圆里，就是旧封面角上的「6d」。
- **App 图标是贴进书里的插图。** 直角，0.5pt 油墨框，紧挨在书名左边，大小约等于书名字高。
- **色带颜色跟着分段走。** 动态＝橙、App＝绿、GitHub＝蓝、Chrome 插件＝樱桃红、网页＝紫。切到别的分段，刊头、价签带、Tab 带一起换色。分段条只在选中项下画 3pt 色条，**不画五色彩虹**。

## 3. 版式

- 左右边距 20pt（藏书票、行项目 28pt）。
- 色带交界一律画 0.75pt 油墨线；条目之间 0.5pt 淡线；不用其它分隔手段。
- 封面区居中排；列表区左对齐，书号单独占左边一栏。
- 字距只给大写拉丁字母（2.2pt）和铭牌（1.5pt）。**带数字的行不加字距**：Gill 的「1」没有旗脚，拉开后会读成「I I 月」。
- 刊头下的小字统一是出版日期行「11 月 25 日 · 星期三 · 24 条」，详情页换成来源。不编英文口号。
- 空白要有身份：页面底部的空白用来放版权页（colophon），不要留成「没东西了」。

## 4. 组件

| 组件 | 规格 |
|---|---|
| Masthead 刊头 | 橙底，含状态栏；中间是白色横椭圆铭牌（苹方 17 Semibold，橙褐字），左右各一根 30pt 白细线；下面一行日期；底边 0.75pt 油墨线 |
| TitleBand 书名带 | 白底；上方一行「*No. 1* · GOOGLE PLAY」；图标和 Gill Bold 38 书名并排；中文副题 16 Medium；36pt 短线；上架时间 12.5 次级色 |
| PriceBand 价签带 | 橙底，高度 ≥100pt（与刊头等高）；白椭圆里放 Baskerville Bold 倍数；右侧放「单日安装」和 Baskerville「6 → 2,935」；顶边 0.75pt 油墨线 |
| CatalogueRow 书目行 | Baskerville Italic 书号（橙褐）｜34pt 框线图标｜Gill 书名 + 中文副题 + why 两行｜右侧 Baskerville Bold 倍数，下面一行 from → to |
| TabBand | 橙底，只有文字（苹方 15 Semibold，字距 2）；选中项是白椭圆；顶边油墨线 |
| TypeBars 活字柱 | 14 根油墨竖条像一排铅字，当天那根是橙色；下面一条油墨基线，只标首尾两个值 |
| Blurb 封底推荐语 | 橙色 Baskerville「“」悬挂在左；正文苹方 Light 19 |
| Section 小节 | 橙褐苹方 12.5 Semibold 标签，后面接一根淡线拉到右边 |
| Bookplate 藏书票 | 双线框（外 1.5 / 内 0.75，间距 4）；EX LIBRIS 大写；「此书属于」苹方 Light 24；一根签名线；登录用橙底白字椭圆 |
| ColourKey 色带说明 | 五块等宽色条 + 分段名，告诉用户「颜色＝分类」 |
| Colophon 版权页 | 居中 36pt 短线 + 一行墨色 + 一行次级色 |

## 5. 四个页面

- **boards**：刊头 → 头条书名带 → 价签带（三者合成一本封面）→ 分段 → 油墨线 → 书目行 → Tab 色带。
- **detail**：刊头的铭牌里放 *No. 5*，左边是返回，下面是来源 → 书名带 → 价签带 → 纸色内页：封底推荐语（为什么是今天）、这是什么、活字柱（近 14 日）→ 版权页。
- **ask**：刊头放「问一问」铭牌 → 白带中间是居中的大标题（苹方 Bold 32），接短线和副题 → 「目录」：罗马数字 I / II / III 用 Baskerville，右边 Baskerville 箭头 → 0.75pt 油墨框输入行，发送按钮是橙色横椭圆。
- **me**：刊头放「我的」铭牌 → 藏书票（登录）→ 点线引导的目录式行项目（数字值用 Baskerville）→ 色带说明 → 版权页。

## 6. 禁止

- 圆角卡片、正圆按钮、投影、渐变、毛玻璃、系统蓝、iOS 液态玻璃 Tab。
- 一屏里超过一个完整三段，或者橙色块多于三条（刊头、价签带、Tab 带）。
- Gill Sans 排数字；在带数字的文字上加字距。
- 依赖宋体：iOS 没有预装 Songti SC，会静默回落成苹方。
- 企鹅鸟形或任何官方 Logo、官方封面插画或摄影；商业字体文件。

## 7. 演化记录（3 轮真机闭环）

- **v1 → iter1**：提出「整屏是一本封面」，头条是一张自带上下色条的封面卡。看图发现：一屏四块橙，成了「橙色主题皮肤」；Gill 的「1」把 ×10 读成 ×I0、No. 1 读成 No. I；行内折线像断了的基线；分段下的五色短条像糖果；「ASK THE LIBRARY」是假英文；发送按钮用了正圆。
- **v2 → iter2**：刊头当头条的上色带；数字全部换 Baskerville，书号用斜体；删掉行内折线；分段只给选中项上色；Tab 去掉图标，只留文字铭牌；图表改成活字柱。看图发现：价签带只有刊头一半高，比例不对；宋体没装上，回落成苹方；带数字的标签又被拉开字距；详情页和「我的」页底部空着。
- **v3 → iter3**：价签带拉到 ≥100pt，与刊头等高；推荐语改用苹方 Light + 橙色 Baskerville 悬挂引号；所有标签 0 字距；新增版权页、色带说明、问一问的「目录」。
- **iter3 已知未解**：色带说明里的「Chrome 插件」太长，挤到了「网页」（下一版改成两行，或者缩写成「插件」）；问一问标题上方空白仍偏多，可以把大标题上移到白带的上三分之一；详情页的版权页在第一屏被 Tab 带截掉一半（页面可以滚动，但截图不好看）；14 天数据里接近 0 的那几天画成了短横，读起来像破折号，可以统一给 2pt 最小高度并降低不透明度。
