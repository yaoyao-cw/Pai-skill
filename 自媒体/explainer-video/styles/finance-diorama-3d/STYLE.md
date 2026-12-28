# Stylized Finance History Diorama
财经历史立体微缩场景与股市叙事 · Bombay, 1992 · 一张银行回执

A crowd watches a price climb. Two bankers exchange a sheet of paper after hours. When a red seal invalidates the receipt, the chairman asks where the securities went.

The visual reference is the in-video animation of [DOK.io](https://www.youtube.com/watch?v=zay8CuiBUQ8). The characters, document and market curve are fictional illustrations. The chart conveys direction only. The film makes no claim about a particular trade, price or named individual.

## Art direction

Use fine umber contours, angular shadows on suit lapels, reflected light on skin and visible fibers in the paper. Keep depth legible through overlap and relative motion. The city sits behind the metal window jambs. The actors stand between the glass and the near edge of the desk. Leave a gap between their faces for the pendant light.

| Element | Color | Application |
| --- | --- | --- |
| Ink and night | `#19191F` · `#1C2335` | Silhouettes against lit windows |
| Teak and brass | `#614136` · `#AB7954` | Tables, station hardware and lamp spill |
| Ivory and green | `#F9F2D9` · `#45635D` | Projection screen, market line and engraving |
| Milestone | `#FFFEFA` · `#C95356` | White numerals with a red final digit and a short cast shadow |

Reserve heavy sans serif type for the date and closing question. Set the bank heading in an engraved serif. Keep the ticker inside the cornice. Each quote lamp is an arrow, leaving the market board clear of incidental figures.

## Cut sheet

| Time | Shot | Motion and sound |
| --- | --- | --- |
| 0–4 s | Railway platform | Push through steam. Reveal the four digits in sequence, landing on the last digit at 1.2 s. |
| 4–9 s | Exchange floor | Track past the cheering traders. Trace the green curve toward the raised hand and hold the peak after the chime at 7.3 s. |
| 9–14 s | Private deal | Cut from daylight to indigo. Dolly from the hanging light toward the handshake and the paper beneath it. |
| 14–18.5 s | Receipt insert | Match the ivory sheet to a top-down desk. Bring the stamp in from the right. Strike at 16 s, then lift to expose the ink. |
| 18.5–24 s | Board meeting | Pull back in morning light. Follow the chairman’s gesture to the broker in brown. Hold the question through the last frame. |

The 24-second stage runs at 30 fps. The renderer receives the `editorial_pulse` bed and timed Foley events through stage metadata.

## Framing and adaptation

- **1920 × 1080** — Compose across a broad cinema aperture with a 112 px matte at each horizontal edge. Keep the faces, handshake, date and seal inside the live area.
- **1080 × 1920** — Open the aperture to full height. Raise the skyline and light, bring the two speakers into the center, and build the lower foreground from the desk, ledger and pen. Place the date above the couple and the question inside the bottom safe area.
- **Projection** — Three.js projects each parallel plane through one perspective camera. Canvas draws the cels and the shaded faces of the solid stamp. Set the camera from local shot time on every seek. Keep the stamp pivot and impression in the same paper coordinates.
- **Artwork** — The five original WebP sources are embedded at the end of `demo/index.html`. The first three have transparent backgrounds. The fourth pairs night and day views vertically. The fifth is the railway backdrop. Preserve those layouts when replacing artwork.
- **Timing** — Edit the chapter boundaries and Foley events together. Keep all readable text in `st.drawText` so the stage can report transformed bounds. Check the first and last frames of each cut, the 16 s contact frame and the released seal at 17.7 s.
