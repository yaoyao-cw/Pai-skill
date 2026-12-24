# The School of Life Vintage Paper Collage

人生学校复古黄色纸面拼贴哲学风 · 07-courses-books

**Why them?** Six people look out from a paper album. Two of them sit at opposite ends of a sofa. A skipping record gives their silence a rhythm. When we return to the room, one small sentence changes what their hands do.

The visual reference is the supplied six-frame sheet from [The School of Life](https://www.youtube.com/@theschooloflifetv). The dating reference is [Why We Don’t Have Much Choice in Dating (Despite the Apps)](https://www.youtube.com/watch?v=Q3qLo_kGi10). The cast, poses, dialogue and timing in this demo are original.

## The cut

| Time | Shot | What to watch |
| --- | --- | --- |
| 0–4.6 s | The album | A pencil line crosses the mustard sheet. Portraits drop into place. Eva’s corner lifts just before the cut. |
| 4.6–9.4 s | The sofa | Leo turns away before Eva turns toward him. The gap between them stays open as the camera moves in. |
| 9.4–13.8 s | The box | Two flaps open under hanging lights. Question marks rise in two bursts. A black disc comes up in its sleeve. |
| 13.8–18.6 s | The turntable | Cut from the arc of the disc to a full turquoise record. The arm skips back twice. The notes around the player repeat the same movement. |
| 18.6–24 s | The reply | Return to the same room in a closer shot. “I missed you.” appears on the wall. The figures turn in, touch hands and hold. |

## Illustration

- **People and rooms** use mustard `#CE9E54`, peach paper `#F8D5B5`, oxblood `#8C4845`, olive brown `#8A6F42` and cocoa `#60493B`. Use lavender `#C8ACDD` for soft furnishings and vermilion `#F74F0E` for faces and hands. A short shadow falls down and right. Leave the outer edges uninked.
- **The thought sequence** uses turquoise `#13E3CB`, ink `#0F0E0D` and white `#FCFCFC`. Let the outline miss the fill by a few pixels. Break long pen strokes. Keep the question marks and musical notes irregular.
- **Type** pairs bold Georgia with small, slightly tilted hand-lettered names. Put the main phrase directly on a clear patch of paper. Use the italic cut for the second half of the record title.
- **Texture** comes from a seeded sheet of fibres and the rough edges of individual pieces. Keep the grain fixed when the figures move. Three.js samples the curved outlines. Canvas 2D paints the layers in order.

## Adapting the demo

Edit `cast` and `head()` together so the two faces in `room()` still match the album. Preserve the same room across the cut back. For another psychological pattern, choose an object that can physically repeat a gesture, then change one visible choice in the closing shot.

Landscape places the title beside a three-column album and the player. Portrait stacks the title above a two-column album or the player, narrows the sofa, hangs a small print on the high wall and staggers the two question bubbles vertically. The titles and names use `st.drawText` through the stage text helper. All poses and camera moves are functions of the requested time.

The timeline runs for 24 seconds at 30 fps. The music preset is `minimal_pad`. Paper flips mark the album and box, clicks follow the needle, and a single chime accompanies the hands meeting.
