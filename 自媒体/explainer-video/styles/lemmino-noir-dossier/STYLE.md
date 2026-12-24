# LEMMiNO Obsidian Minimalist Dossier
## LEMMiNO 极简暗黑空间档案片

[The Landing at George Yard](demo/index.html) · [Metadata](style.json) · [Channel reference](https://www.youtube.com/watch?v=lADBHDg-JtA)

A red edge around Martha Tabram’s portrait becomes a building outline, then a staircase. Two witnesses pass the same landing 75 minutes apart. The camera returns to the print as the inquest report describes what the first witness could tell.

### Shot plan

| Seconds | Camera and action |
| --- | --- |
| 0–4.5 | Open on the engraving. Move the print aside as the name and date develop. Let the camera advance another three percent. |
| 4.5–9 | Cut to an oblique survey of George Yard. Follow the amber line to the entrance. The footprint rises, showing two flights of stairs in plan. |
| 9–14 | Cut into pale daylight. Arc toward the open front as the four storeys separate. Keep the red stair bay in the centre. |
| 14–19.5 | Look down into the cutaway. The east wing recedes to its foundation lines. Keep the leader attached to the landing while the witness changes from Crow at 03:30 to Reeves at 04:45. |
| 19.5–24 | Return to the engraving in a chalk-white mount. Bring up the report one line at a time, with the final phrase in faded red. |

### Materials and type

- The archive field is neutral `#101010`. The print has an uneven paper edge, fixed fibres of grain and a separate light film grain sampled at 30 fps. Reserve `#EAE9E5` for paper and the clearest type.
- Carry a single vermilion `#D83D43` subject through the cuts. Keep the survey arcs in muted cyan `#98B7BA` and the approach line in amber `#C7AD79`.
- Start the plaster at `#C9CDD0`. A high raking key casts real shadows through the window reveals. A red bounce lights the landing. Leave the centre sharp and soften the near and far edges.
- Track the name in light sans serif. Use a serif italic for source lines, spaced Roman capitals on the mount and typewriter figures for testimony. Keep the rest of the frame free of player graphics during capture.

### Adaptation and review

The stage runs for 720 frames at 30 fps with the `docu_drone` bed. All moves use absolute shot time. Change the camera rig and the shared 18 × 9 plan together if the building changes. The sizes, neighbouring streets, approach line, storey count and room layout are illustrative. They do not establish a witness route or the building’s historic dimensions.

Landscape places the print and evidence side by side. Portrait moves the print up, sets the quote below the mount, backs the camera away from the building and puts the times above the stairs. Both versions register the text through `ExplainerStage.drawText`.

Useful stills for host review are 2.7 s (identity), 8.4 s (plan), 13.3 s (storeys), 15.3 s and 18.9 s (witness labels), and 22.7 s (mount and quotation). Check the stair shadows, line attachment and white edge against the dark field in both formats.

### Source notes

The demo draws only the engraving from the supplied first in-video still, embedded locally. The paper mounts, typography, survey, architecture and camera paths are constructed in code. Replace the source print and its sampling rectangle together when adapting the template.

The date, place and witness times follow [the inquest reports transcribed by Casebook](https://www.casebook.org/official_documents/inquests/inquest_tabram/). The closing line comes from the 10 August 1888 account in *The Times*, which reports Crow’s testimony in the third person.
