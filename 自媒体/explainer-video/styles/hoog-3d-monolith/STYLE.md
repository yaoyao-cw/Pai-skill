# Hoog Stylized 3D Architectural Explainer
## Hoog 电影感纯三维模型科普重构

[The Road That Rises](demo/index.html) · [Style metadata](style.json) · 24 seconds · 30 fps

A ship approaches a bridge that sits below its mast. The camera follows a cable over a wheel and down to a stack of iron plates. As the plates descend, the road climbs. The ship passes underneath and traffic resumes.

This is a fictional port and a simplified vertical-lift bridge. The supplied contact sheet shows live action, red relief and monochrome effects. Its colors inform the model materials. The architectural CGI, camera moves and lettering follow the written brief.

### Shot plan

| Seconds | Camera | Physical cue |
| --- | --- | --- |
| 0–4.5 | Sweep in from behind the ship toward the channel axis | The striped gates fall. The mast stands above the low truss. |
| 4.5–9 | Cut to a close orbit around the sunlit sheave | The bearing stays still as the ochre spokes turn behind it. |
| 9–14 | Follow one red counterweight down its guides | The truss rises on the other side of the same pier. |
| 14–19 | Cut to water level and retreat ahead of the bow | The strip of sky above the mast shows the available clearance. |
| 19–24 | Crane back to a high three-quarter view | The stern clears, the road settles, the gates rise and cars cross. |

### Light, color and scale

- Use the warm directional key to separate the narrow faces of the towers. Keep the rim cooler and let the sun cast a continuous shadow across the truss and water.
- Start with chalk concrete `#DEDBCD`, red oxide `#944347`, ochre `#C98A37`, charcoal `#12181E` and nearly black green `#1F2520`. Reserve `#F3F6F5` for rails, paint and lettering. These are input colors. Atmosphere, ACES and shadow change the displayed pixels.
- Signal scale with small repeating details such as formwork seams, mooring posts, ladder rungs and lane markings. Keep the distant roofs simple. The mast should be legible against the gap below the road.
- Water uses a reflected camera at half resolution, with surface distortion in world coordinates. Screen grain stays fixed on a paused frame.

### Layout and motion

Use one sentence-case label per shot in Helvetica Neue or Arial. A fine leader ends in a small two-tone pin projected from a model coordinate. Keep the label inside `st.safe` and draw it with `st.drawText`. The final shot stays unlabeled until the deck has nearly seated.

The wide view separates the ship and towers diagonally. Portrait turns toward the channel axis, increases the vertical field of view and reserves sky for the label. The close-up keeps the two cable runs and the sheave in a single vertical composition.

When adapting the model, keep the deck, cable lengths, counterweights and wheel rotation tied to the same lift distance. The opposite cable runs change length by equal amounts. Divide travel by the groove radius to turn each wheel in radians. Check the stern against the far edge of the span before starting the return stroke.

### Host review

Serve the demo from the repository root so its local import map resolves. Inspect both aspect ratios at 1.8, 7.8, 10.8, 13.4, 17.5 and 23.8 seconds. Watch the rim clearance, the moving label pin, the sky above the mast and the road joints after landing. The soundtrack uses `docu_drone` with timed mechanical accents in the stage event list.
