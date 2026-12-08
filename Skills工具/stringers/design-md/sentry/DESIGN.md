# Sentry v2 — 设计语言(rev 3)

> 独立设计语言研究,inspired by Sentry。不含任何商业字体文件、Logo、官方吉祥物插画或摄影;只写字体族与系统/开源替代。
> 界面里不出现 Sentry 字样与其标志。

## 0. 灵魂(一句话)

**深紫夜里的一张值班台:每个异动都是一条带编号的 Issue,每根柱子都是一次真实发生的事件,手能按下去的东西都有一块厚厚的底。**

遮掉 Logo 认出 Sentry 靠三件事,缺一不可:
1. **深紫而不是黑**——夜间画布带紫调,连中性灰都偏紫(Scraps 的透明中性色是 `#E7DBFF` 加透明度,不是白)。
2. **Issue 流**——左侧等级色条 + 粗标题 + 灰色等宽「出处」行 + 右侧 14 天事件小柱图 + 计数。这是全世界开发者每天盯的那张表。
3. **Chonky 按钮**——2025 起的产品 UI 里,按钮/徽章/勾选框都有一块实心的深色底边(`chonk`),像机械键帽。

## 1. 观察到的品牌事实(转译依据)

- 设计系统 Scraps(开源仓库 `static/packages/scraps/src/theme/`):
  - 字体栈 `sans: Rubik`,`mono: 'Roboto Mono'`。
  - 深色主题:背景 `#2D2B30 / #232125 / #1A191C`(紫调中性);accent `#7553FF`(blurple),promotion `#FF45A8`,danger `#FF002B`,warning `#FFCE00`,success `#00F261`;
    accent 文本 `#ABA8F8`,promotion 文本 `#EA95B9`;语义色 good `#5ECE73` / meh `#FFCE00` / bad `#FF002B`。
  - chonky:`embossed.accent = #7553FF 底 + #120539 chonk`;`embossed.neutral = #2D2B30 底 + #131215 chonk`;`debossed` = 内凹输入面。
- 官网:深紫底、大号粗体标语、自嘲口吻(「Code breaks, fix it faster」),复古电脑感插画(我们不用插画)。
- 产品:Issues 列表(等级色条、短 ID 如 `PROJ-1A`、事件/用户计数、小柱图)、Issue 详情(异常标题等宽、事件柱图、Tags 分布、Breadcrumbs 时间线、Stack Trace)、Crons/Uptime 的一排 check-in 小格。

## 2. 色彩

| token | hex | 用途 |
|---|---|---|
| canvas | `#1D1430` | 全局底:深紫夜(rev2 从 `#181225` 提饱和——iter1 截图里它读成藏青黑,「紫」没了) |
| surface | `#271C3D` | 面板 |
| raised | `#33284D` | chonky 中性按钮面 |
| deboss | `#140D22` | 内凹:输入框、搜索栏、异常块、分段控件槽 |
| hairline | `#E7DBFF` 10% | 分隔线 / 描边 |
| ink | `#FFFFFF` | 标题、数字 |
| ink-2 | `#B4ADC2` | 正文次级 |
| ink-3 | `#7E7590` | 等宽元信息、坐标 |
| **blurple** | `#7553FF` | 品牌主色:主按钮、选中态、柱图主色 |
| blurple-text | `#ABA8F8` | 深底上的 blurple 文字 |
| chonk | `#120539` | 主按钮厚底 |
| 等级色 | red `#FF002B` / pink `#FF45A8` / yellow `#FFCE00` / blurple | 只由倍数触发(见 §5) |
| green | `#00F261` 点 / `#5ECE73` 面 | 只给「健康」:在线点用 vibrant;**成片的格子用 semantic.good `#5ECE73`**(rev2:24 格霓虹绿成片刺眼) |

规则:等级色只由数据触发;blurple 是唯一的品牌动作色;不用渐变按钮、不用投影,深度一律来自 chonk 实心底。
- rev2 · 唯一允许的「光」:屏幕顶部一块 blurple 径向微光(≤16% → 0,半径约 1.2 屏宽),转译官网的紫色夜空;只在顶部,不进卡片。
- rev2 · 柱图不再按等级堆叠上色:iter1 里 Kiku(黄)一家占满最后一根柱,整张图读成「黄色」,误导。合计图只用 blurple 单色,等级色留给每一行自己。

## 3. 字体

