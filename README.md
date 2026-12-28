# Pai-skill

PAI 的 agent skill 仓库。按领域分目录存放可被 Grok / Claude / 其他 coding agent 加载的 `SKILL.md`。

## 目录

```
设计和UI/
  design-md/                      把品牌判断写成 design.md，约束 CSS primitives，避免通用 SaaS 布局
  holo-card/                      从图片生成可交互全息卡（LerSent001）
  answer-me-with-html/            复杂解释做成一页 HTML（QingYunA；模型写稿，CLI 渲染）
  archify/                        想法或代码库画成可交互架构图（tt-a1i，MIT，v3.0.1）
  jakubkrehel-skills/             界面设计工程技能集合（UI/字体/颜色/无障碍/布局/文案 + review 工作流；jakubkrehel）
  anatomy/                        一句话生成精细可交互等距机械图（物体即解释；SVG + WebGL / 3D；wheresryan22）
  colorfigures/                   用自然语言生成手绘等距、可旋转、可透视、带标注与交互的日常物件 HTML 插图（April Zhu，MIT；基于 ISO-GLOW / iso-figure）
  tinycharts/                     手绘等距风格的可交互状态图 / 过程图（April Zhu，免费版 9 种图类型；个人非商用）
  hand-drawn-styles/              内置 22 种手绘画风配方 + 3.1 稳定版，输出可复制的生图提示词（不生图；threerocks，MIT）
  huashu-design/                  花叔Design：HTML 做原型/PPTX/动画/信息图 + 设计评审，先出三方向（alchaincyf，MIT）
  fantastic-posters/              31 种风格海报生成（GPT Image 2，自动选风格；robonuggets，MIT）
  motionsites-web-builder/        MotionSites 电影感落地页/hero（高赞样例+媒体架+截图自检；Motionsites-AI，MIT+媒体条款）
  brands-design-md/               品牌 DESIGN.md / tokens 参考库（ricocc，无 SKILL.md）
  ux-ui-agent-skills/             UX/UI 指令层：DTCG token + 19 个 Claude skill（plugin87）
  emilkowalski-skills/            设计师/工程师 UI 与动画 skill 包（emilkowalski，13 个）
  stageshow/                      帮 agent 做出更像真产品的假 UI 静图/光标动画/bento（Benji Taylor，MIT）
  animal-island-ui-style/         岛风 React UI 组件库的可安装风格 skill（guokaigdg，MIT，v4.0.2 @ 36096d91）
  animation-principles/           Disney 12 原则动画 skill 市场：144 个 Claude Code skill，分 12 类（dylantarre，MIT）
  gif-factory/                    GIF 工厂：表情包、光栅卡、动态海报、动态签名、电影片头（40 种字体）、动态绘本、品牌短片（WoYun520 / Levi 卧云，MIT）
品牌IP与形象/
  ip-as-logo/                     极简圆角吉祥物方图（s1dashu，MIT）
  personal-ip-image-pack/         授权照片转个人卡通 IP（DoraRabbitYan）
  ip-character-designer/          动漫 IP 全案 / 日系轻漫画（Beatatata，MIT）
  pai-infinite-loop-ip/           Pai 无限循环人设质量锁与出图流程（本仓库）
  ip_illustration_for_yourself/   萌粒风个人 IP 全套（EverettFish）
  avatar-forge-skill/             风格锁定头像 AvatarForge（SeasonXue，MIT）
  Punk-Skill/                     punk-avatar + punk-cover（adrianpunk）
购物/
  taobao-buy/                     淘宝下单与限时抢购：真实鼠标选规格、整点立即购买、验证码与付款交接
知识库管理/
  bookmark-digest/                X 书签 → fail-closed agent inbox（runesleo）
  afu-llm-todo/                   管家阿福 Inbox → Wiki → Todo Card → Calendar（LearnPrompt）
  nihaixia/                       倪海厦视角的中医经方 Skill（六经辨证；伤寒/金匮/内经/本草/针灸 + 医案；jangviktor-web；无 LICENSE 文件，README 标 MulanPSL-2.0）
自媒体/
  Easel/                          OpenClaw 自媒体 skill 包（ZJU-REAL）
  hypit/                          用参考视频/brief 做可改可复用的视频生产（hypit-ai）
  wedding-video-guided-wizard/    14 步婚礼真实故事视频引导式 Skill（aaronyi97）
  summer-swimsuit-candid-pov/     成年人物夏季泳装 POV 抓拍提示词（huangguoyang）
  native-subtitle-quote-image/    原生字幕拼图：真实帧做成 3:4 社交长图（chengyi-ai）
  yichen-jianying-edit/           剪映无界面草稿生成/修改与可选原生导出（mcncarl/yichen-skills；私有核心另装）
  cy-carousel/                    AI 科技类小红书图文轮播（封面＋10 页，真实素材 + 手排；chengyi-ai）
  openzine/                       PDF 或图片文件夹转 3D 翻页电子书（独立 HTML，离线可用；JosssphZhou）
  handraw-style/                  手绘风格编号画廊与双语提示词 Skill（329 风格 + 165 排版 + 36 单色；yang0）
  shouzhuo-sfx-skill/             守拙 SFX：读取动画代码，为自媒体和口播视频的动效自动合成配音效（Shouzhuo03，MIT，v0.1.0 @ ef093457）
  xiaoer-wx-svg/                  公众号纯 SVG 动效长图 skill（Jane-xiaoer / 小耳，MIT + NOTICE 附加条款，@ 443b48d5；能力为上游自称，未运行验证）
  maitian-publish/                成片→多平台发布素材/工程（CzzzzzzJ/mdldm-maitian，仅 skill 包）
  live-panel-skill/               一份 JSON 生成动态架构图：终端风常驻动画/浅色信息图，导出 mp4 或实时网页（ythx-101）
  cinetty/                        一份 project.yaml 生成在终端里播放的架构动画（6 个成品模板；JosssphZhou，MIT）
Skills工具/
  luban/                          鲁班：打磨可传播的 Skill 资产（LearnPrompt）
  kitter/                         Kitter CLI skill 库管理（what1f）
  stringers/                      独立开发全流程 skill：设计/动效/付费墙/ASO/预检/广告 + 市场 MCP（komako-workshop，MIT）
  haiming-app-monetization/       App 商业化：onboarding / 付费墙 / 套餐评估（HammingDev）
  browser-capture/                浏览器 CDP + Hook 抓包与逆向 skill / CLI（duwqijlk，MIT；能力为上游自称，未作运行验证）
```

