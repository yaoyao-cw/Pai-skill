---
version: v3.1
name: Fujifilm (inspired) — Film Simulation
description: "Independent design-language study inspired by Fujifilm: the app as a camera plus its roll of film. Warm print-white paper like a film box interior, a matte-black camera top plate with engraved expanded lettering, dial scales with a red index mark, frame numbers like a negative's rebate, and Fuji-box green as the one structural colour."
inspired_by: Fujifilm (X-series cameras, film packaging, instax) — study only; no logo, no official photography, no font files, no film-stock trademarks in UI
colors:
  paper: "#F4F2EC"
  paper-2: "#EAE7DF"
  ink: "#121212"
  ink-2: "#4A4A47"
  ink-3: "#8A8883"
  hairline: "#D6D2C8"
  body: "#161616"
  body-2: "#232323"
  engraving: "#F2F2EE"
  silver: "#BDBDB6"
  green: "#00995A"
  red: "#E5002D"
typography:
  masthead: { fontFamily: PingFang SC, fontSize: 28px, fontWeight: 600 }
  engraving: { fontFamily: SF Pro Expanded, fontSize: 11px, fontWeight: 600, letterSpacing: 1.2px, case: upper }
  frame-code: { fontFamily: SF Mono, fontSize: 11px, fontWeight: 600 }
  name: { fontFamily: PingFang SC / SF Pro, fontSize: 17px, fontWeight: 600 }
  body: { fontFamily: PingFang SC, fontSize: 14px, fontWeight: 400, lineHeight: 1.5 }
  figure-xl: { fontFamily: SF Pro Expanded, fontSize: 64px, fontWeight: 600 }
  figure: { fontFamily: SF Pro Expanded, fontSize: 20px, fontWeight: 600 }
rounded:
  plate: 14px
  icon: 10px
  control: 999px
spacing:
  margin: 20px
  row: 16px
---

# Fujifilm (inspired) — Film Simulation · v3.1

单位:iOS pt,参考机 iPhone 17 Pro(402 × 874)。只做浅色外观——纸是主角,黑色只以「机身顶盖」的身份出现。

## 1. 遮掉 Logo 也认得出来的东西

Fujifilm 的灵魂不在 Logo,在三种材料的叠加:

1. **机身**:哑光黑顶盖、银色金属、滚花边、刻字。快门/ISO/曝光补偿三个转盘上**宽体、等宽、白色刻上去的数字**,外加一枚**红色/白色的指示标**。它让人想拿手去拧。
2. **胶片**:胶片盒的**绿**(那种印刷油墨的鲜绿)、片基边上的**帧号**(12 · 12A · 13)、DX 条码、齿孔。一卷 24 张、36 张——「EXP」这个单位本身就是美学。
3. **成片与数据表**:instax 相纸的暖白边、胶片说明书上的特性曲线和规格表——工程师的诚实。

转译到一个没有照片、只有中文和数字的 App:**纸做底,黑顶盖做「转盘」,绿色只做结构(焦点、当前、确认),红色只出现一次(指示标)。**

## 2. 颜色

| token | hex | 用途 |
|---|---|---|
| paper | #F4F2EC | 全局底,暖白,像相纸边 |
| paper-2 | #EAE7DF | 次级面 |
| ink / ink-2 / ink-3 | #121212 / #4A4A47 / #8A8883 | 正文三级 |
| hairline | #D6D2C8 | 0.5pt 分隔 |
| body / body-2 | #161616 / #232323 | 顶盖、数据板 |
| engraving | #F2F2EE | 顶盖上的刻字 |
| silver | #BDBDB6 | 金属细节、刻度 |
| green | #00995A | 焦点框、当前项、「今天」那根柱 |
| red | #E5002D | 转盘指示标 ▲,每屏最多一处 |

禁止:渐变背景、玻璃、彩色阴影、第三种强调色。

## 3. 字

- 中文一律 PingFang SC(系统)。
- 拉丁标签 = **SF Pro Expanded,大写,字距 +1.2**:这是「刻在机身上的字」。开源替代 Archivo Expanded / Space Grotesk。
- 帧号、规格表数字 = SF Mono(开源替代 IBM Plex Mono / JetBrains Mono)。
- 大数字(×489)= SF Pro Expanded Semibold,等宽数字(monospacedDigit)。
- 不捆绑任何字体文件。

## 4. 标志性组件

