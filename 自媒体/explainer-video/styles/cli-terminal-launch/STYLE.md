# 19 · Neon Glass CLI & DevTool Launch (`cli-terminal-launch`)

## Aesthetic & Creator Use Case
Built for **open-source maintainers, CLI creators, Rust/TypeScript build tools, and AI coding agents** launching on X, GitHub, and Product Hunt. Plain black terminal screen recordings look flat, low-contrast, and forgettable in fast-scrolling social feeds.

Instead, this style mounts a genuine **Warp / Ghostty frosted-glass terminal (`backdrop-filter: blur(28px)`)** inside `stage.domLayer` over a vivid **macOS Sonoma-inspired indigo/cyan/fuchsia aurora mesh wallpaper**, accented with neon cyan (`#22D3EE`), ultraviolet (`#A855F7`), emerald (`#4ADE80`), and electric yellow (`#FACC15`).

## Color Palette & Lighting Architecture
- **Midnight Indigo Base (`#0B1021`)**: Deep translucent glass substrate (`78%–86%` alpha) that preserves crisp monospace readability while letting aurora blooms glow softly behind the pane.
- **Electric Cyan (`#22D3EE`)**: Primary Warp block border, active CLI package token, and GPU shader sparkline stroke.
- **Ultraviolet Purple (`#A855F7`)**: CLI flag highlights (`--style`), worker thread sparklines, and split-window rim glow.
- **Neon Emerald (`#4ADE80`)**: `[██████████] 100%` completion bars, `EXIT 0` badges, and `✓ Saved out/launch-1080p.mp4` confirmation banners.
- **Solar Gold (`#FACC15`)**: Prompt `$` sigil, millisecond latency readouts (`140ms`, `90ms`, `55ms`), and GitHub Star badges.

## 4-Act Visual Choreography (20s Reference)
1. **Act I · Aurora Glass Terminal & Block Banner (`0.0s–5.0s`)**
   - A full-scale translucent terminal window (`84%` viewport fill) tilts into place with subtle 3D CSS `perspective(1400px)` spring motion over an animated macOS aurora desktop and status bar.
   - Features a multi-stop gradient block banner (`███ EXPLAINER CLI v3.0`), rapid syntax-highlighted command typing (`$ npx explainer-video@latest render --style 3d-launch`), and 3 pre-flight architecture cards.
2. **Act II · Blazing Multi-Thread Pipeline & Sparklines (`5.0s–10.0s`)**
   - Parallel emerald and cyan block progress bars surge to `100%` across `Three.js WebGL 140ms`, `Neural Voiceover 90ms`, and `-14 LUFS Master 55ms`.
   - Three live telemetry cards render deterministic inline `<svg>` CPU/GPU/jitter sparklines updating smoothly every frame.
3. **Act III · Split-Workspace & Preview Player Reveal (`10.0s–15.0s`)**
   - The terminal shifts into split-workspace layout while a sleek **macOS Preview Player** window pops open with spring physics, displaying a live-animated 3D silicon AI chip & rocket launch render plus `✓ Saved out/launch-1080p.mp4 (4.2 MB)`.
4. **Act IV · Hero `npm i -g` Install Card (`15.0s–20.0s`)**
   - Consolidates into a bold developer CTA window spotlighting `$ npm i -g explainer-video`, `★ 32.8k GitHub Stars`, `MIT Open Source`, and `16:9 + 9:16 Native` badges.

## Dual-Aspect Layout Strategy (`16:9` & `9:16`)
- **`16:9` Landscape (`1920×1080`)**:
  - Top macOS menu bar + centered hero headline (`64px`), full-width `1752px` glass window in Acts I/II/IV, and horizontal side-by-side split (`45%` terminal left, `52%` Preview Player right) in Act III.
- **`9:16` Portrait (`1080×1920`)**:
  - Stacked single-column telemetry cards, generous `27px–34px` monospace command typography, and vertical top/bottom split workspace (`39%` terminal top, `58%` Preview Player bottom) in Act III.

## Deterministic Engineering & Readcheck Rules
- **Pure `t`-Driven State**: Every typed character index, progress percentage, 3D tilt angle, scrubber width, and SVG polyline vertex is a pure function of `t` and `noise2D`—zero `Math.random()` or `Date.now()`.
- **Canvas + DOM Layering**: Keep `stage.ctx` transparent above `stage.domLayer` so `stage.drawText`, `drawStyledCaptions(..., "terminal_cli")`, and `drawCutTransition(..., "flash")` composite cleanly over CSS `backdrop-filter` glass.
- **Leaf-Only `data-rc` Tags**: Never attach `data-rc` to both a container and its child; place `data-rc` only on non-overlapping leaf titles/commands safely above the bottom caption bar (`H - 134` in `16:9`, `H - 305` in `9:16`).

## Customization Hooks for Creators
- Swap `CMD_FULL` with your own CLI command (`npx create-...`, `cargo install ...`, `uvx ...`).
- Update the 3 pipeline progress rows in Act II with your tool's real benchmark latencies.
- Replace the inline SVG preview scene in Act III with your product's diagram, output chart, or architecture badge.

## Sound Design & Event Cue Map (`EVENTS`)
| Timestamp | SFX Stem | Visual Trigger |
| :---: | :--- | :--- |
| `0.20s` | `whoosh` | Aurora desktop & frosted glass Warp window 3D entrance |
| `0.65s` | `type_tick` | Rapid `npx explainer-video@latest` syntax-colored typing |
| `1.35s` | `ping` | Pre-flight engine inspector tiles lock into place |
| `5.00s` | `shutter` | Flash transition into 16-worker parallel compile bars |
| `6.40s` | `chime` | `[██████████] 100%` emerald completion lock |
| `10.00s` | `whoosh` | Split-workspace horizontal/vertical window glide |
| `10.70s` | `pop` | macOS Preview Player 3D Rocket & Chip viewport pop-in |
| `15.00s` | `sub_hit` | Final hero `npm i -g explainer-video` install lockup |
| `15.90s` | `chime` | `✓ READY TO RUN` & GitHub Star badge highlight |

## Performance & Capture Notes
- Headless Chromium captures CSS `backdrop-filter: blur(28px)` and inline `<svg>` gradients at 1:1 logical resolution (`1920×1080` or `1080×1920`) with zero antialiasing blur.
- Keep aurora drift transforms on GPU-composited `translate(...) scale(...)` properties for locked 60fps interactive playback in the live showcase gallery.
