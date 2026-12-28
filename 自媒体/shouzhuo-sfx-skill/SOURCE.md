# Source

- 来源：用户 yao yao 在对话中发来的截图（2026-12-09），截图作者 守拙 Shouzhuo，画面写着「开源在这个仓库 / Shouzhuo03/Shouzhuo-SFX-skill / 发给你的Ai」。截图原帖链接未提供。
- 上游仓库：https://github.com/Shouzhuo03/Shouzhuo-SFX-skill
- 上游描述：读取动画代码，为自媒体和口播视频自动合成并搭配动效音效的 Agent Skill。
- 归档提交：ef093457066554da4afbbdcc1d3f03b925de54ac
  - 提交说明：Add four playable sound previews
  - 提交时间：2026-12-04 04:46 AM ET（2026-12-04 17:46 北京时间；git 显示 2026-12-04 17:46:46 +0800）
  - 提交链接：https://github.com/Shouzhuo03/Shouzhuo-SFX-skill/commit/ef093457066554da4afbbdcc1d3f03b925de54ac
- 标签：v0.1.0（指向同一提交）
- 默认分支：main
- 许可证：MIT License（LICENSE 文件载明 Copyright (c) 2026 Shouzhuo SFX Skill contributors；代码和音频均 MIT）
- 作者 / 出品：守拙 Shouzhuo（GitHub Shouzhuo03）
- 内置 agent skill：`shouzhuo-sfx/SKILL.md`（frontmatter name: `shouzhuo-sfx`），面向固定时间轴的代码动画视频（HTML/CSS、GSAP、Three.js、Canvas 或已导出 MP4），内置 Click、Type、Select、Whoosh 四个零依赖 Python 程序化合成引擎；仓库根目录无 SKILL.md。
- 使用方式（上游 README）：让支持 Skills 的 Agent 加载 `shouzhuo-sfx/` 目录；或用 Python 3.9+ 直接运行示例：
  `python3 shouzhuo-sfx/scripts/render_sfx.py shouzhuo-sfx/examples/ui-actions.json --out output/demo.wav`
  输出立体声 WAV 和时间表；合入 MP4 需要 FFmpeg 和 FFprobe。`downloads/` 另有 4 个演示合集 WAV 和 16 个单条动作 one-shot WAV（48 kHz、16-bit 立体声）。上游 README 未给出 `npx skills add` 之类的一键安装命令。
- 分类：Pai-skill「自媒体」（上游自述面向自媒体和口播视频的动效配音，与 xiaoer-wx-svg 等视频/内容创作类 skill 同属内容生产）。
- 归档日期：2026-12-09（America/New_York，美东时间；对应北京时间 2026-12-10）
- 本归档未安装或运行该 skill，未执行仓库 hooks 或 Python 脚本，未生成或试听任何音效；上游关于动作识别、波峰对齐、合成效果等陈述均未验证。
- GitHub 上的 Pai-skill 收录放入 `自媒体/shouzhuo-sfx-skill/`，保持上游仓库内部结构；完整字节级快照以本目录 `Shouzhuo-SFX-skill-ef0934570665.zip` 为准（SHA-256 见 SHA256SUMS）。