- 拉丁与数字:Rubik → iOS 无内置,**用 SF Pro Rounded(`.rounded`)替代**——两者都是微圆角几何无衬线;开源可打包 Rubik(OFL)。
- 等宽:Roboto Mono → SF Mono(`.monospaced`);开源替代 Roboto Mono / JetBrains Mono。短 ID、时间、计数、键名全部等宽。
- 中文:PingFang SC;标题 Semibold/Bold,正文 Regular 15/22。
- **rev2 · 等宽只给 ASCII**:SF Mono 没有中文,中文落回苹方后按等宽格子排,iter1 的「11 月 25 日」「14 天」「Spike · 单日安装」字间全被撑开。
  规则:等宽文本里**不许出现一个汉字**——短 ID、时间 `11-25`、计数、`key:value` token 用等宽;中文标签一律苹方,拼在等宽旁边用 HStack。
- **rev2 · Rubik 的角色要真的出现**:所有拉丁名(Loquelo、Google Play)和大数字都是圆角几何体。
- **rev3 · 但不许用根视图 `.fontDesign(.rounded)`**:iter2 实测它会覆盖子视图里 `design: .monospaced`,GPLAY-5、11-25 全变成比例圆体,
  Sentry 最有辨识度的等宽 ID 一夜消失。做法:每处显式 `sans()`(= `.system(design: .rounded)`)与 `mono()`,两条字体通道互不污染。

## 4. 版式

- 左右 20pt;面板圆角 12;chonky 圆角 10,厚底 3pt。
- 列表不是卡片堆叠:Issue 流是一张连续的表,行之间 hairline。
- 等宽元信息行在每个标题下方,永远灰色、永远比标题小 3–4pt。
- rev2 · 首屏密度:boards 首屏必须看到 ≥5 行 Issue(iter1 只露 3 行,图表吃掉半屏)。合计图高 ≤64pt。
- rev2 · 一切留白必须是「一块」:ask / me 的下半屏不许出现无内容的大空洞,页脚贴底。

## 5. 标志性组件

1. **IssueRow**:左 3pt 等级色条 · 图标 32 · 名称(粗)+ 说明(灰)+ 等宽元信息(`GPLAY-3 · 7 月上架`)· 右侧 14 天小柱图 + 等宽计数。
2. **等级映射**:倍数 ≥100 → 爆发 red;≥20 → 急升 pink;≥8 → 上升 yellow;其余 → 回温 blurple。
3. **EventBars**:事件柱图,柱宽一致、间隙 2pt,最后一根(今天)高亮。
   rev2:大图保留线性刻度 + Sentry 式**虚线水平网格与左侧等宽刻度值**(0 / 中值 / 峰值),再加一条**起点虚线**(= from 值);
   行内迷你图 iter1 在线性刻度下六条一模一样(点线 + 一堵墙),零信息 → 迷你图与合计图改用 **√ 刻度**,并在列头注明「√」;迷你图宽 64、底部一条 hairline 基线,柱最小 1pt。
   rev3:起点线不用黄色(iter2 黄虚线横穿柱子、标签撞柱,读成脏);改成 ink-2 细虚线**画在柱子后面**,标签「起点 3」贴图表右端、线的上方,背景透明。
   图表头右侧放 Sentry 侧栏式三连数:`今日 31 · 峰值 31 · 起点 3`(等宽数字 + 苹方标签)。
4. **ExceptionBlock**:内凹深面 + 首行异常类型(等宽 `Spike` + 苹方「单日安装」)+ 巨大圆角数字 `3 → 31` + 倍数徽章 + 一行 what。
   rev2:why 只在面包屑出现一次(iter1 重复了两遍)。
7.1 rev3 · 面包屑时间列一律完整等宽日期(`2026-07` / `11-22` / `11-25`),宽 56;iter2 的「07」无上下文。
5. **Chonky**:主按钮 blurple + chonk 厚底;中性按钮 raised + 深底。
   rev2:分段 tab 改成 **chonky 分段控件**(内凹槽 + 选中项凸起带厚底),这是 Scraps 的 SegmentedControl,比下划线 tab 更像 Sentry。
6. **SearchTokens**:内凹搜索栏里放 `键:值` token,键灰值 blurple。
7. **Breadcrumbs**:时间线,等宽时间戳 + 类型小方块 + 一句话。
8. **CheckinStrip**:一排绿色小格,表示连续在线/更新的天数。rev2:格高 18、`#5ECE73`、圆角 2,最后一格(今天)用 blurple 带厚底——今天还在跑。

