# 87 · The 80/20 Asymmetric Fulcrum

The hook takes its composition from the supplied thumbnail for [Better Than Yesterday’s Pareto explainer](https://www.youtube.com/watch?v=EAynHZE-lK4). Read the blue line across the top, then follow the red words down to the lifted fifth of the pie. A bright white center and shaded corners give the board depth. Let the drawing fill the frame without the black bars from the thumbnail.

Keep black ink around each letter, the lower rim of the pie and the silhouette of the machine. Use red for the small input and blue for the larger result. In the comparison shot, each percentage has its own pie because tasks and results have different totals. The lever is an analogy for unequal impact. The percentages are illustrative.

## Shot plan

| Seconds | Action and camera |
| --- | --- |
| 0–4 | Open on “DO MORE BY DOING LESS”. Tilt the pie toward the viewer and spring the red 72° sector out of its seat. |
| 4–8.5 | Cut to a pair of pies. Trace the arrow from 20% of tasks to 80% of results. Keep the unused part of each pie grey. |
| 8.5–12 | Push in on the short arm. Four iron plates land at 8.8, 9.4, 10 and 10.6 seconds. The bearing rocks on each impact. |
| 12–15.5 | Track the gold ball down two brass rails. Its dark seam turns through the highlight. |
| 15.5–20 | Cut wide to show the whole lever. The ball reaches the stop at 17.9 seconds. The load rises and the beam settles. |
| 20–24 | Return to the red sector. Hold “FIND YOUR 20%” while the arrow draws toward the selected slice. |

## Building another shot

- Keep the 24-second timeline at 30 fps. Set the music bed to `minimal_pad`. Chapter times, narration cues and sound effects live in the stage metadata.
- Compose landscape at 1920 × 1080 and portrait at 1080 × 1920. In portrait, split the hook after “MORE”, stack the comparisons vertically, and look along the beam to fit both ends. Check the falling fourth plate against “WEIGHTS” at 10.44 seconds.
- Each hand-lettered glyph has an advance and an SVG path on a 100-unit cap height. Add any missing letters to `letters` before changing copy. The `label` helper fits a whole line proportionally and registers the ink bounds in `stage.frameTexts` for readcheck.
- Three.js projects the mechanism through an orthographic camera. Canvas paints the visible faces, shadows, ink and highlights. Keep the pivot fixed in world space. Use beam coordinates for the tray, plates, rails, stop and ball. The rolling radius depends on rail spacing. Change `radius`, `railOffset` and `rampHeight` together if altering contact geometry.
- Drive motion from stage time. The tilt and impact response are choreographed. Check the ball against the stop, the low end against the floor and the full span against the frame after a change to the lift.
