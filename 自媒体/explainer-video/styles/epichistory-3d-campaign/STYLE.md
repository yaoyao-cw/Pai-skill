# Epic History Atmospheric 3D Campaign · 史诗历史戏剧化三维战役画卷

*The Narrow Sea* is a fictional naval passage. Leontes looks across the water, signals to the fleet, and the ships round an island while the ranks watch from the quay. The place, route and commander are original. The visual reference is the supplied [Epic History](https://www.youtube.com/@EpichistoryTv) montage, including the close profile, the low-angle gesture, the small italic portrait title and the painted chart.

## Cut sheet

| Frames at 30 fps | Time in seconds | Camera and action |
| --- | --- | --- |
| 0–125 | 0–4.2 | Push past the violet mantle toward the eye. Let the gaze shift before the name appears. |
| 126–257 | 4.2–8.6 | Cut across the eyeline. Pull back as the elbow opens and the commander points into the light. |
| 258–425 | 8.6–14.2 | Follow the fleet south. Circle the island first, then lay down the curved pale arrow. The separate blue arrow shows wind. |
| 426–569 | 14.2–19 | Truck right and rise through the ranks. Keep the sun behind the fluted columns and the standards in motion. |
| 570–719 | 19–24 | Move across the bow. Repeat the standard’s gold sun on the sail and let the wake carry the last line. |

## Painting and staging

The daylight sky runs from slate `#535660` to silver `#DCECF4`. Use the brightest break to separate the nose and fingertip from the cloud bank. Keep shadow planes broad on skin, then sharpen the eye, circlet, shoulder seams and clasp. The mantle is deep violet `#420F45`. Reserve crimson `#661D26` and old gold `#D7AB64` for details that recur across cuts.

On the chart, the water changes from `#1A303C` to `#457267` as it approaches the shelf. Derive the relief, foam and near-shore contours from the same elevation field. Keep the arrow, fleet and island in a single map transform. Let the chart fill the frame.

Use warm ivory italic Georgia with a Times New Roman fallback. A soft shadow holds the lettering over changing skies. Only the wind direction takes spaced capitals. All visible lettering passes through `st.drawText` in screen space. The name sits beside the face in landscape and above it in portrait. Move the strait label below the route in portrait. Use `st.safe` to protect the closing line.

## Reuse

The demo combines articulated Canvas cels with Three.js perspective projection. The quay uses fluted rings and masonry blocks. The ship uses curved hull sections and a subdivided sail. Canvas paints the projected surfaces back to front so their edges share the palette of the portrait. The cloud fields, relief and grain are generated locally. No uploaded still is embedded.

Edit `cuts` together with chapter, gesture and audio cue times. Edit `course` in chart coordinates and keep the fleet offset clear of shallow water. Recheck the route at both ends of the camera move. Change `camera` and the convoy positions together when reframing the fleet. The music bed is `docu_drone`. The stage publishes Foley cues for the film builder.

For host review, sample 1.6, 6.4, 10.2, 13.6, 16.5 and 22.8 seconds in both aspects. Check the gaze, fingertip, ring closure, arrow clearance, depth between standards and columns, and the final sail emblem. The stage accepts `?capture=1&aspect=9:16` and `?capture=1&aspect=16:9`.
