# Eastory Animated Frontline War Map · Eastory 动态战线与兵团推进地图

A red salient moves west across a printed atlas. At river scale the ink symbols become raised counters. On the return to the atlas, the original front is still visible behind the advance.

The visual reference is Eastory’s [Eastern front losses mapped](https://www.youtube.com/watch?v=cD2XpNWjjyo) and the supplied in-video frames. The demo follows a simplified June–July 1944 sequence through Belarus. It uses an original map and animation. The front positions, pocket, unit IDs and arrows illustrate motion design. They are unsuitable for measuring historical positions, force strengths or losses.

## Map and type

| Layer | Treatment |
| --- | --- |
| Theatre | Olive grey `#736E5B` and burnt sienna `#B56548` against pale water `#E9EDED`. Let the coastal silhouette, roads and drainage remain visible. |
| Regional map | Warm grey under a vermilion wash `#D3675E`. Switch the western field to slate blue `#557093` for the Minsk pocket. Draw a dark keyline and a finer red stroke on the shared edge. |
| Table | Peach `#E8B598` and grey `#C5B8B0` paper with muted rivers. Use oxide red faces, deep red edges, blue counters, short cast shadows and gold numerals. |
| Date | Upper left in heavy yellow serif on the wide map. Use outlined pale yellow Courier for the week and the daily date. Keep both locked to the screen. Week 1 begins on 22 June. |
| Places | Serif town names, small double-ring pins and a larger cream sans-serif focus name with a wine outline. Drop secondary names as space closes. |
| Movement | Grow red arrows along a curved path. Keep the point aligned with its tangent and draw the opening line in dashes. Preserve the same map coordinates across cuts. |

## 24 seconds at 30 fps

| Time | Camera and action |
| --- | --- |
| 0–4.6 s | Push from the Baltic and Black Sea into the centre of the front. Three arrows extend in sequence. |
| 4.6–9.4 s | Cut to Orsha. Crossed formation symbols follow the irregular contour as the newly occupied strip widens. |
| 9.4–14 s | Cut down to the Berezina region. Turn and lower an orthographic camera over the advancing counters. |
| 14–19.6 s | Return overhead at Minsk. An isolated blue pocket contracts while the camera moves toward Vilnius. |
| 19.6–24 s | Pull back along the path of the advance. Compare the red front with the original dashed line on 13 July. |

Use the `docu_drone` bed. Leave space around the daily counter. Keep the map full bleed without title cards, decorative panels or a progress rail.

## Reuse and verification

- Edit `rows` and `days` together. Each row begins with a north-to-south coordinate followed by one easting for each key date. The same function supplies both the boundary and the adjacent unit positions. Set `routes` to match the revised movement.
- `atlasPaths()` contains simplified [Natural Earth physical vectors](https://www.naturalearthdata.com/downloads/10m-physical-vectors/) and [cultural vectors](https://www.naturalearthdata.com/downloads/10m-cultural-vectors/). Map units use `x = 60 × (longitude − 28)` and `y = 100 × (54 − latitude)`. Roads provide modern cartographic context. Minor settlement marks, contours and hill shading are procedural. The [campaign chronology](https://ww2theatres.com/eastern-front/bagration/) informs the major transitions.
- In `atlasShot`, each camera key stores two centre coordinates and separate landscape and portrait scales. Portrait follows the north–south front. The table uses its own counter spacing and projection for portrait. Place all text through `st.drawText` inside `st.safe`.
- Seek directly with `window.seekTo(t)` in capture mode. Check the first frame, the four cuts and the final hold in both aspects. Verify the date rolls from 30 June to 1 July, all four numbers stay on their pieces, and returning to the same time restores the same image.
