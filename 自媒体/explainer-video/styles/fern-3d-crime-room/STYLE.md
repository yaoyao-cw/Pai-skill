# Seven Seconds in Room B (Director's Cut)

A fictional reconstruction of a 6.60 m walk through a vault corridor. The first step, the interruption of a crimson beam and the final footprint give the viewer three points in time to compare. The closing plan shows the route from above.

**24 seconds · 30 fps · 720 frames · `docu_drone`**

| Film time | Camera | Action |
| --- | --- | --- |
| 0–6 s | Orbit, then push toward the wheel | The lamp picks out the ledger. The three evidence cards fold away as the title fades. |
| 6–11.5 s | Follow the wheel, then pull back through the doorway | The door swings inward to reveal the figure against a frosted wall. The near wall lowers from 9.93 to 11.06 s as the walk begins. |
| 11.5–17.5 s | Track alongside the figure | The lens moves closest at 14 s, when a red reflection flares on the lead leg. The camera eases back as the figure slows. |
| 17.5–24 s | Rise into a measured plan | The cards return. The door arc and survey ticks appear around the footprints. The last frame holds the seven-second finding and the frame count. |

## Time and distance

The top clock shows fictional scene time in hours, minutes, seconds and frames. The lower ruler follows the figure's centre. Its 44 divisions are 15 cm each. The leading foot reaches the beam 30 cm ahead of the body at the midpoint.

| Event | Film frame, starting at zero | Scene time | Distance |
| --- | --- | --- | --- |
| First stride | 315 | 02:18:00:00 | 0.00 m |
| Beam interruption | 420 | 02:18:03:15 | 3.30 m |
| Final stance | 525 | 02:18:07:00 | 6.60 m |

## Art direction and reuse

- Keep a cool steel and concrete base. Reserve amber for the desk, cyan for the camera sweep and crimson for the crossing. A single shadow-casting key defines the cut edges.
- Build repeated details through `part` before `assemble()`. Instances share geometry and finish within each moving parent. Keep the hinge, wheel and sliding bolts on separate pivots.
- The walk uses twelve landings and two-link leg IK. Change `X0`, `X1`, `Z` and the timing constants together with the floor marks, event cues and captions. Keep the printed soles and feet on the same landing coordinates.
- `wide` fits the projected section into the area reserved for the model. Portrait turns toward the long axis and stacks the title above the room. The plan projects through the same camera. Update its cut edges and `bounds` together when moving walls.
- `blendShot` eases the camera between compositions over 4.07–6.49 s, 10.48–12.55 s and 17.5–22.58 s. It interpolates distance logarithmically to keep the final approach smooth. Preserve those overlaps across chapter boundaries.
- Keep the cards in the wide views and the caption band clear of the beam. In portrait, leave a separate row below the caption for the distance ruler. The closing timer sits beside the room in landscape and above it in portrait.
- All geometry, maps, particles and light volumes are local. Seek directly with `window.seekTo(t)`. Use `?capture=1&aspect=9:16` for the vertical frame or `?nocap=1` to hide the narrative captions.

[Demo](demo/index.html) · [Style metadata](style.json)
