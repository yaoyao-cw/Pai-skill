<div align="center">

[🇺🇸 EN](../../README.md) · **🇨🇳 简中** · [🇯🇵 日本語](README.ja.md) · [🇰🇷 한국어](README.ko.md) · [🇫🇷 FR](README.fr.md) · [🇧🇷 PT-BR](README.pt-BR.md) · [🇹🇷 TR](README.tr.md) · [🇮🇩 ID](README.id.md) · [🇪🇸 ES](README.es.md)

# Explainer Video

**用纯代码 1:1 复刻 100+ 爆款 YouTube 3D 与动画频道画风（$0 生图账单）。**

<p align="center">
  <a href="https://github.com/doorlessai/explainer-video/stargazers"><img src="https://img.shields.io/github/stars/doorlessai/explainer-video?style=flat-square&logo=github&color=18181b" alt="GitHub Stars" /></a>
  <a href="#styles"><img src="https://img.shields.io/badge/YouTube_Styles-100%2B-ef4444?style=flat-square&logo=youtube&logoColor=white" alt="100+ YouTube Styles" /></a>
  <a href="../../LICENSE"><img src="https://img.shields.io/badge/License-MIT-16a34a?style=flat-square" alt="MIT License" /></a>
</p>

💬 **发一句话选题** → 🎨 **套用 100+ 油管爆款画风** → 🎬 **本地直出 1080p 成片（含配音 · 字幕 · 音效）**

<br/>

涵盖 Vox、Kurzgesagt、Fern、3Blue1Brown、LEMMiNO、Branch Education 等频道画风。共 **132 款确定性模板**，含 **32 款开发者 3D 产品发布、命令行演示与 Shorts 模板**。基于 `Three.js`、`WebGL` 和 `Canvas`，可用 **Claude Code**、**Codex**、**Google Antigravity** 或 **Cursor** 在本地导出 1080p 视频。

