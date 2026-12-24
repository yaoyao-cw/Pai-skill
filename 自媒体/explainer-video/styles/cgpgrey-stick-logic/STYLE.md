# CGP Grey Monochrome Stick Logic · CGP Grey 极简黑白火柴人逻辑动画

**Who Gets the Hat?** is a 24-second, 30 fps explanation of plurality voting. Nine pirates choose between three candidates. Four votes win the hat even though five pirates preferred somebody else. The new captain's first order gives the losing candidates a job.

The visual reference is the supplied six-frame in-video sheet from [CGP Grey](https://www.youtube.com/@CGPGrey). The story and vector drawings are original. The full frame is the stage in each format. The black strips separating the reference thumbnails stay out of the picture.

## Drawing the cast

- Start at the centre of the head. Draw a flat `#D4D4D4` oval with radii 61 and 48, an 11-unit `#050505` outline, two oval eyes and one mouth stroke. Place the shoulders at 64, belt at 146 and feet at 231. Use the same line weight and round caps on limbs. Bend arms at one elbow.
- Change an expression with a single move. Shift both eyes toward the prize, tip one eyebrow, open the mouth or hold a straight line while the other characters react. Leave the eyes visible under the brim.
- Keep one identifier when a costume changes. Blue wears a circle on a sash, red a triangle, green a diamond on a skirt. Repeat these marks in white on the ballot papers. The feathered tricorn can then replace the blue cap without changing the winner's identity.
- Save the fine lines for the objects that explain the story. The prize gets gold braid, a skull and a red feather. The boat gets rope ladders, iron hoops, oar pins and brass portholes. The figures need no modelling or cast shadows.

## Colour and lettering

| Element | Treatment |
| --- | --- |
| Deck | Cloud silhouettes on a blue sky fading to pale cyan at a straight `#487EA4` sea horizon. Dark brown planks and a continuous rail establish the floor. |
| Voting field | Sampled moss green `#6C8F59` with sparse seeded grass strokes. |
| Count | Sampled neutral grey `#B4B4B4`. White edges separate overlapping ballots. Match each numeral to the paper beneath it. |
| Objection | Slate `#393F49` with a narrow pale keyline behind the black limbs. Keep the arrow clear of the faces. |
| Identifiers | Blue `#183998`, red `#C21223`, green `#087458`. Reserve `#F9CE49` for trim. |

Use a faint, stationary grain across the cels. Set dialogue in mixed-case bold Comic Sans MS with Chalkboard SE and local sans-serif fallbacks. A white speech balloon has a thin black outline, a small shadow and one pointed tail. Use bold sans-serif figures with white outlines for the count. Keep every word and numeral registered through `st.drawText` with the camera transform active for the tally.

## Shot plan

| Time | Physical action | Camera and sound |
| --- | --- | --- |
| 0–4.5 s | A tricorn dangles above three hopefuls. Each points to themselves. | Punch in on the hat, pull back for three clicks spaced nine frames apart. |
| 4.5–9 s | Nine crew members raise marked papers in reading order. | Cut to grass and pull back. A paper flip cues each arm. |
| 9–14 s | Each falling ballot advances only its own count. The totals settle at 4, 3 and 2. | Cut to grey. Each landing ticks. The hat changes hands on the stamp at 12.6 s. |
| 14–19 s | The five dissenters return with the same papers. A single arrow singles out the winner. | Cut to slate. Ease toward the captain, then wait for the smile. |
| 19–24 s | “Four picked me.” The frame opens to reveal the two rivals at the oars. “Now row.” | Start tight. Pull back just before the order. Each stroke pivots about a fixed pin and kicks up spray. |

Use the `editorial_pulse` bed with the timed Foley events in the stage metadata. Keep the last line on screen through the rowing cycle.

## Native layouts

**1920 × 1080.** Use a single line of candidates, then two staggered rows of four and five voters. Give each tally a column. Put the five dissenters on the left and the captain on the right. Reveal both blades at the sides of the hull.

**1080 × 1920.** Put the centre candidate on a barrel and bring the other two forward. Arrange voters three by three. Stack the count in three rows, each reading candidate, numeral, papers. Place the objectors above the captain. Steepen the oar strokes to keep the movement visible in the narrower frame.

Derive the layout from `st.isPortrait`, `st.W`, `st.H` and `st.safe`. Keep type within x 96–1824 and y 72–988 in landscape, x 72–1008 and y 140–1700 in portrait. Check the top of the 4 against the frame and its lower edge against the feather during the winner reveal.

## Reuse and review

The demo uses Canvas 2D and the local stage, motion and cinema modules. Each seek resolves the shot, poses, camera and paper positions from time. Grass and surface grain use fixed seeds. Keep the `votes` array in crew order so that the tally and the objection agree. If the result changes, update the dialogue and staging for the new totals.

For a six-still review, sample 0.9, 8.3, 13.2, 17.8, 20.0 and 22.9 seconds in each format. Check the hat silhouette, nine distinct papers, the 4–3–2 split, five dissenters, the captain's reaction and the oar grips. Scrub across the cuts at 4.5, 9, 14 and 19 seconds to check the timing separately.
