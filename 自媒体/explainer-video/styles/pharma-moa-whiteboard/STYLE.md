# 119 · Pharmacology MOA Whiteboard · 药理作用机制白板

**How does famotidine work?** In 24 seconds, a felt-tip marker follows a signal from the stomach wall to a single receptor. The viewer sees the same stomach again after the receptor is occupied.

## Look and composition

Use the [Speed Pharmacology reference](https://www.youtube.com/watch?v=lkrTOSUTvAg) for the teaching board. Draw on pure white with a flat camera. A pink cutaway, a small chocolate-eating brain, a curved arrow and a dark sleeve give the viewer recognizable landmarks. Keep the anatomy lightly shaded. Reserve the brightest highlights and deepest shadows for the marker, hand and molecular model.

The [Drug Chug reference](https://www.youtube.com/watch?v=zLfPSYrG-To) informs the opening. Set a cyan wedge against the board, outline the diagonal in black and extend the bottom into a short tab. Alternate heavy white question words and a black mixed-case drug name. Remove the wedge when the explanation begins. The player supplies any letterboxing.

| Ink or fill | Meaning |
| --- | --- |
| White `#FFFFFF` and near-black `#131315` | Board, outlines, arrowheads and handwritten circles |
| Cyan `#39B7F6` and blue `#0876B5` | Opening field and the drug that occupies the receptor |
| Salmon `#F3B4A7` and green `#247E55` | Stomach wall and parietal cell |
| Violet `#8346B5` and gold `#FFCA25` | H2 pocket and histamine |
| Red `#C82B39` | Inhibition bar, falling signal and final result |

Use Arial Rounded MT Bold for the question and numbered statements. Use Chalkboard SE or Comic Sans MS for nearby labels. Keep labels horizontal, including those beside a rotated diagram. Draw labels through `st.drawText` so the stage measures each one. The blue key and gold sphere differ in shape as well as color.

## Shot plan

| Seconds | Action | Reading cue |
| --- | --- | --- |
| 0–4 | Open on the complete question. Draw an arrow into the amber fluid and circle “Stomach acid”. | Name the drug and class before introducing the pathway. |
| 4–10 | Connect the tissue sample to two enlarged cells. Release gold dots from the enterochromaffin-like (ECL) cell. Trace their route to H2 on the parietal cell. | Follow the marker from the messenger to its target. |
| 10–18 | Show the H2 signal passing through cyclic AMP to the proton pump. Let histamine leave the pocket, seat the blue blocker, draw the red bar and slow the outgoing H+ stream. | The drug acts at H2. The pump is downstream. |
| 18–24 | Return to the original cutaway. Keep the drug in the receptor while histamine continues to arrive. Lower the amber fill and point to the new level. | Compare acid output against the earlier view. |

Use the `editorial_pulse` bed at a conversational level. Align soft marker sounds to the nib, a small click to binding, and a single chime to the result. The demo exposes narration and event timing through stage metadata for the renderer.

## Layout and reuse

- **1920 × 1080** — Place the organ left of its magnified cells. In the close-up, read from the receptor at right through the cell toward the stomach lumen at left.
- **1080 × 1920** — Move the wedge above the organ. Stack organ and cells, then turn the close-up so the signal travels downward. Counter-rotate each label and route the proton symbols between the two lower annotations.
- **Motion** — Sample the same curve for each marker path and its nib. Project the histamine model with local Three.js vector math. Drive every position, binding state and fluid level from stage time so a seek reproduces the frame.
- **Adapting the topic** — Pick one physiological signal, one target and one visible consequence. Update the organ, molecular sketch, binding sequence, chapter titles and narration together. Keep the before and after views registered. Recheck the moving symbols, sleeve and label clearances in both formats.

## Medical scope

The diagram simplifies a competitive interaction. The pocket and key indicate occupancy. The fluid level and proton cadence illustrate a relative change in secretion. They carry no dose, onset time or measured effect size. The ball-and-stick sketch shows histamine with hydrogens omitted.

The [PEPCID prescribing information, section 12](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=a06502d9-7903-4f37-833e-e5763d502def) describes competitive H2 inhibition and reduced gastric secretion. [The Physiology of the Gastric Parietal Cell](https://pmc.ncbi.nlm.nih.gov/articles/PMC7327232/) covers ECL cells, histamine signaling and the gastric proton pump.
