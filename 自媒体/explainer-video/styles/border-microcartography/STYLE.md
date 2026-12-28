# Border Microcartography · 边界微地理图解

**Visual reference** — WonderWhy’s *Fun Fact About Every Country in the World – Part 1* thumbnail. Set heavy white type on alternating crimson and black strips. Bleed each strip to the left edge and cut its right edge just past the last letter. Keep the ocean deep blue and let green, sand and snow describe the land.

## Shot plan · 24 seconds at 30 fps

| Time | Picture and motion |
| --- | --- |
| 0–3.6 s | Open on the world. Two pulsing locators mark the regions that contain three countries. Push toward the map on the last beat. |
| 3.6–8.4 s | Hold Lesotho in red within South Africa. A curved arrow links the country to a circular enlargement. Trace its perimeter in white. |
| 8.4–13.2 s | Cut to Italy. Keep the Adriatic visible as San Marino expands in the lens. |
| 13.2–18.4 s | Move down the peninsula to Rome. Switch from hillshade to an illustrative street pattern around Vatican City. |
| 18.4–24 s | Dim the world and compare Lesotho with San Marino at one area scale. Show the division, then reveal the rounded ratio. |

## Production notes

- A Three.js orthographic camera projects both the Canvas paths and their anchors. Use a separate local projection for each region. Place the lens to the right in landscape and below the pin in portrait. Measure every text line with the stage and keep it inside the safe bounds.
- The lens uses an independent zoom for each country. In the comparison, normalize each silhouette by polygon area before scaling it to the UN surface areas for [Lesotho](https://unstats.un.org/UNSDWebsite/publications/pocketbook/world-stats-pocketbook-2025.pdf#page=160) and [San Marino](https://unstats.un.org/UNSDWebsite/publications/pocketbook/world-stats-pocketbook-2025.pdf#page=223).
- Use a dry voice over a low `docu_drone` bed. Lead each focus cut with a short whoosh, then a marker cue as the outline draws. Narration, captions and sound events are stage metadata.
- Coastlines and regional boundaries use simplified [Natural Earth land](https://www.naturalearthdata.com/downloads/110m-physical-vectors/110m-land/) and [country vectors](https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-admin-0-countries/). The two small outlines follow public-domain maps of [San Marino](https://commons.wikimedia.org/wiki/File:San_Marino_CIA_map.gif) and [Vatican City](https://commons.wikimedia.org/wiki/File:Map_of_Vatican_City.jpg). Relief and city blocks are procedural illustrations. All geometry is inline.
