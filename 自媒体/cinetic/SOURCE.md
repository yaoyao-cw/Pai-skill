# Source

- 来源：用户 yao yao 于 2026-12-24 在对话中发来的 X 帖子，要求「收藏下这个」：https://x.com/goan999999/status/2135308328771469465 （作者 @goan999999，帖子介绍 Cinetic v3，称其为开源动效视频制作 Skill，MIT 协议）
- 上游仓库：https://github.com/Leonxlnx/cinetic
- 上游描述：Cinetic v3 是面向 coding agent（Codex、Claude Code 等）的动效设计 skill。给一段创意描述，协助完成脚本、分镜、动态排版、视觉特效、音乐卡点和成片渲染，交付 MP4 以及可编辑的源代码。
- 归档提交（HEAD，main）：3f7836b6b7b49f09c4b9768d8930b1ca8004164b
  - 提交说明：Merge pull request #30 from Leonxlnx/docs/github-sponsors
  - 提交时间：2026-12-19 16:40 ET（美东时间；2026-12-20 05:40 北京时间；git 显示 2026-12-19 22:40:49 +0100）
  - 提交链接：https://github.com/Leonxlnx/cinetic/commit/3f7836b6b7b49f09c4b9768d8930b1ca8004164b
- 最新标签：v3.0.0（指向提交 ba59853731b5c1a8053fcdc979120f62921ce040，是 HEAD 的祖先；HEAD 在其后多了两个仅涉及 README 赞助信息的提交）
- 默认分支：main
- 许可证：MIT License（LICENSE 及 skills/*/LICENSE.txt 均载明 Copyright (c) 2026 Leonxlnx）
- 作者：Leonxlnx（Leon Lin）
- 包含的 skill（仓库根目录无 SKILL.md）：
  - `skills/cinetic-studio/SKILL.md`（frontmatter name: `cinetic-studio`）：Cinetic v3 主推 skill，用于制作发布广告、产品更新、功能短片、视觉文章、动态图形、动态 UI、动态字体和 VFX；默认 1920×1080、60 fps，带音乐和音效设计。
  - `skills/cinetic/SKILL.md`（frontmatter name: `cinetic`）：Cinetic 2 Remotion 套件（`skills/cinetic/kit/`），用于已有 Cinetic 项目或明确要求 Cinetic 2 动效库的请求。
- 安装命令（上游 README）：
  ```sh
  npx skills add Leonxlnx/cinetic --skill cinetic-studio
  ```
  Cinetic 2 套件的安装命令（docs/setup.md）：`npx skills add Leonxlnx/cinetic --skill cinetic`
  另有 Codex / Claude Code 插件方式，同时包含 Studio 和 Cinetic 2 Remotion 套件。
- 分类：Pai-skill「自媒体」。它是视频/动效成片制作类 skill，与同在「自媒体」的 cinetty（JosssphZhou/cinetty，名字相近但为不同项目）、post-production-skill、wedding-video-guided-wizard、shouzhuo-sfx-skill 同类；「设计和UI」下主要是 UI 设计、海报、界面动效原则类 skill。
- 易混说明：Pai-skill「自媒体/cinetty」是另一个仓库 JosssphZhou/cinetty，不是本项目。
- 归档日期：2026-12-24（America/New_York，美东时间）
- 本归档只做只读克隆和静态检查，未安装或运行该 skill，未执行仓库内任何脚本、构建命令或 hooks；上游关于效果、性能的陈述均未验证。
- 云盘本目录文件：`cinetic-3f7836b6b7b4.zip`（上游 HEAD 的 `git archive` 快照，约 2.0 MB，共 451 个文件）、`SKILL.md`（`skills/cinetic-studio/SKILL.md` 原样副本）、`SKILL-cinetic.md`（`skills/cinetic/SKILL.md` 原样副本）、本 `SOURCE.md`。
- GitHub 上的 Pai-skill 收录放入 `自媒体/cinetic/`，保持上游仓库内部结构，另加 SOURCE.md。
