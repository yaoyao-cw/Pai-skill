# ColdFusion Dark Tech Documentary · ColdFusion 暗黑科技与商业纪实

**NVIDIA | From Games to AI** follows one idea across five shots. A flight simulator redraws many pixels together. A parallel array shows how the work can be divided. The same visual pattern returns in rows of machines training a model.

The channel benchmark is [ColdFusion](https://www.youtube.com/@ColdFusion), with [The NVIDIA Scandal Goes Deeper than You Think](https://www.youtube.com/watch?v=PptRrzYY61w) as the catalog reference. This demo tells an original, illustrative story. The chip, game, pigeon and server room are drawn in code. The array illustrates concurrency and carries no claim about a particular GPU's internal layout or performance.

## Picture direction

Use the supplied six in-video frames as a guide to switching media. Give the diagrams a worn charcoal surface and crisp, flat silhouettes. Reserve shallow focus and directional light for the hardware. Keep the warm natural-history insert close enough to see the bird's iris. The black gutters in the contact sheet stay outside the composition.

| Source cue | Colour and treatment |
| --- | --- |
| Cut-paper date and speech bubble | Chalk on `#343438`, an angular `#FEFEFE` paper slip and a small `#C50035` enamel accent |
| Pigeon against warm timber | `#140704` shadows, `#62330D` and `#71471C` highlights, green and plum neck feathers |
| Lattice | `#CDCDCE` rails with `#B8B8B9` diagonal braces. Carry the truss beyond the picture edge. |
| Rail crossing and flight deck | `#AD9A7F` arches, `#83BDD1` sky, `#C1C5C4` framing and fine white contours |
| Direction sign | White keyline around `#FFC728` on `#0097FF`. Echo the arrow colour at the advancing edge of the calculation. |
| Hardware bookends | `#07111E` shadows, blue haze, shallow focus on the package and a hard overhead light in the aisle |

## Cut sheet

The edit runs for 24 seconds at 30 fps. Frame ranges include both endpoints. Use direct cuts and give the viewer time to read after each reveal.

| Frames | Seconds | Camera and action |
| --- | --- | --- |
| 0–131 | 0–4.4 | Open on the engraved lid. Pull back and turn the board slightly as the softbox reflection reveals the package edge. |
| 132–275 | 4.4–9.2 | Move toward the CRT. Bank the horizon behind a fixed cockpit. The train passes under the blue sign as the ground moves across the windshield. |
| 276–419 | 9.2–14 | Cut to a chalk lattice. Widen the angle while eight lanes light up in parallel. Amber leads the cyan fill. |
| 420–575 | 14–19.2 | Bring a frosted photographic mount level. Push in on the eye as a thin scan crosses the image. Reveal the species only after the scan. |
| 576–719 | 19.2–24 | Travel down an aisle of servers. Let the nearest faces pass the lens while the ceiling lights converge above the final line. |

Use the `docu_drone` bed. A click introduces the CRT, short ticks mark the computation, and a shutter opens the archive shot. Keep the low-frequency accents at the two changes in physical scale. The stage exposes narration, cue timings and sound events to the film builder.

## Composition and type

Set the date in a loose chalk hand, the paper label in italic Georgia and the engraved name in bold Helvetica. Use upright Georgia for the closing line. Set the archive description in sans serif and reserve its italic answer for the right end of the glass. Keep titles separate from narration. All visible lettering passes through `st.drawText` with a width limit.

| Layout | 1920 × 1080 | 1080 × 1920 |
| --- | --- | --- |
| Safe text area | x 96–1824, y 72–988 | x 72–1008, y 140–1700 |
| Hardware | Grazing view, wide aisle | Steeper board angle, taller corridor with lower camera |
| CRT and diagram | Text on the left, action to the right | Date and paper above monitor, title above a taller lattice |
| Archive | Broad glass mount, slightly above centre | Fit the entire mount across the frame with cool defocused light above and below |

## Implementation and review

`demo/index.html` uses the local Three.js import map for perspective projection and Canvas 2D for the image layers. `resolveScene` selects the shot from stage time. Seeded plates hold static artwork. Camera position, light, grain phase and status indicators can be evaluated in any seek order. The layout reads `st.safe` and `st.isPortrait` on each draw.

For six review stills, sample **1.8, 5.8, 10.8, 15.8, 17.8 and 21.8 seconds**. Inspect the lettering on the moving chip, the cockpit silhouette, the parallel wave, the archive before and after recognition, and the final vanishing point. On a browser-enabled host, use `node core/render/readcheck.mjs coldfusion-empire --aspect both` and `npm test` for the repository gates.