1. **顶盖 Top Plate**:body 色圆角 14 的块,内部只放刻字与转盘;顶部一条 6pt 的滚花纹(1pt 竖线,间距 2pt,silver 30%)。
2. **转盘刻度 Dial Scale**:分类切换不做胶囊 tab,而是一条展开的转盘——标签在上、刻度线在下,当前项白字 + 下方红色 ▲ 指示标。
3. **帧号 Frame Code**:列表项不用 1、2、3,用 `01A`、`02A`……(SF Mono,green)。
4. **对焦框 AF Brackets**:四个 L 形角标,1.5pt green。用于「当前最重要的那一条」(榜单第一条、详情头部),表示「合焦」。
5. **直方图 Histogram**:时间序列一律画成柱状直方图,柱 ink(纸上)或 engraving(顶盖上),**最后一根(今天)用 green**。
6. **规格表 Spec Sheet**:详情页的数据用胶片说明书的表格:左标签 Expanded 小号大写,右值 Mono,行间 hairline。
7. **片边 Rebate**:页底一条细黑带,齿孔 + 小字(帧号、产品名),像底片边。
8. **快门键 Shutter**:发送键是同心圆:silver 外圈 + body 内芯。

## 5. 页面骨架(v1 原稿;以 §7–§9 的修订为准)

- **boards**:刊头「什么值得做」+ 右侧 `24 EXP`;一块顶盖装日期刻字与转盘分类;下方帧列表,第一条套对焦框。
- **detail**:返回 + 帧号;对焦框里的图标 + 品名;黑色数据板(大倍数 + 直方图);WHY / WHAT 两节;规格表;底部动作。
- **ask**:大标题三行;三条建议做成编号卡;底部输入条 + 快门键。
- **me**:顶盖做登录卡;菜单列表像机身设置菜单;页底片边。

## 6. 合规

独立研究,不使用 Fujifilm 标志、官方摄影、胶片型号名称(PROVIA 等)或任何商业字体文件。

## 7. iter1 复盘 → v2 规则(先改规范再改代码)

亲眼看 iter1 四张图的结论:**像一个「米色底 + 黑卡片」的金融模板,富士味只停在细节里。** 具体:

1. 黑色太多。顶盖 + 黑胶囊 tab bar 两块黑在同一屏,视觉重心被黑吃掉;富士最可辨认的是**胶片盒的绿**,而绿只出现在 10pt 小字里。
2. 列表直方图在平稳期被画成一串 1.5pt 的小方块,看上去像虚线/坏图。
3. 首条标题「修/图App」孤字折行;帧号 01A 独占一列,浪费 40pt 宽度又和对焦框打架。
4. 转盘每个标签下都有一模一样的五根刻度,不像转盘,像装饰花边。
5. 详情页规格表重复了数据板已经说过的 3 / 31 / 单日安装;中文进 Mono 后字距散掉(「2026 年 7 月上架」)。
6. Ask 是标准 AI 模板(大标题 + 三张白卡 + 输入框),中下部 40% 空白;Me 页下半屏空着,片边浮在半空。

v2 规则:

- **材质配额(每屏)**:最多 **一块绿色实面**(胶片盒面)+ **一块黑色实面**(机身/片边)。其余全部是纸与墨。tab bar 不再是黑胶囊,改为纸底 + 顶部 hairline + 当前项下方红色 ▲(转盘指示标的延续)——红色仍然每屏只出现一次,tab bar 的 ▲ 和转盘的 ▲ 不同屏共存时以转盘为准,tab bar 改用 ink 短横。
- **胶片盒面 Box Face**(新组件):green 实面,圆角 4(纸盒的硬边,不是 App 卡片的大圆角),白色刻字;左上是规格(`24 EXP`),右下是大字。用于 boards 刊头与 me 登录卡。
- **转盘刻度改为连续刻尺**:整条宽度每 6pt 一根细刻度(4pt 高),标签正下方是长刻度(9pt),当前项长刻度变 ink + 下方红 ▲。刻尺在纸上用 ink,不再放进黑顶盖。
- **直方图**:用 `log(1+v)` 归一,底部一条 hairline 基线;最小柱高 1pt。平稳期显示为贴着基线的低矮纹理,而不是虚线。
- **列表帧行**:帧号移到品名上方的说明行(`01A · GOOGLE PLAY` 那种片边小字),图标 48 / 圆角 11;对焦框四角离内容 10pt 且对称。
- **中文永不进 Mono**。规格表只放数据板没有的信息(来源、上架、观察区间、峰值所在日)。
- **Ask**:建议改为「模拟菜单」——无卡片,hairline 分行,左侧一枚 10×14 的色块(green / ink / silver,像胶片盒侧边色标),第一行带红色 ▶ 表示当前选择;输入条整体是一块黑顶盖(knurl + 输入 + 快门键),这就是本屏的黑色实面;本屏绿色实面 = 「3,000+」规格章。
- **Me**:登录卡 = 胶片盒面(绿);新增「本卷」帧计数器:第 No.24 期,用 24 格小帧排成一条胶片,最后一格 green;片边贴在 tab bar 正上方,作为页面收尾。

## 8. iter2 复盘 → v3 规则

iter2 成立的:**绿色胶片盒面一出现,遮掉 Logo 也认得出是富士**;详情页黑色 EVF 数据板里套绿色对焦框的 ×10 是全套最好的一个画面;纸底 tab bar 把黑色降到每屏一块,呼吸感对了。