## 安装

把某个 skill 目录拷到 agent 的 skills 路径，例如：

```bash
cp -R 设计和UI/design-md ~/.grok/skills/design-md
cp -R 设计和UI/holo-card ~/.grok/skills/holo-card
cp -R 设计和UI/emilkowalski-skills/snapshot-2026-09-15/skills/emil-design-eng ~/.grok/skills/emil-design-eng
cp -R 自媒体/hypit ~/.grok/skills/hypit
cp -R 设计和UI/answer-me-with-html ~/.grok/skills/answer-me-with-html
cp -R 设计和UI/archify ~/.grok/skills/archify
cp -R 设计和UI/jakubkrehel-skills ~/.grok/skills/jakubkrehel-skills
cp -R 设计和UI/anatomy ~/.grok/skills/anatomy
cp -R 设计和UI/colorfigures ~/.grok/skills/colorfigures
cp -R 设计和UI/tinycharts ~/.grok/skills/tinycharts
cp -R 设计和UI/hand-drawn-styles ~/.grok/skills/hand-drawn-styles
cp -R 设计和UI/huashu-design ~/.grok/skills/huashu-design
cp -R 设计和UI/fantastic-posters ~/.grok/skills/fantastic-posters
cp -R 设计和UI/motionsites-web-builder ~/.grok/skills/motionsites-web-builder
cp -R 设计和UI/stageshow ~/.grok/skills/stageshow
cp -R 设计和UI/animal-island-ui-style ~/.grok/skills/animal-island-ui-style
cp -R 设计和UI/animation-principles ~/.grok/skills/animation-principles
cp -R 设计和UI/gif-factory ~/.grok/skills/gif-factory
cp -R 品牌IP与形象/pai-infinite-loop-ip ~/.grok/skills/pai-infinite-loop-ip
cp -R 品牌IP与形象/avatar-forge-skill ~/.grok/skills/avatar-forge-skill
cp -R 品牌IP与形象/Punk-Skill/skills/punk-avatar ~/.grok/skills/punk-avatar
cp -R 购物/taobao-buy ~/.grok/skills/taobao-buy
cp -R 知识库管理/bookmark-digest ~/.grok/skills/bookmark-digest
cp -R 知识库管理/afu-llm-todo ~/.grok/skills/afu-llm-todo
cp -R 知识库管理/nihaixia ~/.grok/skills/nihaixia
cp -R 自媒体/yichen-jianying-edit ~/.grok/skills/yichen-jianying-edit
cp -R 自媒体/cy-carousel ~/.grok/skills/cy-carousel
cp -R 自媒体/openzine ~/.grok/skills/openzine
cp -R 自媒体/handraw-style ~/.grok/skills/handraw-style
cp -R 自媒体/shouzhuo-sfx-skill/shouzhuo-sfx ~/.grok/skills/shouzhuo-sfx
cp -R 自媒体/xiaoer-wx-svg ~/.grok/skills/xiaoer-wx-svg
cp -R 自媒体/maitian-publish ~/.grok/skills/maitian-publish
cp -R 自媒体/live-panel-skill ~/.grok/skills/live-panel-skill
cp -R Skills工具/luban ~/.grok/skills/luban
cp -R Skills工具/kitter ~/.grok/skills/kitter
cp -R Skills工具/stringers/skills/stringers ~/.grok/skills/stringers
cp -R Skills工具/haiming-app-monetization ~/.grok/skills/haiming-app-monetization
cp -R 自媒体/native-subtitle-quote-image ~/.grok/skills/native-subtitle-quote-image
cp -R Skills工具/browser-capture ~/.grok/skills/browser-capture
```

新开一轮对话后才会被发现。
