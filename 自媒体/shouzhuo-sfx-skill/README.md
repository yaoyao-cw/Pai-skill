# Shouzhuo SFX Skill

读取动画代码，为自媒体和口播视频里的动效自动配音效。

<details>
<summary>English</summary>

Shouzhuo SFX Skill reads animation code to find key actions and generate sound effects in sync with the timeline. It focuses on creator videos and talking-head content.

All sounds are synthesized by four built-in engines: Click, Type, Select, and Whoosh. The project plans to cap the number of engines at eight. A focused set gives the agent fewer, better-matched choices and helps keep the results consistent.

Load [shouzhuo-sfx](shouzhuo-sfx/) in a compatible agent. The skill outputs a stereo WAV and a cue sheet, and can add the mix to an MP4 with FFmpeg and FFprobe.

</details>

## 音效预览

GitHub 播放器默认静音，试听时可点扬声器图标打开声音。

**点击 · Click** · [WAV](downloads/demos/mouse_click_sfx_final.wav)

https://github.com/user-attachments/assets/2677f160-0375-4d87-bdc9-fdc75649ff26

**打字 · Type** · [WAV](downloads/demos/typing_sfx_final.wav)

https://github.com/user-attachments/assets/0bd40054-d434-492e-a50c-f98239ff094e

**选中 · Select** · [WAV](downloads/demos/select_sfx_final.wav)

https://github.com/user-attachments/assets/d61330c2-b51c-4f90-85b0-ca591a6e83da

**转场 · Whoosh** · [WAV](downloads/demos/whoosh_sfx_final.wav)

https://github.com/user-attachments/assets/f14ad020-ffdd-469e-aa8b-9cec4c464071

## 工作原理

Skill 从 HTML/CSS、GSAP、Three.js 或 Canvas 等动画代码中识别关键动作和时间点，按动作生成音效并对齐时间轴。

所有音效均由内置合成器生成。目前有点击、打字、选中、转场四个合成器，未来计划最多扩展到八个。控制模型可调用的范围，能减少随意选音，让音色更一致、搭配效果更稳定。

## 使用

让支持 Skills 的 Agent 加载 [shouzhuo-sfx](shouzhuo-sfx/)，再让它分析你的动画并生成音效。也可以用 Python 3.9+ 直接运行示例。

```bash
python3 shouzhuo-sfx/scripts/render_sfx.py shouzhuo-sfx/examples/ui-actions.json --out output/demo.wav
```

输出立体声 WAV 和时间表。合入 MP4 需要 FFmpeg 和 FFprobe。另有 [WAV 素材](downloads/)可直接用于剪辑，代码和音频采用 [MIT 许可证](LICENSE)。
