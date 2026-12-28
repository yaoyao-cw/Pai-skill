# Domain Knowledge Poster · 学科全景知识海报

Follow three landmarks on a single illustrated sheet. An apple drops beside a tree, Earth rounds a dip in a coordinate grid, and a photon travels away from an atom. The camera returns to the whole sheet with three circled equations and a red line joining the branches.

The visual reference is the supplied thumbnail for [The Map of Physics](https://www.youtube.com/watch?v=ZihywtixUYo) by @DomainofScience. The demo draws its own lettering, coastlines, diagrams and paper texture. The diagrams are mnemonic illustrations. The atomic orbits and gravity well are schematic.

## Directing the 24 seconds

| Time | Camera and ink |
| --- | --- |
| 0–2.55 s | Hold the white felt-tip title on dimmed paper. Let the map enlarge slightly as the ink clears. |
| 2.55–7.90 s | Push into the peach region. Follow the falling apple and circle **F = ma** at 5.2 s. |
| 7.90–13.50 s | Trace the first dotted crossing to the blue region. Earth passes the Sun. Circle **E = mc²** at 10.6 s. |
| 13.50–19.70 s | Follow the second crossing to the violet region. Electrons pass behind and in front of the nucleus. Circle **E = hf** at 16.4 s. |
| 19.70–24 s | Pull back until all three equations and both crossings are visible. Let the last two seconds settle on the map. |

Use the `editorial_pulse` bed with the stage's paper flips and quiet whooshes at camera departures. Align marker sounds with the first stroke of each circle.

## Drawing the sheet

- Start with peach, sky blue and lilac land masses on a leaf-green ground. Use near-black coastlines, a cream cloud for philosophy and a mauve coast for open questions. Keep the grain fixed to the paper.
- Give each branch one large moving demonstration, four smaller sketches with narrow inked labels and a cream equation slip. Keep the red pencil marks after leaving a branch so the final view records the journey.
- Draw headings from the rounded capital strokes in `alphabet`. Vary baseline, angle and pen width slightly. Reserve white for the cover. The opening holds **THE MAP / OF / PHYSICS** across the wide sheet and splits **THE** and **MAP** into separate lines on a phone.
- Use the broad reference composition across 1920 × 1080. In 1080 × 1920, stagger the three regions down the page. Keep the drawings in proportion and place the spare diagrams in the outer bends.

## Adapting the demo

Edit `branches` for titles, four topic pairs, artwork and equations. Add small drawings to `diagrams` in a roughly 110 × 80 unit box. Adjust `wide`, `tall`, the land contours and the two cubic crossings together when moving a landmark. The camera reads its destinations from the same arrays. Treat the red route as reading order.

The stage supplies time, aspect and safe bounds. Three.js rotates vectors, then Canvas draws the projected curves with the same pen as the rest of the poster. Use absolute time for every pose, including the partial red marks. The fixed seed is only for the paper.

Check the cover, camera crossings and final overview in both aspects. Project the full label before fading it near the safe edge. Keep the title footprint clear while the cover is visible. Hand-drawn headings register their own screen boxes, while topic names and equations use `st.drawText`.
