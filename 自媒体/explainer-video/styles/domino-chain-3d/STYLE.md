# The Thirtieth Domino

A steel ball rolls through clipped grass and tips a five-centimetre domino. The camera stays with the advancing edge as the stones grow past a spectator, the lights around the park and eventually the apartment towers.

## Visual reference

The [Domino effect simulation Dude benchmark](https://www.youtube.com/watch?v=5uHUVyy3rNw) puts pale, heavy slabs outdoors in hard afternoon light. Keep the near face in cool shade, with warm light down the narrow edge. The pips are deep cups with a bright lip. A recessed bar separates the two halves. The reference thumbnail’s field, skyline and observer are recreated procedurally. The phone-holding spectator is a fixed, shadow-casting profile.

Use the [Idan David Animations comparison](https://www.youtube.com/watch?v=JxAMNzlUFFE) for the sense of scale. Both channel records in `style.json` preserve the supplied dossier snapshot dated 12 December 2026.

## Shot plan

The demo runs for 24 seconds at 30 fps. All six shots follow the same continuous fall.

| Time in seconds | Camera and action |
| --- | --- |
| 0–3.35 | Start at grass level. The striped ball hits at 0.65 seconds. A brief **5 cm** sets the scale. |
| 3.35–6.85 | Rise over the overlapping stones. **×1.30** gives the growth factor. |
| 6.85–10.50 | Hold the spectator on the left, then accelerate with the line. Keep this field view free of type. |
| 10.50–14.65 | Drop below the contact point. Frame the pips and bright edges against the sky. |
| 14.65–18.10 | Look down the line from above to reveal the increasing gaps. |
| 18.10–24 | Frame the last three stones against the city. Show **101 m** briefly, then follow the final fall and crane over the dust. |

Portrait moves farther along the chain and changes the vertical field of view. Each scale mark uses the stage safe area and appears alone. Keep the open field and the landing clear of captions and playback graphics.

## Geometry and timing

- One world unit is one metre. The height of stone **n** is **0.05 × 1.30ⁿ⁻¹** metres. Stone 15 is 1.97 m tall. Stone 30 is 100.77 m tall, rounded to 101 m on screen.
- Width is half the height and thickness is 13%. The clear gap is 54% of the outgoing stone’s height. Its leading edge pivots through `asin(gap)` before touching the next back face.
- The fall uses an analytic acceleration curve with progressively longer intervals. Solve from the last stone backwards on every seek. Near the ground, support transfers from the outgoing tip to the next stone’s heel. This is a choreographed contact model with fixed pivots.
- The same contact times drive chalk dust, small camera impulses and Foley over `minimal_pad`. The final slab starts falling at 20.45 s and lands at 22.50 s. Its perimeter throws up the largest plume.

## Adapting the demo

Edit `firstHeight`, `growth`, `count`, `gap` and `interval` together. Recheck the spectator position, city clearance, final camera path, spoken comparison and scale marks after any change. The shadow camera follows the action while the direction of sunlight stays fixed. Seeded grass, trees and buildings are built once at a constant world scale.

For a six-still review, compare both aspects at 0.35 s, 7.6 s and 21.4 s. Check the ball and first stone, the spectator and shadow line, then the clearance above the tilting skyline-scale stone. Scrub across 22.50 s to check the landing.
