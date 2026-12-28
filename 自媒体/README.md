# 自媒体

内容生产、分发、账号运营相关 skill。

## Skills

| 目录 | 用途 | 来源 |
| --- | --- | --- |
| `Easel/` | OpenClaw 自媒体 skill 包（优先 `skills/openclaw`） | [ZJU-REAL/Easel](https://github.com/ZJU-REAL/Easel) |
| `hypit/` | 参考视频/brief → 可改可复用的视频生产（只收 `skills/hypit`） | [hypit-ai/hypit](https://github.com/hypit-ai/hypit) |
| `wedding-video-guided-wizard/` | 14 步婚礼真实故事视频引导式 Skill | [aaronyi97/wedding-video-guided-wizard](https://github.com/aaronyi97/wedding-video-guided-wizard) |
| `summer-swimsuit-candid-pov/` | 成年人物夏季泳装、男友/朋友 POV 自然抓拍提示词（只交提示词） | [huangguoyang/summer-swimsuit-candid-pov](https://github.com/huangguoyang/summer-swimsuit-candid-pov) |
| `native-subtitle-quote-image/` | 真实视频帧做成 3:4 社交字幕长图；原生不重绘、脚本不冒充 | [chengyi-ai/native-subtitle-quote-image](https://github.com/chengyi-ai/native-subtitle-quote-image) |
| `yichen-jianying-edit/` | 匹配版剪映上无界面生成/修改原生草稿，或按明确要求导出原生 MP4 | [mcncarl/yichen-skills](https://github.com/mcncarl/yichen-skills/tree/main/yichen-jianying-edit) |
| `qiaomu-download/` | 通用在线视频下载与媒体提取（yt-dlp） | [joeseesun/qiaomu-download](https://github.com/joeseesun/qiaomu-download) |
| `post-production-skill/` | Seedance 2.5 后期 VFX / 转场提示词 | [huangbai-AI/post-production-skill](https://github.com/huangbai-AI/post-production-skill) |
| `autoclip/` | 高光剪辑产品的 Agent Skill 入口（不含完整产品） | [zhouxiaoka/autoclip](https://github.com/zhouxiaoka/autoclip) |
| `cy-carousel/` | AI 科技类小红书图文轮播（封面＋10 页，真实素材 + 手排） | [chengyi-ai/cy-carousel-skill](https://github.com/chengyi-ai/cy-carousel-skill) |
| `openzine/` | PDF 或图片文件夹转可翻页 3D 电子书（独立 HTML，离线可用） | [JosssphZhou/openzine](https://github.com/JosssphZhou/openzine) |
| `shouzhuo-sfx-skill/` | 守拙 SFX：读取动画代码，为自媒体和口播视频的动效自动合成并搭配同步音效，输出立体声 WAV/时间表，可合入 MP4（skill 在 `shouzhuo-sfx/`；MIT；能力为上游自称，未运行验证） | [Shouzhuo03/Shouzhuo-SFX-skill](https://github.com/Shouzhuo03/Shouzhuo-SFX-skill) |
| `xiaoer-wx-svg/` | 公众号纯 SVG 动效长图（小耳公众号SVG；Jane-xiaoer，MIT + NOTICE 附加条款；能力为上游自称，未运行验证） | [Jane-xiaoer/xiaoer-wx-svg](https://github.com/Jane-xiaoer/xiaoer-wx-svg) |
| `maitian-publish/` | 成片整理成 B站/小红书/抖音/视频号/YouTube/X/IG 发布素材与工程，交给麦田分发 | [CzzzzzzJ/mdldm-maitian](https://github.com/CzzzzzzJ/mdldm-maitian) |
| `live-panel-skill/` | 一份 JSON 生成动态架构图：终端风常驻动画或浅色动态信息图，导出 H.264 mp4 或实时网页 | [ythx-101/live-panel-skill](https://github.com/ythx-101/live-panel-skill) |
| `cinetty/` | 一份 project.yaml 生成在终端播放的架构动画（6 个成品模板；需 Python 3.12+、Make） | [JosssphZhou/cinetty](https://github.com/JosssphZhou/cinetty) |

## 安装

把需要的子 skill 拷到 agent skills 路径，例如：

```bash
cp -R 自媒体/Easel/skills/openclaw/card-xiaohongshu ~/.grok/skills/card-xiaohongshu
cp -R 自媒体/native-subtitle-quote-image ~/.grok/skills/native-subtitle-quote-image
cp -R 自媒体/yichen-jianying-edit ~/.grok/skills/yichen-jianying-edit
cp -R 自媒体/cy-carousel ~/.grok/skills/cy-carousel
cp -R 自媒体/openzine ~/.grok/skills/openzine
cp -R 自媒体/shouzhuo-sfx-skill/shouzhuo-sfx ~/.grok/skills/shouzhuo-sfx
cp -R 自媒体/xiaoer-wx-svg ~/.grok/skills/xiaoer-wx-svg
cp -R 自媒体/maitian-publish ~/.grok/skills/maitian-publish
cp -R 自媒体/live-panel-skill ~/.grok/skills/live-panel-skill
cp -R 自媒体/cinetty ~/.grok/skills/cinetty
```
