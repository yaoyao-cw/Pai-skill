# 115 · Military TO&E Cards / 编制装备卡组图解

**Why add a third truck?** A fictional medical platoon has three four-person teams and two field ambulances. Charlie has an empty vehicle slot. Filling it gives every team a truck while the roster stays at twelve.

**为什么增配第三辆救护车？** 虚构医疗排有三个四人小队，起初只有两辆车。编制树标出查理队的空位，单卡展示补车过程，最后用同一比例的图标核对前后数量。示例人数与车辆数仅用于演示。

## Visual language

The supplied [Battle Order reference](https://www.youtube.com/watch?v=wsGedibiLyM) sets the cover composition. Set a short black question on the bright left side, with amber backlight and deep green shadow behind the subject. Draw a white handwritten leader to the object. The diamond medical patch and winged badge repeat across the deck. The channel snapshot and its source date live in `style.json`.

| Ink | Use |
| --- | --- |
| `#101913` and `#0B3531` | Black type, outlines, dark map and inactive card headers |
| `#F8EBC7` | Warm stock, chart headings and tree connectors |
| `#697345` | Olive bodywork, crew helmets and uniforms |
| `#F6A435` | Active branch, inventory change and new count |
| `#C33922` | Medical markings and missing vehicle label |

Use heavy capitals for the question and unit names, narrow bold type for counts, and a script face for the two handwritten notes. Keep the cards square-cornered with offset backing sheets. The dashed slot always occupies the same position as its replacement.

## 24-second sequence

| Time | Action | What to preserve |
| --- | --- | --- |
| 0–5 s | The camera pushes toward a field ambulance. The arrow draws above the cab. | Keep all three lines of the question clear of the windshield. |
| 5–11 s | The platoon branches into Alpha, Bravo and Charlie. Focus moves along the roster. | Four portraits per team. Only Charlie has an empty slot. |
| 11–17 s | Charlie's card lands on the map. A truck fills the slot and the +1 tag settles. | Leave the crew in place as the vehicle count changes. |
| 17–24 s | Trucks stamp into two aligned rows and the underline draws beneath the unchanged headcount. | One bar segment per vehicle. Leave the third position empty in the first row. |

The export uses `docu_drone`. Stage events cue paper flips at cuts, short stamps on arrivals and clicks as the highlighted unit changes.

## Layout and implementation

- **1920 × 1080** — Keep the question to the left of the cab. Run a horizontal branch above three tall cards. Put the crew and vehicle side by side on Charlie's enlarged card.
- **1080 × 1920** — Move the question above the vehicle. Run the tree down the left margin of three wide cards. Stack the crew over the truck on the enlarged card. Put both comparison headers above their rows.
- `ExplainerStage` owns time, safe bounds and text registration. Three.js projects each card's local axes through an orthographic camera. Canvas draws the projected sheet and its contents under the same transform.
- `paintTruck` builds the cached vehicle sprite. `medic` draws one crew portrait. Seeded paper grain, lighting and terrain stay fixed across seeks. All springs, focus changes and line reveals use the chapter clock.
- To adapt the example, update the team names, portraits, quantities and final rows together. Verify the sum of the team counts against the parent and keep the same icon scale across comparison rows.

For host review, open `/styles/military-toe-cards/demo/index.html?capture=1&aspect=16:9` or switch to `aspect=9:16`. Seek to **2.4**, **9.65** and **21.9** seconds in each aspect for six stills. The enlarged card can also be inspected at **12** and **15.3** seconds.
