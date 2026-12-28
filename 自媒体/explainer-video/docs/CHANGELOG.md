# Changelog

## Unreleased

- Browse 132 thumbnails from the video gallery. Open a full-size example, adapt one of 22 compositions to a new subject, or typeset an image locally in landscape or portrait.
- Use the [thumbnail workflow](../skills/explainer-video/references/thumbnails.md) to prepare five headline options, clean artwork briefs and editable exports. Ten examples include 17 text-free illustrations.

## [1.0.0] - 2026-12-04

### Added
- **Core Deterministic Code-Video Engine (`core/`)**:
  - `ExplainerStage` dual-aspect (`16:9` 1920×1080 & `9:16` 1080×1920) canvas/WebGL runtime with anti-slideshow virtual camera, kinetic captions, chapter progress rail, and live scrubbable preview HUD (`player.js`).
  - Analytical mass-spring-damper physics, easings, stagger, and seeded noise (`motion.js`).
  - High-craft motion primitives (`primitives.js`): tactile newsprint paper, torn-paper cards, marker highlighters, animated line/bar/candlestick/donut charts, built-in offline vector world map + great-circle route arcs, 2.5D isometric prisms, and flow-graph packets.
  - Headless Chrome (`playwright-core`) frame-exact MP4, animated WebP, and poster renderer (`render-video.mjs`) + one-command film builder (`build-film.mjs`).
  - Automated dual-aspect visual QA (`readcheck.mjs`) checking text frame clearance, pairwise text overlap collisions, and frame motion variance.
  - Broadcast `-14 LUFS` audio pipeline (`core/audio/`): 14 pure-code procedural Foley SFX, 6 ambient musical beds, neural `edge-tts` word-boundary caption alignment (`.srt` + JSON) with offline fallback, and automatic `-9 dB` voice sidechain ducking.
- **32 Pure-Code Explainer Styles Across 8 Visual Stations (`styles/`)**:
  - Station 01 · Editorial & Investigation (`vox-halftone`, `nyt-scrollstory`, `redacted-dossier`, `headline-collage`)
  - Station 02 · Minimalist Philosophy & Essays (`koe-monochrome`, `visualize-value`, `swiss-kinetic`, `zen-ink-paper`)
  - Station 03 · Finance, Markets & Wealth (`bloomberg-terminal`, `neon-wealth`, `empire-timeline`, `versus-arena`)
  - Station 04 · AI, Code & Architecture (`bento-apple`, `neural-blueprint`, `code-walkthrough`, `math-cosmos`)
  - Station 05 · Maps, History & Geopolitics (`geopolitics-map`, `3d-globe-network`, `tactical-radar`, `historical-chronicle`)
  - Station 06 · Science, Space & Teardowns (`kurzgesagt-cosmos`, `engineering-blueprint`, `exploded-3d`, `bio-cell-pulse`)
  - Station 07 · SaaS, Product & UI Motion (`saas-camera-tour`, `cli-hacker-demo`, `chat-story-thread`, `funnel-conversion`)
  - Station 08 · High-Tempo Rankings & Simulations (`tier-list-ranking`, `bar-chart-race`, `crowd-simulation`, `kinetic-manifesto`)
- **Google Antigravity Native Plugin + Cross-Agent Packaging**:
  - `.antigravity-plugin/plugin.json`, `plugin.json`, `mcp_config.json`, and self-contained **Explainer Studio MCP App** (`mcp/server.mjs` + `mcp/studio-app.html`) with `aux_pane` side-panel integration.
  - Open Agent Skills standard (`skills/explainer-video/SKILL.md`), `.claude-plugin/`, and `.cursor-plugin/` manifests.
- **Interactive 60fps GitHub Pages Gallery (`docs/`)** & Light/Dark adaptive bilingual READMEs (`README.md`, `README.zh-CN.md`).
