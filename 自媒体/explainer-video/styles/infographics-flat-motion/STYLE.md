# Bold Flat Character Motion Infographic

高饱和粗线条矢量科普动画剧场

[The four-dollar coupon · 四美元的息票](demo/index.html) follows a fictional bond from the bank steps to a classroom. A broker holds up a coupon worth $4 a year. When the bond's price halves, the payment stays fixed and the current yield doubles.

## Directing the cast

The six supplied in-video frames from [The Infographics Show](https://www.youtube.com/@TheInfographicsShow) guide the staging. Use full-bleed flat color, broad silhouettes and simple faces. Build depth with a row of smaller figures behind a desk, overlapping shoulders in the foreground and short oval shadows under shoes. Keep the largest areas of sky and wall clean. Reserve the repeating ornament for the red close-up.

| Set | Colors | Action |
| --- | --- | --- |
| Bank steps | Limestone `#F5F3E7`, sky `#97CED1`, lawn `#CADB73` | The broker raises a green-edged coupon. An investor gestures back. |
| Hearing room | Ochre `#D9A947`, wood `#C89D8A` | The chair turns toward a dial as the needle sweeps from 4% to 8%. |
| Market | Turquoise `#2DC9B3`, mint `#6FE0CC` | Opposing arrows rock on their post. The middle trader looks from buyer to seller. |
| Classroom | Sage `#6C8782`, white `#FFFFFF`, navy `#0D0C2B` | The teacher compares ten coins with five. A falling red arrow joins the stacks. |
| Coupon close-up | Red `#AD3131`, cream `#FFFAE3`, green `#278C79` | The broker shows the calculation on a certificate with the opening coupon's seal. |

Give each recurring character a recognizable hairline, jacket and accessory. The eyes blink separately from the mouth movements. Use thick round strokes for sleeves and finer lines for brows, glasses and seams. Set wrist targets in head-relative coordinates. The two arm segments meet at a calculated elbow, and the cuffs rotate with the forearms. Draw the held object between the sleeves and hands.

## Cutting the 24 seconds

At 30 fps the five shots start on frames **0, 138, 276, 420 and 570**. Open mid-gesture. Pull back to the group, cut close to the chair, pan across the market, then push toward the board as the lower price appears. Hold the last calculation through frame 719. The cut timings are original to this demo.

Keep words on objects. Use bold white sans-serif lettering with a small offset shadow for street signs and dark numerals on cream paper or a white board. The opening price uses a compact calendar tab. Route every label through `st.drawText` so the stage records the transformed bounds.

## Adapting a shot

- **16:9** pairs the presenter and prop horizontally. Keep the key action inside the group and the dial beside the chair.
- **9:16** moves the dial above the chair, stacks two investors in depth, and stages the teacher below the board. The final shot uses a two-handed grip under the broker's face. Check both hands against the fraction at the peak of the lift.
- **Timing** comes from the local shot time in `st.start`. Change `beats`, the matching shot functions and the Foley events together. The player exposes narration copy and the `editorial_pulse` cue as metadata. Audio is added during production.
- **Arithmetic** uses annual cash payment divided by purchase price. When changing the example, update the opening price, coupon, dial, coin counts, board labels, final fraction and narration together.
- **Playback** uses Canvas 2D and the local Three.js `Vector2` import for arm geometry. With the repository server running, open [landscape](demo/index.html?aspect=16:9) or [portrait](demo/index.html?aspect=9:16). Add `&safe=1` to inspect the safe area.

[Style metadata](style.json)
