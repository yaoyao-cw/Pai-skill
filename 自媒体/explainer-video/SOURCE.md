# Source

- 来源：用户 yao yao 于 2026-12-24 在对话中发来的演示页链接，要求「收藏一下」：https://doorlessai.github.io/explainer-video/
- 上游仓库：https://github.com/doorlessai/explainer-video
- 上游描述：Explainer Video 是面向 coding agent（Claude Code、OpenAI Codex、Google Antigravity、Cursor 等）的开源纯代码动效 / 解说视频制作 skill。用 Three.js、WebGL 和 Canvas 复刻 100+ 热门 YouTube 解说频道的视觉风格（Vox、Kurzgesagt、Fern、3Blue1Brown 等），另含开发者 3D 发布片、CLI 演示和 Shorts 模板，本地渲染 1080p MP4（配音、字幕、音效），无需付费 AI 视频生成。
- 归档提交（HEAD，main）：2bb84a407dbe7786ad60a839d05f4fae7e08519c
  - 提交说明：Keep GitHub clone targets separate from package names and preserve quoted descriptions
  - 提交时间：2026-12-23 21:51 ET（美东时间；2026-12-24 10:51 北京时间；git 显示 2026-12-24 10:51:36 +0800）
  - 提交链接：https://github.com/doorlessai/explainer-video/commit/2bb84a407dbe7786ad60a839d05f4fae7e08519c
- 标签：上游没有 git 标签；`package.json` / `plugin.json` 版本号为 4.0.0
- 默认分支：main
- 许可证：MIT License（LICENSE 载明 Copyright (c) 2026 Crazy Mei (@CrazyKaomei / github.com/kaomei)）
- 作者：Crazy Mei（@CrazyKaomei）
- 包含的 skill：共 1 个 SKILL.md
  - `skills/explainer-video/SKILL.md`（frontmatter name: `explainer-video`）：Explainer Video Studio 主 skill。5 步制作流程（定位引擎与选风格/画幅 → 留存优先的旁白与分镜 → 配音字幕 → 渲染 → 双画幅 QA），支持 16:9（1920×1080）和 9:16（1080×1920），附独立缩略图/封面工作流。参考资料在 `skills/explainer-video/references/`（director-playbook、retention-hooks、style-catalog、audio-tts-guide、dual-aspect-qa、thumbnails），脚本在 `skills/explainer-video/scripts/`。
- 模板概况：`styles/` 下 132 个风格模板（每个含 STYLE.md 和 demo），按 8 个分类组织，索引见 `styles/INDEX.md`；渲染引擎在 `core/`（runtime、render、audio、mcp 等）；演示站源码在 `docs/`（即上方演示页）。
- 安装命令（上游 README）：
  - 交给 agent 的安装提示：`Help me install https://github.com/doorlessai/explainer-video — clone it, run npm install, connect skills/explainer-video, and read SKILL.md.`
  - skills.sh 一行安装：
    ```sh
    npx skills add doorlessai/explainer-video
    ```
  - 手动克隆：`git clone https://github.com/doorlessai/explainer-video.git && cd explainer-video && npm install`；Antigravity 用 `agy plugin install .`，Claude Code / Codex / Cursor 可把 `skills/explainer-video` 软链到各自 skills 目录。
- 分类：Pai-skill「自媒体」。它是视频/动效成片制作类 skill，与同在「自媒体」的 cinetic、cinetty、post-production-skill、shouzhuo-sfx-skill 同类。未新建顶级分类。
- 归档日期：2026-12-24（America/New_York，美东时间）
- 本归档只做只读克隆和静态检查，未安装或运行该 skill，未执行仓库内任何脚本、构建命令或 hooks；上游关于效果、成本的陈述均未验证。

## 云盘本目录文件

上游 HEAD 的 `git archive` 快照 `explainer-video-2bb84a407dbe.zip` 约 204.8 MB（205 MB），超过云盘上传 100 MB 限制，因此按字节切成 3 个分卷上传（`split -b 90M`）：

| 文件 | 大小（字节） | SHA-256 |
| :--- | ---: | :--- |
| `explainer-video-2bb84a407dbe.zip.part00` | 94371840 | 0be5cd9c70112e7b218cb220e242d01917d1e2863cff8ea7c23711aa6a5f2d12 |
| `explainer-video-2bb84a407dbe.zip.part01` | 94371840 | c3658321f28055f944ac78c1574a8b80b7f6e95b033178489a0cf88266eae2bc |
| `explainer-video-2bb84a407dbe.zip.part02` | 16060770 | bcbad9c3a323b91945ff8be5bc683fe513ccb965505c1bebc2f30787a4d63359 |
| 合并后的 `explainer-video-2bb84a407dbe.zip` | 204804450 | 8ffb32474c7702fc0e8a23a0753cad65bf630634478261f4c5362eadb296caa9 |

合并方法（按顺序拼接）：

```sh
cat explainer-video-2bb84a407dbe.zip.part00 explainer-video-2bb84a407dbe.zip.part01 explainer-video-2bb84a407dbe.zip.part02 > explainer-video-2bb84a407dbe.zip
sha256sum explainer-video-2bb84a407dbe.zip   # 应为 8ffb3247...caa9
unzip explainer-video-2bb84a407dbe.zip
```

另有：
- `SKILL.md`：`skills/explainer-video/SKILL.md` 原样副本（SHA-256 1196fae01522d265d2e1adbaa072177898f85dba7a30d36a60e52d55a34374de）
- `UPSTREAM-README.md`：上游 `README.md` 原样副本（SHA-256 cec5bf76c42a9e8ba3aa105e1e341fd6e55efdd792175d7cbe69211f31387d22）
- 本 `SOURCE.md`

GitHub 上的 Pai-skill 收录放入 `自媒体/explainer-video/`，保持上游仓库内部结构（完整树，最大单文件约 15.5 MB，未超 GitHub 100 MB 限制），另加 SOURCE.md。