狠批:

1. 盒面中间是一大块空绿,像普通 hero 卡;副标语「每天一卷…」是自己编的文案,不在业务数据里。
2. 列表直方图改成 log 后像条形码:柱宽随数据点数变化(Kiku 只有 6 点,柱子粗成黑块),纯 ink 太重。
3. 详情底部 CTA 被滚动截成一条绿边,看着像 bug;EVF 板顶部的滚花被圆角切掉,像撕边。
4. Ask 的空白出现在列表和输入框之间——位置不对,看着像没排完。左侧色块意义不明,红 ▶ 掉出页边距。
5. Me 的「本卷」24 格深色块像电量条;下半屏仍空,片边和本卷两个胶片元素各说各的。

v3 规则:

- **只用业务数据 + 界面标签**。不写营销副标语;不写无意义的英文装饰(删掉 `1 ACCOUNT`)。英文刻字只做标签(SOURCE / WINDOW / INPUT),不承载信息。
- **盒面 Box Face 的版式**:左侧刊头(白,Bold 30)+ 日期;右侧是一枚**大号规格数**(`24`,Expanded Bold 46)下面刻 `EXP`——像胶片盒正面的张数。底部双白线。高度收紧到内容高度,不留空绿。
- **列表直方图**:固定柱宽 3pt、间距 1.5pt,右对齐,柱色 ink-3,今天 green;log 刻度保留(让平稳期有纹理),但颜色降一级,不再抢标题。
- **滚花只属于「可以动手的物件」**:输入条/快门所在的黑板。EVF 数据板不加滚花,改为内描边 0.5pt silver 20% + 四角 EVF 小字(左上指标、右上区间、左下 −13、右下今天)。
- **详情页 CTA 钉在底部**:纸底 + 顶部 hairline 的托盘里放一块绿色盒面按钮——这一屏的绿色实面。
- **Ask 的留白是「海报留白」**:标题顶在上方,建议列表沉到输入板上方,中间的空白归属标题。建议左侧换成**胶片盒端标**:18×24、圆角 2 的色块(green / ink / silver),里面白色 Mono 序号;当前项的红 ▶ 放在页边距内侧。
- **Me 页的胶片条 Contact Strip**(新组件,取代 v2 的「本卷」和片边):整宽黑色片条,上下齿孔,中间是第 17–24 帧负片框(深灰框 + 片边帧号 17 · 17A … 24),**第 24 帧(今天)用 green 实心并写「今天」**;片边印字是 `什么值得做 · Stringers`。它贴在 tab bar 上方作为整页收尾,也是这一屏唯一的黑色实面。

## 9. iter3 复盘 → v3.1(定稿前的最后一刀)

iter3 成立的:刊头盒面「什么值得做 + 大号 24 EXP + 双白线」像一只真的胶片盒;列表固定柱宽后直方图退成安静的纹理,倍数和品名成为主角;EVF 板的内描边让它像取景器屏而不是卡片;Ask 的海报留白归属于标题,建议列表的盒端标让三个选项有了「胶卷型号」的物件感;Me 页的负片条第一次把「每天一卷」讲成了一个画面。

狠批:

1. Me 页中段仍有约 1/4 屏空白;8 帧负片框是近正方形,不像 35mm 的 3:2 横幅。
2. 白底 App 图标(heedam、Loquelo)在暖白纸上没有边界,像漏了图。

v3.1 规则:

- **负片框必须 3:2 横幅**。Me 页胶片条只放最近 4 帧(第 21–24 帧),每帧约 80×53,帧号印在框上方片边,第 24 帧 green 实心写「今天」。宁可少几帧,也不要把帧压成方块。
- **Me 的纵向节奏**:标题 → 盒面(登录)→ 设置列表 → 弹性空白 → 胶片条;弹性空白不超过 1/6 屏,多出来的分给盒面与列表的行高(行高 54)。
- **App 图标一律 0.5pt hairline 描边**(ink 12%),防止白底图标溶进纸里。
- 重拍后 Me 页的弹性空白约占 1/6 屏,正好卡在上限。下一步如果还要收:把胶片条加到 5 帧,或在设置列表下面加一行「本卷 No.24 · 11 月 25 日」小字。不要为了填满去编内容。

## 10. 速记(给下一个用这份规范的人)

- 纸是底,黑是机身(每屏最多一块),绿是胶片盒(每屏最多一块),红是指示标(每屏最多一处)。
- 四个签名动作:**盒面刊头 / 转盘刻尺 + 红 ▲ / 绿色对焦框 / 负片帧号**。每屏挑两三个当主角,画面就是富士的。四个同屏时(榜单首页),帧号只能做 10pt 小字,对焦框只套第一条,否则就成了 cosplay。
- 数字用 SF Pro Expanded(刻字感),中文永远 PingFang,不进 Mono。
- 不编文案,不用照片,不用胶片型号名,不放 Logo。
