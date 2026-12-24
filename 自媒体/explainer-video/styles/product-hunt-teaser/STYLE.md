# 07 · Product Hunt #1 Launch Teaser (`product-hunt-teaser`)

## Visual DNA & Storytelling Premise
`product-hunt-teaser` is engineered specifically for launch day conversion on Product Hunt, X, and SaaS landing pages.
Set on a bright, tactile warm cream studio surface (`#FFF7F4`) contrasted against signature Product Hunt Coral (`#FF6154`) and sharp Obsidian (`#111827`) chrome,
the film executes a classic high-retention hook-shatter-proof-trophy arc at 82%–90% hero viewport fill.

## Assigned Palette & Contrast System
- **Warm Launch Cream (`#FFF7F4`)**:
  Bright daytime editorial backdrop enriched with coral-amber radial washes and subtle warm dot-grid texture.
- **Product Hunt Coral (`#FF6154`)**:
  Flagship studio accents, giant pulsing `▲ 1,940` upvote hero block, shutter wipe bars, and `#1` medallion.
- **Obsidian Chrome (`#111827`)**:
  Crisp brutalist drop shadows, 1-Prompt Video Studio UI shell, trophy card surface, and headline ink.
- **Laurel Gold (`#F59E0B`)**:
  Five-star `★★★★★` maker ratings, metallic SVG laurel wreath branches, and celebratory confetti ribbons.
- **MIT Emerald (`#10B981`)**:
  `"100% Free MIT · 60fps"` verification pills, `$0.00 API Cost` counters, and live render health badges.

## Typography, Captions & Audio Direction
- **Display Typography**:
  Ultra-bold Obsidian sans (`weight: 900`, `-0.03em` tracking) paired with crisp monospace invoice & CLI badges.
- **Caption Treatment**:
  `"swiss_brutal"` (`bg: "#111827"`, `accent: "#FF6154"`, `color: "#FFFFFF"`) anchored cleanly inside `stage.safe`.
- **Cut Transitions**:
  `"shutter"` angled Coral & Obsidian wipe at `[5.0, 10.0, 15.0]`.
- **Audio Bed & Foley**:
  `"editorial_pulse"` BGM with `"pop"`, `"stamp"`, `"shutter"`, `"whoosh"`, `"ping"`, `"impact"`, and `"chime"`.

## 4-Act Launch Teaser Choreography (20 Seconds)
1. **Act 0 · Painful "Before" Tool-Tax Pileup (`0.0s–5.0s`)**
   - Six tilted red-bordered SaaS invoice & error cards (`After Effects $54/mo`, `Agency $5,000`, `AI Credits $180/mo`, `40 Hours Wasted`, `Stock Audio $89/mo`, `Render OOM`) pile up rapidly.
   - Slammed before `t = 1.0s` by a giant crimson `STOP PAYING THE TOOL TAX` stamp banner so `t = 1.6s` freezes as a dramatic poster.
2. **Act 1 · Outward Shatter & 3D Studio Card Flip (`5.0s–10.0s`)**
   - Invoice cards blast outward along radial vectors as a sleek Coral & Obsidian flagship card flips 180° in 3D (`perspective: 1400px`).
   - Reveals the live 1-Prompt Video Studio UI with `"100% Free MIT · 60fps"` badges settled before `t = 6.2s` (`t = 7.2s` hero frame).
3. **Act 2 · 2×2 Maker Review Wall & Pulsing `▲ 1,940` Upvote Box (`10.0s–15.0s`)**
   - Dense 2×2 grid of `★★★★★` Maker Review Cards with colorful circular avatars pairs with a giant Coral Upvote Box pulsing on every spring beat.
4. **Act 3 · `#1 PRODUCT OF THE DAY` Golden Laurel Trophy (`15.0s–20.0s`)**
   - Metallic gold SVG laurel wreath crowns the `#1 PRODUCT OF THE DAY` Obsidian emblem and `npx explainer-video` launch URL amidst deterministic confetti.

## Dual-Aspect Layout Rules (`16:9` & `9:16`)
- **Landscape (`1920×1080`)**:
  Wide 3×2 invoice pileup, `1380×670` studio split-pane UI, side-by-side 2×2 review grid + `400px` Coral Upvote tower, and `1340px` trophy card.
- **Portrait (`1080×1920`)**:
  2×3 vertical invoice stack, `910×1150` stacked studio monitor, 2×2 compact maker wall above a wide `880px` Coral Upvote banner, all above `y = 1600`.

## Anti-Patterns (Strict Prohibitions)
- **NEVER** fill `stage.ctx` with an opaque background—render only transparent shockwaves, confetti, and captions above `stage.domLayer`.
- **NEVER** nest `data-rc` attributes on parent containers; keep inactive acts `display: none`.
- **NEVER** use `Math.random()` or `Date.now()`—all shatter trajectories and confetti physics use `createRng(seed)`.
