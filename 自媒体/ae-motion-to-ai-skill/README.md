# ae-motion-to-ai-skill

**以前做条像样的片头，或者修个穿帮镜头，都绕不开 After Effects。**

现在我把 10 个高频后期和救片效果放进了 AI 剪辑台。只要说清要求，或者直接框选，就能出可编辑的时间线。

**这 10 套指令、局部框选的写法和交片检查清单，我都帮你整理在这里了，直接拿走！**

## 里面有什么

| 效果 | 指令 |
| --- | --- |
| 穿越机快切卡点，框选改色 | [01](templates/01-autocut-and-local-recolor.md) |
| Logo 光轨描边与星尘拖尾 | [02](templates/02-logo-stroke-glow-intro.md) |
| 四向机械快门转场 | [03](templates/03-shutter-split-transition.md) |
| 动态数据图卡与同步字幕（芯片画面为视觉示意） | [04](templates/04-talking-head-data-card.md) |
| 液态铬字片头（FLOVA KODA） | [05](templates/05-liquid-chrome-title.md) |
| 巨浪流体大字 | [06](templates/06-dynamic-kinetic-typography.md) |
| 柱后遮罩显字 | [07](templates/07-foreground-mask-text.md) |
| 一堆原片自动挑镜重剪 | [08](templates/08-smart-cut-from-raw-footage.md) |
| 雨夜招牌改字，头发照样挡住新字 | [09](templates/09-sign-text-replace.md) |
| 霓虹牌去乱码 | [10](templates/10-neon-gibberish-removal.md) |

每一套都有中文指令和英文译文，也写了以前在 AE 里要怎么折腾、什么情况要小心。文章里放的是精简版，这里的更完整。

另外还有两份：

- [交片检查清单](checklists/qa-checklist.md)：交片之前照着看一遍、听一遍。
- [积分和耗时明细](examples/benchmark-template.md)：每一条花了多少，都在里面。这是我单次跑出来的结果，不代表官方报价。

## 怎么用

**第一次用，先记住这 5 步：**

1. **先定标准。** 找一段 AE 模板预览，或者自己画张排版示意，让工具先看见及格线。
2. **人先搭骨架。** 自己先挑镜头、定切点，拼成无字底片。
3. **参考和底片分开喂。** 指令写死「底片原速全长、参考只学风格严禁入片」。
4. **片子要讲内容，数据用自己的。**
5. **局部微调，一次只改一处或两三秒。** 其余画面、剪辑和声音不需要再改。

然后打开上面任意一套指令，把方括号里的文件名、文字和秒数换成你自己的，就能直接抄。

我是在 Flova Koda 里做的，没有 Koda 也可以用，这套方法和检查清单放到别的 AI 剪辑工具里一样适用。

## 怎么装

先下载到本地：

```bash
git clone https://github.com/huangserva/ae-motion-to-ai-skill.git
```

然后复制到你用的工具里，选一个就可以：

```bash
# Claude Code
mkdir -p ~/.claude/skills && cp -r ae-motion-to-ai-skill ~/.claude/skills/

# Codex、Antigravity
mkdir -p ~/.agents/skills && cp -r ae-motion-to-ai-skill ~/.agents/skills/
```

装好以后，直接跟它说「帮我做一个液态金属字的片头」，它就会照着里面的写法来。

## English

Ten post-production and shot-rescue effects that used to need After Effects, turned into ready-to-copy prompts for AI video editors. Each card has the original Chinese prompt, an English translation, and notes on where it still falls short. Works as an Agent Skill in Claude Code, Codex and Antigravity. Tested in Flova Koda, but the workflow and the QA checklist are not tied to it.

## 协议

[MIT](LICENSE)。里面提到的 Envato 链接只是公开预览页，用来参考风格，仓库里没有放任何付费素材。
