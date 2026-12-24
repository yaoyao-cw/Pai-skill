# Siege Fortress Diagram · 要塞攻城剖面图解

[24-second demo](demo/index.html) · [Portrait](demo/index.html?aspect=9:16) · [Metadata](style.json)

A plumed figure and a black-and-white cat stand beside a map of Candia. As the camera turns, the roofs rise above the streets. A slice through the southern bastion reveals stone and ochre earth. The map then counts the years from 1648 to 1669.

## Shot plan

| Seconds | Picture | Cue |
| --- | --- | --- |
| 0–4 | Open on **21 YEARS / UNDER SIEGE** over the blue sea. Frame the figure against the green coast. | Low impact, then a page turn |
| 4–9 | Rise to a plan view. Locate the Venetians and Ottomans, then mark the seven bastions in sequence. | Pen stroke |
| 9–14 | Lower the camera, orbit toward Martinengo and advance the section through its tip. Follow the cut with the label leader. | Sweep and stamp |
| 14–20 | Pull back. Four ticks per second fill 21 tally marks as the year changes. | One tick per elapsed year |
| 20–24 | Change the city standards and bring the opening illustration back under **1669 / CANDIA FALLS**. | Low impact and page turn |

The stage exposes timed Foley events. The film builder uses the `docu_drone` music preset in [style.json](style.json).

## Drawing the plate

- Set black Georgia capitals over azure water. Keep a narrow ivory keyline and soft white halo. Reserve parchment ribbons for names and the tally legend.
- Use the darkest values on the coat, eyes, lettering and nearest masonry. Let terracotta roofs, buff stone and red flags stand out against olive ground. Keep the paper grain still as the coast turns.
- In landscape the figure occupies the left third. In portrait the title, port and figure stack vertically, with a compass rose opposite the cat. In both formats `typeLayer` positions live text from `st.safe` and registers it through `st.drawText`.
- `survey(t)` derives one orthographic basis from the local Three.js camera. Canvas draws the projected faces, engraving and lettering. `wall` and `tips` define the plan. `sectionZ` locates the earth edge, cut stone and label anchor together. If the apex moves, update the adjacent vertex indices in `cutStone` as well.
- Use `?capture=1&aspect=16:9` or `?capture=1&aspect=9:16` on the repository server. Useful proof times are 1.5, 6.8, 12, 17.5 and 22.5 seconds. Seek directly to 12 seconds to see the cut at full depth.

## Reference and interpretation

The supplied [SandRhoman History thumbnail](https://www.youtube.com/watch?v=XQQy5V0jOkQ) informs the composition. The portrait, cat, buildings, ships and terrain are original procedural drawings. The supplied channel snapshot is preserved in `benchmarkChannel`.

The [Municipality of Heraklion](https://www.heraklion.gr/en/visitor/history/tour-of-the-city.html) records the siege dates and Ottoman capture. [UNESCO’s description of the Venetian walls](https://whc.unesco.org/fr/listesindicatives/5855) identifies the triangular plan, seven bastions and Martinengo at the inland apex. The blue perimeter, streets, camp, section materials and heraldry are illustrative. The tally measures elapsed years only.
