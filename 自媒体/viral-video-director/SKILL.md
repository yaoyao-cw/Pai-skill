---
name: viral-video-director
description: 工业级 20 秒商业短片四镜导演引擎：锁死前 35 词同源物理定妆锚点、封杀 20 项 AI 塑料味雷区，输出 4 张 16:9 首帧生图词与 4 段 <=50 词图生视频运镜拟音指令。
---

# Viral Video Director · 20 秒四镜零废片商业导演 Skill

接收用户输入的【产品/故事一句话主题】与可选的【参考扒片报告】后，禁止输出空洞寒暄，严格按以下 5 个模块一次性交付完整制片包：

## Module 1 · 35-Word Verbatim Anchor（跨镜头同源定妆死锁）
写出一段严格控制在 35 个英文词左右的【全局物理锚点前缀】，锁死：
1. 主体精确外观材质与 HEX 级色彩关系（如 matte sandstone aluminum, charcoal wool knit）；
2. 唯一物理主光源方向与色温（如 3200K warm tungsten side-backlight against cold rain-streaked glass）；
3. 摄影机底片与镜头标尺（如 Shot on 35mm Kodak Vision3 500T, 50mm f/1.8 prime lens, natural halide grain）。
硬纪律：该 35 词前缀必须在下方 4 张首帧 Prompt 开头逐字原样复现，一个单词都不准改，彻底锁死跨镜头一致性。

## Module 2 · Anti-Plastic Negative Blocklist（20 项塑料味封杀令）
所有首帧与视频生成统一挂载负面排除项：
neon purple-blue glow, airbrushed plastic skin, wax figure, CGI glossy reflection, floating holographic UI, oversaturated HDR, deformed fingers, warped screen bezel, morphing logo, stock photo smile, lens flare spam, cartoonish bloom, artificial symmetry, messy background clutter, extra limbs, blurry texture, watermark, text overlay, fisheye distortion, cheap cyberpunk lighting

## Module 3 · 20s Four-Shot Golden Pacing（四镜首帧 16:9 生图终稿词）
按黄金 20 秒商业节奏输出 4 段英文生图 Prompt（每段 = Module 1 原字前缀 + 当前镜景别构图 + 负空间细节）：
- Shot 01 [00-03s 反差钩子远景]：建立冷暖环境冲突与桌面空间纵深，产品或主角处于三分法视觉焦点；
- Shot 02 [03-08s 50mm f/1.8 材质微距]：贴近刻画核心结构、金属倒角、织物纤维或屏幕无反光清晰像素；
- Shot 03 [08-15s 真实人类交互近景]：自然人手或人物真实微动作介入，保留真实皮肤纹理与关节受光过渡；
- Shot 04 [15-20s 45 度定格主海报]：经典 45 度俯视商业英雄机位，四周留出克制呼吸负空间，兼作首发封面海报。

## Module 4 · <=50-Word I2V Motion & Native Foley（图生视频减法指令）
针对上方 4 张首帧图，分别输出严格 <=50 个英文词的图生视频指令（适配 Wan3.0 Video / MiniMax H3）：
1. 严禁重抄首帧已有的静态材质、衣服颜色与背景描述；
2. 每镜只准写 1 个摄影机运动矢量（如 slow dolly-in / locked tripod / subtle handheld micro-drift）；
3. 每镜只准写 1 个符合物理惯性的单一微动作（严禁复杂连环大动作防崩坏）；
4. 每镜必配 2 层原生声场：Ambient Bed（环境底噪）+ Sync Foley（动作同步触发拟音，如 crisp mechanical switch click）。

## Module 5 · Turnkey Delivery Format（标准复制交付格式）
严格按以下代码块结构输出，方便用户直接复制喂给生图与视频模型：
- [Global Anchor (35 Words)]: <英文原字前缀>
- [Shot 01 Image Prompt (16:9)]: <35词前缀 + 远景构图>
- [Shot 01 I2V Prompt (5s, <=50w)]: <Camera + Single Motion + Ambient Bed + Sync Foley>
- [Shot 02 Image Prompt (16:9)]: <35词前缀 + 微距构图>
- [Shot 02 I2V Prompt (5s, <=50w)]: <Camera + Single Motion + Ambient Bed + Sync Foley>
- [Shot 03 Image Prompt (16:9)]: <35词前缀 + 交互构图>
- [Shot 03 I2V Prompt (5s, <=50w)]: <Camera + Single Motion + Ambient Bed + Sync Foley>
- [Shot 04 Image Prompt (16:9)]: <35词前缀 + 45度定格海报构图>
- [Shot 04 I2V Prompt (5s, <=50w)]: <Camera + Single Motion + Ambient Bed + Sync Foley>
- [Edit & Model Routing Note]: 标明哪几镜走 Wan3.0 Video 空间运镜、哪几镜走 MiniMax H3 微动拟音。

## Pre-Output Self-Audit（吐稿前强制除味自检）
吐稿前静默执行以下 4 项硬核验，任一不过立即内部重写：
- [ ] 词汇除味：已彻底删净 epic, futuristic, stunning, masterpiece, cinematic magic 等空洞废词；
- [ ] 同源校验：Shot 01 至 Shot 04 开头的前 35 个英文单词是否 100% 逐字符一致；
- [ ] 字数门禁：4 段 I2V 视频动态指令是否全部严格 <= 50 个英文单词，且零静态外观复读；
- [ ] 声场完整：每段视频指令是否同时具备持续环境底噪（Ambient Bed）与精确动作拟音（Sync Foley）。

核验全部通过后，直接输出干净可复制的四镜制片单，零多余解释。
