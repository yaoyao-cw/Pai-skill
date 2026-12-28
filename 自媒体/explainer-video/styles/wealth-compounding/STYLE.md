# 30 · The Compounding Machine

The opening asks how wealth builds. One paycheck splits in two, and the camera follows the smaller share for forty years. Every number in the film belongs to that deposit.

The visual reference is the supplied **How Money Works** thumbnail. Its most important details are the strip of engraved eyes, the exposed paper fibres on both sides of the tear, and the thick black shadow beneath the white letters. The vault mechanism, ledger animation and coin choreography interpret the supplied motion brief. Channel figures and source timestamps are preserved in `style.json` under `benchmarkChannel` and `darkHorses`.

## Composition and finish

- **Cover stock** uses dyed green paper (`#395E3D`) with short fibres, coarse mottling and fine grain. The opening fills the active picture. The black bands around the source preview stay outside the crop.
- **Money detail** comes from the supplied `thumb1.jpg`, embedded in the HTML for offline playback. Only the central banknote band is sampled. Two independent ragged edges, a pale paper core and contact shadows sit above the sliding engraving. Keep both eyes visible in portrait.
- **Headlines** use hand-drawn, condensed capital outlines with a 44-unit cap height. Warm white ink (`#FFFDF7`), a dark keyline and a soft offset shadow preserve the thumbnail's contrast. Change the words with the `print` helper. Add any missing glyphs to the outline table. The helper scales the whole line uniformly and registers its bounds in `st.frameTexts`.
- **Vault shots** deepen the stock to `#051B14`. Reeded gold (`#F6C15A`) follows the invested share. Desaturated green (`#86BBA0`) carries spending. Guilloché lines echo the engraving around the seal and the flywheel.
- **Lighting** combines a warm moving key, cool rim, brass bounce, environment reflections, soft shadows and ACES filmic mapping. An oblique camera move reveals the depth between the outer case, bolts, spokes and raised dollar sign. The comparison shot uses an orthographic camera so equal values have equal heights.

## Edit plan · 24 seconds at 30 fps

| Time (s) | Picture and motion | Reading order |
| --- | --- | --- |
| 0–3.2 | The tear opens onto the bill. The paper and engraving move independently. | HOW TO ACTUALLY / BUILD WEALTH |
| 3.2–7.2 | Two ribbons unwind from a brass seal. Widths follow an 80/20 split. | One $1,000 paycheck pays for $800 of spending and a $200 deposit. |
| 7.2–11.6 | Cut to the vault. The handle accelerates against three returning arrows. | At an assumed 8% annual rate, $200 earns $16 in year one and $17.28 in year two. |
| 11.6–16.2 | Cut to a torn ledger. The green trace plots cumulative interest. A red pencil circles the first annual point above the dashed principal line. | Year 10 brings cumulative interest to about $232. |
| 16.2–20.8 | Four stacks rise in decade order as the camera lowers and the key light crosses their edges. | Balances at years 10, 20, 30 and 40 round to $432, $932, $2,013 and $4,345. |
| 20.8–24 | Match back to a closer crop of the same eyes. Hold the result and its assumptions through the last frame. | $200 becomes about $4,345 in 40 years at 8% a year. |

The example assumes annual compounding with all interest retained, no fees, taxes or subsequent deposits. It illustrates arithmetic under a constant hypothetical rate. Use `balance(n) = 200 × 1.08ⁿ` before rounding. The ledger subtracts the original $200. The stacks show total balances. At year nine, cumulative interest is still $199.80.

The audio bed is `docu_drone`. Paper flips introduce the banknote and ledger. The vault locks on impact, clicks count annual credits, and the pencil stamp lands at the crossover. Events and narration copy live in stage metadata.

## Native framing and review

| Frame | Composition |
| --- | --- |
| 1920 × 1080 | Keep type within x 96–1824 and y 72–988. Use two long cover lines, a left-to-right fork, a left-hand vault with the balance to its right and four equally spaced stacks. |
| 1080 × 1920 | Keep type within x 72–1008 and y 140–1700. Divide the opening into four short lines. Run the fork vertically, center the vault above its readout, deepen the ledger and raise the stacks above the lower safe margin. |

Use `st.isPortrait` and `st.safe` at each seek. The time passed to each shot is the stage time minus its cut point. Fixed seeds control paper grain. Moving parts, light positions and camera angles derive from time. The local Three.js import map and runtime modules are the only code dependencies.

Useful stills for host review are **1.6, 5.5, 10.5, 15.4, 19.9 and 22.5 seconds**. Check the eye crop, ribbon joins, wheel highlights, circled data point, tallest stack and final amount in that order. The renderer needs WebGL 2. Review both aspect ratios with capture mode enabled.
