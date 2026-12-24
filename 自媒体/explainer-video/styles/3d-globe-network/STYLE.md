# Orbital & Subsea Globe

**How a Message Crosses the Atlantic** follows one message from New York to London. The camera shows the ocean crossing, opens a cable to reveal the glass, follows the light through a repeater, then lifts above Earth to show the radio route.

The demo runs for **24 seconds at 30 fps** with `docu_drone`. The stage holds the English narration, timed captions, chapter boundaries and sound cues. Both formats use the same six cuts.

## Reference and art direction

The supplied [neo thumbnail](https://www.youtube.com/watch?v=krSePO1QsDI) shows a white aircraft in profile against slate blue. Its blue stripe leads the eye into a cutaway. Pale edges, deep recesses and a few warm interior details separate the layers. Apply that treatment to the cable jacket, repeater housing and satellite bus. Keep the camera close enough to see how the parts fit together. Use [VISION’s ocean crossing](https://www.youtube.com/watch?v=yd1JhZzoS6A) as the geographic reference for the story. The supplied channel snapshots and dates live in `style.json`.

| Material | Color | Treatment |
| --- | --- | --- |
| Studio sweep | `#142235` to `#344A61` | Soft pool of light, dark corners, fine fixed grain |
| Ceramic shell | `#ECF2F6` | Broad overhead reflection and a narrow blue rim |
| Enamel stripe | `#1761AB` | Repeat on the jacket and repeater for continuity |
| Radio | `#65CEDD` | Narrow beams and traveling points between space and ground |
| Optical path | `#FFAD52` | Warm track with a bright moving core against blue water |

Use a serif for the opening lead-in and the orbital heading. Set the destination word in heavy, closely spaced sans serif. Place short labels in the open space around the model, with a hairline ending on the named part. Keep captions separate from those lines.

## Shot list

| Time | Camera and action | Host review frame |
| --- | --- | --- |
| 0–4 s | Drift east across the Atlantic. The globe fills the right side of the wide shot as the first pulse crosses. | 2 s · title and rim |
| 4–8 s | Cut closer, bank over the ocean and trace the crossing between the two city markers. | 6 s · both endpoints |
| 8–12 s | Roll toward the cable face while the white jacket and spiral armor slide back at different speeds. The copper sleeve and individual fibers remain in view. | 10 s · layer separation |
| 12–16 s | Move sideways over rippled sand. A dim pulse enters the housing, brightens at the amplifier and leaves along the cable. | 14.7 s · amplification |
| 16–20 s | Track the satellite above the limb. The view shifts across the solar cells, foil, radiator and two dishes as the signal travels up and down. | 18 s · panel highlights and link visibility |
| 20–24 s | Pull back from the same cities. The surface routes spread outward while the relay moves along its orbit. | 22 s · route and orbit separation |

## Geography and scale

The demo embeds simplified [Natural Earth 1:50m land polygons](https://www.naturalearthdata.com/downloads/50m-physical-vectors/50m-land/) as an SVG path. It uses 20 coordinate units per degree with the origin at 180° W, 90° N. The atlas packs land, coastal shading and seeded relief into separate color channels. The surface shader adds light, reflected sky and a 15° graticule. The relief is decorative.

The arcs illustrate connectivity between cities. Their height, equipment dimensions, satellite altitude and signal speed are exaggerated for visibility. The city markers identify the ends of the story. A surveyed cable route or real landing station would require its own coordinates.

## Framing and playback

- **1920 × 1080** uses a left title column, a nearly horizontal section and a low camera over the seabed. Keep the projected path clear of the title as the Earth rotates.
- **1080 × 1920** moves the title above the globe, banks the city pair, tilts the cable diagonally and widens the view of the solar wings. Place the steel and glass labels on opposite sides of the section.
- Keep all text in `st.safe`. Draw through `st.drawText` so the stage can measure each line. The portrait breaks in `verticalLines` preserve the words of each cue. These are demo timings. Align to the actual recording if adding narration.
- Import Three.js through the local import map. Keep map data and all generated materials local. Build meshes once, then set transforms, draw ranges, lights and label anchors from the requested second. Recompute the lens and principal point on aspect changes.
- For host QA, compare the six review frames, inspect the cuts on both sides of each four-second boundary and check both formats with `node core/render/readcheck.mjs 3d-globe-network --aspect both`. Run `npm test` on a browser-enabled host.
