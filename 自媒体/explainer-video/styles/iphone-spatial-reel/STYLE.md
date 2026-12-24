# 02 · 3D Smartphone App Showreel (`iphone-spatial-reel`)

## Visual DNA & Medium Identity
Designed for **flagship mobile apps, consumer AI copilots, and modern fintech launches**, `iphone-spatial-reel` breaks away from generic dark-room tech renders by staging a desert-titanium 3D smartphone inside a **warm daylight architectural cyclorama (`#F5EFE6` → `#EAE2D3`)**.

Instead of pasting a static MP4 onto a mockup, `build3DPhone()` drives a live `540×1120` HTML5 `CanvasTexture` at 60fps:
- The **Dynamic Island** morphs open from a compact pill (`164×42px`) into a `468×136px` AI copilot capsule with reactive 22-bar voice waveforms.
- A **Multi-Segment Revenue Ring** sweeps continuously with live formatted currency telemetry (`$24,800 → $148,920`).
- **Swipeable Fintech Cards** glide horizontally across the lower viewport under analytical spring easing while the Three.js PBR chassis catches cobalt and rose studio rim highlights.

## Color & Material Palette
- **Warm Studio Cyclorama (`#F5EFE6` / `#EAE2D3`)**: Radial studio paper gradient applied to `stage.wrapper.style.background` with a grounded Three.js contact shadow disc.
- **Editorial Charcoal Ink (`#111827`)**: Ultra-crisp Swiss display typography, Dynamic Island shell, and brutalist caption strip for maximum daylight legibility.
- **Electric Cobalt (`#2563EB`)**: Primary interactive telemetry, 3D leader callouts, orbital studio ring, and shutter cut accent.
- **Pulse Magenta (`#EC4899`)**: Live AI voice waveform energy inside the expanded Dynamic Island and warm fill lighting.
- **Mint Yield (`#10B981`)**: Positive financial delta indicators and rising revenue ring completion arc.

## 4-Act Camera & Motion Choreography (20s)
1. **Act I · Spinning Titanium Rise (`0.0s–5.0s`)**
   - `build3DPhone({ bodyColor: 0xd6d3d1 })` rises from `y = -2.85` into the warm cyclorama with a damped axial spin (`-1.25π → +0.26 rad`) as the live screen boots.
   - Top editorial badge + bold `#111827` headline establish the product premise.
2. **Act II · Dynamic Island Voice Wave Macro (`5.0s–10.0s`)**
   - Camera dollies tightly onto the upper bezel (`z = 5.15`, `lookAt y = 0.72`) while the Dynamic Island springs wide with live `#EC4899` / `#38BDF8` voice bars.
   - Two `three.project()` vector leader lines track 3D anchors on the Dynamic Island and card carousel in real time.
3. **Act III · Dual-Angle Tilt & Spatial Metric Orbit (`10.0s–15.0s`)**
   - Device tilts into a compound hero angle (`pitch -0.22 rad`, `yaw +0.42 → -0.38 rad`) surrounded by four frosted studio metric cards (`+38.4%`, `12 ms`, `60 FPS`, `$0 API`).
4. **Act IV · Asymmetric Studio Hero Lockup (`15.0s–20.0s`)**
   - Smooth crane pull-back frames an asymmetric editorial product lockup (left thesis stack + right poised 3D smartphone on `16:9`; top thesis + centered lower hardware on `9:16`).

## Audio, Captions & Transitions
- **BGM Preset**: `"bento_warm"` paired with 9 frame-accurate SFX cues (`whoosh`, `pop`, `shutter`, `ping`, `click`, `chime`).
- **Caption Style**: `"swiss_brutal"` (`bg: "#111827"`, `accent: "#2563EB"`, `color: "#F5EFE6"`).
- **Cut Transitions**: `"shutter"` wipes at `[5.0, 10.0, 15.0]` seconds.

## Dual-Aspect Framing Rules (`16:9` & `9:16`)
- **Landscape (`1920×1080`)**: Flanking `2×2` metric cards (`w = 370px`) in Act III and left-aligned editorial lockup (`x = safe.left + 28`) opposite the right-shifted 3D phone (`x = +1.72`) in Act IV.
- **Vertical Shorts (`1080×1920`)**: Pull `camera.z` back (`+2.55`), shift the 3D phone lower (`y = -0.92`) in Acts III–IV, and stack callout chips cleanly inside `stage.safe` above `y = 1580` so captions never collide.
- Every `stage.drawText` call specifies `maxWidth` and maintains `>= 1.55×` vertical line separation.

## Anti-Patterns (Strictly Forbidden)
- **Never** use a dark `#070a12` background—this style's signature identity is warm daylight studio minimalism (`#F5EFE6`).
- **Never** paint an opaque 2D `ctx.fillRect(0, 0, W, H)` over `stage.canvas` (which sits above `stage.glContainer` and would hide Three.js).
- **Never** use `Math.random()`, `Date.now()`, `stage.drawCaptions`, or `stage.drawChapterRail`.

## 3D Device & CanvasTexture Coordinate Reference
- **Phone Chassis**: `2.15 × 4.45 × 0.22` PBR metallic slab (`bodyColor: 0xd6d3d1`, `metalness: 0.9`, `roughness: 0.18`).
- **Live Screen Resolution**: `540 × 1120` logical pixels (`SRGBColorSpace`):
  - `y = 26..162`: Morphing Dynamic Island pill + reactive 22-bar voice waveform.
  - `y = 196..606`: Multi-segment revenue arc (`#2563EB`, `#EC4899`, `#10B981`) + formatted net yield readout.
  - `y = 636..898`: Clipped horizontal spring-carousel of 3 fintech action cards with live sine sparklines.
- **Lighting Rig**:
  - Hemisphere sky/ground (`0xfffbeb` / `0xd6cfc2`, intensity `1.35`)
  - Studio Key (`0xffffff`, `[5, 9, 8]`, intensity `2.5`)
  - Orbiting Cobalt Rim (`0x2563eb`, `x = -6 * cos(0.65t)`, intensity `2.8`)
  - Warm Magenta Fill (`0xec4899`, `[6, -2, 5]`, intensity `1.9`)
