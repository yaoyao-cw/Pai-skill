# 04 · Three.js Commit City & Repo Launch (`github-3d-skyline`)

## Visual DNA & Medium Identity
Crafted for **open-source repository launches, CLI/SDK major version drops, and GitHub Trending announcement reels**, `github-3d-skyline` transforms the iconic contribution heatmap into a **living 16×7 Three.js cyber-architectural metropolis (`112` illuminated towers)**.

Every commit skyscraper is deterministically seeded via `createRng(20261204)` with zero random drift, crowned by a luminous neon cap plate, and staged over a midnight slate plinth (`#060D14`) with exponential depth fog. A low-altitude virtual drone threads the emerald canyon before a golden viral release monolith (`#FACC15`) erupts `4×` above the skyline as GitHub Stars rocket from `0` to `30,000 ★`.

## Color & Material Palette
- **Midnight Cyber Slate (`#060D14`)**: Deep atmospheric sky, exponential fog (`density: 0.034`), and dark terminal window chrome.
- **Commit Emerald (`#10B981`)**: Core PBR skyscraper body (`metalness: 0.48, roughness: 0.26`), grid accents, and CLI borders.
- **Neon Mint Crown (`#34D399`)**: High-activity commit spires, rooftop light plates, leader lines, and flash cut tint.
- **Viral Release Gold (`#FACC15`)**: The `v2.0` breakout monolith, expanding ground shockwave ring, and `★ 30,000` star counter readout.
- **Terminal Ice (`#E2E8F0`)**: Crisp monospace command strings, PR badges, and headline lockups.

## 4-Act Camera & Motion Choreography (20s)
1. **Act I · 16×7 Emerald Skyline Eruption (`0.0s–5.0s`)**
   - `112` commit towers spring out of the dark contribution grid in a left-to-right chronological wave (`dt = localT - (week * 0.14 + day * 0.04)`).
   - Wide isometric crane sweep establishes the growing open-source city beneath the launch headline.
2. **Act II · Low-Altitude Drone Fly-Through (`5.0s–10.0s`)**
   - Camera drops to `y = 2.65` and glides down the glowing emerald avenue (`x: -6.4 → +3.6`), banking subtly.
   - Two `three.project()` vector leader callouts track milestone skyscrapers (`PR #412 · WebGL Core` and `PR #508 · 60fps Audio Sync`).
3. **Act III · 4× Golden Monolith Surge & `30,000 ★` Counter (`10.0s–15.0s`)**
   - Tower `(13, 3)` ignites in `#FACC15` gold and surges `4×` higher (`1.65 → 6.60m`) with an expanding 3D golden ground ring and warm point-light bloom.
   - A HUD star counter climbs deterministically from `0` to `30,000 ★` alongside `#1 GITHUB TRENDING`.
4. **Act IV · `git clone` Open-Source Hero Lockup (`15.0s–20.0s`)**
   - High panoramic pull-back frames the illuminated emerald-and-gold skyline beneath a crisp `drawWindowChrome` terminal (`$ git clone ...` + `$ npx explainer render`).

## 3D Geometry & Audio/Caption Spec
- **Grid Dimensions**: `16` weeks (`x ∈ [-8.4, +8.4]`) × `7` days (`z ∈ [-3.36, +3.36]`), `0.84 × 0.84` footprint per tower.
- **Audio Mix**: `"cyber_grid"` BGM + 9 SFX cues (`sub_hit`, `whoosh`, `ping`, `riser`, `impact`, `type_tick`, `chime`).
- **Caption & Cut Presets**: `"terminal_cli"` bottom CLI log bar + `"flash"` cuts (`#34D399`) at `[5.0, 10.0, 15.0]`.

## Dual-Aspect Framing Rules (`16:9` & `9:16`)
- **Landscape (`1920×1080`)**: Drone callouts split cleanly into upper (`y <= 320`) and mid-lower (`y = 600..780`) lanes; Act IV terminal window (`960×188px`) sits in the upper frame (`y = 182..370`) leaving `y = 440..930` clear for the 3D city.
- **Vertical Shorts (`1080×1920`)**: Pull `camera.z` back (`+4.2`), separate Act II callout chips to `safe.top + 22` and `H - 420` (`1500px`), and keep all HUD cards strictly above `y = 1580` so `"terminal_cli"` (`y = 1665`) never overlaps.

## Anti-Patterns (Strictly Forbidden)
- **Never** use `Math.random()` for commit tower heights—always seed `createRng(seed)` once at setup so every render is frame-identical.
- **Never** fill `stage.canvas` with an opaque rectangle over `stage.glContainer`.
- **Never** call legacy `stage.drawCaptions` or `stage.drawChapterRail`.

## 3D Tower Matrix & Camera Coordinate Reference
- **Skyscraper Instancing (`16 × 7 = 112` Nodes)**:
  - Footprint: `0.84 × 0.84` on `1.12` center-to-center pitch (`plinth: 20.2 × 0.26 × 9.6`).
  - Intensity Levels (`0..3`): Base heights `[0.22, 0.68, 1.32, 2.15]` in `[0x064e3b, 0x047857, 0x10b981, 0x34d399]` with `0.78×0.78` rooftop light plates.
  - Viral Release Spire (`w = 13, d = 3`): Scales `4.0×` (`1.65 → 6.60`) in `#FACC15` with `PointLight(0xfacc15, 4.2, 14)` and expanding `RingGeometry` wave.
- **4-Act Camera Keyframes**:
  - Act I: Crane glide `[-10.8, 8.2, 12.6] → [-5.6, 6.2, 12.6]` (`+4.4z` in `9:16`).
  - Act II: Drone avenue sweep `x: -6.6 → +2.8`, `y: 2.65` (`3.5` in `9:16`), `z: 5.8`.
  - Act III: Orbit around `(heroTower.x, 2.6, 0)` at radius `8.8` as star counter climbs `0 → 30,000`.
  - Act IV: Panoramic pull-back `[0.4, 7.0, 14.6]` framing `drawWindowChrome` CLI card above the skyline.
