# 32 · Macroeconomic Gear Train

*How the Credit Cycle Works* runs for 24 seconds at 30 fps. A central bank turns the first wheel. A flash crosses the teeth to credit, then spending, before the drive splits toward inflation and asset prices. The reversal illustrates one possible policy response. The wheels show connections and lag without assigning a magnitude to any effect.

## Reference and drawing

The title study comes from the supplied thumbnail for [How The Economic Machine Works](https://www.youtube.com/watch?v=PHe0bXAIuk0) by [Principles by Ray Dalio](https://www.youtube.com/@principlesbyraydalio). Its navy picture occupies the middle 480 × 270 pixels of a 480 × 360 image. Use that picture area as the landscape composition. Leave the black padding out of both masters.

Draw a single ivory hairline with two returning curls at each corner. Center a small oval clock above the lettering, with a scroll on either side. Keep the two levels of italic type below a short rule. The clock, title, running time and model credit belong to this demo. The channel attribution and the comparison with [How Money Works Uncut](https://www.youtube.com/watch?v=wH8e6q-j5NY) live in `style.json`.

| Element | Treatment |
| --- | --- |
| Ground | Ink navy `#030921`, seeded cloth grain, a pool of cool light behind the gears |
| Display | Warm ivory `#FBF8EE`, tall single-stroke capitals with slight variations in slope and baseline |
| Secondary type | Bold italic Georgia with a Times New Roman fallback, optically centered under the rule |
| Wheels | Pale gold reflections, shaded brass flanks and dark blue enamel bearings |
| Inflation | Copper rim and oxblood enamel, with the same ivory strokes as the other symbols |

Display letters are paths in `alphabet`. When changing a heading, add any missing glyphs there. Keep the ink bounds in `st.frameTexts` and use `st.drawText` for the italic copy. Break phrases by meaning. Keep the horizontal rule clear of the first line.

## Camera and action

| Time in seconds | Shot | Action |
| --- | --- | --- |
| 0–3.2 | Title page | The clock hand sweeps, the rule grows and the title pushes forward. |
| 3.2–7.2 | Interest rates fall | The bank dial turns down. The drive accelerates and light crosses to the banknotes. |
| 7.2–11.6 | Credit expands | Cut across the axis and track from the fanned notes to a striped shop awning. |
| 11.6–15.8 | Prices climb | Pull back from the shop. Two successive reflections reach the price tag and the house. |
| 15.8–19.8 | Rates rise | Isolate the bank from an oblique angle. The dial sweeps back as the drive stops at 17 seconds and reverses. |
| 19.8–24 | The credit cycle | Cut square to all five engraved hubs. Trace the two branches again and hold the conclusion. |

The audio bed is `docu_drone`. Time the click to the stop, the final chime to the wide cut and the lighter ticks to the diagram changes. The demo exposes chapter, caption, narration and sound event metadata through the stage. Use `?nocap=1` when another layer provides the explanatory captions.

## Mechanical construction

Load Three.js through the local import map. Each `THREE.ExtrudeGeometry` has eight pierced windows, a depth of 29 model units and a pitch radius of six units per tooth. The 34-tooth bank drives 24 teeth for credit and 30 for spending. Spending drives 22 for inflation and 24 for assets.

Project the wall facets with the orthographic camera. Shade each visible wall from its transformed normal, then draw the pierced front cap, bevel highlights, screws and fixed enamel bearing in that order. The bearing belongs to the axle so the engraved symbol stays legible as the rim spins. Use a single integrated drive angle at time `t`. At every contact the follower turns by the negative driver-to-follower tooth ratio with a half-tooth offset at the line of centers. Seeking across a cut must preserve phase.

## Layout and review

- **1920 × 1080** uses a frame inset of 81 × 90 px. Alternate the illustration and the text column. Reserve the top and bottom of the final shot for the heading and conclusion.
- **1080 × 1920** uses a frame inset of 46 × 84 px. Stack the cover over three lines. Turn the train a quarter turn, counter-rotate the symbols and place the explanatory copy below the mechanism. Keep text within the stage safe area from y = 140 to 1700.
- Review at 1.35, 5.2, 9.6, 13.5, 17.7 and 22.6 seconds. Check the curls, the two outgoing contacts on the spending wheel, the reversing index and clearance above the credit wheel in the final shot. Scrub backward through 17 seconds to check the reversal.
