# Tactical Battle Maps · 立体战役推演地图

[Cannae 216 BC: Anatomy of a Perfect Double Envelopment](demo/index.html) · [Metadata](style.json)

The first frame shows the trap in profile. Hannibal’s cobalt center bulges toward the deep crimson Roman ranks. Follow the crescent standards as the line bends back, then follow the two blue arrows around the rear. The camera climbs until the whole enclosure is visible.

## The 24-second cut

| Time | Action | Camera and annotation |
| --- | --- | --- |
| 0–5 s | The armies face each other beside the Aufidus. | Start obliquely over the Roman rear. Keep the turquoise river on the right and name both armies. |
| 5–11.5 s | The legions advance. Hannibal’s center yields first, drawing the leading files into a pocket. | Push toward the contact line. Crimson arrows track the advance. Small gold rings mark contact. |
| 11.5–18 s | The African infantry wheel inward. Cavalry passes behind the Roman ranks. | Follow the pivot. Leaders point to the flanks, then yield to two wide arcs outside the riders’ paths. |
| 18–24 s | The last gap closes. The Roman ranks compress inside the blue oval. | Rise over the enclosure. Fade the arrows as the figures appear at 20.12 s. Keep the map visible above the proportional bars. |

## Art direction

- Use warm paper, pale field boundaries and an engraved contour every 0.135 map units. Every fourth line carries more ink. Keep the strongest relief outside the maneuver area.
- Reserve crimson and cobalt for the two forces. Match each arrow to its formation. Gold devices and ivory crescents distinguish the armies even at reduced saturation.
- Give each formation a chamfered base with a narrow inlay and a soft contact shadow. Light the curved emblems from the upper left, with a cool edge light on the helmets. Keep the cavalry dust low so it passes behind the figures.
- Use the upper corners for the place, date and compass rose. Set the act in Georgia and the single supporting sentence in a plain sans serif. Keep the last comparison on the same page as the map.
- The movement, chapter copy and sound events run at 30 fps. The stage exposes narration and the `docu_drone` music cue to the film builder.

## Adapting the scene

Edit the inline module in [demo/index.html](demo/index.html). Serve the repository root so the local Three.js import map and runtime paths resolve.

1. Shape the river with `channel` and `halfWidth`. The relief, water, banks and grove exclusions share that curve. `engrave` traces intersections on the displaced mesh.
2. Edit `units` and `deploy` together. Each block has one matrix, with the individual miniatures batched by geometry and finish. The center and the first Roman row use the same contact curve. The signed indices in `ring` assign the final positions of all 21 blue blocks.
3. Edit `ride` to change both the cavalry path and its dust trail. Match the arrows in `orders` and contact flashes in `sparks` to the new movement. Project each arrow before trimming it by screen distance to keep its tip moving smoothly.
4. Check both layouts at 2, 6, 10.5, 13, 15, 16.5, 19.5 and 22.8 seconds. Portrait uses a higher camera, deeper ranks and a stacked comparison. Keep the infantry leaders above the turning bases, the rear arrows clear of the horses and the type inside the safe area.
5. For frame capture use `?capture=1&aspect=16:9` or `?capture=1&aspect=9:16` and call `window.seekTo(t)` after `window.READY`. Add `&nocap=1` to hide the supporting sentence.

## Reading the figures

The map is schematic. Terrain, mirrored cavalry paths, emblems and block counts illustrate the sequence. A block has no fixed troop value.

The comparison uses **estimated deaths** on both sides, including allies. Livy reports 45,500 infantry and 2,700 cavalry killed on the Roman side (48,200 total) and about 8,000 of Hannibal’s troops. The displayed ratio rounds 48,200 ÷ 8,000 to about 6 to 1. Ancient accounts differ. See [Livy, Book XXII, section 49](https://facultystaff.richmond.edu/~wstevens/romanhistory/history222texts/livycannae.pdf#page=3) and the [comparison of Livy 22.49.15 and 22.52.6 with Polybius](https://erenow.org/ww/cannae-fields-of-battle/26.php).
