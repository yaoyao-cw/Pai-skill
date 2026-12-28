# 18 · GLSL Iridescent Liquid Metal & Wavefield (`quantum-fluid-shader`)

## Visual DNA & Aesthetic Intent
Designed for **frontier AI model releases, quantum computing announcements, neural audio/voice unveils, and flagship research keynotes**, this style fuses organic GPU fluid dynamics with mathematical wave physics.
Rather than static gradients or busy wireframe dashboards, the entire viewport breathes as a continuous metallic membrane computed in GLSL: double domain-warped fractional Brownian motion (`fbm(p + fbm(p + t))`) morphs seamlessly into coherent dual-emitter interference ripples, illuminating frosted-glass benchmark typography above.

Key aesthetic pillars:
- **Thin-Film Metallic Normals**: Finite-difference heightfield gradients drive real-time Fresnel iridescence and razor-sharp pearl specular crests.
- **Pixel-Locked Hybrid Choreography**: 2D vector phase rings in `stage.ctx` lock to the exact UV coordinates of the two GLSL wave emitters (`Ψ₁` and `Ψ₂`).
- **Editorial Keynote Restraint**: Generous negative space, ultra-clean frosted glass cards, and whisper-light serif captions.

## Palette & Iridescent Mapping
| Token | Hex | Shader & UI Role |
| :--- | :--- | :--- |
| **Abyssal Void** | `#050816` | Trough valleys of the liquid metal surface and frosted card backdrops. |
| **Quantum Cyan** | `#00F5D4` | Constructive wave crests, primary reasoning latency rings, and delta bars. |
| **Harmonic Violet** | `#7B2CBF` | Mid-slope thin-film iridescence and secondary modal coupling accents. |
| **Phase Magenta** | `#FF007F` | High-curvature Fresnel rim dispersion and SWE-Verified benchmark highlights. |
| **Specular Pearl** | `#F8FAFC` | Metallic Blinn-Phong highlights, hero keynote headlines, and whisper captions. |

## 4-Act Film Choreography (20 Seconds)
1. **Act I · Liquid Silk Awakening (`0.0s–5.0s`)**
   - Full-bleed domain-warped FBM liquid silk (`morph: 0.0 -> 0.14`) ripples out of `#050816` darkness with chromatic cyan-magenta crests.
   - Centered keynote reveal locks in `"FRONTIER MODEL v4"` with crisp tracking and release badge.
2. **Act II · Dual-Source Quantum Interference (`5.0s–10.0s`)**
   - `u_params.x` morphs the shader (`0.18 -> 0.96`) into concentric two-source wave interference (`sin(d₁ω - t) + sin(d₂ω - t)`).
   - Synchronized 2D emitter reticles (`Ψ₁ REASONING` and `Ψ₂ MULTIMODAL`) pulse with live token throughput (`128K Context · 340 tok/s`).
3. **Act III · Harmonic Resonance & Benchmark Cards (`10.0s–15.0s`)**
   - Standing-wave nodal lattice peaks (`morph: 0.72`, boosted specular energy) beneath three floating glassmorphic benchmark cards (`MMLU-Pro 94.8%`, `SWE-Verified 82.6%`, `GPQA Quantum 91.2%`) with animated cyan-magenta progress bars.
4. **Act IV · Serene Iridescent Horizon Lockup (`15.0s–20.0s`)**
   - `u_params.w` calms the field into a wide horizontal liquid-mirror wave beneath the closing `"FRONTIER MODEL v4"` lockup and API endpoint pill.

## Typography, Audio & Cinema Grammar
- **Typography**: Crisp geometric sans (`900` weight for `"FRONTIER MODEL v4"`, tight `-2.5px` letter-spacing) paired with monospace latency metrics.
- **Captions**: `drawStyledCaptions(stage, t, CAPTIONS, "minimal_whisper", { color: "#F8FAFC" })` backed by a subtle bottom gradient scrim for effortless legibility.
- **Transitions**: `drawCutTransition(stage, t, [5.0, 10.0, 15.0], "flash", { color: "#CCFBF1" })` — clean cyan-pearl optical flashes.
- **Audio**: `"minimal_zen"` crystalline ambient pulse paired with `"riser"`, `"sub_hit"`, `"ping"`, `"pop"`, and `"chime"` cues.

## Dual-Aspect Framing Rules (`16:9` & `9:16`)
- Normalize shader coordinates by `min(u_resolution.x, u_resolution.y)` and scale `emitterSep` (`0.34` on `16:9`, `0.24` on `9:16`) so both interference centers remain well inside portrait safe margins.
- Render Act III's three glass benchmark cards in a 3-column horizontal grid on `16:9` and a compact 3-row vertical stack on `9:16` strictly above `H - 335`.
- Never cover `stage.glContainer` with an opaque 2D fill; use translucent `rgba(5, 8, 22, 0.68)` frosted cards so liquid caustics shimmer underneath.

## Anti-Patterns (Strictly Forbidden)
- **Never** call legacy `stage.drawCaptions` or `stage.drawChapterRail`.
- **Never** use `Math.random()`, `Date.now()`, or non-deterministic shader noise.
- **Never** paint an opaque 2D canvas rectangle on top of `stage.glContainer`—let the iridescent shader breathe behind translucent glass cards.
- **Never** use WebGL 2-only GLSL functions (`tanh`, `round`, non-constant loop bounds) that fail in WebGL 1 headless capture.
- **Never** hardcode landscape pixel X positions for emitter callouts or benchmark cards without portrait responsive branching.
- **Never** place text or pills closer than `1.55x` font size vertically, or omit `maxWidth` on `stage.drawText`.
