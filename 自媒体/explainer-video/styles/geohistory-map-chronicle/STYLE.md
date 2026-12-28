# GeoHistory Flat Borders & Atlas Morph

**GeoHistory 高精平面版图演变图** · Business, Money & Global Maps · 24 seconds · 30 fps

[German Reunification, 1989–1990](demo/index.html) opens on two territories. The camera follows demonstrations in Leipzig, a breach in the Berlin Wall and the arrival of a common currency. A wider map gathers the treaty signatories. One uninterrupted field of color replaces the two states.

The visual reference is the in-video atlas in [Geo History’s history of Germany](https://www.youtube.com/watch?v=Ts3I-3T5JGI). The six reference frames informed the colors, relative label sizes, date tabs, key and circular symbols. The demo draws its own graphics.

## Drawing the atlas

| Layer | Treatment |
| --- | --- |
| Water and land | Fill the frame with Baltic blue `#1585AB`. Lay down neutral `#F2F2F2` land and a very faint seeded grain. Keep the lighting uniform. |
| Territory | Fill West Germany in periwinkle `#8EA2F9` and East Germany in coral `#F55464`. Clip the eastern layer to the national outline. Sweep orchid `#F690F6` across both to cover the internal frontier. |
| Linework | Draw subdued blue rivers, hairline gray borders and a darker plum contour for the subject. Divide stroke widths by camera scale so the lines stay fine during the push into Berlin. |
| Labels | Use regular Gill Sans with Trebuchet MS and Verdana fallbacks. Center town names above dark dots. The event and date use white type on translucent charcoal rectangles. Reserve the white-edged chapter plate for the final change. |
| Symbols | Set flags and hand-drawn pictograms inside black circular outlines. Use yellow `#FFDE14` behind illustrations. Limit shadow and highlight to the disks and chapter plate. |
| Chronology | The moving dot beneath the date shows elapsed film time. Each tick marks a cut. The stage player controls seeking. Match lower-right legend rows to the current fills. |

## Shot sheet

| Time (s) | Date | Direction |
| --- | --- | --- |
| 0–4.8 | [9 October 1989](https://www.leipzig.travel/en/fileadmin/Mediendatenbank/4_B2B/2_Medien/2_Pressemitteilungen/35-Jahre-Friedliche-Revolution-Lichtfest-Leipzig-leipzig-travel.pdf) | Move east from a divided Germany. Bring in a candle and marchers below Leipzig. |
| 4.8–9.6 | [9 November 1989](https://www.berlin.de/en/history/8482274-8619314-opening-and-fall-of-the-berlin-wall.en.html) | Push toward Berlin. Separate the wall halves and move the two flag disks apart. |
| 9.6–14.4 | [1 July 1990](https://www.bundesregierung.de/breg-de/schwerpunkte/deutsche-einheit/d-mark-wird-zahlungsmittel-353940) | Follow the Deutsche Mark from Frankfurt to Leipzig. The dotted arc represents monetary union. |
| 14.4–19.2 | [12 September 1990](https://www.bundesregierung.de/breg-de/schwerpunkte/deutsche-einheit/unterzeichnung-des-2-4-vertrags-432842) | Pull back over Europe. Group the two German flags above the document and the four Allied flags below. The grouping identifies the six parties to the Moscow signing. |
| 19.2–24 | [3 October 1990](https://www.bundesregierung.de/breg-de/schwerpunkte/deutsche-einheit/die-einheit-ist-wirklichkeit-432814) | Cut back to Germany. Reveal one territory, remove the internal line and hold on a single tricolor. |

## Authoring and capture

- Each camera key in `shots` holds longitude, latitude and scale. The local projection uses 72 horizontal units per degree east and 100 vertical units per degree south, centered on 10° E, 51° N. The same transform locates every town and symbol.
- Tune `wide` and `tall` separately. Portrait keeps Bonn and Berlin inside the narrow field by reducing the eastward pan. Place the dateline and legend relative to `st.safe`. Use `st.drawText` for every label, including engraved lettering.
- All paths compile once. Animation derives from stage time. The stage exposes five chapters and timed Foley cues. The music preset is `docu_drone`.
- Serve from the repository root. Append `?aspect=16:9&capture=1` or `?aspect=9:16&capture=1` to the demo URL. Suggested stills at 2.9, 7.4, 12.6, 17.35, 20.38 and 23.85 seconds show every beat and both sides of the final transition.

## Geographic scope

The inline paths are simplified from public-domain Natural Earth 1:10m [administrative polygons](https://www.naturalearthdata.com/downloads/10m-cultural-vectors/10m-admin-1-states-provinces/) and [rivers](https://www.naturalearthdata.com/downloads/10m-physical-vectors/10m-rivers-lake-centerlines/). Adjacent regions share boundaries. The modern outlines of the five eastern German states approximate the historical division. Berlin is shown separately in neutral ink until reunification. The city symbol summarizes the opening of the Wall without mapping individual sectors or crossings. The animated color sweep represents a single change of state on 3 October.
