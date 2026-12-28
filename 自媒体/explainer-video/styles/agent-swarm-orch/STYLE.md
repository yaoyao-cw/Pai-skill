# 15 · Multi-Agent Swarm Command Center (`agent-swarm-orch`)

## Visual DNA & Aesthetic Direction
Built for **multi-agent AI frameworks, autonomous coding orchestrators, parallel DevOps pipelines, and agentic SaaS launches**.
Instead of sparse node-and-line diagrams floating in empty dark space, this style fills `88%` of the viewport like a futuristic **AI Mission Control Deck**.
A luminous hexagonal **Gemini / Claude Orchestrator** core decomposes a high-level prompt into six live glassmorphic mini-application sandboxes, streams glowing cyan and magenta data orbs along cubic Bezier conduits, executes a dramatic `0.4s` QA self-healing loop, and fuses all six verified outputs into a master `1080p` deliverable.

## Color Palette & Material System
| Role | Hex | Visual Usage |
| :--- | :--- | :--- |
| **Mission Obsidian** | `#070B19` | Deep orbital command deck backdrop with glowing radar grid and nebula bloom |
| **Coordinator Cyan** | `#38BDF8` | Hexagonal core rings, Bezier conduits, Script & Neural TTS sandboxes |
| **Synaptic Violet** | `#A855F7` | Three.js 3D Coder & GLSL Shader GPU windows, counter-rotating HUD rings |
| **Verified Emerald** | `#10B981` | Readcheck QA pass states, 6/6 verified matrix wave, and Master MP4 showcase |
| **Diagnostic Amber** | `#F59E0B` | `-14 LUFS Synth` meters and Act 2 `Text Overlap Caught @ 4.2s` alert pulse |

## Typography, Audio & Transition Spec
- **Mission Headlines**: `Inter` / `SF Pro Display` `900` uppercase (`50px–66px`) with `-1.8px` tight tracking.
- **Sandbox Code & Telemetry**: `ui-monospace` / `SF Mono` `600–800` for TypeScript snippets, GLSL uniforms, LUFS meters, and git patch diffs.
- **Caption Preset**: `"glass_spatial"` frosted spatial pill anchored cleanly inside the lower safe zone.
- **Cut Mode**: `"flash"` (`#BAE6FD`, `0.18s` window) punctuating structural state transitions across the 4 acts.
- **Soundtrack & SFX**: `"cyber_grid"` paired with deterministic `sub_hit`, `whoosh`, `shutter`, `ping`, `glitch`, `chime`, and `impact` cues.

## 4-Act Mission Control Choreography (20 Seconds)
1. **Act 0 · Hexagonal Core & 6-Subtask Decomposition (`0.0s–5.0s`)**
   - The prompt `"Build Full SaaS Launch Video"` enters the pulsing **GEMINI / CLAUDE ORCHESTRATOR** hexagonal HUD ring, fanning glowing Bezier conduits out to all 6 live subtask nodes (`01` through `06`).
2. **Act 1 · 6 Live Sandbox Mini-Windows (`5.0s–10.0s`)**
   - Six frosted-glass mini-application windows fill the mission wall (`01 · Script & Hook`, `02 · Three.js 3D Coder`, `03 · GLSL Shader GPU`, `04 · Neural TTS`, `05 · -14 LUFS Synth`, `06 · Readcheck QA`), each rendering live code, shader plasma, animated audio bars, or progress gauges while data orbs fly along Canvas conduits.
3. **Act 2 · QA Overlap Catch & Self-Healing Wave (`10.0s–15.0s`)**
   - `06 · Readcheck QA` flashes amber (`Text Overlap Caught @ 4.2s`) and fires a diagnostic pulse back to `02 · Three.js 3D Coder`.
   - At `t = 12.1s`, an AST hot-patch separates the colliding boxes and triggers an emerald wave turning all 6 nodes `100% VERIFIED ✓`.
4. **Act 3 · 6-Stream Master MP4 Fusion (`15.0s–20.0s`)**
   - All six emerald-verified agent streams converge into a 3D glass `1080p MASTER MP4 · SHIPPED IN 18s` showcase card with multi-track timeline lanes and live master waveform.

## Dual-Aspect Layout Rules (`16:9` & `9:16`)
- **Landscape (`16:9`, `1920×1080`)**: 3-left + Hex Core + 3-right topology in Act 0, `3×2` mini-window wall in Act 1, side-by-side QA/Coder inspector + 6-pill matrix in Act 2, and 6-badge left column feeding the right Master MP4 card in Act 3 (`y <= 930`).
- **Vertical Shorts (`9:16`, `1080×1920`)**: Top Hex Core + `2×3` subtask grid in Act 0, `2×3` mini-window wall in Act 1, stacked QA/Coder inspector + `2×3` matrix in Act 2, and `2×3` verified chips feeding the hero Master MP4 card in Act 3 (`y <= 1590`).
- Inactive acts enforce `display: none` and `data-rc` is applied strictly to non-overlapping leaf titles.

## Anti-Patterns (Strictly Forbidden)
- **Never** leave wide empty background voids around tiny circular nodes; maintain `85%–90%` mission-control viewport fill.
- **Never** draw opaque full-screen rects on `stage.ctx` that hide `stage.domLayer`; render backdrops on `#aso-bg` inside `domLayer` and draw flying Bezier orbs + captions on `stage.ctx`.
- **Never** use `Math.random()` or `Date.now()`; drive all equalizer bars, orb phases, and gauges deterministically from `t`.

## Production Adaptation Checklist
1. Update the top telemetry prompt string and 6 `AGENTS` definitions to match your orchestrator's real worker tools.
2. Customize each mini-window's code snippet, shader preview, or metric readout in Act 1.
3. Replace Act 2's `Text Overlap Caught @ 4.2s` alert and diff lines with your real self-healing validator (unit test, schema check, or linter).
4. Update Act 3's `1080p MASTER MP4 · SHIPPED IN 18s` title and track lanes for your final build artifact.
5. Run `node core/render/readcheck.mjs agent-swarm-orch --aspect both` to verify zero collisions and `minPixelStd > 18`.

## Rendering Layer Architecture
- **Layer 1 (`#aso-bg` Backplate Canvas)**: Mission-control tech grid, radial cyan/violet nebula bloom, twinkling starfield, and structural Bezier conduits.
- **Layer 2 (`stage.domLayer` Glass HUD)**: Frosted `backdrop-filter: blur(18px)` sandbox mini-windows, hexagonal SVG core, live code/audio meters, and 3D Master MP4 card.
- **Layer 3 (`stage.ctx` Top Overlay)**: Central nexus conduit orbs, cinema atmosphere, `"glass_spatial"` captions, and `"flash"` scene cuts.
