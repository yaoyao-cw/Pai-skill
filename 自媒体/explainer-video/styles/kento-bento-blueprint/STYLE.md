# Kento Bento Paper-Cut Heist Storyboard

Kento Bento 纸艺卡通案件故事板 · [The Missing Fox / 消失的狐面](demo/index.html)

A theatre guard finds a bell hanging from a snapped red braid. Three minutes separate a photograph of a fox mask on display from another showing it on an actor. The actor lifts the mask and gives himself away.

This is a fictional case. The [Kento Bento reference](https://www.youtube.com/watch?v=oI8trlbCbU8) and the supplied contact sheet guide the drawing. The story, mask design, cut lengths and printed times are original to this demo.

## Drawing the scene

- Build the face around a broad forehead, rounded cheeks and a short chin. Taper the brows and upper lids to points. Keep the irises small, clip them inside the white of the eye and let the gaze land before the mouth changes.
- Preserve the different light sources in the reference. Use amber skin `#EEB474` over an olive uniform `#38452B` in the guard room. At the doorway, cool the skin to `#CECCDA` and set the plum coat `#4E2B4B` against blue `#476C96` and deep ink `#030109`.
- In the last shot, let the ivory mask `#FAF3ED` and red ribbon `#B53031` stand out against near-black burgundy `#10070A`. Draw one hard shadow under the hair and jaw. Reserve soft shadows for the paper, pins and raised mask.
- Keep the paper grain stationary. Use a soft edge falloff, with the brightest region around the eyes or the clue. Leave the portraits free of text. The only type in the picture is bold monospaced time on the bottom margins of the two prints.

## Cut sheet

The demo runs for 720 frames at 30 fps. Each cut starts on the first frame listed.

| Frames | Seconds | Camera and action |
| --- | --- | --- |
| 0–134 | 0–4.5 | Push in as the guard raises the bell. His eyes open, then his jaw drops. |
| 135–269 | 4.5–9 | Cut to a cold doorway. The company steps forward and the lead glances sideways. |
| 270–410 | 9–13.7 | Follow a red pencil line through the theatre. The fox reappears at the far door. |
| 411–554 | 13.7–18.5 | Pull back from the first print. Land the second, then circle the mask beside the actor's face. |
| 555–719 | 18.5–24 | Match the painted mask to a close-up. Lift it to the temple, reveal the eyes and hold on the smile. |

Use the `docu_drone` bed. Stage events mark the bell, reaction, paper, pencil, shutter and final lift. Keep the last chime quiet enough to leave room for the pause.

## Layout and reuse

At 1920 × 1080 the witnesses flank the lead and the photographs sit side by side. At 1080 × 1920 the witnesses stand higher in the doorway, the plan turns a quarter turn with upright mask symbols, and the prints stack within the safe height. Register both times with `st.drawText` so the camera and print rotations are included in the reported bounds.

For a different case, replace `fox()` once to change the recurring clue. Keep its centre near the origin and its silhouette within roughly 390 × 380 drawing units. When changing the architecture, update the wall openings in `theatre()` and the waypoints in `trail()` together. The route advances by distance, so a short corridor takes less time than a long one.

[Style metadata](style.json) · [Landscape](demo/index.html?aspect=16%3A9) · [Portrait](demo/index.html?aspect=9%3A16)

