# PolyMatter Crisp Pastel Vector Economics · 极简低饱和矢量经济图解

**One bag, two prices** follows a seven-ounce bag of tortilla chips from a supermarket to a doorstep. The film measures the difference between the two displayed prices. It makes no claim about how much the driver earns or what the trip costs.

## Visual reference

The supplied PolyMatter contact sheet mixes documentary inserts with editorial graphics. This demo adapts the aerial grocery comparison in frame 4 and the divided relief map in frame 1. It draws the package, city, courier and terrain in code. The footage and thumbnail pixels stay out of the render. The cut timing is an interpretation of still references.

- Place one white-edged pack above the highlighted store roof. Point back to the roof with a short white arrow. Keep the second pack straight, with a contact shadow on the white listing. The cobalt wash grows stronger toward the listing.
- On relief, keep the blacks green (#191F18). Set warm white figures (#F0F7EF) in heavy monospace, with a smaller tracked legend above. Pair green marks (#64C66A) with a narrow luminous seam. Both marks refer to the two example prices.
- At street level, simplify to cream daylight (#F9F4E8), terracotta cargo (#D56242), teal cab (#64AEA5) and navy shadows (#192D49). Hold the van against a slower skyline. Match its front wheel to the closing coin.

## Shot plan · 24 seconds at 30 fps

| Time | Action | Portrait staging |
| --- | --- | --- |
| 0–5.6 | Pull back from the roof, land the cutout and reveal the delivery listing. The cart confirms the selection. | The listing becomes a horizontal strip below the map. |
| 5.6–9.8 | Cut to shaded relief. Reveal the two prices in reading order. | Rotate the seam and stack the figures. |
| 9.8–14.8 | Pull back to the district. The blue line follows the van around the bends to the house. | Turn the street plan and route together. Keep the markers upright. |
| 14.8–19.6 | Track the van in profile. Reveal the 82¢ difference, then push into the front wheel. | Reserve the upper sky for the difference. |
| 19.6–24 | Turn the hub into a coin and show the markup relative to the shelf price. | Place the coin above the percentage. |

## Adapting the demo

The reference listing shows $3.45 in store and $4.27 for delivery. This example uses a fictional package design and schematic geography. Set `shelf` and `online` in integer cents. The difference is 427 − 345 = 82 cents, and 82 ÷ 345 rounds to 23.8%. Update the wording if the online price falls below the store price.

Keep the market at the map origin. Update the road coordinates and `points` together when rerouting. Three.js supplies the corner curves. The van and painted line use the same cumulative distance. Cached map and foil textures use fixed seeds. All animation comes from stage time.

Preview the demo through the repository server with `?capture=1&aspect=16:9` or `?capture=1&aspect=9:16`. Suggested host stills are 0.8, 3.0, 7.8, 12.5, 17.0 and 22.0 seconds. Check the transition from frame 587 to 588 for hub alignment. The score preset is `editorial_pulse`, with timing cues in the stage events.
