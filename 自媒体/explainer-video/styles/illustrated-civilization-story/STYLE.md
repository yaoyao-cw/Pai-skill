# Dark-Grid Expressive Hand-Drawn History / 深色网格手绘插画与历史幽默叙事

**Can You Read This Seal?** gives three illustrated characters a stamp and a deceptively easy assignment. They can name the bull. Can they read the signs above it?

The supplied [Odd Compass](https://www.youtube.com/@OddCompass) in-video frames guide the drawing, framing and lettering. The [reference video](https://www.youtube.com/watch?v=bBbE4iOm4cs) supplies the Indus Valley setting. The dialogue, cast, costumes and seal design are original illustrations. The date sets the scene approximately. The signs are illustrative and the exchange is fictional. For the archaeological context, see the Met’s [discussion of Indus seals and their inscriptions](https://resources.metmuseum.org/resources/metpublications/pdf/Art_of_the_Bronze_Age_Southeastern_Iran_Western_Central_Asia_and_the_Indus_Valley.pdf#page=84).

## Picture and timing

| Seconds | Action | Direction |
| --- | --- | --- |
| 0–4.6 | A man stands with folded arms next to an enlarged seal. | Open on the pose. Tip the stone toward the viewer. Draw the yellow arrow, then pop in “read it.” Hold for the raised eyebrow. |
| 4.6–9.2 | A potter and a woman join him. She offers the seal. | Pan into a shoulder-to-shoulder lineup. Wait for the wrist to lift before “You first.” The eyes pass the question back. |
| 9.2–14 | The stone turns face down and presses into clay. | Track the turn, punch in on contact at 10.8 seconds, then pull back to compare the reversed impression with the original. |
| 14–18.6 | The engraved bull becomes a living illustration on pale paper. | Enlarge the animal, flick its tail, add two red hearts and rule the caption. Cut to purple cloth for the speaker’s moment of triumph. |
| 18.6–24 | The presenter isolates the inscription. | Follow a white arrow to the enlarged signs. Reveal “Still undeciphered.” on parchment. Let her look up before “…moo?” |

## Drawing the next story

- Use near-black ink `#171219` for the contours. Draw long contours at roughly twice the weight of the eyelids, finger joints, folds and hatching. Keep faces angular, fit shadows to cheekbones and overlap the arms and costume layers. Use flat cut shadows and a few narrow highlights.
- Start with the bowed grid on `#232726`. Dim it over `#242328` behind the opening collage. Use pale fibrous stock near `#DCDCDC` for a comic aside. Carry red `#BD2A3A`, blue `#27728B` and violet `#614B78` through cloth, symbols and jewelry. Reserve yellow `#F3C441` for a command or connection.
- Set the date in heavy slab serif, underline once and tuck the place name into a black strip. Use a pointed speech balloon for a short aside. Fit every phrase through `word()` and `st.drawText`. The type stack begins with Superclarendon and Rockwell, with Georgia and generic serif fallbacks.
- Keep the same prop drawing in the hand, the close-up and the impression. Change `signs()` and `bull()` once. The clay mirrors the entire carved face. Three.js supplies the orthographic rotation basis for `stone()`. Canvas draws the inked surfaces.
- Animate the glance, brow, head tilt and wrist separately in `pose()`. Time them to the joke. Cut on changes of subject and let the viewer read the reaction. Keep texture seeds fixed so a paused frame remains stable.

## Framing and playback

The demo runs for 720 frames at 30 fps. Each shot reads local seconds from the stage chapters. The player exposes the chapter and sound-effect cues. The catalog selects `editorial_pulse`. There is no recorded narration.

Landscape uses the width for a lineup and side-by-side comparison. Portrait puts the presenter below the other two characters, sends the stone down the canvas, and places the enlarged inscription above the hand. Keep text inside `st.safe` in both formats and allow waist crops for the figures.

For six host review stills, sample **2.6**, **7.2** and **16.6 seconds** in each aspect. Check the date against the colored cutouts, the presenter’s fingers against the seal and the gap between the hearts and horns. When scrubbing, check the reversed impression at 13 seconds and the last speech balloon at 23 seconds.
