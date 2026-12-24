# Astrum Deep Space Planetary Visualizer
## Astrum 深空行星渲染与航天科普

**24 seconds · 30 fps · 16:9 and 9:16 · docu_drone**

A moon crosses Jupiter while its shadow races ahead of it. A cut to Saturn reveals a tiny spacecraft. As the camera closes in, the bright dot resolves into a silver dish. Its signal becomes the last moving subject before the title.

### Reference and visual choices

The six supplied frames from [Astrum](https://www.youtube.com/@astrumspace) span an illustrated planet comparison, a Saturn composite, an antenna close-up, a wordmark and two archival collages. This demo follows the CGI flyby and the lit antenna. It takes the cool and warm dust colors from the collages and the thin white lettering from the wordmark. The original shot sequence follows the subject of [What Voyager 1 Found Beyond the Edge of Our Solar System](https://www.youtube.com/watch?v=NiVGpee8M7s).

Fill the native frame with sky. Let the limb run out of frame on approach. Keep the probe readable against the dark side of the planet or a stretch of open sky. Use the bright reflector to carry the eye across the hard cut at 10 seconds. Keep visible type to subject names and the final title.

### Color and light

| Sample | Use |
| --- | --- |
| `#04060A` | Star field between the dust lanes |
| `#141C35` | Cold blue background behind the transmission |
| `#404A57` | Slate haze behind the dish |
| `#828377` | Muted ochre-gray in Saturn's upper cloud layers |
| `#D5EEFD` | Reflected skylight and thin radio wavefronts |
| `#563A3C` | Rust-colored dust around the title |
| `#F5FCFD` | White type and brightest enamel highlights |

Keep the night side dim enough to see the limb against the sky. Only the sunlit edge gets a strong atmospheric highlight. On Saturn, preserve the gap between the major rings and the wedge of shadow behind the planet. On the probe, use cool reflected light to bring out the rods and instrument housings. Leave the recess around the feed dark.

### Shot plan

| Time | Picture and motion | Type |
| --- | --- | --- |
| 0–5 s | Push toward Jupiter. Io moves across the lit edge as the Great Red Spot rotates into view. | Jupiter and Io |
| 5–10 s | Cut to a tilted view across Saturn's rings. Pull back from the planet while Voyager passes closer to camera. | Saturn |
| 10–15 s | Cut to the concave reflector. Orbit toward its optical axis and reveal the truss and camera platform. | High-gain antenna |
| 15–19.5 s | Reverse the viewing angle. Four pale wavefronts leave the dish as the probe recedes against blue dust. | Leave the transmission clear. |
| 19.5–24 s | Cut to a warmer field. Let the widely spaced title settle first, then introduce the location. | VOYAGER 1 / Interstellar space |

The probe geometry, cloud patterns, flyby distances and signal speed are illustrative. Treat the nebulae as a documentary backdrop. The sequence compresses the voyage and does not describe an ephemeris or a measured radio trace.

### Typography and framing

- Set subject labels in Avenir Next Regular with a thin dark edge. Use Optima with generous tracking for the title. Both stacks fall back to local sans-serif fonts.
- In landscape, use the lower left for the planet names and the open left side beside the reflector for the antenna label. Keep the final title centered in the safe area.
- In portrait, angle Saturn's rings more steeply, bring Io in from the left and move the probe along a rising diagonal. Keep Jupiter's label below the globe. Move the other labels above the subject to clear the lower ring arc and the long antenna rods.
- Register all lettering with `st.drawText`. Size changes go through `maxWidth`. Test the full title with the supporting line visible, including font fallback.

### Implementation and review

The local Three.js renderer draws a full-frame shader and a perspective model into the stage canvas. It caches one cloud or nebula texture per active shot. Camera pose, illumination, transit, ring depth and radio wavefront positions are evaluated from the requested stage time. The cache can be rebuilt on any cut. The sky and reflector textures use seeded generators.

Change the cut times in `chapters`, the camera paths in `frame` and the type positions in `lettering`. Keep sound cues in stage metadata synchronized with the corresponding cut or transmission. Use the repository server with `?aspect=16:9&capture=1` or `?aspect=9:16&capture=1`. Check the moving limb at 2.5 s, ring occlusion at 7.5 s, dish shadows at 12.5 s, wavefronts at 17 s and the full title at 22 s. Scrub backward across a cut to confirm the same composition returns.
