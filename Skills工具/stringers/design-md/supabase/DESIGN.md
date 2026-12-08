# Supabase-inspired · 移动端设计规范 v3

> 独立设计语言研究,inspired by Supabase。不使用 Supabase 的闪电 Logo、商标字体文件或官方插画/摄影;只借它的「气质」:深炭黑控制台、一抹翡翠绿、表格与日志、等宽小标、发丝线。

## 0. 灵魂(一句话)

**深夜的控制台里,只有「正在跑」的东西才发绿光。** —— 一切都是表、行、字段与查询;绿色不是装饰,是「活着 / 在涨 / 可执行」的状态信号。

遮掉 Logo 也能认出 Supabase 的,不是绿色本身(绿色满大街),而是这几件事同时出现:
1. **近黑的中性灰阶**(不是蓝黑、不是暖黑)+ 一层一层只差 2–4% 亮度的面,靠 1px 发丝线而非阴影分层。
2. **翡翠绿 #3ECF8E 极度节制**:状态点、关键数字、可执行按钮;大面积绿只出现在「深绿底 + 亮绿描边」的主按钮里。
3. **等宽小字当界面骨架**:列名、类型、ID、快捷键、面包屑分隔符都用 mono;正文与标题用干净的无衬线、偏轻的字重。
4. **控制台语法**:面包屑(组织 / 项目 / 分支徽章)、Tab 下划线、表头带类型的表格、行检查器(key-value)、代码/查询块、`⌘K` 键帽、状态灯。
5. **双色大标题**:一行白、一行绿(官网首屏「Build in a weekend / Scale to millions」的结构),字重 Regular/Medium,不用 Bold 砸人。

## 1. 色彩

| Token | Hex | 用途 |
|---|---|---|
| `bg` | `#121212` | 全屏底 |
| `bgAlt` | `#0F0F0F` | 更深一档:代码块、输入框内部 |
| `surface` | `#171717` | 卡、表格、分组列表 |
| `surface2` | `#1F1F1F` | 表头、悬停/选中行、键帽 |
| `border` | `#2E2E2E` | 默认 1px 发丝线 |
| `borderStrong` | `#3E3E3E` | 输入框、次按钮描边 |
| `fg` | `#EDEDED` | 主文字 |
| `fgLight` | `#A0A0A0` | 次文字 |
| `fgMuted` | `#6B6B6B` | 三级:mono 列名、时间、分隔符 |
| `brand` | `#3ECF8E` | 翡翠绿:状态、关键数字、图表 |
| `brandDeep` | `#006239` | 主按钮填充(配 `brand` 50% 描边) |
| `brandWash` | `#3ECF8E` @ 8–12% | 徽章底、选中态 |

规则:一屏绿色总面积 ≤ 5%(主按钮除外);不使用任何第二强调色;红/黄只在真正的错误/警告时出现(本 App 没有)。

**绿色预算(v2 新增,iter1 教训:绿色到处都是就等于没有)**:每屏只允许「一类」东西是绿的——
- boards:只有倍数列是绿的(它就是这张表的 primary key)。迷你折线改 `fgMuted`,只有末端一个绿点;DAY 徽章、序号改中性灰。
- detail:只有今天那根柱子 + 倍数徽章 + 主按钮。
- ask:只有标题最后一行 + 发送键。编号改 `fgMuted`。
- me:只有主按钮。
- 状态点 StatusDot 不算预算(6pt),但一屏最多一个。

## 2. 字体

- 中文与正文:系统 SF Pro / PingFang SC。标题 Regular–Medium,字号大、行距紧(lineSpacing 2–4),**禁止 Heavy/Black**。
- 长段中文正文用 `fgLight`(v2:iter1 用 `fg` 白正文显得发糊、和标题抢);只有标题、名字、关键数字用 `fg`。
- 等宽:SF Mono(`.monospaced`),用于 eyebrow、列名、类型、数字、ID、键帽。大写英文 + 0.5–1pt 字距。
- 品牌原字体是商业 Circular 类几何无衬线;开源替代:Inter / Manrope / Geist;等宽替代:Source Code Pro / JetBrains Mono / Geist Mono。只写名字,不附文件。
- 字号阶:34 / 24 / 17 / 15 / 13 / 11(mono 11 是最常用的标签字号)。

## 3. 形状与材质

