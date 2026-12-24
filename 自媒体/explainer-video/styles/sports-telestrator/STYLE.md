# Sports telestrator · Positional Play

**24 seconds · 30 fps · 1920×1080 or 1080×1920 · minimal_pad**

Can a winger create a goal without touching the ball? Follow navy seven. The winger
pulls crimson five away from the middle, giving ten a clear pass to nine. Keep the
same shirt numbers, attacking direction and pitch landmarks throughout the move.

## Reference and artwork

The supplied cover for [What is Positional Play?](https://www.youtube.com/watch?v=dhmCwI5vAlE)
by **@Tifo** sets the opening composition. The demo redraws its illustrated coach,
mint sky, distant training ground and yellow sign in paths. The black bands outside
the thumbnail's active picture are omitted. The tactical play and camera blocking
are original to this demo. [DK FALCON](https://www.youtube.com/watch?v=nAsLa3wWypQ)
is the secondary reference for diagram-led storytelling. The supplied observations
and their collection dates live in `style.json` under `benchmarkChannel` and `darkHorses`.

- **Cover** — Shade the face with flat planes of rose, umber and mauve. Reserve
  the finest ink lines for the eyes, brows and mouth. Keep the collar in deep navy.
  Move the foreground portrait and distant skyline at different rates.
- **Type** — Print one short instruction in black on a square-edged yellow
  strip (`#FFDA59`). Cut the capitals tall and heavy with tight counters. Use
  stable pitting and broken ink rings. The display alphabet in `letters` contains
  the glyphs used by this film. Add paths for any new characters before changing copy.
- **Pitch** — Mown emerald (`#2BCE7D`) with deep green shadow (`#128455`),
  warm white chalk (`#FFFEF2`) and diagonal roof shade. The camera should still
  reveal the ball and the pressure on it when the title is covered.
- **Players** — Navy attacks, crimson (`#ED3651`) defends. Use cream rims,
  shaded sidewalls and a short cast shadow. Keep numbers upright. Give the
  black-and-white ball a separate shadow so its height reads during the finish.
- **Pen** — Dashed lime (`#F5FF40`) follows the runner. Dashed crimson follows
  the marker. Solid lime carries the pass. A translucent wedge shows the lane,
  even while five is still blocking it. The freeze darkens the grass and lights
  the relevant players one at a time.

## Shot list

| Time | Frame | Action and sound |
| --- | --- | --- |
| 0–3.2 s | Positional Play | Open on the complete illustrated cover. A stamp lands as the type settles. |
| 3.2–7.2 s | Hold the width | Track the ten players towards goal. Circle seven, then draw the blocked pass from ten towards five. |
| 7.2–11.4 s | Draw the marker | Shutter cut to a tight four-player freeze. Trace seven's run, five's response and the space behind five. |
| 11.4–15.6 s | Open the lane | Restore the wide shot. Seven leads, five follows and ten releases the ball at 14.4 s. |
| 15.6–20.4 s | The finish | Drop behind nine towards the stand. The keeper steps forward. Strike at 17.2 s, flex the net at 18.15 s and lift the crowd on the chime. |
| 20.4–24 s | The decoy run | Cut overhead and replay the same move. Leave both dashed routes visible and return the light to seven. |

The stage carries the narration, phrase cues and Foley events. The visible copy
is the cover, the shot instructions and the shirt numbers. Keep additional
scoreboards, analytics cards and chapter rails out of the picture.

## Camera and layout

The local Three.js perspective camera projects a metre-based pitch. Positive X
points at goal, Y is height and Z spans the width. The Canvas pass inks projected
geometry, including the net strands and seating. Use the same camera for the
chalk, players, pen and ball. The focus distance follows the vertical span in
`rig`. The shot clock drives motion, including crowd response and net recoil.

- **Landscape** — Set the portrait on the left, centre the title over the right
  two thirds and attack to the right. Anchor later signs to the left safe inset.
- **Portrait** — Stack the two title lines above the portrait. Rotate the board
  so play travels upfield and centre the signs across the top. Recompose the
  finishing shot behind the striker in both formats.
- **Readability** — Register each outlined word block using its actual print
  rectangle in `st.frameTexts`. Use `st.drawText` for every shirt number.
  Check the ball against nine as the pass arrives, the arrowheads near the
  touchline and the title clearance above the coach. Inspect the final pose
  as well as the cuts. The same seek must reproduce the same image.