## 6. 四个页面

- **boards** = Issues 页:标题「今日异动」+ 分段 tab(带计数徽章)+ 搜索 token + 合计事件柱图(按产品堆叠、按等级上色)+ Issue 流。
- **detail** = Issue 详情:面包屑导航 + 等级/短 ID + 名称 + ExceptionBlock + 14 天柱图 + 面包屑(上架 → 触发 → 今天)+ 关键数据 + 上下文;底部 chonky 主按钮「问 AI」。
- **ask** = AI 调查台:大标题 + 已索引状态 + 三条建议(chonky 中性卡)+ 上下文条 + 内凹输入框 + chonky 发送钮。
  rev2:中段空洞用真实数据填——「从今日异动问起」:倍数最高的 3 条做成小号 Issue 行(等级条 + 图标 + 名 + 倍数),紧贴输入框上方组成发问簇。
  rev3:iter2 仍有约 180pt 空洞 → 大标题升到 40pt、行距收紧;小号 Issue 行加 14 天 √ 迷你柱(把说明文字换成数据),让发问簇本身就是一块「仪表」。
- **me** = Settings:账号卡(登录 chonky)+ CheckinStrip(第 24 天)+ 设置列表 + 页脚。rev2:页脚贴底;CheckinStrip 降饱和。
  rev3:iter2 下半屏仍空 → 在 CheckinStrip 下加「今日快照」三连数(转译 Sentry 项目卡的健康数字):异动 6 · 最高 ×489 · 合计 11,407,
  数字圆体大号、标签苹方小号、中间竖 hairline;它与 CheckinStrip 合成一张「监控卡」,让「我的」也是值班台的一部分。
- **boards** rev2:顶部合并为一行(字形 + 今日异动 + 计数徽章 | 日期);合计面板 = 左大数 `11,407` + 「较昨日 ×23」 + 右侧 64pt √ 柱图。

## 7. 禁止

- 不画 Sentry 标志、不出现品牌名、不用官方插画角色。
- 不用投影、毛玻璃、渐变按钮、emoji。
- 等级色不做装饰。

## 8. 版本记录

- rev1:深紫画布 + Issue 流 + Chonky 三件套;Scraps 色值;Rubik→SF Rounded、Roboto Mono→SF Mono。
- rev2(看 iter1 截图后):画布提紫 + 顶部微光;等宽不碰中文;根视图 rounded;合计图单色 √ 刻度、高 ≤64;迷你图 √ 刻度;
  Sentry 式图表网格 + 起点虚线;chonky 分段控件;why 去重;ask 用今日异动填空洞;check-in 降饱和、今天用 blurple。
- rev3(看 iter2 截图后):去掉根 fontDesign,恢复等宽通道;起点线改灰、置后、标签不撞柱;图表头三连数;面包屑完整日期;
  ask 标题 40 + 迷你柱发问簇;me 加「今日快照」监控卡。

## 9. iter3 验收与留给下一版的话

- 成立:深紫夜 + 顶部微光一眼是 Sentry 的夜,不是通用深色;等宽短 ID(带斜杠零)+ 等级色条 + √ 迷你柱 + 倍数徽章,构成可认的 Issue 流;
  chonky 厚底出现在分段控件、返回/跟踪、建议卡、发送钮、登录、今天那一格——「能按的都有底」成为全 App 的触感签名;
  详情页「Spike 单日安装 / 3 → 31 ×10」异常块是最值得截图的一屏;我的页的监控卡把「第 24 天」与今日快照合成值班台。
- iter3 中途补丁:问一问发问簇里「SprayClarity」被迷你柱挤成「SprayClari…」→ 名称列 `fixedSize + layoutPriority(1)`,迷你柱 70→58。
  规则:**名字永远不截断,数据列让步**。
- 未解:等级色里 pink 与 red 在小尺寸色条上区分度一般;若出现更多「急升」,可给 fatal 加实心方块图标而不只靠色相。
  Loquelo 这类「13 天平躺 + 1 天爆」在 √ 刻度下仍是一堵墙——这是数据本身,不美化。
- 生产建议:打包开源 Rubik(OFL)与 Roboto Mono 替换 SF Rounded / SF Mono 可再近一步;禁止使用任何 Sentry 标志与吉祥物插画。
