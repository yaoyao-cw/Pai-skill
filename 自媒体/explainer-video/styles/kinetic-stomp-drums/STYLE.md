# 43 · Apple Don't-Blink Percussion Type Slam (`kinetic-stomp-drums`)

## Visual DNA & Commercial Purpose
Modeled after iconic high-BPM keynote sizzle films (*Don't Blink* / *100 Things*),
`kinetic-stomp-drums` turns punchy launch copy into physical percussion. Instead of static dark
screens or slow crossfades, every ~2.25s–2.5s beat flips the ENTIRE full-bleed viewport across
five high-voltage colors while viewport-filling grotesk words slam inward on analytical springs
with rotated slabs, swooping cursor strikes, and spinning geometric sunbursts.

## Assigned Palette & Color-Inversion Cycle
- **Electric Lime (`#BEF264`)**:
  Act 0 cold-open hook surface, Beat 06 strobe inversion, and Act 3 hero highlight slab.
- **Pitch Obsidian (`#09090B`)**:
  Ultra-crisp black stomp typography on bright fields, Beat 04 overdrive bg, and Act 3 studio void.
- **Hyper Cobalt (`#2563EB`)**:
  Act 1 prompt-engineering full-bleed backdrop and Act 3 specification badge.
- **Hot Coral (`#FB7185`)**:
  Act 2 60fps render-engine backdrop and Act 3 finale perimeter strobe.
- **Pure Flash White (`#FFFFFF`)**:
  Beat 02 full-screen color inversion, crisp backing slabs, and high-contrast Cobalt/Obsidian copy.

## Typography & Percussion Audio Direction
- **Stomp Display**: `Inter, "SF Pro Display", -apple-system, sans-serif` (`weight: 900`, `-4.5px` tracking).
- **Beat Counters & CLI Pills**: `ui-monospace, "SF Mono", Menlo, monospace` (`weight: 700–800`).
- **Caption Preset**: `"kinetic_pop"` word-by-word active highlight anchored in the bottom safe zone.
- **Cut Transition**: `"shutter"` (`#09090B` & `#BEF264` rapid percussion wipe at `[4.5, 9.0, 13.5]`).
- **Audio Bed & Foley**: `"kinetic_drums"` BGM synced to `"impact"`, `"sub_hit"`, `"click"`, `"pop"`, and `"shutter"`.

## 4-Act Short Film Choreography (18 Seconds)
1. **Act 0 · Electric Lime Hook Slam (`0.0s–4.5s`)**
   - Opens on full-bleed `#BEF264` Electric Lime (`0.0s–2.5s`), hard-inverting to `#FFFFFF` Pure White
     on the `2.5s` percussion hit.
   - Giant `"STOP / SCROLLING."` slams onto a rotated slab with an underline bar and corner beat brackets.
2. **Act 1 · Cobalt Prompt & Cursor Strike (`4.5s–9.0s`)**
   - Flips to `#2563EB` Cobalt (`4.5s–7.0s`), hard-inverting to `#09090B` Obsidian at `7.0s`.
   - `"WRITE / ONE PROMPT."` lands inside a bold frame as a giant vector cursor swoops in and clicks.
3. **Act 2 · Hot Coral 60 FPS Sunburst (`9.0s–13.5s`)**
   - Flips to `#FB7185` Hot Coral (`9.0s–11.5s`), hard-inverting to `#BEF264` Electric Lime at `11.5s`.
   - A 28-ray spinning kinetic sunburst frames `"RENDER / 60 FPS."` with crisp solid backing slabs.
4. **Act 3 · Obsidian Studio Lockup (`13.5s–18.0s`)**
   - Locks into `#09090B` Obsidian with `#FFFFFF` & `#BEF264` `"OWN YOUR / STUDIO."` and dual-aspect CTA pill.

## Dual-Aspect Layout Rules (`16:9` & `9:16`)
- **Landscape (`1920×1080`)**:
  Hero stomp lines (`124px`) and sub-badges stay strictly above `H * 0.68` (`y <= 724`) with `1.58×`
  vertical line separation; `"kinetic_pop"` captions run cleanly at `y = 994`.
- **Portrait (`1080×1920`)**:
  Thumb-stopping stomp lines (`106px`) center between `y = 560` and `y = 920` (`< H * 0.68 = 1305`),
  leaving wide vertical breathing room above `"kinetic_pop"` captions (`y = 1665`).
- Always pass `maxWidth: safe.w - 84` on stomp words so camera zoom punches never clip frame edges.

## Anti-Patterns (Strict Prohibitions)
- **NEVER** build static dashboard boxes, slow gentle fades, or low-contrast muted palettes.
- **NEVER** call `stage.drawCaptions` or `stage.drawChapterRail`.
- **NEVER** use `Math.random()` or `Date.now()`.
