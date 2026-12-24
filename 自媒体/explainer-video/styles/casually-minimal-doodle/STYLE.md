# Casually Explained Deadpan MS-Paint Doodle
极简涂鸦线稿与冷幽默科普卡

[A Meeting About Meetings](demo/index.html) · 24 seconds · 30 fps · 16:9 and 9:16

An employee complains about too many meetings. His manager proposes another one. Their hands meet, their faces turn photographic, and the two of them hold the pose a little too long.

## Drawing the joke

Begin on white. Give the speaker two dot eyes, a short level mouth and an oversized, slightly lopsided head. Let the red tie point straight down even when the arms are flung up. Draw each outline once and keep it still through the pause. A single blink should be visible.

Use black strokes of roughly 4–7 logical pixels, with thinner detail for calendar rulings and coffee steam. Leave the fill flat. Shape changes, large areas of white and a hard cut to a much louder image supply the contrast. The gold projection screen and the rainbow pyramid follow the classroom and diagram shots in the [channel reference](https://www.youtube.com/watch?v=kM9G8kLEBX0).

| Use | Color |
| --- | --- |
| Canvas and outlines | `#FFFFFF` and `#000000` |
| Shirt and tie | `#79C9FF` and `#F40000` |
| Projection screen and upper trim | `#F7BA61` and `#FBDDAB` |
| Sky and sand | `#C5ECFD` and `#F1CD98` |
| Pyramid, base to peak | `#75FF59`, `#FAFF0C`, `#BB3EE0`, `#5BA5FE`, `#D5000C` |
| Meetings and decisions | `#F40000` and `#1667D9` |

Set dialogue in regular Comic Sans MS with Chalkboard SE and local cursive fallbacks. A short pen stroke can identify the speaker. Use the same hand for diagrams, rotating labels along the plane they describe. All lettering goes through `st.drawText` with a width limit.

## Cut sheet

| Seconds | Action | Timing cue |
| --- | --- | --- |
| 0–4 | The employee stares at the calendar. Red circles fill the weekdays, then spill into Saturday. | Push in for the last mark. |
| 4–8.5 | The manager offers a solution. | Swap heads on the high five at 5.7 s, punch in and hold. |
| 8.5–14 | Build the meeting agenda from the bottom up. Waiting for Dave occupies the broadest tier. | Point out the tiny red tip marked “Work” at 11.4 s. |
| 14–19.5 | The manager rides the red line up. The blue line stays flat until meeting six. | At 17.3 s reveal the only decision, “Same time next week?” |
| 19.5–24 | The door opens. Dave apologizes. | At 21.8 s replace his excuse with “I was in a meeting.” Hold to the cut. |

## Adapting the scene

- Keep the complaint, the chart and the last line connected. The figures are fictional. When changing the story, update the spoken copy in `cuts`, the hand-lettered lines, the graph points and the Foley times together.
- The high five uses two isolated head sprites from the supplied second in-video frame. The inline WebP contains two 134 × 184 cells. For a different cast, replace the atlas with cleared portraits facing inward or keep the drawn faces throughout. The sprites decode before the first seek.
- Landscape pairs the desk and calendar across the frame. Portrait places the calendar above the desk, moves the lecturer below the diagram and splits dialogue at phrase boundaries. Check the last zoom in each layout against `st.safe`.
- Use the local runtime from the repository server. The stage quantizes time to 30 fps and derives every pose from the current frame. The `minimal_pad` bed leaves space for marker strokes, paper flips and the high-five pop.
