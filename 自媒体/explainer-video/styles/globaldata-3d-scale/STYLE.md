# Dark Studio 3D Scale Arena · 纯黑摄影棚级 3D 尺度排队对比

A camera travels right along a row of moons and dwarf planets. Each world rests on the same charcoal floor, with the next larger body entering from the right. The first frame puts tiny, irregular Hyperion beside Mimas, Enceladus and Ceres.

The visual reference is the **lower row of the supplied Global Data in-video frames**. Use its black backdrop, floor horizon, soft contact shadows and three lines of unboxed text. The channel metadata in [style.json](style.json) identifies the [benchmark video](https://www.youtube.com/watch?v=SjZUiYOjSCg). The [demo](demo/index.html) uses original procedural surfaces.

## Stage and light

| Element | Direction |
| --- | --- |
| Backdrop | Pure `#000000`. Keep the space above the horizon empty except for labels. |
| Floor | Neutral gray, about `#545454` at the far edge and `#343434` near the lens. Add fine grain, a broad shadow falling back to the right and a smaller dark core at contact. |
| Reflection | Mirror the camera below the floor. Soften the reflected render with mip levels and let the color disappear toward the viewer. |
| Surfaces | Use matte rock near `#C0B9B3`, blue ice near `#BABDC4` and warm mineral deposits near `#C3B09C`. Let individual bodies supply the color. |
| Lighting | Put a warm key high on the left, cool fill to the right and a soft rear light along the upper limb. Keep the underside dark enough to read as a volume. |

Generate the terrain once from each body's seed. Stamp crater basins, walls and ejecta into spherical maps. Use distinct landmarks to tell close sizes apart, such as Pluto's pale heart, the Moon's dark plains and Io's sulfur-colored patches. These are illustrative surfaces.

## Camera and timing

The demo runs **24 seconds at 30 fps**. Keep every center on the same depth line and set the radius to the displayed diameter in kilometers divided by 2,000. A cut changes camera distance while the last subject stays in view as a scale reference. Within each shot, track at a constant speed. The cuts carry quiet whoosh cues over the `docu_drone` bed.

| Seconds | Frames | Left to right | Comparison |
| --- | --- | --- | --- |
| 0–4.8 | 0–143 | Hyperion, Mimas, Enceladus, Ceres | The outline rounds out as diameter more than triples. |
| 4.8–9.6 | 144–287 | Ceres, Tethys, Dione, Rhea | The first three nearly match before Rhea fills the right side. |
| 9.6–14.4 | 288–431 | Rhea, Titania, Eris, Pluto | Eris and Pluto differ by only 51 km in the displayed figures. |
| 14.4–19.2 | 432–575 | Pluto, Europa, the Moon, Io | Earth's Moon sits between two moons of Jupiter. |
| 19.2–24 | 576–719 | Io, Callisto, Titan, Ganymede | Titan's smooth haze crosses the frame before the final cratered surface. |

Moon diameters use twice the mean radii in [JPL's satellite table](https://ssd.jpl.nasa.gov/sats/phys_par/), rounded to kilometers. Hyperion uses a mean diameter for its irregular shape. Ceres uses the [JPL mean radius](https://ssd.jpl.nasa.gov/planets/phys_par.html). Pluto and Eris use [NASA's approximate diameters](https://science.nasa.gov/solar-system/planets/planet-sizes-and-locations-in-our-solar-system/). These choices account for small differences from older on-screen figures.

## Floating labels and aspect ratios

Center **name**, classification and **diameter with unit** over each projected crown. Use Helvetica Neue Bold with Arial fallback, near-white `#F4F4F4` for the name and value, and `#DADADA` for the smaller middle line. Register each line with `st.drawText`. Keep the three lines together as the plate fades near an edge.

- **1920 × 1080** uses a 26° vertical field of view, a horizon at 30–36% of frame height and contact near 86%. Start at 57 / 29 / 47 px for the three lines. Leave room for two to four plates.
- **1080 × 1920** uses a 35° lens, a horizon near 38% and contact near 78%. Recalculate the camera travel for a closer pass over one or two subjects. Start at 69 / 36 / 57 px. A label can move inward while its sphere crosses the edge if the adjacent column is clear.

For a different lineup, sort by diameter, keep the objects grounded, and set each shot's first index to its predecessor's last index. Check both aspects at each cut and halfway between neighboring centers, where the space for labels is smallest.
