# 3D Monument Data Column Showcase · 三维雕像群与数据柱状对比大秀

A human figure establishes scale on a tiled plaza. The camera travels along six statues beside a road, then follows the same ranking up a line of blue glass towers. Passing vehicles, changing sightlines and small flags show the size of the subjects before the numbers register.

The visual reference is [Real Data Comparison’s statue comparison](https://www.youtube.com/watch?v=YEPJDkZRdJU) and the supplied in-video frames from [@RealDatacomparison](https://www.youtube.com/@RealDatacomparison). The tower sequence adapts the channel’s portrait treatment to the same six monuments.

## Shot list

| Time at 30 fps | Frames | Direction |
| --- | --- | --- |
| 0–3.6 s | 0–107 | Pull away from the 176 cm figure. Set white type on a floating black placard and bring deep yellow lettering across the foreground. |
| 3.6–9.2 s | 108–275 | Cut to the road. Track past the 42 m Amitabha Buddha, 67 m Confucius and 93 m Statue of Liberty as the lens rises. |
| 9.2–15.2 s | 276–455 | Cut back to a wider view. Continue past bronze Ushiku, the gold halo of Guanyin and the gilded Laykyun Sekkya. Let moving traffic cross the lower edge. |
| 15.2–20.4 s | 456–611 | Cut above the clouds. Revisit the ranking on tiled towers with sculpted portraits, national flags and gold-edged numerals. |
| 20.4–24 s | 612–719 | Reverse the viewing angle and push toward the 115 m leader. Let the camera settle while the flags keep moving. |

## Art direction

- Light the front left of the figures with a warm directional key. Use a cool sky fill and rear rim to separate the dark bronze, pale stone, oxidized copper and gold. Preserve contact shadows and the receding square grid.
- Start with a pale cyan horizon `#DDF9FA`, cool paving near `#899FB2` and a black-blue plaque near `#10151D`. Pair white figures and names with yellow title faces near `#F9D525`. Give the foreground type a dark extruded edge.
- Use an orange-to-red backdrop behind each tower portrait. Keep the blue country tab inside the portrait, the name on the black lintel and the number over the glass. Render the unit in yellow. The flags and the number travel with each building.
- Use the `editorial_pulse` bed. The stage event list marks the title impact, cuts and closing chime.

## Data and geometry

The `entries` array in [demo/index.html](demo/index.html) pairs each sculpt with its country, flag, displayed metres and plaza position. The numbers reproduce the supplied frames for visual comparison. They can include different pedestal conventions. For a factual ranking, verify heights against a common measurement convention before replacing the data.

The plaza uses one scene unit per ten metres, measured from the bottom of the model to its highest point. The opening figure has its own camera scale. The towers share a 16-unit shaft below the visible comparison and gain 0.077 units per metre. Compare roof elevations and printed numbers. The cloud layer hides the base.

Build each portrait from the finished geometry with an orthographic camera. The demo caches these six views at startup. Tiled glass, flags, surface grain and clouds are generated locally. Camera poses, traffic and cloth displacement depend on the requested stage time.

## Framing and review

Landscape tracks multiple figures across the plaza. Portrait travels farther along the row, slows over each tower and stacks the title in three lines. Placards project from the models and fade at the safe boundaries. Keep every text face in the stage readcheck registry.

Serve from the repository root. Append `?aspect=16:9&capture=1` or `?aspect=9:16&capture=1` to the demo URL. Add `&safe=1` for guides. For a six-still review, sample 1.5, 5.2, 10.5, 14.6, 17.8 and 23.2 seconds. Inspect the crown and torch silhouettes, road visibility, text clearance, flag attachment and final number contrast.
