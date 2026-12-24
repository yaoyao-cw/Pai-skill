# 42 · Müller-Brockmann Brutalist Type Poster (`swiss-kinetic`)

## Visual DNA & Editorial Purpose
Rooted in the 1950s Zurich International Typographic Style pioneered by Josef Müller-Brockmann,
Armin Hofmann, and Karl Gerstner, `swiss-kinetic` turns structural arguments and design manifestos
into kinetic museum posters. Every block, rule, and headline snaps to a visible mathematical column
grid over warm exhibition paper (`#F4F1EA`), pairing stark `#0D0D0D` neo-grotesk letterforms with
bold International Orange (`#FF3B00`) and Zurich Cobalt (`#2563EB`) constructivist slabs.

## Assigned Palette & Print Materiality
- **Swiss Museum Paper (`#F4F1EA`)**:
  Warm archival cotton stock rendered with subtle paper fibers (`drawPaperBackground`).
- **Grotesk Press Black (`#0D0D0D`)**:
  Heavy `3px–3.5px` baseline rules, flush-left neo-grotesk headlines, and structural ink blocks.
- **International Orange (`#FF3B00`)**:
  Primary asymmetric focal slabs, kinetic highlight bands, and active ratio callouts.
- **Zurich Cobalt (`#2563EB`)**:
  Proportional Fibonacci circles, counter-sliding typographic bands, and harmonic diagonal bars.
- **Drafting Stone (`#78716C`)**:
  Visible 12-column / 6-column modular grid hairlines and archival museum folio headers.

## Typography & Sound Direction
- **Display Grotesk**: `Inter, "Helvetica Neue", Arial, sans-serif` (`weight: 900`, `-3px` to `-5px` tracking).
- **Folio & Specifications**: `ui-monospace, "SF Mono", Menlo, monospace` (`weight: 700–900`, uppercase).
- **Caption Preset**: `"swiss_brutal"` solid `#0D0D0D` architectural bar with `#FF3B00` leading tab.
- **Cut Transition**: `"shutter"` (`#FF3B00` & `#0D0D0D` angled print-press blade at `[5.0, 10.0, 15.0]`).
- **Audio Bed & Foley**: `"editorial_pulse"` BGM accented by `"stamp"`, `"shutter"`, `"whoosh"`, `"click"`, and `"impact"`.

## 4-Act Short Film Choreography (20 Seconds)
1. **Act 0 · Giant `01` & Asymmetric Poster Grid Snap (`0.0s–5.0s`)**
   - Visible modular hairline columns frame a monumental cropped `"01"` (`decorative: true`) over
     snapping `#FF3B00`, `#0D0D0D`, and `#2563EB` geometric slabs.
   - Flush-left grotesk display copy establishes `"OBJECTIVE / VISUAL / ORDER."`
2. **Act 1 · Counter-Sliding Typographic Bands (`5.0s–10.0s`)**
   - Three full-width brutalist poster bands (`CLARITY`, `OVER`, `DECORATION`) counter-glide
     horizontally inside `#0D0D0D`, `#FF3B00`, and `#2563EB` slabs with sliding index squares.
3. **Act 2 · Proportional Bar & Circle Ratio Matrix (`10.0s–15.0s`)**
   - A mathematical Swiss dissection contrasts an `80% SIGNAL` field (nested proportional Cobalt
     and Orange golden-ratio `1:1.618` circles) against a dense `20% PURE INK` black column.
4. **Act 3 · Müller-Brockmann Diagonal Rhythm Lockup (`15.0s–20.0s`)**
   - Inspired by iconic Tonhalle Zürich concert posters, `-45°` tilted bars in `1:2:3:5:8` harmonic
     widths pulse rhythmically beside `"FORM OBEYS RHYTHM."`

## Dual-Aspect Layout Rules (`16:9` & `9:16`)
- **Landscape (`1920×1080`)**:
  12-column Zurich poster grid above `y = 930`; asymmetric left type column paired with right-hand
  constructivist geometry in Acts 0 and 3; horizontal 80/20 split in Act 2.
- **Portrait (`1080×1920`)**:
  6-column vertical street-poster layout above `y = 1585`; vertical hero blocks stack cleanly above
  flush-left headlines, keeping unobstructed clearance above `"swiss_brutal"` captions (`y = 1665`).
- Mark giant cropped numerals and top folio chrome `decorative: true`, maintain `>= 1.55×` vertical
  line spacing, and pass explicit `maxWidth` on every `stage.drawText`.

## Anti-Patterns (Strict Prohibitions)
- **NEVER** use dark `#070a12` backgrounds, rounded glassmorphism cards, or soft blurred neon glows.
- **NEVER** call `stage.drawCaptions` or `stage.drawChapterRail`.
- **NEVER** use `Math.random()` or `Date.now()`.
