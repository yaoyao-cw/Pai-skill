# OverSimplified Chibi Map Comedy / OverSimplified Q版火柴人与趣味战争地图

**The War of the Last Carrot · 最后一根胡萝卜之战**

A stable hand reports a shortage. Two armies converge on a single carrot. The horse eats it and gets crowned. This is an original fictional skit. Its map exaggerates the Channel coast for legibility.

## Drawing the joke

Use the animated stable, field and solitary figure in the supplied [OverSimplified](https://www.youtube.com/@OverSimplified) reference sheet as the model for the staging. The sponsor cutaways use a different photographic treatment. Keep the cartoon full bleed. The black bands in the contact sheet belong to the source framing.

- Draw broad cream ovals in `#FAF0E7`, small dot eyes, a short mouth and one clean black stroke per arm. Make the coat narrower than the head. The moustache, sash, rosette and plume identify the speakers at map scale.
- Let the eyebrows and mouth change on a cut. Save the big white eyes for the instant something goes wrong. Hold the body still for the reply.
- Put the stable in muted gray and brown with a small amber light. The exterior moves from `#5DAA2A` to `#538B34` grass, with `#646043` road shadows. Use thin background lines and dark foreground outlines. Apply the same seeded grain at every exposure.
- Set short spoken lines in bold Comic Sans MS with local rounded fallbacks. Use white letters with a dark stroke for asides. Give orders a hand-shaped white balloon. Keep text in the stage registry with `st.drawText`.

## Shot sheet

| Time | Picture and timing |
| --- | --- |
| 0–4.5 s | Show the carrot, the officer, his aide and the horse before anyone speaks. Push in on “Guard it!” at 2.5 s. |
| 4.5–9.5 s | Cut overhead. Draw the red front at 5.2 s and the blue front at 6.4 s. Replace the target with the carrot at 7.8 s. |
| 9.5–14 s | Cut to the village road. March the two sides in. Pass the pointing gesture from left to right on the retort. |
| 14–18.5 s | The horse dips to the plate. Match the crumbs and open jaw at 15.6 s. Punch in on the stunned officer at 16.5 s and hold for “Oh.” |
| 18.5–24 s | Pull back to the flags and rail. Drop the crown at 20.5 s. Both officers bow as the answer lands. |

## Reuse and checks

The demo runs for 720 frames at 30 fps. `shots` selects a drawing function and supplies local time. The stage event list uses absolute seconds for the offline mixer and the `editorial_pulse` bed. The HTML draws the picture and exposes cue metadata.

The landscape map places the commanders on opposite coasts. Portrait stacks them above and below the route. In the bite shot, portrait moves both men in front of the table so their faces stay visible below the plate. Adjust `panX` and `panY` together if moving the left officer. The camera ends on his eyes.

Use the repository's static server and open `/styles/oversimplified-history-stage/demo/index.html`. Select `?aspect=9:16` for portrait. In capture mode use `window.seekTo(t)` for repeatable stills. Useful review times are 1.3, 8.5, 10.7, 15.9, 17.6 and 22.5 seconds. Check the speech tails, both arrowheads, the bite contact, the close-up and the crown clearance.
