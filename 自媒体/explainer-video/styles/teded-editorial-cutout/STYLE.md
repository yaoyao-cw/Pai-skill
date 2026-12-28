# TED-Ed Rich Editorial Cutout Animation
## TED-Ed 艺术感扁平插画与纸艺剧场

[A One-Way Ticket on the Wind](demo/index.html) follows a dandelion seed with a suitcase. A gardener blows on the flower. Its white filaments spread into a striped parachute, carry the traveler past a swallow and fold back into a tuft beside a snail. The change of scale lets us see what makes the seed such a good passenger.

## Drawing from the reference

The six supplied [TED-Ed](https://www.youtube.com/@TEDEd) frames range from a sea-green miniature landscape to a peach stage, a quiet orchard and a yellow meadow. The common features are fine irregular contours, expressive profiles, flat pigment and long areas of uninterrupted color. Black strips around the source stills belong to the framing. The painting fills the stage in both formats.

| Scene element | Paint | Handling |
| --- | --- | --- |
| Orchard | `#A5AF9D` `#5C6D45` | Sage air, overlapping olive crowns, one blue coat |
| Seed close-up | `#86AEA2` `#5FB7A5` | Celadon wash, teal body, cream filaments |
| Village | `#F4AC9C` `#D76343` | Peach sky and terracotta contours behind the traveler |
| Swallow | `#B5DAE3` `#272849` | Powder-blue sky with a midnight-indigo silhouette |
| Landing | `#DACD7E` `#F3AF45` | Straw yellow, amber flower centers, cool foreground leaves |

The swatches are representative of the stills. Indigo and amber accents carry the warm and cool contrast across cuts. Shade the cheek, wing or jacket with a second cut shape. Keep perspective legible with differences in scale, value and travel speed. Reserve the darkest lines for eyes, hands and moving joints. The paper texture uses fixed noise at three scales plus short fibers. It stays stationary as the camera moves.

**Typography** follows the wordless frames. Character gestures and the striped canopy carry the explanation. The demo contains no visible text. If adapting it for a labeled lesson, keep a single short phrase in open sky with `st.drawText`, measure it inside `st.safe` and recheck both layouts.

## Timing at 30 fps

| Seconds | Frames inclusive | Direction |
| --- | --- | --- |
| 0–4.6 | 0–137 | Push toward the gardener. The cheek swells, the eyes close and the seeds break away in batches. |
| 4.6–9.4 | 138–281 | Cut to the seed's height. The white fan opens into seven alternating panels. Ease back as the flower drops away. |
| 9.4–14.6 | 282–437 | Track the passenger above a village. The sun barely moves while three ridges slide past at different speeds. |
| 14.6–19.2 | 438–575 | Cut to blue. The swallow banks, opens its beak and dives below the case. The traveler's gaze turns back. |
| 19.2–24 | 576–719 | Follow the descent into the meadow. Compress briefly at ground contact, then allow time for the tuft to return and the traveler to wave. |

These timings are original editorial choices. Still images convey composition and color but do not establish shot lengths. The music preset is `minimal_pad`. Stage events cue the breath, canopy, lift, close pass and landing.

## Reuse and layout

- The stage uses a scale of 1.6 pixels per drawing unit. The canvas is 1200 × 675 units in landscape and 675 × 1200 in portrait. The safe-area center anchors the flight.
- In portrait the flower sits below the gardener, the village horizon drops, the swallow approaches from below and the landing pair move closer together. Recompose each shot before adjusting its zoom.
- Keep `traveler()` shared across the five shots. Animate `sail` from 0 to 1 to open the canopy, use `wind` for limb and scarf drag and `alarm` for the startled expression. All pose inputs derive from the requested time.
- Three.js supplies the Bézier flight curves through the local import map. Canvas 2D draws the artwork. No image files, remote fonts or external services are needed.

Benchmark metadata points to [What happens if you accidentally eat moldy food?](https://www.youtube.com/watch?v=1IVlILdETAw) by Josephine Wee. The seed journey is an original demonstration.
