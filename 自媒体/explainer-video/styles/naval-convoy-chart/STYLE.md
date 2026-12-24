# 121 · Naval Convoy Chart / 海战船队航迹图

**Station** 05-business-maps · Business, Money & Global Maps · 商业拆解、财富逻辑与全球地图

The viewer starts behind an aircraft, sees the voyage on a chart, then drops to deck height to see what one lost ship meant. The last shot returns to the same tilted sea. Gaps between the wakes tell the story.

## Reference and visual hierarchy

The reference is the supplied thumbnail for House of History’s [Japan’s Disastrous Convoy Hi-71: 1944](https://www.youtube.com/watch?v=YzrJS9RAVPM). The channel snapshot and empty comparison list are preserved in `style.json`. No reference image, channel logo, video frame or network asset is loaded by the demo.

- Reserve the upper right for the silver **HI-71** block. Its five outlines have a dark extrusion, a narrow highlight, a graphite middle and a second silver reflection near the foot. Keep the title level as the horizon rolls.
- Balance the title with an olive airframe and two smaller silhouettes on the left. A red roundel and warm chart pin carry the only saturated red before the night scene.
- The light falls through cloud just right of centre. The sea grades from a pale horizon to slate blue and near-black foreground. Grain, glints and V-shaped wakes distinguish surface movement from camera movement.
- Use ivory condensed capitals, wide tracking and a light keyline against a shaded lower edge. Dates sit beside a compass. Keep chart labels upright and attach the changing escort count with a fine leader.

| Colour | Use |
| --- | --- |
| `#121725` | Keel, shadow and title edge |
| `#454F65` | Open water |
| `#B6B9C2` | Steel reflections and cloud breaks |
| `#F4EDDA` | Names, dates and compass |
| `#AB3026` | Roundels and ports |
| `#EBA755` | Route accents, tonnage and reflected fire |

## 24-second shot plan

| Time | Picture and movement | Story beat |
| --- | --- | --- |
| 0–5.5 s | Bank over the formation. The nearest aircraft rolls away as the horizon drifts. | Establish the convoy code and the threat. |
| 5.5–11.5 s | Cut overhead. A moving group of hulls follows the gold track. The dashed line leads toward Manila. | Five escorts join at Mako. On 18 August two turn back. |
| 11.5–18.5 s | Push in on the liner under driving rain. A short light pulse at 14.2 s gives way to drifting smoke and broken reflections. | Identify **Teia Maru** and its 17,537 gross register tons. |
| 18.5–24 s | Return to the opening angle in low light. Hold the title while the ship headings diverge. | The convoy scatters. |

Use the catalogue bed `docu_drone`. The stage publishes cue times for riser, shutter, ping, whoosh and impact in `EXPLAINER_META.events`. Leave room for narration between cues. The HTML provides the animation and cue sheet, with audio mixing handled separately by the renderer.

## Production notes

- Run from the repository web root. The only module specifier outside `/core/runtime/` is `three`, resolved by the local import map. Three.js transforms airframe vertices. Canvas paints the depth-sorted panels, rigging, chart and type on the same capture surface.
- Every time-dependent value is derived from the requested second. Rebuild seeded samples in the same order on each seek. The cloud and sea plate is generated once at fixed resolution and reused across aspect changes.
- For another voyage, edit the coast arrays in longitude/latitude order, the shared `project` and `route` functions, the port labels, the event dates and the two fleet layouts together. Preserve the distinction between travelled and projected track. Check the entire fleet footprint at island passages.
- In 1920×1080, frame the aircraft below the left third and set the title inside the upper right. In 1080×1920, centre the large lettering beneath the date and lengthen the convoy column. The small chart title stays on the date row. Recompute each composition from `st.isPortrait` and `st.safe`.
- Keep ordinary text in `st.drawText`. The hand-drawn title registers one bounding box with `st.frameTexts`. Recheck the title outline, date, port names, leader and footer on both sides of every cut when changing copy.

## Historical scope

The chart compresses the voyage. Hulls are representative, the line is schematic, and the screen times are editorial. The escort figures describe changes to the group. The gross tonnage belongs to one ship and measures enclosed volume.

The [Matsuwa movement record](https://www.combinedfleet.com/Matsuwa_t.htm) documents the reinforcements, departure in bad weather and two returning escorts. The [Awa Maru record](https://www.combinedfleet.com/Awa_t.htm) follows the convoy during the night of 18 August. The [passenger ship loss register](https://www.ahoy.tk-jk.net/macslog/PassengershipslostinWW2as.html) lists Teia Maru’s tonnage.
