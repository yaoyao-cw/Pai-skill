# Branch Education 3D Chip & Hardware · Branch 级芯片与计算机 3D 剖视

`branch-hardware-3d` brings the viewer from the voltage regulators around a CPU socket to the conducting channel under a transistor gate. The last cut reveals where a processor fits inside a handheld computer.

The visual reference is [Branch Education](https://www.youtube.com/@BranchEducation), particularly the motherboard, exploded handheld and dark tabletop cutaway in the supplied in-video frames. The [CPU episode](https://www.youtube.com/watch?v=16zrEPOsIcI) is the catalog benchmark. The models, display illustration and shot timings are original. The frames give lighting and composition cues, while the camera paths are interpretations for this 24-second demo.

## Shot plan

| Time at 30 fps | Camera and action | Readable landmarks |
| --- | --- | --- |
| 0–4.8 s · frames 0–143 | Crane toward an oblique motherboard. Two banks light up in sequence around the socket. | Yellow VRM callout, silver processor lid, cool grey DIMM slots, exposed contacts and retention arm |
| 4.8–9.6 s · 144–287 | Cut to a package on a smaller board. Separate the board layers, substrate, die and lid. Lower the viewing angle, then push toward the die. | A tiled silicon surface above solder balls and gold lands |
| 9.6–14.4 s · 288–431 | Track a moving point along a bent copper run. Pass the vertical vias and look down through the gaps to the crossing metal level. | A gold line and cyan carriers identify one path through the copper |
| 14.4–19.2 s · 432–575 | Arc toward the cut face of a planar transistor. The gate brightens, a thin channel forms under the insulator, then carriers cross the channel. | Gate, insulating strip, two teal regions and electron motion |
| 19.2–24 s · 576–719 | Cut to a bright bench. Hold the parts apart, lower the board and screen into the shell, then tilt up to the illuminated landscape. | Battery, processor, fan, mint and coral controls |

The socketed board and soldered package illustrate different mounting arrangements. The last shot shows another application of the same principle. The diagrams exaggerate clearances, layer thicknesses and carrier sizes for legibility. Sphere motion illustrates conduction and does not measure electron speed or signal propagation.

## Light, finish and type

| Reference color | Application |
| --- | --- |
| `#1E1E1E`, `#242424` | Near-neutral charcoal studio with fine grain and gentle edge falloff |
| `#BEBFBA` | Daylight worktop with a concrete bump map and broad contact shadows |
| `#58615E`, `#455451`, `#12644F` | Muted PCB family, graphite solder mask and green daughterboard |
| `#AAA9A3`, `#D4D2CD` | Midtone metal and brushed highlights on the heat spreader |
| `#C77B4E`, `#DB8651` | Copper sidewalls, interconnects and vertical contacts |
| `#FBEC65`, `#30D7F4` | Regulator or gate emphasis and cool leader lines |
| `#85E9D4`, `#FF8174` | Molded handheld controls |

The ACES-lit scene uses a warm key, a cool rim, soft shadow maps and an equirectangular studio reflection with long white panels. Preserve the dark gaps between panels so highlights travel across the bevels. Repeated pins, solder balls and small passives use instanced geometry. PCB traces, serial marks, lithography and the display artwork live on the corresponding surfaces.

Use one or two short component names in semibold Trebuchet MS with Arial fallback. Keep them horizontal at 53 px in landscape and 58 px in portrait. Each projected leader ends on a physical feature. Draw the horizontal segment on the side of the text facing the anchor. Use deep teal over the bright bench. Keep the footage free of chapter rails, logos, title cards and letterboxing.

## Layout and reuse

- Run the demo from the repository server so the local Three.js import map and runtime paths resolve. The only time input is the `ExplainerStage` callback. A cut occupies 144 frames.
- At 1920 × 1080, offset the package to the right of its two labels. At 1080 × 1920, center it, increase layer clearance and move the labels above and below it. The handheld has its own portrait spacing.
- `frame()` sizes the short axis of the view at the target distance. Adjust the span and view offset together when replacing a model. Move the associated world-space anchors in the same shot function.
- Keep text inside `st.safe` and pass it through `st.drawText`. The macro shots use full-frame foreground geometry, so a cropped trace at the edge is intentional.
- Use the `editorial_pulse` bed. The stage event list marks the regulator sequence, scale changes, gate opening and shell closure for the audio pipeline.

## Host review

Suggested stills at 2.6, 7.3, 12.1, 17.6, 20.2 and 23.6 seconds cover all five scales and both states of the handheld. Check the regulator glow against the lid, die visibility under the cover, carrier depth at bends, the thin gate insulator, and clearance around both handles. Inspect the same anchors in portrait. The host can run `node core/render/readcheck.mjs branch-hardware-3d --aspect both` for browser text metrics and frame checks.
