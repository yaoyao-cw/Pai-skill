# 65 · The $100 inflation test

A 24-second, 30 fps grocery experiment for 1920 × 1080 and 1080 × 1920. A fixed sum buys less over time. A separate example shows how the same price can buy a smaller package.

## Art direction

The supplied Economics Explained thumbnail puts condensed yellow type on torn black paper against a shallow-focus crowd. Its gold medal catches light above the foreground. This demo moves the composition into a grocery aisle. A red-rimmed wire basket crosses a milled gold dollar, with the shelf stock falling out of focus behind both. The tilted yellow price seal carries the five-dollar example.

Use warm yellow `#FFCF36`, ink `#101116`, paper `#FFF6DE`, checkout red `#C42021` and bronze `#AB732B`. Set short headlines in local DIN Condensed or Impact. Keep data labels upright. Preserve the exposed white fibres and the uneven widths of the title strips.

The channel snapshot in `style.json` comes from the supplied dossier. [Economics Explained](https://www.youtube.com/watch?v=Qk6AuhfjvTk) is the primary reference. [Explains 101](https://www.youtube.com/watch?v=np_M42Yi8jY) is the secondary reference for a short, host-free explanation. The shot timing and camera moves are original to this demo.

## Shot map

| Seconds | Picture | Reveal |
| --- | --- | --- |
| 0–3.4 | Low push past a full basket with a gold dollar behind it | The $100 inflation test |
| 3.4–7.4 | Cut to a high three-quarter angle and track across the basket | The date changes at 5.4 s. A scan crosses the groceries as the right side empties. |
| 7.4–10.8 | Reverse the composition and orbit the coin | A dark sector covers the lost share. The remaining gold represents $46.21 in January 1995 dollars. |
| 10.8–15.4 | Drop a crimped oat pouch onto a mechanical scale | Keep the $5 seal fixed as the pouch contracts and the needle moves from 500 g to 450 g. |
| 15.4–18.8 | Cut to both packs at the same scale | A 10% weight cut raises the price per gram by 11.1%. |
| 18.8–24 | Bring a torn sheet across the counter | Draw the January cash series against a hypothetical hedge that exactly tracks CPI. |

## Evidence and assumptions

The chart uses the unadjusted U.S. city average all-items CPI-U, series CUUR0000SA0. The array contains one observation each January. See the [BLS historical table, page 1](https://www.bls.gov/regions/southwest/data/consumerpriceindexhistorical_us1982-84_table.pdf) and [BLS recent monthly table](https://www.bls.gov/regions/mid-atlantic/data/consumerpriceindexhistorical_us_table.htm).

- Divide the January 1995 index of 150.3 by the January 2026 index of 325.252 and multiply by $100. The result rounds to $46.21. The basket illustrates general buying power. Its contents do not measure grocery inflation.
- The red line plots that calculation for each year, with straight segments between January readings. The gold line assumes a perfect CPI match before costs and taxes. The chart starts at 100 in real terms and shows a vertical range of 40–100.
- The oat example holds the shelf price at $5. Divide 500 cents by each weight to get 1.00¢ and approximately 1.11¢ per gram. Compute the change from the unrounded ratio, 500 ÷ 450 − 1.

## Production notes

The demo imports local Three.js through the import map and uses the runtime physical world for ACES lighting, reflections and shadows. The stage composites a seeded shelf backdrop, a transparent WebGL pass, paper typography and captions. The `docu_drone` bed and timed effects are declared in stage metadata.

Keep the focus point in `shoot()` paired with the paper positions in `titles()`. Portrait places the headline over the prop and reserves a separate caption band. The chart uses its own safe-area gutters for years and endpoint labels. Use `?aspect=9:16&capture=1` for portrait capture and add `&nocap=1` for the clean version.

When adapting the figures, update the January series, dates, weight examples and caption cues together. Check both directions of seeking around 5.4 s and 13.2 s. In host renders, inspect the opening rim, the dial and price seal, the pack labels and the chart endpoints in both aspects.
