# 02 · Linear-Grade 3D Spatial SaaS Tour (`saas-spatial-tour`)

## Visual DNA & Storytelling Premise
`saas-spatial-tour` transforms B2B SaaS product launches, AI workflow platforms, and developer workspace demos into a flagship $15,000 keynote film.
Built natively inside `stage.domLayer` with genuine CSS3 `perspective: 1300px` 3D transforms, `backdrop-filter: blur(24px)` frosted glass surfaces,
multi-stop neon rim gradients, and crisp inline `<svg>` telemetry, every single act fills 80%–88% of the viewport with multi-layered spatial depth.

## Assigned Palette & Lighting Architecture
- **Cosmic Indigo Void (`#0B0720`)**:
  Deep obsidian-violet studio backdrop illuminated by three drifting volumetric mesh orbs and a subtle architectural grid.
- **Electric Indigo (`#6366F1`)**:
  Primary workspace border accents, active navigation highlights, workflow progress rails, and area-chart midtones.
- **Spatial Cyan (`#38BDF8`)**:
  Specular glass rim glow, `⌘K` command focus ring, live cursor aura, and high-frequency velocity sparklines.
- **Hyper Magenta (`#EC4899`)**:
  Auto-Ship CTA energy gradients, click shockwave accents, signup badges, and peak MRR growth bars.
- **Keynote Alabaster (`#F8FAFC`)**:
  High-contrast display headlines (`56px–64px`), tabular revenue readouts, and crisp glass UI typography.

## Typography, Captions & Audio Direction
- **Display Headlines**:
  Bold geometric sans (`weight: 900`, tight `-0.03em` tracking) crowned by a glowing status eyebrow pill inside `stage.safe`.
- **Caption Treatment**:
  `"glass_spatial"` frosted capsule rendered cleanly on `stage.ctx` above the 3D DOM stage.
- **Cut Transitions**:
  `"flash"` luminous cyan-violet optical flash at `[5.0, 10.0, 15.0]`.
- **Audio Bed & Foley**:
  `"cyber_grid"` synth pulse paired with `"sub_hit"`, `"whoosh"`, `"pop"`, `"ping"`, `"riser"`, and `"impact"`.

## 4-Act Spatial Choreography (20 Seconds)
1. **Act 0 · 3D Frosted-Glass SaaS Workspace (`0.0s–5.0s`)**
   - Giant gradient headline crowns a massive `1360×740` (`920×1180` in `9:16`) frosted-glass SaaS window tilted at `rotateX(14deg) rotateY(-16deg)`.
   - Packed with sidebar navigation, 3 AI workflow cards, colorful status pills, and animated SVG sparklines settled before `t = 1.6s`.
2. **Act 1 · Cursor Glide, Shockwave & `translateZ(90px)` `⌘K` Modal (`5.0s–10.0s`)**
   - A sleek glowing `<svg>` cursor glides across the 3D workspace and clicks `"⚡ Auto-Ship Campaign"` at `t = 5.8s`, firing a concentric shockwave ring.
   - An elevated `⌘K` glass command palette springs forward in true 3D space (`translateZ(90px)`) with 4 autonomous launch actions fully open at `t = 7.2s`.
3. **Act 2 · Revenue Wing Tilt, MRR Rocket & `translateZ(120px)` Signup Toasts (`10.0s–15.0s`)**
   - Camera zooms and tilts toward the analytics wing (`rotateY(13deg)`) as the MRR counter rockets `$12,400 -> $94,800 (+664%)` above 12 glowing gradient bars.
   - Three live customer signup toast notifications float in elevated foreground 3D space (`translateZ(120px)`).
4. **Act 3 · Front-Facing 3D Glass Triptych & Launch CTA (`15.0s–20.0s`)**
   - Three layered spatial product cards fan out symmetrically around an elevated center hero card above the `"Start Free · Ship 10x Faster"` launch CTA pill.

## Dual-Aspect Layout Rules (`16:9` & `9:16`)
- **Landscape (`1920×1080`)**:
  Wide `1360×740` workspace with full left sidebar, 3-column workflow cards, right-floating `translateZ(120px)` signup toasts, and 3-card horizontal triptych.
- **Portrait (`1080×1920`)**:
  Native `920×1180` vertical spatial workspace, stacked workflow modules, foreground signup toasts, and tiered 3D triptych framed strictly above `y = 1580`.
- Keep inactive act containers `display: none` so `readcheck` inspects only active `[data-rc]` leaf headlines without phantom overlap.

## Anti-Patterns (Strict Prohibitions)
- **NEVER** draw an opaque `ctx.fillRect(0, 0, W, H)` on `stage.ctx`—keep the 2D canvas transparent so `stage.domLayer` shines underneath.
- **NEVER** nest `data-rc` attributes on both parent containers and child nodes.
- **NEVER** use `Math.random()` or `Date.now()`—all motion, bars, and ambient particles must be 100% deterministic functions of `t`.
