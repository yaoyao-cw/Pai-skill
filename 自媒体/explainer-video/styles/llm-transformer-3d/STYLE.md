# Inside an LLM · llm-transformer-3d

**24 seconds · 30 fps · 1920×1080 and 1080×1920 · editorial_pulse**

Follow a single prompt through the model. Four words become four columns of numbers. One highlighted attention path connects “river” to “its”. The camera turns to show the repeated layers, then a distribution over possible continuations. The last shot completes the sentence.

## Reference and composition

The supplied thumbnail for [3Blue1Brown’s chapter on transformers](https://www.youtube.com/watch?v=wjZofJX0v4M) sets the opening composition. Five silver spines recede behind a dark front slab. Nine ruled panels contain red and teal coefficients, pale column vectors and a single gold row each. Five faint sheets continue into the black space behind the title. The reference’s letterbox bars are outside the artwork.

The moving arcs take their secondary cue from [Gal Lahat’s attention visualization](https://www.youtube.com/watch?v=RNF0FvRjGZk). Trace a connection from the earlier token toward the position receiving its information. Give that path enough space to read its direction. Keep quieter paths visible as context. The two channel records in `style.json` preserve the supplied research snapshot and its source fields.

| Element | Treatment |
| --- | --- |
| Background | A near-black field around `#080808`, with a subtle lift behind the geometry |
| Main type | Regular Times New Roman, Liberation Serif or Times, in `#FAF9F5`. Set “LLM” about 1.75 times as large as “Inside an” |
| Token identity | Cyan `#58C4DD` for “river”, green `#83C167` for “broke”, warm yellow `#FFE36A` for “its” and the selected word |
| Coefficients | Cool positive and coral negative values with explicit signs. Keep small entries on the printed planes and readable examples in the large brackets |
| Lighting | Warm moving key from upper left, cool rear rim and neutral hemisphere fill. Preserve black faces and bright side edges |

## Shot plan

| Seconds | Camera and action |
| --- | --- |
| 0–4 | Begin on the full cover. Drift toward a frontal view, clear the title, then push into the matrix. |
| 4–8 | Four token cubes settle. Arrows lead down into bracketed vectors. A ripple highlights successive components. |
| 8–12.5 | The same cubes move lower. Three sets of Bézier tubes trace earlier-to-later connections. Dim the secondary paths as the gold arrow arrives at “its”. |
| 12.5–17 | Cut to six separated layers. Twenty-one strands carry a moving slice of light through the printed planes. Show attention and feedforward as parts of each layer. |
| 17–21.5 | Separate the example logits, normalize them and project the percentages above the towers. Hold the final distribution long enough to compare all four words. |
| 21.5–24 | Return to the opening angle. Replace the title with “The river broke its” and reveal “banks” in gold. Draw the underline from left to right. |

## Adapting the demo

- Keep four short tokens in `words`. Update `vectors`, `inks`, the highlighted source and destination in `attentionPaths`, the closing sentence and the narration together. The vertical dots stand for omitted coordinates.
- The weights, vectors, token boundaries and attention paths illustrate an example. The demo uses a four-outcome vocabulary with invented logits. At full separation the probabilities round to 72%, 14%, 9% and 5%. Keep the winning candidate first if replacing the data. The bars and labels use the same normalized values.
- The local import map supplies Three.js. Three seeded canvas textures provide the decorative matrix print. `expose()` composites the WebGL buffer onto the stage before `st.drawText` paints the readable labels. Each seek sets the camera, transforms, draw ranges and material state from the requested time.
- Landscape places the title to the right and sends the signal across the frame. Portrait places the title below the stack, increases arc height, sends the signal upward and puts the softmax equation below its heading. Derive text widths and margins from `st.safe`. Preserve these separate compositions when editing the lens.
- The stage metadata carries the music, transition cues and optional narration. The diagrams use direct labels. Keep badges, rails and caption panels out of the composition.

## Host review

Sample 2, 6, 10.6, 14.8, 20 and 23 seconds. Check the silver spines against black, signs inside the brackets, the arrow entering “its”, separation between the six planes, the softmax indices and the gold underline. Verify both aspects with `node core/render/readcheck.mjs llm-transformer-3d --aspect both` and run `npm test` on a browser-enabled host.
