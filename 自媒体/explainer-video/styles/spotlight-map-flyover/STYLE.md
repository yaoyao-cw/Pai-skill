# Hawaii’s Logistics Problem

A gold container is bound for Hilo. Why does its ship stop in Honolulu? The camera follows the box across the pier, then pulls back to show the second voyage.

[Landscape demo](demo/index.html?aspect=16%3A9) · [Portrait demo](demo/index.html?aspect=9%3A16) · [Style metadata](style.json)

## Direction

Use the [Wendover Productions reference](https://www.youtube.com/watch?v=JrO_tvMjqjo) for the opening composition. A freighter cuts diagonally across turquoise water below a volcanic headland. Set three tight lines of heavy white type on stepped black rectangles. Balance the sun and mountain motif at upper left with yellow, orange and red stripes at lower right. Keep the picture full bleed.

On the chart, trade daylight for deep blue water, illuminated shelves and a warm moving light. Use [Map Pack](https://www.youtube.com/watch?v=VHulM3SCuXU) as the reference for selective illumination. Keep one illuminated course in motion at a time. Reserve black plates for the story beats and ports. Track the smaller island names directly over the relief.

| Time | Camera and action |
| --- | --- |
| 0–4.2 s | Push in as the bow turns across the title. Sunlight catches the bridge, ribbed containers and foam. |
| 4.2–8.4 s | Cut to Oʻahu. Descend toward Honolulu as the inbound line rounds the coast. |
| 8.4–13 s | Pick up the gold container. Cut beneath the gantry for the crossing, then reverse to the receiving barge for the drop. |
| 13–18.6 s | Follow the tug past Lānaʻi and Maui. The pool of light travels with the tow. |
| 18.6–24 s | Rise above both ports as the tug reaches Hilo. Hold the complete route under “ONE BOX. TWO VOYAGES.” |

## Adapting the scene

- **Geography** — `geo` takes degrees west and north. Edit the shoreline vertices and volcanic peaks in `islands` together. The signed shoreline distance drives the shelf bands and the raised coast. The Honolulu–Hilo service appears in [Young Brothers’ port listing](https://htbyb.com/tariff-5a/). Shorelines, heights, courses, vessel scales and the crane transfer are illustrative.
- **Movement** — Update `inbound` and `onward` together with the port coordinates. Check the interpolated curves against every shoreline. The route, spotlight and tug use the same arc-length fraction. Keep the separate gold box aligned with the vacant stack position at pickup and the barge deck load at release.
- **Framing** — `coastalShot` and `atlasShot` use separate lens positions for each aspect. Landscape holds the bow to the right of the title. Portrait places it above the title and rotates the island chain along the long axis. Keep text in `st.safe` and register every line with `st.drawText`.
- **Playback** — The demo runs for 24 seconds at 30 fps with `docu_drone`. Geometry uses seeded noise. Every move is evaluated from stage time, including the wake, hoist, trail and pulses. The demo uses local Three.js and runtime modules with no remote assets.