- 圆角:卡片 8,按钮 6,徽章 4,图标 10(App 图标 40–64pt 外加 1px `border` 描边)。
- 分层只靠「亮度差 + 1px 发丝线」;**零投影、零毛玻璃、零渐变填充**。
- 唯一允许的氛围:极淡的点阵(dot grid,`fg` 4–6%)和关键区域下方的绿色径向辉光(`brand` ≤ 10%),每屏最多一处。

## 4. 标志性组件

1. **TopBar 面包屑**:`[方形应用标] 什么值得做 / 榜单 [DAY 24 徽章]`,分隔符 `/` 用 `fgMuted`。
2. **StatusDot**:6pt 绿点 + 外圈 3pt 绿 20% 光晕,用在「正在涨 / 已同步」。
3. **Tabs**:文字 Tab,选中项 `fg` + 底部 1.5pt `fg` 下划线(不是绿色),底边一条整宽 `border`。
4. **DataTable**:表头 `surface2`,列名 mono 11 `fgMuted` 大写 + 类型小字(`text` / `int8`);行与行之间 1px 分隔;右列数字 mono 右对齐。
5. **RowInspector**:key(mono `fgMuted`)/ value(正文)两列 key-value,用在详情页。
6. **QueryBlock**:`bgAlt` 底 + 描边,mono 12,关键字 `brand`,字符串 `fgLight`——把当前筛选写成一句可读的查询。
7. **PrimaryButton**:`brandDeep` 填充 + `brand` 50% 描边 + 白字;**SecondaryButton**:`surface2` 填充 + `borderStrong` 描边。
8. **Kbd 键帽**:`surface2` + `border`,mono 11,如 `⌘K`、`↵`。
9. **BarChart**:使用量柱状图式:细柱、`border` 虚线网格、mono 刻度;历史柱 `fgMuted`/`surface2` 灰,只有「今天」一根是 `brand`(v2)。
10. **StatStrip**(v2,来自项目概览页的指标卡):一条描边容器横分 3 格,每格 mono eyebrow + 大号 mono 数字 + 一行小注;只放 Fixture 能直接算出的数(条数、最高倍数、最大单日量)。
11. **Callout**(v2,来自文档的 admonition):`surface` 底 + 描边 + 左侧 16pt 图标格,用于「为什么涨」这类结论句。
12. **AuthForm**(v2,来自登录页):标题 + 副标 → 输入框(`bgAlt` + `borderStrong`,mono placeholder)→ 主按钮 → 分隔线 + 次级链接。把「手机号 + 验证码」真的画成两个字段。
13. **SidebarTab**(v2):底部 Tab 的选中态是 `surface2` 圆角 6 的底块 + `border` 描边(控制台侧栏选中行),不是变色图标。
14. **Composer**(v2):AI 面板的输入框 + 上方紧贴的建议 chips/行;空白交给点阵和辉光,不交给虚空。
15. **QueryResult**(v3,取代 boards 上分开的 QueryBlock + DataTable):SQL 编辑器的「上查询、下结果」是一个物体——同一个描边容器,上半 `bgAlt` 代码区(行号 + 右上 `N rows`),一条发丝线,下面是表头与结果行。iter2 三个描边盒子摞在一起是「盒子汤」,合并后层级立刻清楚。
16. **ActiveCell**(v3,表格编辑器的选中单元格):结果第一行的倍数单元格套一圈 1px `brand` 描边、圆角 4——这是全屏唯一的「焦点」,比放大字号更像控制台。
17. **ContextCard**(v3,AI 面板的「它能看见什么」):描边容器,mono 键 + 值:`products 3000+ 已研究`、`feed N rows`(v3 定稿去掉日期:日期已在 boards 标题里,这一行放不下「键 + 值 + 日期 + 6 枚图标」,硬塞会把整列撑出屏幕边距) + 今日 App 图标一排(18pt、圆角 5、间距 3、各带 1px `border`,**不重叠**;键列宽 56,值 mono 14;行内文字一律单行不换行——第二次重拍时「6 rows / 11 月 25 日」被挤成两行,控制台的一行数据绝不能折行;iter3 初拍试过 -8pt 和 -6pt 叠放,白底图标都糊成一条,读不出是 6 个——控制台里的头像叠放只适用于圆形人像,不适用于方形 App 图标)。用真实上下文填满中段,而不是靠点阵硬撑。
18. **ConnectCard**(v3,控制台的 Connect 卡):把「接进我的 agent / 安装 skill」从设置列表里提出来:左 32pt 终端图标格 + 标题 + mono 副标 + 右侧次按钮。设置列表只留剩下的行。

