# 14 · Spotify-Grade Wrapped Data Showreel (`year-wrapped-recap`)

## Visual DNA & Creator Use Case
Inspired by **Spotify Wrapped, GitHub Unwrapped, and Apple Music Replay**, this style turns annual product telemetry, community milestones, or creator stats into a **100% full-bleed maximalist color celebration**.
Every single act saturates `85%–95%` of the frame with bold neo-brutalist borders, stepped Memphis geometry, kinetic display typography, and tactile holographic foil surfaces designed to trigger instant screenshots and social shares.

## Color Palette & Material System
| Role | Hex | Visual Usage |
| :--- | :--- | :--- |
| **Cosmic Plum** | `#1E0038` | Neo-brutalist card ink, deep contrast outlines, and central arch stage |
| **Festival Magenta** | `#FF007F` | Starburst wedges, hard offset drop shadows, `#2` pill, and holo aura |
| **Acid Lime** | `#CCFF00` | Primary hero accents, `#1` leaderboard pill, odometer slots, and captions |
| **Electric Mint** | `#00F5D4` | Stepped Memphis inner arches, `#3` leaderboard pill, and tarot foil |
| **Solar Tangerine** | `#FF6D00` | Warm stepped rings, `#4` leaderboard pill, and celebratory confetti |

## Typography, Audio & Transition Spec
- **Kinetic Poster Type**: `Inter` / `SF Pro Display` `900` ultra-black (`60px–96px`) with `-2.5px` tight tracking and solid `#1E0038` neo-brutalist block shadows.
- **Odometer & Badges**: `ui-monospace` / `SF Mono` `800–900` tabular numerals for mechanical digit reels and genre share tags.
- **Caption Preset**: `"kinetic_pop"` with `#CCFF00` Acid-Lime active word pill and `#1E0038` dark contrast ink.
- **Cut Mode**: `"shutter"` (`#CCFF00` + `#FF007F`, `0.20s` window) snapping cleanly across all four festival acts.
- **Soundtrack & SFX**: `"kinetic_drums"` paired with upbeat pop, whoosh, chime, and riser cues.

## 4-Act Wrapped Choreography (20 Seconds)
1. **Act 0 · Starburst Poster & Holographic Disc (`0.0s–5.0s`)**
   - Rotating 16-wedge Acid-Lime & Hot-Magenta starburst ribbons fill 100% of the viewport behind stacked `"YOUR 2026 IN MOTION"` poster typography and a spinning `conic-gradient` holographic disc.
2. **Act 1 · Memphis Arches & Rolling Odometer (`5.0s–10.0s`)**
   - Concentric stepped Memphis geometric arches frame a giant mechanical 7-slot rolling odometer locking onto `"184,920"` (`MINUTES WATCHED · TOP 0.2% WORLDWIDE`).
3. **Act 2 · 5-Rank Stacked Leaderboard Pills (`10.0s–15.0s`)**
   - Five candy-colored neo-brutalist pills spring-stack across the frame (`#1 Pure-Code 3D` through `#5 AI Swarms`) with bold genre badges and share bars.
4. **Act 3 · 3D Collectible Holographic Tarot Card (`15.0s–20.0s`)**
   - A 3D-tilting collectible holographic card (`"BUILDER ARCHETYPE: THE VISUAL ARCHITECT"`) shimmers with moving rainbow foil, sacred-prism SVG crest, and mythic stats.

## Dual-Aspect Layout Rules (`16:9` & `9:16`)
- **Landscape (`16:9`, `1920×1080`)**: 2-column poster + spinning disc in Act 0, wide 7-tile odometer in Act 1, full-width 5-pill stack in Act 2, and side-by-side persona traits + 3D tarot card in Act 3 (`y <= 924`).
- **Vertical Shorts (`9:16`, `1080×1920`)**: Stacked poster + giant disc in Act 0, tall Memphis arch stage in Act 1, tall 5-pill stack in Act 2, and hero 3D tarot card filling the vertical viewport in Act 3 (`y <= 1580`).
- Inactive act layers enforce `display: none` and `data-rc` is placed strictly on non-overlapping leaf headlines/titles.

## Anti-Patterns (Strictly Forbidden)
- **Never** render Wrapped stats on a plain dark SaaS background; maintain full-bleed multi-hue geometric energy on every frame.
- **Never** put `data-rc` on scrolling digit strips; annotate standalone headlines so readcheck bounding boxes remain exact.
- **Never** use `Math.random()` or `Date.now()`; drive all starburst rotation, odometer reels, and sparkles deterministically from `t`.

## Production Adaptation Checklist
1. Update Act 0's year badge and 3 summary chips with your platform or creator milestones.
2. Change Act 1's `digits` array (`[1, 8, 4, 9, 2, 0]`) and percentile banner to your headline watch-time or commit metric.
3. Replace Act 2's 5 `RANKS` entries (titles, genre tags, and play-minute totals) with user top categories.
4. Customize Act 3's archetype name, Roman numeral (`ARCANA XIV`), and 3 attribute scores for shareable persona cards.
5. Run `node core/render/readcheck.mjs year-wrapped-recap --aspect both` to confirm zero overlaps and `minPixelStd > 18`.

## Rendering Layer Architecture
- **Layer 1 (`#ywr-bg` Backplate Canvas)**: Full-bleed procedural geometry (16-wedge starbursts, concentric Memphis arches, diagonal color splits, and festival burst rings).
- **Layer 2 (`stage.domLayer` UI Cards)**: Crisp neo-brutalist CSS3 containers, `overflow: hidden` mechanical odometer columns, and 3D `perspective(1300px)` holographic foil cards.
- **Layer 3 (`stage.ctx` Top Overlay)**: Four-point kinetic sparkles, cinema light-leak atmosphere, `"kinetic_pop"` word highlights, and `"shutter"` transitions.
