# Four Years in Gold

A fictional skater reaches 14.2 million subscribers. Three minutes later, ten million remain. This 24-second demo runs at 30 fps with the `docu_drone` score.

The visual reference is [SunnyV2](https://www.youtube.com/@SunnyV2) and the supplied thumbnail for [How Scientology Destroyed A Popular Skateboarding Channel](https://www.youtube.com/watch?v=uEk_pc0xVYc). The channel and video statistics in [style.json](style.json) come from the supplied December 12, 2026 snapshot. The portrait, skate sequence and audience history are original illustrations of a fictional story.

## Shot plan

| Time | Picture | Motion |
| --- | --- | --- |
| 0–3.5 s | **WEIRDEST / DOWNFALL / EVER.** beside the ink portrait | Open on the full headline. A red pencil line catches up with the last word as the camera pushes in. |
| 3.5–7.5 s | A skater clears a concrete bank at sunset | Track the deck past the fence and skyline. The gold curve and subscriber counter climb together. |
| 7.5–11 s | **14.2M** beside a cast gold play award | Orbit past two reflected strip lights. Hold the number steady as the lens moves closer. |
| 11–15.5 s | A reverse close-up looks into the play cutout | At 12 s the casting breaks into eight pieces. Cut wide at 12.6 s to show the exposed red edges and the three-minute interval. |
| 15.5–20 s | A crimson loss curve crosses the fragments | Advance the clock from 00:00 to 03:00. The negative count reaches −4,200,000 and holds. |
| 20–24 s | **4.2M / GONE IN / 3 MINUTES.** | Match the opening crop. The gaze drops and a jagged red boundary travels across the monochrome face. |

## Composition and editing

- **Thumbnail.** Use the active 16:9 image inside the reference. Let the hair and shoulders bleed into the frame. Keep the black field clear around the lettering. In 9:16 the portrait fills the upper frame and the shoulders fade into the headline below.
- **Type.** The display alphabet in `glyphs` uses a 100-unit cap height. Add outlines for any new characters before changing a headline. The `headline` helper registers the ink bounds in `st.frameTexts`. Counters and axis labels use `st.drawText`.
- **Data.** The `growth` and `losses` arrays are in millions. Each line tip and counter share one interpolated value. When replacing the story, update the chart ranges, peak and closing text, and narration together.
- **Metal.** Keep adjacent pieces on the same seam samples. The grain uses the original casting coordinates. Each shard turns about its own pivot. The elapsed time since the fracture controls separation, rim light, sparks and camera recoil.
- **Layout.** In 16:9 the award sits right of the number. In 9:16 it sits below the title. The macro shot alone intentionally crops through the casting without text. All motion can be evaluated directly at any time.

[Landscape demo](demo/index.html?aspect=16%3A9) · [Portrait demo](demo/index.html?aspect=9%3A16)
