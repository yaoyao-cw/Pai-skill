# 34 · 3D Compute Node Cutaway (`exploded-3d`)

**Inside an AI Superchip & Liquid-Cooled Compute Node**

24 seconds · 30 fps · 720 frames · `editorial_pulse`

Why does a liquid-cooled node need fans? Start close enough to see both
impellers turn. Follow the coolant under the shroud, then lift the cooling
assembly to reveal the electronics beneath it. Finish with the complete
assembly open so viewers can trace the heat path back to its source.

The node is an illustrative hybrid design. Fin spacing, contact size, layer
travel and flow speed are exaggerated for clarity. The two dies and eight
HBM3e stacks describe this model. They imply no product specifications.

## Four chapters

| Seconds | Camera and mechanical action | What to read |
| --- | --- | --- |
| 0–3.7 | Move from a three-quarter view toward the front of the assembled node. Keep the impellers turning under the title. | The twin air inlets and the separate liquid connections |
| 3.7–8 | Crane up and section the cover past both rotors. | Follow the blue supply through three passes in the copper to the orange return. |
| 8–18.5 | Retract the guides and raise the fan deck, cooler and package layers in sequence. Begin moving in as the outer layers dissolve. Lift the silicon again to reveal the interposer. | Air flows around the cooler to the power stages. At 13 s the focus shifts to the eight memory stacks. Follow the mint pulses down to the interposer and back to the logic pads. |
| 18.5–24 | Pull back along the same camera path as the assembly reappears. Slice the front fascia and package at different depths, keeping the rotors intact. Settle the camera by 22.92 s. | Heat travels up from the dies. The vapor chamber label gives way to the copper fins at 21.31 s. Keep the microvias, dies and shroud labeled through the last frame. |

## Model and finishes

Use Y for separation and positive Z for the front. Keep all tier-local dimensions
in their assembled positions. Animate the groups from a shared zero datum.
The board stays on the plinth during the wide shots.

- Give the anodized aluminum shell two through bores. Use the bore chord at
  the current cut depth to close the exposed metal without bridging either opening.
  Each rotor carries 21 curved airfoils, a stepped hub and an index mark.
  Leave the seven stationary supports visible through the blades.
- Keep the vapor chamber below the liquid channels. Four banks of copper fins
  flank a continuous spline with hex unions and compression bands at the ends.
- Place two patterned logic dies between two rows of four layered memory stacks.
  Draw the die masks, interposer routing and board artwork once with seeded canvas
  textures. Instance the repeated parts, including the 31 × 15 gold via field.
- Use a warm key, a low cool rim and a soft front fill with the procedural
  environment and ACES tone mapping. Keep the highlight off the broad brushed
  face of the shroud. Soften the board reflection and darken the contact area
  directly beneath the PCB on the plinth.

| Finish or signal | Color | Reading cue |
| --- | --- | --- |
| Studio sweep | `#101C29` | A soft pool of light separates the silhouette from the background. |
| Aluminum | `#C7D4DE` | The outer shell and the thin edge of the openings catch the rim light. |
| Machined copper | `#E58649` | Bright tips separate individual fins from the darker channels. |
| Coolant | `#42D7FF` to `#FF9957` | Pulses advance along the tube from the inlet to the return. |
| Air | `#9BD6FE` | Three translucent paths per side link the blowers to the power stages. |
| Tensor data | `#63F5BD` | The near traces descend onto the interposer and turn up to the GPU pads. |
| Gold | `#FFC266` | Contacts repeat along the package edge and below the interposer. |

## Camera and annotation rules

Use the local Three.js import map and the stage, motion and physical-world
runtime modules. All camera, cutter, rotor and shader parameters derive from
the requested time. Recompute the camera projection before drawing leaders.
Project a point on each moving part through its world matrix and the active
camera. Keep text registered with `st.drawText`. Use the same projection for
both layers of the dissolve so the dies stay aligned throughout the move.

- **1920 × 1080** uses a 21° vertical field of view, widening to 24° for the
  package insert. Put component names in opposing side columns. Reserve the
  lower safe margin for one explanatory sentence.
- **1080 × 1920** uses 36° and 39° respectively. Extend the wide-shot lift
  distances by 1.66× and move the labels to paired rows above and below the
  hardware. Frame the package diagonally at up to 48° yaw and 63° elevation.
  Route the long leaders around the outside of the stack. Break captions at
  phrase boundaries and reserve the bottom of the safe area for both lines.
- Use `?nocap=1` to suppress only the narration captions. Keep the physical
  labels and the opening title. The cue sheet supplies timed text and narration
  metadata. Align it again if a recorded voice track replaces these cues.

## Review

Inspect the two apertures at 0 s, the open fluid channel at 6 s, the separated
tiers at 11.5 s, the exposed memory routes at 17 s and the cut faces at 23.5 s.
Check both aspects for label clearance, closed metal edges, legible pulse
direction and a steady final camera. Seek backward to the same frames to check
repeatability.

The host browser checks are `node core/render/readcheck.mjs exploded-3d --aspect both`
and `npm test`. The latter also exercises the full style catalog.
