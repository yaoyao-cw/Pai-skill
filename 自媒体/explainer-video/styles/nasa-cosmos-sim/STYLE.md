# NASA Scientific Space 3D Simulation · NASA 科学级天体与轨道三维仿真

**Light Around a Black Hole** follows an orbiting telescope across the limb of Earth, cuts to a stellar outflow, then moves from a distant disk to the light that wraps around a black hole. The last two shots carry the explanation entirely through the motion of the light.

The visual reference is the supplied set of in-video frames from [NASA Goddard](https://www.youtube.com/@NASAGoddard). The demo uses original procedural imagery. The observatory takes the place of the ground observers in the twilight frame. The channel ident is omitted.

## Shot design

| Seconds | Camera and subject | What to preserve |
| --- | --- | --- |
| 0–4 | Track the telescope along a circular arc and approach its open aperture. | Keep both solar wings in frame. A warm sunrise grazes the cloud tops under a narrow blue limb. |
| 4–9 | Cut into the outflow. Change the viewing angle as the tracer particles cross the frame. | Peach polar shells overlap a blue equatorial waist. The center stays translucent. |
| 9–14 | Push toward the disk as the line of sight rises from 5° to 11° above its plane. | Hold the entire disk against the galactic dust lane long enough to read the scale change. |
| 14–19 | Cut above the shadow and follow the far side of the disk over the thin inner ring. | Keep a strip of black between the two arcs. Let the outer disk fill the corners. |
| 19–24 | Reverse the view from inside the disk cavity and roll toward the starfield. | Let the foreground stream fall across the lower frame. Leave the sky visible above it. |

## Color, light and type

- Preserve a neutral **#060606** sky and a fully black shadow. The Earth's twilight tends toward **#1B1C30**. The galactic plane uses a broad mist, a narrower **#80604E** dust lane and fine point sources.
- Reserve **#9991B8** and **#E1D6E7** for the diffuse outflow. Use a darker red outer disk with **#F67720**, **#F9D972** and **#FDF8B1** along the hotter filaments. The disk emits its own light.
- Use Helvetica Neue or Arial in mixed case. Place a single subject and one short reading in the safe area. Fade the reading before the cut. Keep the final ten seconds free of text. Use `?nocap=1` for clean plates.

## Implementation notes

The demo uses local Three.js and the project's `ExplainerStage`. The stage composites the WebGL canvas and registers both lines through `st.drawText`. The 1920 × 1080 and 1080 × 1920 cameras use separate offsets, lens scales and telescope tracking distances. Use `?aspect=9:16` for the vertical composition.

The orbit table integrates light paths in the Schwarzschild model in units of the Schwarzschild radius. At each pixel the shader looks up the first two equatorial crossings. The reverse angle samples the captured branch. The displayed angle comes from the same camera parameter as the disk. The sky, gas temperatures, orbital timing and outflow are illustrative. The demo contains no measured telescope data.

Edit the cuts in `shots` and the framing in `frame()`. The particle phases and texture data are seeded once. All changing state comes from the requested time. Use the `docu_drone` bed and keep the cut effects below the narration.