## 5. 四个页面

- **boards 榜单**:面包屑 TopBar(DAY 徽章中性)→ 双色标题(日期白 / 「N 个产品在涨」绿,30pt)→ Tabs → **QueryResult**(查询 + 结果一体,首行倍数 ActiveCell)。v3 删掉 StatStrip:rows 已写在标题里、×489 已在首行,同屏重复的数字是噪音。**QueryBlock 必须为真**:写了 `order by 涨幅 desc`,表就真的按倍数降序排(iter1 写 desc 却升序,是程序员一眼就会嘲笑的破绽)。
- **detail**:面包屑 → 图标 + 名字 + 来源徽章 + 上架徽章(不编造 RISING 之类的标签)→ 副名 → 指标卡(`from → to` 左,倍数 mono 26 绿色右对齐同基线——v3 取代 iter2 那枚太小的徽章;灰柱 + 绿今日)→ Callout「为什么涨」→ 「这是什么」段落(`fgLight`)→ RowInspector(id 行右侧带复制图标)→ 底部按钮。主按钮文案不用 ASCII 冒号。
- **ask 问一问**:AI Assistant 面板:eyebrow → 双色三行标题 → 副标 → **ContextCard**(v3:iter2 中段 250pt 只有几乎看不见的点阵,仍是虚空)→ 建议行 → Composer;点阵只铺在标题区,底部辉光保留。
- **me 我的**:AuthForm 式登录页(「登录」大标题 + 手机号/验证码两个字段 + 主按钮)→ **ConnectCard**(接进我的 agent)→ SETTINGS 列表(对话记录 / 关于)→ mono 页脚。不再出现「还没登录 / 未登录」这种重复;placeholder 不写假手机号。

## 6. 禁忌

- 不画 Supabase 闪电 Logo,不写「Supabase」字样在界面中。
- 不用霓虹绿发光文字、不用绿色大色块背景、不用渐变按钮。
- 不用 iOS 默认 List 灰底分组样式;不用系统蓝。
- 不编造数据:所有数字来自 Fixture(计数、最大值等派生可以)。
- 不留虚空:任何一块 > 80pt 的竖向空白必须由结构(Composer、表单)或极淡氛围(点阵/辉光)承担。(v2)
- 控制台语法要「为真」:查询、类型、键名必须和画面里的数据对得上。(v2)
- 同屏不重复同一个数字;一屏可见的独立描边容器 ≤ 3 个,彼此相关的(查询与结果)必须合并。(v3)

## 7. 演化记录

- v1:定调——中性近黑、发丝线、mono 骨架、双色标题、QueryBlock/DataTable/RowInspector。
- v2(看 iter1 后):绿色预算(每屏一类绿);QueryBlock 必须为真(表按倍数降序);新增 StatStrip / Callout / AuthForm / SidebarTab / Composer;长正文降为 `fgLight`;禁止虚空与编造标签。
- v3(看 iter2 后):QueryResult 合并查询与结果、ActiveCell 绿圈做唯一焦点、删 StatStrip(同屏重复);ContextCard 用真实上下文填 ask 中段;ConnectCard 把「接进我的 agent」升格;detail 倍数改大号绿字、id 加复制图标;新增「盒子 ≤ 3、数字不重复」两条禁忌。
- v3 定稿(iter3 三次重拍):ContextCard 图标从叠放改成不重叠的一排、行内文字禁止折行、去掉放不下的日期——每次都是先改本文件再改代码重拍。

## 8. 遗留与下一步(iter3 之后)

- me:设置列表与页脚之间仍有约 120pt 空白;下一步可以把页脚做成控制台底部状态栏(版本 + 日期,mono,上发丝线)贴住 Tab 栏。
- boards:结果表只显示到第 5 行,HIRKA 被 Tab 栏切掉一半——可以在表底加 `showing 6 of 6 rows` 的分页脚,让被切的那一行有收口。
- ask:标题区点阵在 TopBar 下方就开始,和面包屑略打架;可以让点阵从 eyebrow 往下 8pt 才开始。
- 品牌应用标「值」在四页都是绿色方块,和「每屏一类绿」略冲突;可考虑改成 `surface2` 底 + 绿色字。