[快速上手](#quick-start) · [X 教程](https://x.com/AveryRunsAI/status/2129862667384897708) · [132 款风格](#styles) · [常见问题](#faq) · [社区](#community)

[**▶ 开启声音看完整宣传片 & 在线试玩 100+ 款画风 ↗**](https://doorlessai.github.io/explainer-video/?lang=zh-CN)

<br/>

<a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN">
  <img src="https://doorlessai.github.io/explainer-video/readme/trailer-hero.webp" width="100%" alt="Explainer Video — Official Launch Trailer" />
</a>

</div>

---

## 为什么用它？

| 方案 | 画面与文字精准度 | 单条成本 | 上手门槛与画风库 |
| :--- | :--- | :--- | :--- |
| **AI 视频大模型**（Sora / 可灵 / Runway） | 文字、数字与图表经常乱码变形 | $5 – $30 / 条（反复抽卡） | 风格不可控，改一个字要重新生成 |
| **从零手写代码**（Remotion / Manim） | 文字锐利精准 | $0 | 需自己写几百行场景与镜头代码 |
| **Explainer Video（本仓库）** | **1080p 纯代码矢量/3D，文字零乱码 + 自动防遮挡质检** | **$0 API 账单** | **1 句提示词直接套用 100+ 成熟油管频道画风** |

---

## 热门 YouTube 画风实机展示

百万至千万级订阅频道的标志性 3D 与动画视觉，全部由纯代码实时渲染，零乱码、零抽卡。点击任意动图即可在线预览并复制提示词：

<table width="100%">
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/desktop-stickman-studio.webp" width="100%" alt="桌面交互火柴人动画" /></a><br/>
      <a href="../../styles/desktop-stickman-studio/STYLE.md"><b>桌面交互火柴人动画</b></a><br/>
      <sub>火柴人从工具栏拽下选框，反手框住了追着它跑的光标。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@alanbecker">@alanbecker</a>（30M 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/kurzgesagt-cosmos.webp" width="100%" alt="高饱和扁平矢量科普" /></a><br/>
      <a href="../../styles/kurzgesagt-cosmos/STYLE.md"><b>高饱和扁平矢量科普</b></a><br/>
      <sub>一场海上探险，追着一束白光穿过晶体，看它如何分成满天彩虹。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@kurzgesagt">@kurzgesagt</a>（25.9M 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/teded-editorial-cutout.webp" width="100%" alt="绘本插画与纸艺动画" /></a><br/>
      <a href="../../styles/teded-editorial-cutout/STYLE.md"><b>绘本插画与纸艺动画</b></a><br/>
      <sub>一阵风把蒲公英的白绒毛撑成了小旅客的降落伞。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@TEDEd">@TEDEd</a>（21M 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/vox-halftone.webp" width="100%" alt="新闻地形图与荧光批注" /></a><br/>
      <a href="../../styles/vox-halftone/STYLE.md"><b>新闻地形图与荧光批注</b></a><br/>
      <sub>从卫星地形图推近温哥华海岸，拆解细高塔楼如何与街道衔接。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@Vox">@Vox</a>（12.7M 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/llm-transformer-3d.webp" width="100%" alt="三维矩阵与数学可视化" /></a><br/>
      <a href="../../styles/llm-transformer-3d/STYLE.md"><b>三维矩阵与数学可视化</b></a><br/>
      <sub>跟随四个词元穿过层层矩阵，看上下文如何影响下一个词的预测。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@3blue1brown">@3blue1brown</a>（8.83M 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/geopolitics-chokepoint.webp" width="100%" alt="三维地缘地图与航道" /></a><br/>
      <a href="../../styles/geopolitics-chokepoint/STYLE.md"><b>三维地缘地图与航道</b></a><br/>
      <sub>从纸质地球仪俯冲至油轮航道，量出海峡最窄处，追踪石油东运路线。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@johnnyharris">@johnnyharris</a>（6.4M 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/lemmino-noir-dossier.webp" width="100%" alt="极简暗黑悬案档案" /></a><br/>
      <a href="../../styles/lemmino-noir-dossier/STYLE.md"><b>极简暗黑悬案档案</b></a><br/>
      <sub>从一幅黑白版画走进红色楼梯平台，追溯两次目击之间的七十五分钟。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@LEMMiNO">@LEMMiNO</a>（5.8M 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/fern-3d-crime-room.webp" width="100%" alt="三维案件空间还原" /></a><br/>
      <a href="../../styles/fern-3d-crime-room/STYLE.md"><b>三维案件空间还原</b></a><br/>
      <sub>钢门开启，镜头跟随人影走过金库走廊。七秒后，俯视蓝图显出完整路径。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@fern-tv">@fern-tv</a>（5.77M 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/machine-cutaway-3d.webp" width="100%" alt="三维机械剖视拆解" /></a><br/>
      <a href="../../styles/machine-cutaway-3d/STYLE.md"><b>三维机械剖视拆解</b></a><br/>
      <sub>从整机追到运动部件，剖开外壳看清原理，再回到现场看它如何做功。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@JaredOwen">@JaredOwen</a>（4.45M 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/3d-globe-network.webp" width="100%" alt="三维全球网络与光缆" /></a><br/>
      <a href="../../styles/3d-globe-network/STYLE.md"><b>三维全球网络与光缆</b></a><br/>
      <sub>跟随信号跨越大西洋，剖开铠装海缆，再升至近地轨道。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@neoexplains">@neoexplains</a>（3.05M 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/branch-hardware-3d.webp" width="100%" alt="三维芯片与硬件剖视" /></a><br/>
      <a href="../../styles/branch-hardware-3d/STYLE.md"><b>三维芯片与硬件剖视</b></a><br/>
      <sub>从主板供电区推向芯片内部，看晶体管的导电沟道如何形成。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@BranchEducation">@BranchEducation</a>（2.78M 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/wealth-scale-skyscraper.webp" width="100%" alt="三维城市尺度对比" /></a><br/>
      <a href="../../styles/wealth-scale-skyscraper/STYLE.md"><b>三维城市尺度对比</b></a><br/>
      <sub>从一块代表百万美元的金色立方体出发，看一千块如何叠成高楼。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@MetaBallStudios">@MetaBallStudios</a>（1.98M 订阅）</sub>
    </td>
  </tr>
</table>

---

<!-- project-sponsor:start -->
<a id="project-sponsor"></a>

#### 项目赞助 · [支持本项目 ↗](https://telegram.me/CrazyKaomei)

<table>
<tr>
<td width="140" align="center" valign="middle"><a id="sponsor-renoise"></a><a href="https://renoise.ai/?utm_medium=github&amp;utm_source=explainer-video-chen-202612"><img src="https://doorlessai.github.io/explainer-video/readme/sponsors/renoise.png" alt="Renoise" width="64"><br><strong>Renoise</strong></a></td>
<td><p>想要真人实拍感画面、数字人口播或带货短片？把参考视频或需求丢给 Renoise AI，一个订阅调遍全球顶流视频大模型，超长单镜一次生成，角色全程一致。</p><p>Cutting Room 自动剪气口、配字幕音效，几小时的活几分钟搞定；网页、App 及 Claude Code、Codex（MCP）都能直接做，1080p 视频低至 ¥0.22/秒。</p><p>🔥 <strong>Advanced 年付首年限时 2.1 折，每天不到 ¥10，新会员热门模型不限量生成。</strong> <a href="https://renoise.ai/?utm_medium=github&amp;utm_source=explainer-video-chen-202612">解锁无限生成 + 2.1 折&nbsp;→</a></p></td>
</tr>
<tr>
<td width="140" align="center" valign="middle"><a id="sponsor-openspeaker"></a><a href="https://openspeaker.ai/?r=403259&amp;s=explainer"><img src="https://doorlessai.github.io/explainer-video/readme/sponsors/openspeaker.png" alt="OpenSpeaker" width="64"><br><strong>OpenSpeaker</strong></a></td>
<td><p>OpenSpeaker 是专为创作者与 AI Agent 打造的高性价比多引擎配音与音频平台——通过一套统一 API 或 MCP 服务（支持 Claude Code / Codex / Cursor），即可调用 ElevenLabs、MiniMax、Fish Audio、Vbee 与 Edge 音色库，并原生输出对齐好的 SRT 字幕。</p><p>按量付费、无需绑定月费订阅，<strong>低至 $5 起享 1,000,000 积分</strong>。<a href="https://openspeaker.ai/?r=403259&amp;s=explainer">立即体验 OpenSpeaker&nbsp;→</a></p></td>
</tr>
</table>

<!-- project-sponsor:end -->

---

<a id="quick-start"></a>

## 快速上手

原生适配 **Claude Code**、**OpenAI Codex**、**Google Antigravity** 与 **Cursor**，无需配置任何付费生图或生视频 API Key。

### 1. 发一句话交给编程 Agent 安装

复制以下内容直接发给你的 AI 助手：

```text
帮我安装 https://github.com/doorlessai/explainer-video ，克隆仓库并执行 npm install，挂载 skills/explainer-video 后读取 SKILL.md。
```

或通过 [skills.sh](https://skills.sh) 在终端一行命令安装：

```bash
npx skills add doorlessai/explainer-video
```

### 2. 用自然语言描述你要拍的短片

**场景 A · 油管爆款 3D / 动画科普短片：**

```text
用 explainer-video 的 wealth-scale-skyscraper（百万与十亿美元三维高塔）风格做一条 25 秒 16:9 短片，直观对比 100 万与 10 亿美元的物理高度差，包含旁白、同步字幕与拟音混音，导出 1080p MP4。
```

**场景 B · 开发者产品 / 开源项目 3D 发布短片：**

```text
用 explainer-video 读取我这个项目的核心亮点，选 saas-spatial-tour 或 macbook-3d-showcase 画风定制拍一条 20 秒 16:9 的 3D 产品发布短片，导出 1080p MP4。
```

<details>
<summary><b>手动命令行安装（Antigravity / Claude Code / Codex / Cursor）</b></summary>

```bash
# One-line CLI install via skills.sh (Claude Code / Codex / Cursor / Antigravity)
npx skills add doorlessai/explainer-video

# Or manual full-engine clone
git clone https://github.com/doorlessai/explainer-video.git
cd explainer-video
npm install

# Google Antigravity (loads Skill + Explainer Studio side-pane + director agent)
agy plugin install .

# Claude Code
ln -s "$PWD/skills/explainer-video" ~/.claude/skills/explainer-video

# OpenAI Codex / Cursor
ln -s "$PWD/skills/explainer-video" ~/.codex/skills/explainer-video
```

</details>

---

<a id="styles"></a>

## 完整目录 — 8 大系列共 132 款纯代码风格

全部 132 款模板原生适配 **`16:9` 横屏** 与 **`9:16` 竖屏**——点击下方任意分类即可展开动图预览：

<a id="01-product-launch"></a>
<details>
<summary><b>01 · 产品发布与独立开发</b> &nbsp;<code>10 款</code> &nbsp;<sub>3D MacBook · 空间毛玻璃 · 开源天际线</sub></summary>

<br/>

<p align="center">
  <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN#01-product-launch">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://doorlessai.github.io/explainer-video/readme/stations/01-product-launch-zh-dark.webp" />
    <source media="(prefers-color-scheme: light)" srcset="https://doorlessai.github.io/explainer-video/readme/stations/01-product-launch-zh-light.webp" />
    <img src="https://doorlessai.github.io/explainer-video/readme/stations/01-product-launch-zh-light.webp" width="100%" alt="01 · 产品发布与独立开发" />
  </picture>
  </a>
</p>

<table width="100%">
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/macbook-3d-showcase.webp" width="100%" alt="3D 笔记本实机揭幕" /></a><br/>
      <a href="../../styles/macbook-3d-showcase/STYLE.md"><b>3D 笔记本实机揭幕</b></a><br/>
      <sub>瓷面展台上的笔记本缓缓开盖，镜头掠过实时蓝色屏幕，带出仓库名称与安装命令。</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/saas-spatial-tour.webp" width="100%" alt="空间毛玻璃界面导览" /></a><br/>
      <a href="../../styles/saas-spatial-tour/STYLE.md"><b>空间毛玻璃界面导览</b></a><br/>
      <sub>三维透视悬浮工作台，融合光标交互动效、快捷命令面板与实时增长图表。</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/iphone-spatial-reel.webp" width="100%" alt="3D 移动应用摄影棚" /></a><br/>
      <a href="../../styles/iphone-spatial-reel/STYLE.md"><b>3D 移动应用摄影棚</b></a><br/>
      <sub>暖调摄影棚灯光下的 3D 手机旋转特写，呈现灵动岛声波与卡片交互。</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/spatial-command-k.webp" width="100%" alt="快捷命令流光面板" /></a><br/>
      <a href="../../styles/spatial-command-k/STYLE.md"><b>快捷命令流光面板</b></a><br/>
      <sub>极光流体制图着色器衬底，聚焦毛玻璃搜索栏实时输入与全球节点响应。</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/github-3d-skyline.webp" width="100%" alt="开源贡献 3D 天际线" /></a><br/>
      <a href="../../styles/github-3d-skyline/STYLE.md"><b>开源贡献 3D 天际线</b></a><br/>
      <sub>由代码提交矩阵生长出的三维翡翠城市群，配低空掠过镜头与发布里程碑。</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/bento-keynote.webp" width="100%" alt="发布会级 Bento 矩阵" /></a><br/>
      <a href="../../styles/bento-keynote/STYLE.md"><b>发布会级 Bento 矩阵</b></a><br/>
      <sub>昼光银建筑感多宫格排版，支持向芯片核心与性能指标平滑推镜特写。</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/product-hunt-teaser.webp" width="100%" alt="产品首发路演短片" /></a><br/>
      <a href="../../styles/product-hunt-teaser/STYLE.md"><b>产品首发路演短片</b></a><br/>
      <sub>从繁琐旧流程对比切入三维产品翻转亮相、真实口碑墙与首发勋章定格。</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/before-after-ux-slider.webp" width="100%" alt="改版前后滑动对比" /></a><br/>
      <a href="../../styles/before-after-ux-slider/STYLE.md"><b>改版前后滑动对比</b></a><br/>
      <sub>让同一笔订单始终对齐，用激光滑杆擦除争抢注意力的控件。</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/pricing-tier-magnet.webp" width="100%" alt="高转化定价页聚光灯演示" /></a><br/>
      <a href="../../styles/pricing-tier-magnet/STYLE.md"><b>高转化定价页聚光灯演示</b></a><br/>
      <sub>三张玻璃套餐卡围绕账期开关展开，最后以专业版订阅数推算月经常性收入。</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/founder-mrr-milestone.webp" width="100%" alt="独立开发营收里程碑" /></a><br/>
      <a href="../../styles/founder-mrr-milestone/STYLE.md"><b>独立开发营收里程碑</b></a><br/>
      <sub>从第一笔订阅开始，沿着蓝宝石色增长曲线，见证月经常性收入突破五万美金。</sub>
    </td>
  </tr>
</table>

</details>

<a id="02-viral-shorts"></a>
<details>
<summary><b>02 · 爆款短片与盘点钩子</b> &nbsp;<code>11 款</code> &nbsp;<sub>@TheInfographicsShow · @CasuallyExplained · @theangryexplainer</sub></summary>

<br/>

<p align="center">
  <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN#02-viral-shorts">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://doorlessai.github.io/explainer-video/readme/stations/02-viral-shorts-zh-dark.webp" />
    <source media="(prefers-color-scheme: light)" srcset="https://doorlessai.github.io/explainer-video/readme/stations/02-viral-shorts-zh-light.webp" />
    <img src="https://doorlessai.github.io/explainer-video/readme/stations/02-viral-shorts-zh-light.webp" width="100%" alt="02 · 爆款短片与盘点钩子" />
  </picture>
  </a>
</p>

<table width="100%">
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/kinetic-stomp-drums.webp" width="100%" alt="节奏撞色满版字卡" /></a><br/>
      <a href="../../styles/kinetic-stomp-drums/STYLE.md"><b>节奏撞色满版字卡</b></a><br/>
      <sub>随节拍切换的高饱和撞色背景与满屏动态排印，适合快节奏概念预告。</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/social-thread-viral.webp" width="100%" alt="社媒长帖与对话拆解" /></a><br/>
      <a href="../../styles/social-thread-viral/STYLE.md"><b>社媒长帖与对话拆解</b></a><br/>
      <sub>微倾三维视角呈现热门推文串、团队对话记录与关键细节放大批注。</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/year-wrapped-recap.webp" width="100%" alt="年度盘点几何画报" /></a><br/>
      <a href="../../styles/year-wrapped-recap/STYLE.md"><b>年度盘点几何画报</b></a><br/>
      <sub>高饱和几何色带、滚动里程碑计数器、年度榜单与总结卡片。</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/satire-punch-explainer.webp" width="100%" alt="高能吐槽硬核科普" /></a><br/>
      <a href="../../styles/satire-punch-explainer/STYLE.md"><b>高能吐槽硬核科普</b></a><br/>
      <sub>火柴人自作聪明动了一个开关，手写大字和倒下的骨牌接连揭晓后果。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@theangryexplainer">@theangryexplainer</a>（350K 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/quiz-countdown-hook.webp" width="100%" alt="5 秒倒计时互动竞猜短片" /></a><br/>
      <a href="../../styles/quiz-countdown-hook/STYLE.md"><b>5 秒倒计时互动竞猜短片</b></a><br/>
      <sub>三次对折，打一个孔。给你五秒猜展开后的图案。</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/receipt-expose-scroll.webp" width="100%" alt="长账单逐项暴击揭秘" /></a><br/>
      <a href="../../styles/receipt-expose-scroll/STYLE.md"><b>长账单逐项暴击揭秘</b></a><br/>
      <sub>从小木屋报价一路追到账单底部，逐笔圈出加收费用。</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/day30-challenge-tracker.webp" width="100%" alt="30 天副业挑战实测榜" /></a><br/>
      <a href="../../styles/day30-challenge-tracker/STYLE.md"><b>30 天副业挑战实测榜</b></a><br/>
      <sub>看版画工作室逐日盖章，把每次开单和零单都记进挑战日历。</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/quote-highlighter-reel.webp" width="100%" alt="精装金句荧光笔划线短片" /></a><br/>
      <a href="../../styles/quote-highlighter-reel/STYLE.md"><b>精装金句荧光笔划线短片</b></a><br/>
      <sub>精装书在桌面摊开，双色笔迹把一句原创短诗留给下一位读者。</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/viral-retention-hook.webp" width="100%" alt="黄金 3 秒完播钩子解剖" /></a><br/>
      <a href="../../styles/viral-retention-hook/STYLE.md"><b>黄金 3 秒完播钩子解剖</b></a><br/>
      <sub>水滴倒跳回滴管，反常的一帧抛出问题，牵引观众看到揭晓。</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/casually-minimal-doodle.webp" width="100%" alt="极简涂鸦冷幽默科普" /></a><br/>
      <a href="../../styles/casually-minimal-doodle/STYLE.md"><b>极简涂鸦冷幽默科普</b></a><br/>
      <sub>歪歪扭扭的黑线、尴尬的对视，最后让图表说出笑点。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@CasuallyExplained">@CasuallyExplained</a>（4.1M 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/infographics-flat-motion.webp" width="100%" alt="高饱和扁平矢量科普剧场" /></a><br/>
      <a href="../../styles/infographics-flat-motion/STYLE.md"><b>高饱和扁平矢量科普剧场</b></a><br/>
      <sub>跟着经纪人手中的四美元息票，从银行门前走进交易市场和教室。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@TheInfographicsShow">@TheInfographicsShow</a>（15.5M 订阅）</sub>
    </td>
    <td width="50%"></td>
  </tr>
</table>

</details>

<a id="03-ai-tech"></a>
<details>
<summary><b>03 · AI 工作流与科技横评</b> &nbsp;<code>18 款</code> &nbsp;<sub>@3blue1brown · @BranchEducation · @ByteByteGo</sub></summary>

<br/>

<p align="center">
  <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN#03-ai-tech">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://doorlessai.github.io/explainer-video/readme/stations/03-ai-tech-zh-dark.webp" />
    <source media="(prefers-color-scheme: light)" srcset="https://doorlessai.github.io/explainer-video/readme/stations/03-ai-tech-zh-light.webp" />
    <img src="https://doorlessai.github.io/explainer-video/readme/stations/03-ai-tech-zh-light.webp" width="100%" alt="03 · AI 工作流与科技横评" />
  </picture>
  </a>
</p>

<table width="100%">
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/agent-swarm-orch.webp" width="100%" alt="多智能体协同拓扑" /></a><br/>
      <a href="../../styles/agent-swarm-orch/STYLE.md"><b>多智能体协同拓扑</b></a><br/>
      <sub>中枢节点向六个实时沙盒窗口并发分发任务，呈现自动质检与闭环合流。</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/cinema-code-diff.webp" width="100%" alt="代码重构与性能火焰图" /></a><br/>
      <a href="../../styles/cinema-code-diff/STYLE.md"><b>代码重构与性能火焰图</b></a><br/>
      <sub>深色编辑器逐行呈现算法精简过程，右侧同步联动延迟骤降曲线。</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/cli-terminal-launch.webp" width="100%" alt="毛玻璃终端工具演示" /></a><br/>
      <a href="../../styles/cli-terminal-launch/STYLE.md"><b>毛玻璃终端工具演示</b></a><br/>
      <sub>极光桌面上的半透明现代终端，演示一行命令并行构建与实时预览联动。</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/llm-transformer-3d.webp" width="100%" alt="三维矩阵与数学可视化" /></a><br/>
      <a href="../../styles/llm-transformer-3d/STYLE.md"><b>三维矩阵与数学可视化</b></a><br/>
      <sub>跟随四个词元穿过层层矩阵，看上下文如何影响下一个词的预测。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@3blue1brown">@3blue1brown</a>（8.83M 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/system-arch-iso.webp" width="100%" alt="等距云原生架构图解" /></a><br/>
      <a href="../../styles/system-arch-iso/STYLE.md"><b>等距云原生架构图解</b></a><br/>
      <sub>在白底等距架构图上，跟随一次用户资料请求穿过服务器池、Redis 和 PostgreSQL。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@ByteByteGo">@ByteByteGo</a>（1.44M 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/algorithm-manim-canvas.webp" width="100%" alt="算法路径可视化画布" /></a><br/>
      <a href="../../styles/algorithm-manim-canvas/STYLE.md"><b>算法路径可视化画布</b></a><br/>
      <sub>两道搜索波穿过紫色河谷，沿不同的探索轨迹找到同一条最短路径。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@Reducible">@Reducible</a>（338K 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/intuitive-3d-physics.webp" width="100%" alt="直观三维物理演示" /></a><br/>
      <a href="../../styles/intuitive-3d-physics/STYLE.md"><b>直观三维物理演示</b></a><br/>
      <sub>沿着红色箭头追踪金色回路中的电流，再进入晶体管内部，观察电子怎样形成导电沟道。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@EugeneKhutoryansky">@EugeneKhutoryansky</a>（1.04M 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/kinetic-data-poster.webp" width="100%" alt="动能数据海报" /></a><br/>
      <a href="../../styles/kinetic-data-poster/STYLE.md"><b>动能数据海报</b></a><br/>
      <sub>一辆红色电动轿车驶出工厂，带出季度排名、车型占比和全球交付节奏。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@visualcap">@visualcap</a>（95K 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/stat-chart-race.webp" width="100%" alt="动态排行榜赛跑图" /></a><br/>
      <a href="../../styles/stat-chart-race/STYLE.md"><b>动态排行榜赛跑图</b></a><br/>
      <sub>十条彩色横柱随年份交替领先，展现千年间的排名变化。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@DataIsBeautifulOfficial">@DataIsBeautifulOfficial</a>（1.41M 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/ai-risk-creature-fable.webp" width="100%" alt="卡通寓言与思想实验动画" /></a><br/>
      <a href="../../styles/ai-risk-creature-fable/STYLE.md"><b>卡通寓言与思想实验动画</b></a><br/>
      <sub>独眼守卫把本该保护的兔子全锁了起来，还因此拿了勋章。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@RationalAnimations">@RationalAnimations</a>（506K 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/ai-automation-pipeline.webp" width="100%" alt="全自动 AI 工作流引擎" /></a><br/>
      <a href="../../styles/ai-automation-pipeline/STYLE.md"><b>全自动 AI 工作流引擎</b></a><br/>
      <sub>石墨色弹珠穿过三道黄铜环与玻璃棱镜，化为一串金珠，带动飞轮。</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/old-vs-new-workflow.webp" width="100%" alt="传统与 AI 效率分屏对比" /></a><br/>
      <a href="../../styles/old-vs-new-workflow/STYLE.md"><b>传统与 AI 效率分屏对比</b></a><br/>
      <sub>让同一条剪辑任务跑过手工时间线与单指令产线。</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/prompt-to-profit-loop.webp" width="100%" alt="多平台内容分发飞轮" /></a><br/>
      <a href="../../styles/prompt-to-profit-loop/STYLE.md"><b>多平台内容分发飞轮</b></a><br/>
      <sub>一条深度选题变成五种内容，读者反馈回流到下一期。</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/side-hustle-scoreboard.webp" width="100%" alt="商业回报排行计分板" /></a><br/>
      <a href="../../styles/side-hustle-scoreboard/STYLE.md"><b>商业回报排行计分板</b></a><br/>
      <sub>用同一张九十天成绩单比较五种数字业务。</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/api-cost-showdown.webp" width="100%" alt="付费订阅与开源成本对比" /></a><br/>
      <a href="../../styles/api-cost-showdown/STYLE.md"><b>付费订阅与开源成本对比</b></a><br/>
      <sub>将月度软件账单拆为四笔可替换的订阅费。</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/local-vs-cloud-stack.webp" width="100%" alt="云端与本地私有算力对比" /></a><br/>
      <a href="../../styles/local-vs-cloud-stack/STYLE.md"><b>云端与本地私有算力对比</b></a><br/>
      <sub>追踪一个提示词，看它如何从拥堵的云端闸口转入封闭的本地 GPU 回路。</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/tool-stack-blueprint.webp" width="100%" alt="一人团队黄金工具栈蓝图" /></a><br/>
      <a href="../../styles/tool-stack-blueprint/STYLE.md"><b>一人团队黄金工具栈蓝图</b></a><br/>
      <sub>四层等距玻璃板逐层展开，让一个想法穿过一人工作室的整条生产线。</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/branch-hardware-3d.webp" width="100%" alt="三维芯片与硬件剖视" /></a><br/>
      <a href="../../styles/branch-hardware-3d/STYLE.md"><b>三维芯片与硬件剖视</b></a><br/>
      <sub>从主板供电区推向芯片内部，看晶体管的导电沟道如何形成。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@BranchEducation">@BranchEducation</a>（2.78M 订阅）</sub>
    </td>
  </tr>
</table>

</details>

<a id="04-documentary"></a>
<details>
<summary><b>04 · 大案起底与深度调查</b> &nbsp;<code>14 款</code> &nbsp;<sub>@Vox · @LEMMiNO · @fern-tv</sub></summary>

<br/>

<p align="center">
  <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN#04-documentary">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://doorlessai.github.io/explainer-video/readme/stations/04-documentary-zh-dark.webp" />
    <source media="(prefers-color-scheme: light)" srcset="https://doorlessai.github.io/explainer-video/readme/stations/04-documentary-zh-light.webp" />
    <img src="https://doorlessai.github.io/explainer-video/readme/stations/04-documentary-zh-light.webp" width="100%" alt="04 · 大案起底与深度调查" />
  </picture>
  </a>
</p>

<table width="100%">
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/coldfusion-empire.webp" width="100%" alt="暗黑科技与商业纪实" /></a><br/>
      <a href="../../styles/coldfusion-empire/STYLE.md"><b>暗黑科技与商业纪实</b></a><br/>
      <sub>跟着一枚图形芯片，从飞行模拟器走进 AI 数据中心。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@ColdFusion">@ColdFusion</a>（4.9M 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/vox-halftone.webp" width="100%" alt="新闻地形图与荧光批注" /></a><br/>
      <a href="../../styles/vox-halftone/STYLE.md"><b>新闻地形图与荧光批注</b></a><br/>
      <sub>从卫星地形图推近温哥华海岸，拆解细高塔楼如何与街道衔接。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@Vox">@Vox</a>（12.7M 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/magnates-corkboard.webp" width="100%" alt="调查档案软木板" /></a><br/>
      <a href="../../styles/magnates-corkboard/STYLE.md"><b>调查档案软木板</b></a><br/>
      <sub>钨丝灯扫过软木证据墙，沿着绷紧的红线，从共用信箱追到午夜汇款单。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@MagnatesMedia">@MagnatesMedia</a>（1.86M 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/split-timeline-heist.webp" width="100%" alt="双线同步逃脱复盘" /></a><br/>
      <a href="../../styles/split-timeline-heist/STYLE.md"><b>双线同步逃脱复盘</b></a><br/>
      <sub>窗边的人与街上的车共用一个倒计时，两条时间线在车顶交汇。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@primalspace">@primalspace</a>（1.95M 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/sunnyv2-rise-fall.webp" width="100%" alt="博主兴衰与数据纪实" /></a><br/>
      <a href="../../styles/sunnyv2-rise-fall/STYLE.md"><b>博主兴衰与数据纪实</b></a><br/>
      <sub>一名滑板创作者用了四年积累观众，却在三分钟内失去 420 万订阅者。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@SunnyV2">@SunnyV2</a>（4.4M 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/aviation-blackbox-radar.webp" width="100%" alt="航班雷达与黑匣子复盘" /></a><br/>
      <a href="../../styles/aviation-blackbox-radar/STYLE.md"><b>航班雷达与黑匣子复盘</b></a><br/>
      <sub>721 航班从雷达上消失后，黑匣子又记录了 36 秒。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@MiniAirCrashInvestigation">@MiniAirCrashInvestigation</a>（238K 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/fern-3d-crime-room.webp" width="100%" alt="三维案件空间还原" /></a><br/>
      <a href="../../styles/fern-3d-crime-room/STYLE.md"><b>三维案件空间还原</b></a><br/>
      <sub>钢门开启，镜头跟随人影走过金库走廊。七秒后，俯视蓝图显出完整路径。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@fern-tv">@fern-tv</a>（5.77M 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/ponzi-pyramid-collapse.webp" width="100%" alt="三维庞氏金字塔崩塌" /></a><br/>
      <a href="../../styles/ponzi-pyramid-collapse/STYLE.md"><b>三维庞氏金字塔崩塌</b></a><br/>
      <sub>跟随一笔 100 美元的存款，看资金如何流向塔顶，又如何在断流时引发崩塌。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@Explains101">@Explains101</a>（354K 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/dayone-docu-essay.webp" width="100%" alt="冷灰线条与单点猩红视觉随笔" /></a><br/>
      <a href="../../styles/dayone-docu-essay/STYLE.md"><b>冷灰线条与单点猩红视觉随笔</b></a><br/>
      <sub>影子说，再看一分钟。床头的闹钟记下了代价。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@dayonefilmsofficial">@dayonefilmsofficial</a>（200K 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/aviation-design-chronicle.webp" width="100%" alt="电影级三维航空器纪实" /></a><br/>
      <a href="../../styles/aviation-design-chronicle/STYLE.md"><b>电影级三维航空器纪实</b></a><br/>
      <sub>环绕极地客机，剖开银色机身，再从航线图看懂机翼为何加长。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@MustardChannel">@MustardChannel</a>（2.4M 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/kento-bento-blueprint.webp" width="100%" alt="纸艺卡通案件故事板" /></a><br/>
      <a href="../../styles/kento-bento-blueprint/STYLE.md"><b>纸艺卡通案件故事板</b></a><br/>
      <sub>一根断绳、三名嫌疑人、两张照片，串起剧场面具失窃案。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@KentoBento">@KentoBento</a>（1.3M 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/lemmino-noir-dossier.webp" width="100%" alt="极简暗黑悬案档案" /></a><br/>
      <a href="../../styles/lemmino-noir-dossier/STYLE.md"><b>极简暗黑悬案档案</b></a><br/>
      <sub>从一幅黑白版画走进红色楼梯平台，追溯两次目击之间的七十五分钟。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@LEMMiNO">@LEMMiNO</a>（5.8M 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/epichistory-3d-campaign.webp" width="100%" alt="戏剧化三维历史战役" /></a><br/>
      <a href="../../styles/epichistory-3d-campaign/STYLE.md"><b>戏剧化三维历史战役</b></a><br/>
      <sub>风暴暂歇，统帅挥手发令。镜头切入手绘海图，追随舰队穿越海峡。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@EpichistoryTv">@EpichistoryTv</a></sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/macmave-3d-mystery.webp" width="100%" alt="电影级暗夜三维悬疑场景" /></a><br/>
      <a href="../../styles/macmave-3d-mystery/STYLE.md"><b>电影级暗夜三维悬疑场景</b></a><br/>
      <sub>搜救直升机侧倾飞过山湖，另一道光却悬停在水面上方。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@MacMaveStudios">@MacMaveStudios</a>（173K 订阅）</sub>
    </td>
  </tr>
</table>

</details>

<a id="05-finance-maps"></a>
<details>
<summary><b>05 · 商业拆解与全球地图</b> &nbsp;<code>31 款</code> &nbsp;<sub>@OverSimplified · @RealLifeLore · @johnnyharris</sub></summary>

<br/>

<p align="center">
  <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN#05-finance-maps">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://doorlessai.github.io/explainer-video/readme/stations/05-finance-maps-zh-dark.webp" />
    <source media="(prefers-color-scheme: light)" srcset="https://doorlessai.github.io/explainer-video/readme/stations/05-finance-maps-zh-light.webp" />
    <img src="https://doorlessai.github.io/explainer-video/readme/stations/05-finance-maps-zh-light.webp" width="100%" alt="05 · 商业拆解与全球地图" />
  </picture>
  </a>
</p>

<table width="100%">
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/3d-globe-network.webp" width="100%" alt="三维全球网络与光缆" /></a><br/>
      <a href="../../styles/3d-globe-network/STYLE.md"><b>三维全球网络与光缆</b></a><br/>
      <sub>跟随信号跨越大西洋，剖开铠装海缆，再升至近地轨道。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@neoexplains">@neoexplains</a>（3.05M 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/geopolitics-chokepoint.webp" width="100%" alt="三维地缘地图与航道" /></a><br/>
      <a href="../../styles/geopolitics-chokepoint/STYLE.md"><b>三维地缘地图与航道</b></a><br/>
      <sub>从纸质地球仪俯冲至油轮航道，量出海峡最窄处，追踪石油东运路线。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@johnnyharris">@johnnyharris</a>（6.4M 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/wealth-compounding.webp" width="100%" alt="极简商业与复利图解" /></a><br/>
      <a href="../../styles/wealth-compounding/STYLE.md"><b>极简商业与复利图解</b></a><br/>
      <sub>透过撕开的钞票看黄铜金库运转，跟随一笔本金，见证四十年的复利增长。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@HowMoneyWorks">@HowMoneyWorks</a>（1.77M 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/macro-cycle-clock.webp" width="100%" alt="宏观经济齿轮传动图" /></a><br/>
      <a href="../../styles/macro-cycle-clock/STYLE.md"><b>宏观经济齿轮传动图</b></a><br/>
      <sub>五枚黄铜齿轮演示利率变化如何传导至信贷、消费、通胀和资产价格。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@principlesbyraydalio">@principlesbyraydalio</a>（3.21M 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/rich-vs-broke-cashflow.webp" width="100%" alt="双路径现金流图解" /></a><br/>
      <a href="../../styles/rich-vs-broke-cashflow/STYLE.md"><b>双路径现金流图解</b></a><br/>
      <sub>一份工资，两条路径。跟着金币看车贷还款和股票分红怎样改变现金流。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@escaping.ordinary">@escaping.ordinary</a>（1.76M 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/inflation-basket-shrink.webp" width="100%" alt="通胀缩水与百元购买力变迁" /></a><br/>
      <a href="../../styles/inflation-basket-shrink/STYLE.md"><b>通胀缩水与百元购买力变迁</b></a><br/>
      <sub>跟着一百美元逛超市，给缩水包装称重，再比较现金与假设完全跟踪物价的资产。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@EconomicsExplained">@EconomicsExplained</a>（2.9M 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/spotlight-map-flyover.webp" width="100%" alt="聚光灯暗黑地缘故事地图" /></a><br/>
      <a href="../../styles/spotlight-map-flyover/STYLE.md"><b>聚光灯暗黑地缘故事地图</b></a><br/>
      <sub>从远洋货轮到岛际驳船，一束光追踪集装箱在夏威夷的旅程。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@Wendoverproductions">@Wendoverproductions</a>（4.92M 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/empire-territory-timelapse.webp" width="100%" alt="商业版图扩张延时地图" /></a><br/>
      <a href="../../styles/empire-territory-timelapse/STYLE.md"><b>商业版图扩张延时地图</b></a><br/>
      <sub>在模拟的美国包裹市场中，一家物流公司从波特兰起步，建成六座铁路枢纽，拿下 74% 的包裹量。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@RealLifeLore">@RealLifeLore</a>（7.93M 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/battle-map-tactics.webp" width="100%" alt="立体战役推演地图" /></a><br/>
      <a href="../../styles/battle-map-tactics/STYLE.md"><b>立体战役推演地图</b></a><br/>
      <sub>羊皮纸浮雕地图上，弧形战线逐渐收拢，将整支军队围在中央。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@KingsandGenerals">@KingsandGenerals</a>（3.4M 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/billion-dark-cinema.webp" width="100%" alt="暗黑极简财富视觉随笔" /></a><br/>
      <a href="../../styles/billion-dark-cinema/STYLE.md"><b>暗黑极简财富视觉随笔</b></a><br/>
      <sub>金色棋子向前一步，细沙落下，复利的阶梯从黑色大理石中升起。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@billioninspire">@billioninspire</a>（150K 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/metro-line-growth.webp" width="100%" alt="地铁线路年代生长图" /></a><br/>
      <a href="../../styles/metro-line-growth/STYLE.md"><b>地铁线路年代生长图</b></a><br/>
      <sub>从滨水区的一段铁路出发，看地铁如何逐站过江、成环，延伸到远郊。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@MetroLiner">@MetroLiner</a>（69K 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/ops-room-track.webp" width="100%" alt="战术海空单位航迹推演" /></a><br/>
      <a href="../../styles/ops-room-track/STYLE.md"><b>战术海空单位航迹推演</b></a><br/>
      <sub>月色下的海岸浮雕上，舰队与机群沿曲线交错，每个航迹点都与格林尼治时钟同步。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@TheOperationsRoom">@TheOperationsRoom</a>（1.45M 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/military-toe-cards.webp" width="100%" alt="编制装备卡组图解" /></a><br/>
      <a href="../../styles/military-toe-cards/STYLE.md"><b>编制装备卡组图解</b></a><br/>
      <sub>从一张小队卡上的空位，追踪一辆野战救护车如何改变全排的车辆分配。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@BattleOrder">@BattleOrder</a>（540K 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/siege-fortress-diagram.webp" width="100%" alt="要塞攻城剖面图解" /></a><br/>
      <a href="../../styles/siege-fortress-diagram/STYLE.md"><b>要塞攻城剖面图解</b></a><br/>
      <sub>坎迪亚的俯视版画地图缓缓倾转，城墙剖面浮现，克里特岛上的二十一年围城随之展开。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@SandRhomanHistory">@SandRhomanHistory</a>（528K 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/naval-convoy-chart.webp" width="100%" alt="海战船队航迹图" /></a><br/>
      <a href="../../styles/naval-convoy-chart/STYLE.md"><b>海战船队航迹图</b></a><br/>
      <sub>镜头掠过海面，沿战时海图上的航线追踪船队的去向。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@HoH">@HoH</a>（367K 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/polity-year-morph.webp" width="100%" alt="版图逐年变形地图" /></a><br/>
      <a href="../../styles/polity-year-morph/STYLE.md"><b>版图逐年变形地图</b></a><br/>
      <sub>年份逐格跳动，疆界沿海岸推进，圆形放大图追踪关键海峡与城市。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@OllieBye">@OllieBye</a>（377K 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/empire-rank-timeline.webp" width="100%" alt="帝国排行时间轴" /></a><br/>
      <a href="../../styles/empire-rank-timeline/STYLE.md"><b>帝国排行时间轴</b></a><br/>
      <sub>沿时间轴看五个帝国的鼎盛版图，比较它们的最大疆域面积。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@Cottereau1">@Cottereau1</a>（291K 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/border-microcartography.webp" width="100%" alt="边界微地理图解" /></a><br/>
      <a href="../../styles/border-microcartography/STYLE.md"><b>边界微地理图解</b></a><br/>
      <sub>从世界地形图上的一个点，放大看清一条国界的曲折走向。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@WonderWhy">@WonderWhy</a>（849K 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/geo-puzzle-diagram.webp" width="100%" alt="地理冷知识图解" /></a><br/>
      <a href="../../styles/geo-puzzle-diagram/STYLE.md"><b>地理冷知识图解</b></a><br/>
      <sub>先对照两张地图找变化，再跟着一艘船、一粒泥沙解开谜底。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@KhAnubis">@KhAnubis</a>（312K 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/nation-animated-chronicle.webp" width="100%" alt="国家动画编年史" /></a><br/>
      <a href="../../styles/nation-animated-chronicle/STYLE.md"><b>国家动画编年史</b></a><br/>
      <sub>宫廷人物伸手争夺桌上的地图，一个国家的版图随之消失。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@Suibhne">@Suibhne</a>（686K 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/rise-fall-map-essay.webp" width="100%" alt="粗线扁平历史人物与版图叙事" /></a><br/>
      <a href="../../styles/rise-fall-map-essay/STYLE.md"><b>粗线扁平历史人物与版图叙事</b></a><br/>
      <sub>两位使者谈妥价格，旗帜一升一降，地图上的阿拉斯加换了颜色。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@HistoryScope">@HistoryScope</a>（573K 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/ancient-civ-mapboard.webp" width="100%" alt="上古文明地图板" /></a><br/>
      <a href="../../styles/ancient-civ-mapboard/STYLE.md"><b>上古文明地图板</b></a><br/>
      <sub>从羽冠人物群像推入羊皮纸地图，沿海路、古城与彩陶纹样追寻文明的足迹。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@EpimetheusHistory">@EpimetheusHistory</a>（718K 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/token-senate-diagram.webp" width="100%" alt="棋子议政平面图" /></a><br/>
      <a href="../../styles/token-senate-diagram/STYLE.md"><b>棋子议政平面图</b></a><br/>
      <sub>一枚方棋穿过议事厅，打破平票，三艘粮船就此出港。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@HistoriaCivilis">@HistoriaCivilis</a>（1.09M 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/flotilla-track-diagram.webp" width="100%" alt="舰队航迹作战图解" /></a><br/>
      <a href="../../styles/flotilla-track-diagram/STYLE.md"><b>舰队航迹作战图解</b></a><br/>
      <sub>沿着深蓝海面上的两组白色虚线，回看先中弹的航母如何撑到了最后。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@historigraph">@historigraph</a>（530K 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/finance-diorama-3d.webp" width="100%" alt="财经历史立体微缩场景与股市叙事" /></a><br/>
      <a href="../../styles/finance-diorama-3d/STYLE.md"><b>财经历史立体微缩场景与股市叙事</b></a><br/>
      <sub>从孟买交易大厅到深夜签约，再到董事会质询，追踪一张银行回执。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@DOK_io">@DOK_io</a>（10K 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/polymatter-vector-econ.webp" width="100%" alt="低饱和矢量经济图解" /></a><br/>
      <a href="../../styles/polymatter-vector-econ/STYLE.md"><b>低饱和矢量经济图解</b></a><br/>
      <sub>从超市屋顶追到收货门口，拆解一袋玉米片的线上差价。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@PolyMatter">@PolyMatter</a>（1.9M 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/realdata-3d-columns.webp" width="100%" alt="三维地标高度排队对比" /></a><br/>
      <a href="../../styles/realdata-3d-columns/STYLE.md"><b>三维地标高度排队对比</b></a><br/>
      <sub>沿水岸掠过一排巨像，再升至云端，在飘扬的国旗旁读出每座雕像的高度。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@RealDatacomparison">@RealDatacomparison</a>（529K 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/bazbattles-war-parchment.webp" width="100%" alt="古地图兵推与纹章动画" /></a><br/>
      <a href="../../styles/bazbattles-war-parchment/STYLE.md"><b>古地图兵推与纹章动画</b></a><br/>
      <sub>象牙色雕像与鎏金军旗标出两军在绛红地形图上的行进路线。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@BazBattles">@BazBattles</a>（724K 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/eastory-frontline-map.webp" width="100%" alt="动态战线与兵团推进地图" /></a><br/>
      <a href="../../styles/eastory-frontline-map/STYLE.md"><b>动态战线与兵团推进地图</b></a><br/>
      <sub>从大陆地形图切入兵团沙盘，逐日追踪战线变化。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@eastory">@eastory</a></sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/geohistory-map-chronicle.webp" width="100%" alt="平面历史版图演变图" /></a><br/>
      <a href="../../styles/geohistory-map-chronicle/STYLE.md"><b>平面历史版图演变图</b></a><br/>
      <sub>跟随两德之间的边界线，直到它从地图上消失。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@GeoHistory">@GeoHistory</a>（1.04M 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/oversimplified-history-stage.webp" width="100%" alt="Q版卡通趣味历史地图" /></a><br/>
      <a href="../../styles/oversimplified-history-stage/STYLE.md"><b>Q版卡通趣味历史地图</b></a><br/>
      <sub>两军为最后一根胡萝卜远征，战马一口定胜负。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@OverSimplified">@OverSimplified</a>（9.71M 订阅）</sub>
    </td>
    <td width="50%"></td>
  </tr>
</table>

</details>

<a id="06-science-3d"></a>
<details>
<summary><b>06 · 三维奇观与硬核科普</b> &nbsp;<code>33 款</code> &nbsp;<sub>@kurzgesagt · @nucleusmedicalmedia · @Lesics</sub></summary>

<br/>

<p align="center">
  <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN#06-science-3d">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://doorlessai.github.io/explainer-video/readme/stations/06-science-3d-zh-dark.webp" />
    <source media="(prefers-color-scheme: light)" srcset="https://doorlessai.github.io/explainer-video/readme/stations/06-science-3d-zh-light.webp" />
    <img src="https://doorlessai.github.io/explainer-video/readme/stations/06-science-3d-zh-light.webp" width="100%" alt="06 · 三维奇观与硬核科普" />
  </picture>
  </a>
</p>

<table width="100%">
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/blackhole-glsl.webp" width="100%" alt="黑洞引力透镜着色器" /></a><br/>
      <a href="../../styles/blackhole-glsl/STYLE.md"><b>黑洞引力透镜着色器</b></a><br/>
      <sub>以第一人称视角坠向黑洞，追踪吸积盘背面绕行而来的光。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@ScienceClicEN">@ScienceClicEN</a>（959K 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/exploded-3d.webp" width="100%" alt="液冷计算节点三维剖视" /></a><br/>
      <a href="../../styles/exploded-3d/STYLE.md"><b>液冷计算节点三维剖视</b></a><br/>
      <sub>沿铜微鳍片追踪冷却液，抬升散热模组，观察数据如何从堆叠显存传至 GPU 裸片。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@Animagraffs">@Animagraffs</a>（2.4M 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/kurzgesagt-cosmos.webp" width="100%" alt="高饱和扁平矢量科普" /></a><br/>
      <a href="../../styles/kurzgesagt-cosmos/STYLE.md"><b>高饱和扁平矢量科普</b></a><br/>
      <sub>一场海上探险，追着一束白光穿过晶体，看它如何分成满天彩虹。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@kurzgesagt">@kurzgesagt</a>（25.9M 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/bio-cellular-micro.webp" width="100%" alt="三维医学解剖与细胞剖面" /></a><br/>
      <a href="../../styles/bio-cellular-micro/STYLE.md"><b>三维医学解剖与细胞剖面</b></a><br/>
      <sub>从湿润的器官表面深入腺泡细胞，沿导管追踪分泌物流向。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@nucleusmedicalmedia">@nucleusmedicalmedia</a>（6.91M 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/wealth-scale-skyscraper.webp" width="100%" alt="三维城市尺度对比" /></a><br/>
      <a href="../../styles/wealth-scale-skyscraper/STYLE.md"><b>三维城市尺度对比</b></a><br/>
      <sub>从一块代表百万美元的金色立方体出发，看一千块如何叠成高楼。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@MetaBallStudios">@MetaBallStudios</a>（1.98M 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/dopamine-brain-spike.webp" width="100%" alt="神经通路医学图解" /></a><br/>
      <a href="../../styles/dopamine-brain-spike/STYLE.md"><b>神经通路医学图解</b></a><br/>
      <sub>跟随多巴胺穿过突触间隙，再对照尖峰与缓升两条示意曲线。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@Alilamedicalmedia">@Alilamedicalmedia</a>（1.6M 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/clean-vector-explainer.webp" width="100%" alt="极简矢量视觉科普" /></a><br/>
      <a href="../../styles/clean-vector-explainer/STYLE.md"><b>极简矢量视觉科普</b></a><br/>
      <sub>小人奋力推动巨型开关，彩色信号沿着每天晨跑的路线，逐渐连成习惯回路。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@simplyanimatedvisuals">@simplyanimatedvisuals</a>（120K 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/motorsport-crash-replay.webp" width="100%" alt="赛车事故三维复盘" /></a><br/>
      <a href="../../styles/motorsport-crash-replay/STYLE.md"><b>赛车事故三维复盘</b></a><br/>
      <sub>跟随尾流冲进倾斜的组合弯，定格两车车轮接触的瞬间。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@3dcrash">@3dcrash</a>（33K 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/heritage-architecture-walk.webp" width="100%" alt="古迹建筑三维漫游" /></a><br/>
      <a href="../../styles/heritage-architecture-walk/STYLE.md"><b>古迹建筑三维漫游</b></a><br/>
      <sub>从陶瓦屋顶俯瞰古罗马广场，沿石柱走进大理石拱廊，看木屋架逐榀升起。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@historyin3d">@historyin3d</a>（110K 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/amerra-medical-3d.webp" width="100%" alt="三维医疗器官与药理剖视" /></a><br/>
      <a href="../../styles/amerra-medical-3d/STYLE.md"><b>三维医疗器官与药理剖视</b></a><br/>
      <sub>从半透明鼻腔剖面一路跟随雾滴，直至黏膜表面。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@Amerra">@Amerra</a>（389K 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/ancient-athens-3d.webp" width="100%" alt="古典神庙纯三维重建漫游" /></a><br/>
      <a href="../../styles/ancient-athens-3d/STYLE.md"><b>古典神庙纯三维重建漫游</b></a><br/>
      <sub>掠过大理石瓦顶，仰望彩绘山墙，再穿过幽暗柱厅，望向门外的日光。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@AncientAthens3D">@AncientAthens3D</a>（28K 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/astrum-space-odyssey.webp" width="100%" alt="深空行星渲染与航天科普" /></a><br/>
      <a href="../../styles/astrum-space-odyssey/STYLE.md"><b>深空行星渲染与航天科普</b></a><br/>
      <sub>跟随旅行者一号掠过木星云带与土星环，飞入星际空间。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@astrumspace">@astrumspace</a></sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/cellular-bio-3d.webp" width="100%" alt="微距三维细胞与分子生命世界" /></a><br/>
      <a href="../../styles/cellular-bio-3d/STYLE.md"><b>微距三维细胞与分子生命世界</b></a><br/>
      <sub>从毛细血管穿入半透明细胞，沿线粒体内膜追踪旋转的分子马达。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@corticalstudios">@corticalstudios</a>（119K 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/crash-physics-3d.webp" width="100%" alt="三维车辆动力学与碰撞仿真演练" /></a><br/>
      <a href="../../styles/crash-physics-3d/STYLE.md"><b>三维车辆动力学与碰撞仿真演练</b></a><br/>
      <sub>跟随亮黄色跑车冲入隧道，慢放车头擦撞护栏后偏转的瞬间。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@need1228">@need1228</a>（20K 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/evolution-agent-blobs.webp" width="100%" alt="进化智能体斑点模拟" /></a><br/>
      <a href="../../styles/evolution-agent-blobs/STYLE.md"><b>进化智能体斑点模拟</b></a><br/>
      <sub>从两只小斑点争抢午餐开始，看一次争斗的代价如何改变五十代种群。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@PrimerBlobs">@PrimerBlobs</a>（1.94M 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/hoog-3d-monolith.webp" width="100%" alt="电影感三维建筑与工程科普" /></a><br/>
      <a href="../../styles/hoog-3d-monolith/STYLE.md"><b>电影感三维建筑与工程科普</b></a><br/>
      <sub>货船驶近低桥，四组配重同步下沉，桥面升至桅杆上方。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@Hoog">@Hoog</a>（1.1M 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/lesics-engineering-3d.webp" width="100%" alt="高精密三维电机与物理拆解" /></a><br/>
      <a href="../../styles/lesics-engineering-3d/STYLE.md"><b>高精密三维电机与物理拆解</b></a><br/>
      <sub>沿轴拆开电机，观察线圈电流如何带动风扇旋转。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@Lesics">@Lesics</a>（6.5M 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/science-scale-journeys.webp" width="100%" alt="航天与星际尺度三维演进" /></a><br/>
      <a href="../../styles/science-scale-journeys/STYLE.md"><b>航天与星际尺度三维演进</b></a><br/>
      <sub>贴近云海中的银色科考飞机，再从太阳边缘的日珥拉远，直至可观测宇宙。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@ScienceTime24">@ScienceTime24</a></sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/pharma-moa-whiteboard.webp" width="100%" alt="药理作用机制白板" /></a><br/>
      <a href="../../styles/pharma-moa-whiteboard/STYLE.md"><b>药理作用机制白板</b></a><br/>
      <sub>跟着白板笔，从胃部剖面追到法莫替丁作用的受体。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@SpeedPharmacology">@SpeedPharmacology</a>（933K 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/machine-cutaway-3d.webp" width="100%" alt="三维机械剖视拆解" /></a><br/>
      <a href="../../styles/machine-cutaway-3d/STYLE.md"><b>三维机械剖视拆解</b></a><br/>
      <sub>从整机追到运动部件，剖开外壳看清原理，再回到现场看它如何做功。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@JaredOwen">@JaredOwen</a>（4.45M 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/engineering-force-diagram.webp" width="100%" alt="工程受力图解" /></a><br/>
      <a href="../../styles/engineering-force-diagram/STYLE.md"><b>工程受力图解</b></a><br/>
      <sub>跟随流线穿过渐缩弯管，用剖面、压力箭头和公式看懂水流的变化。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@TheEfficientEngineer">@TheEfficientEngineer</a>（1.52M 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/civic-infra-exploded.webp" width="100%" alt="市政基础设施爆炸分解动画" /></a><br/>
      <a href="../../styles/civic-infra-exploded/STYLE.md"><b>市政基础设施爆炸分解动画</b></a><br/>
      <sub>抬起街区、逐层拆开海缆，跟随一道光穿越大西洋。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@explodedworks">@explodedworks</a>（34K 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/structural-load-sketch.webp" width="100%" alt="建筑结构受力简图课堂" /></a><br/>
      <a href="../../styles/structural-load-sketch/STYLE.md"><b>建筑结构受力简图课堂</b></a><br/>
      <sub>从混凝土剖面的受力箭头读到弯矩图，再转动三维切片看清荷载如何传递。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@StructuresExplained">@StructuresExplained</a>（46K 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/industrial-flow-cutaway.webp" width="100%" alt="工业流程剖视动画" /></a><br/>
      <a href="../../styles/industrial-flow-cutaway/STYLE.md"><b>工业流程剖视动画</b></a><br/>
      <sub>剖开银色塔身，沿管线和塔盘追踪原料如何变成一杯琥珀色馏分。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@Jaescompany">@Jaescompany</a>（263K 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/nautical-diagram-cutaway.webp" width="100%" alt="航海工程矢量剖视图解" /></a><br/>
      <a href="../../styles/nautical-diagram-cutaway/STYLE.md"><b>航海工程矢量剖视图解</b></a><br/>
      <sub>从俯视图切到水线下的剖面，看小小的侧船体如何帮三体船回正。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@CasualNavigation">@CasualNavigation</a>（634K 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/anatomy-orbit-tutorial.webp" width="100%" alt="三维解剖环绕教程" /></a><br/>
      <a href="../../styles/anatomy-orbit-tutorial/STYLE.md"><b>三维解剖环绕教程</b></a><br/>
      <sub>环绕观察肩部解剖模型，沿金色高亮肌束追踪每块肌肉从肩胛骨到肱骨的走向。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@Anatomyzone">@Anatomyzone</a>（1.4M 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/organ-physiology-anim.webp" width="100%" alt="清晰解剖结构与生理过程演示" /></a><br/>
      <a href="../../styles/organ-physiology-anim/STYLE.md"><b>清晰解剖结构与生理过程演示</b></a><br/>
      <sub>从血管横切面里的红细胞到分层的血液样本，再沿小腿静脉观察瓣膜如何闭合。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@AniMedical-Animations">@AniMedical-Animations</a>（77K 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/clinical-procedure-3d.webp" width="100%" alt="临床手术／分娩流程 3D" /></a><br/>
      <a href="../../styles/clinical-procedure-3d/STYLE.md"><b>临床手术／分娩流程 3D</b></a><br/>
      <sub>从切口到缝合，用手术特写和四段时间轴讲清剖宫产的过程。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@RMHAnimations">@RMHAnimations</a>（110K 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/cosmos-ambient-odyssey.webp" width="100%" alt="氛围宇宙漫游片" /></a><br/>
      <a href="../../styles/cosmos-ambient-odyssey/STYLE.md"><b>氛围宇宙漫游片</b></a><br/>
      <sub>穿过旋涡星系，沿着纤维状结构掠过宇宙空洞，再拉远至可观测宇宙的边界。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@SEA">@SEA</a>（783K 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/speculative-ship-systems.webp" width="100%" alt="科幻舰体系统剖视" /></a><br/>
      <a href="../../styles/speculative-ship-systems/STYLE.md"><b>科幻舰体系统剖视</b></a><br/>
      <sub>环绕星舰，揭开装甲，追踪一道能量脉冲从核心穿过线圈、点亮尾焰的全过程。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@Spacedock">@Spacedock</a>（480K 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/canon-ship-turntable.webp" width="100%" alt="影视舰船美学转台拆解" /></a><br/>
      <a href="../../styles/canon-ship-turntable/STYLE.md"><b>影视舰船美学转台拆解</b></a><br/>
      <sub>环绕一艘漆面斑驳的货运飞船，钻到船腹下，量一量高脚起落架给货舱留了多少空间。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@ECHenry">@ECHenry</a>（246K 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/globaldata-3d-scale.webp" width="100%" alt="纯黑摄影棚级 3D 尺度排队对比" /></a><br/>
      <a href="../../styles/globaldata-3d-scale/STYLE.md"><b>纯黑摄影棚级 3D 尺度排队对比</b></a><br/>
      <sub>镜头沿深灰摄影棚地面横移，从土卫七到木卫三，逐一对比天体直径。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@globaldata1">@globaldata1</a>（804K 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/nasa-cosmos-sim.webp" width="100%" alt="科学级天体与轨道三维仿真" /></a><br/>
      <a href="../../styles/nasa-cosmos-sim/STYLE.md"><b>科学级天体与轨道三维仿真</b></a><br/>
      <sub>从轨道望远镜出发，追踪黑洞引力如何弯折吸积盘的光。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@NASAGoddard">@NASAGoddard</a>（1.72M 订阅）</sub>
    </td>
    <td width="50%"></td>
  </tr>
</table>

</details>

<a id="07-courses-books"></a>
<details>
<summary><b>07 · 认知心理与精装拆书</b> &nbsp;<code>9 款</code> &nbsp;<sub>@alanbecker · @theschooloflifetv · @CGPGrey</sub></summary>

<br/>

<p align="center">
  <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN#07-courses-books">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://doorlessai.github.io/explainer-video/readme/stations/07-courses-books-zh-dark.webp" />
    <source media="(prefers-color-scheme: light)" srcset="https://doorlessai.github.io/explainer-video/readme/stations/07-courses-books-zh-light.webp" />
    <img src="https://doorlessai.github.io/explainer-video/readme/stations/07-courses-books-zh-light.webp" width="100%" alt="07 · 认知心理与精装拆书" />
  </picture>
  </a>
</p>

<table width="100%">
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/domino-chain-3d.webp" width="100%" alt="三维多米诺复利连锁" /></a><br/>
      <a href="../../styles/domino-chain-3d/STYLE.md"><b>三维多米诺复利连锁</b></a><br/>
      <sub>钢珠撞倒五厘米高的第一块骨牌，连锁反应一路传到公园里高达一百零一米的第三十块。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@Dominoeffectsimulation">@Dominoeffectsimulation</a>（1.86M 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/pareto-80-20-lever.webp" width="100%" alt="极简效率与杠杆图解" /></a><br/>
      <a href="../../styles/pareto-80-20-lever/STYLE.md"><b>极简效率与杠杆图解</b></a><br/>
      <sub>四枚铁砝码，一颗金球。用长臂杠杆演示为什么少数任务能带来大部分成果。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@BetterThanYesterday">@BetterThanYesterday</a>（2.62M 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/desktop-stickman-studio.webp" width="100%" alt="桌面交互火柴人动画" /></a><br/>
      <a href="../../styles/desktop-stickman-studio/STYLE.md"><b>桌面交互火柴人动画</b></a><br/>
      <sub>火柴人从工具栏拽下选框，反手框住了追着它跑的光标。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@alanbecker">@alanbecker</a>（30M 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/mindset-minimal-ink.webp" width="100%" alt="极简思维哲理动画" /></a><br/>
      <a href="../../styles/mindset-minimal-ink/STYLE.md"><b>极简思维哲理动画</b></a><br/>
      <sub>一声提示音，忘了读到哪一行。跟着一只红铃铛，找回专注。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@abettermind">@abettermind</a>（250K 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/stick-qa-history.webp" width="100%" alt="火柴人一问一答史" /></a><br/>
      <a href="../../styles/stick-qa-history/STYLE.md"><b>火柴人一问一答史</b></a><br/>
      <sub>美国人想买个港口，法国却把整片路易斯安那领地摆上了谈判桌。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@HistoryMatters">@HistoryMatters</a>（1.92M 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/illustrated-civilization-story.webp" width="100%" alt="深色网格手绘历史插画" /></a><br/>
      <a href="../../styles/illustrated-civilization-story/STYLE.md"><b>深色网格手绘历史插画</b></a><br/>
      <sub>挑起的眉毛、黏土上的印痕，还有印度河文明留下的一道难题。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@OddCompass">@OddCompass</a>（412K 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/domain-knowledge-poster.webp" width="100%" alt="学科全景知识导图" /></a><br/>
      <a href="../../styles/domain-knowledge-poster/STYLE.md"><b>学科全景知识导图</b></a><br/>
      <sub>从一颗下落的苹果，到弯曲的时空和一束光，沿手绘地图看懂物理学的三个分支。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@DomainofScience">@DomainofScience</a>（1.67M 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/cgpgrey-stick-logic.webp" width="100%" alt="极简黑白火柴人逻辑图解" /></a><br/>
      <a href="../../styles/cgpgrey-stick-logic/STYLE.md"><b>极简黑白火柴人逻辑图解</b></a><br/>
      <sub>九名海盗，三位候选人，只有一顶船长帽。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@CGPGrey">@CGPGrey</a>（6.7M 订阅）</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/schooloflife-vintage-collage.webp" width="100%" alt="复古纸面拼贴哲理动画" /></a><br/>
      <a href="../../styles/schooloflife-vintage-collage/STYLE.md"><b>复古纸面拼贴哲理动画</b></a><br/>
      <sub>六张剪纸肖像，两个沉默的人，一张反复跳针的唱片。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@theschooloflifetv">@theschooloflifetv</a>（9.82M 订阅）</sub>
    </td>
    <td width="50%"></td>
  </tr>
</table>

</details>

<a id="08-creative-brand"></a>
<details>
<summary><b>08 · 先锋视觉与电影质感</b> &nbsp;<code>6 款</code> &nbsp;<sub>@TEDEd · @Tifo · 液态毛玻璃</sub></summary>

<br/>

<p align="center">
  <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN#08-creative-brand">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://doorlessai.github.io/explainer-video/readme/stations/08-creative-brand-zh-dark.webp" />
    <source media="(prefers-color-scheme: light)" srcset="https://doorlessai.github.io/explainer-video/readme/stations/08-creative-brand-zh-light.webp" />
    <img src="https://doorlessai.github.io/explainer-video/readme/stations/08-creative-brand-zh-light.webp" width="100%" alt="08 · 先锋视觉与电影质感" />
  </picture>
  </a>
</p>

<table width="100%">
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/quantum-fluid-shader.webp" width="100%" alt="流光干涉场品牌视觉" /></a><br/>
      <a href="../../styles/quantum-fluid-shader/STYLE.md"><b>流光干涉场品牌视觉</b></a><br/>
      <sub>流体片元着色器从有机湍流平滑收敛为双源相干波纹，配大字视觉标题。</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/swiss-kinetic.webp" width="100%" alt="瑞士国际主义网格排印" /></a><br/>
      <a href="../../styles/swiss-kinetic/STYLE.md"><b>瑞士国际主义网格排印</b></a><br/>
      <sub>外露模块化网格线、国际橙色块与反向滑动的无衬线大字海报。</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/cyberpunk-glitch.webp" width="100%" alt="高反差工业故障界面" /></a><br/>
      <a href="../../styles/cyberpunk-glitch/STYLE.md"><b>高反差工业故障界面</b></a><br/>
      <sub>明黄与碳黑斜切构图，融合切角工业字体、矩阵扫描与色差转场。</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/liquid-glass-manifesto.webp" width="100%" alt="液态毛玻璃与衬线宣言" /></a><br/>
      <a href="../../styles/liquid-glass-manifesto/STYLE.md"><b>液态毛玻璃与衬线宣言</b></a><br/>
      <sub>三枚旋转的光学镜片映照悬挂的绯红与钴蓝双球，时而相合，时而分离。</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/teded-editorial-cutout.webp" width="100%" alt="绘本插画与纸艺动画" /></a><br/>
      <a href="../../styles/teded-editorial-cutout/STYLE.md"><b>绘本插画与纸艺动画</b></a><br/>
      <sub>一阵风把蒲公英的白绒毛撑成了小旅客的降落伞。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@TEDEd">@TEDEd</a>（21M 订阅）</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://doorlessai.github.io/explainer-video/?lang=zh-CN"><img src="https://doorlessai.github.io/explainer-video/cards/sports-telestrator.webp" width="100%" alt="赛场定格战术图解" /></a><br/>
      <a href="../../styles/sports-telestrator/STYLE.md"><b>赛场定格战术图解</b></a><br/>
      <sub>边锋拉开防线，定格画出传球线路，再回到实战看空当如何形成。</sub><br/>
      <sub>视觉对标 <a href="https://www.youtube.com/@Tifo">@Tifo</a>（1.83M 订阅）</sub>
    </td>
  </tr>
</table>

</details>

---

<a id="faq"></a>

## 常见问题 (FAQ)

<details open>
<summary><b>真的是 100% 免费、$0 生图/生视频 API 成本吗？</b></summary>

是的，MIT 开源协议、零月费。所有三维场景与动效均在本地无头浏览器（`Three.js` / `WebGL` / `Canvas`）确定性渲染，配合内置程序化拟音合成与免费神经网络配音（`edge-tts`），**渲染多少条 1080p 成片都不产生第三方视觉 API 账单**。

</details>

<details open>
<summary><b>它和 AI 视频大模型（Sora/可灵）或手写 Remotion/Manim 有什么区别？</b></summary>

**AI 视频模型**遇到价格数字、代码图表与中英排版极易乱码且抽卡昂贵；**Remotion / Manim** 需要从零手写大量脚手架。**`explainer-video`** 直接为 Agent 预置 132 座艺术指导级三维与社论动效世界，自带 `readcheck` 防遮挡质检——文字锐利精准，改词秒级重渲。

</details>

<details>
<summary><b>生成的视频可以在 YouTube (YPP)、B站、抖音开通收益变现吗？</b></summary>

可以。成片在 MIT 协议下 100% 归你所有，具备独立文案、专属三维运镜与原创旁白，不属于重复搬运切片（Reused Content）。最终平台收益资格取决于账号整体原创内容质量。

</details>

<details>
<summary><b>不会写代码、没有高端独显能用吗？</b></summary>

完全能用。你只需选风格、给选题，参数编排、防遮挡质检与 MP4 混音导出均由 Agent 在本地自动完成，普通 MacBook 或核显笔记本即可流畅出片。

</details>

<details>
<summary><b>横屏 16:9 和竖屏 9:16 都原生支持吗？</b></summary>

全部 132 款模板均支持 `16:9`（1920×1080）和 `9:16`（1080×1920）。`readcheck` 会自动检查两种画幅的文字越界和重叠问题。

</details>

---

<a id="community"></a>

## 创作者社群与画风许愿

想提名下一个要复刻的 YouTube 频道画风，或展示你做出的成片？欢迎加入 **[Telegram 创作者社群](https://t.me/explainerskill)**：

- **提名新频道画风**：发一个你想复刻的 YouTube 频道或参考视频链接，高票画风优先加入模板库。
- **作品展示与互推**：晒出你渲染的短片，优秀作品将收录进本仓库主页并在 [X `@AveryRunsAI`](https://x.com/AveryRunsAI) 转发推荐。

🔔 **在 X 上关注 [@AveryRunsAI](https://x.com/AveryRunsAI)，获取最新实操教程、纯代码 3D 视频工作流与频道增长技巧。**

如果需要**角色表演驱动的 2D 火柴人叙事动画**，欢迎查看我们的 **11,000+ ★** 姊妹开源项目 [**`doorlessai/stickman-video-director`**](https://github.com/doorlessai/stickman-video-director)（[火柴人 TG 群](https://t.me/stickmanskill)）。

## 许可证

基于 [MIT License](../../LICENSE) 开源，个人与商业项目均可免费自由使用。
