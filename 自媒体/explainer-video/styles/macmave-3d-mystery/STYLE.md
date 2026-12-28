# The Second Light · 第二道光

A helicopter sweeps a mountain lake at 02:17. From the bank, a witness sees the water turn amber. The reverse angle reveals a second craft. When the view cuts back to the helicopter, only the search lamp is left. It goes out.

This is a fictional encounter. The visual reference is the supplied set of six in-video frames from [Mac Mave Studios](https://www.youtube.com/@MacMaveStudios), especially the moonlit flight, the warm light on the witness and the dark metal hull behind the figures.

## Shot plan

| Time | Camera and action |
| --- | --- |
| 0–5 s | Track beside the helicopter. Keep the nose below the moon and the blue ridge line just below the fuselage. The time fades in over the dark lake. |
| 5–9.5 s | Cut low and close. Move from the engine housings toward the windscreen while the aircraft banks. The gimballed lamp sweeps across the frame. |
| 9.5–14 s | Look over the witness’s shoulder. Pull focus toward the passing helicopter. The witness looks up as amber light spreads across the mist. |
| 14–19 s | Widen from the same bank. A slow inward move reveals the underside of the disc. The revolving ribs and stationary outer rim move at different rates against the rising head in the foreground. |
| 19–24 s | Cut back to cold light and pull away. The search lamp dies at 20.06 s. Hold the title over the lake as the helicopter recedes. |

## Light, surface and type

- Use the sampled night blues `#021627`, `#1F3A53`, `#3C5E7D` and `#82A1B9` from the waterline up to the lunar halo. Keep the tree line close to `#062024`. Break the sky with thin, wind-driven cloud banks.
- Save `#46120C`, `#CC8C48` and `#E5CF99` for the encounter. Let the light reach the hair, jacket and water before showing its source.
- The source frames contain no visible type. The time and title use restrained, widely spaced pale lettering. Keep the middle three shots clear. All lettering goes through `st.drawText` inside `st.safe`. Use `?nocap=1` for a clean picture.
- Keep the camera close enough to see cockpit reflections and the tail beacon. For portrait, back up the camera, open the vertical field of view and shorten the crossing. Give the witness and the disc separate heights in the frame.

## Implementation

[Demo](demo/index.html) · [Metadata](style.json) · 24 seconds at 30 fps · `docu_drone`

Serve the repository root so the import map resolves the local Three.js module. The demo uses a linear scene buffer with a depth texture. The second pass integrates the searchlight along the viewing ray up to the nearest surface. The lamp mount, shaft and water highlight share a position and direction. Keep these together when changing the flight path in `compose`.

Both aspect ratios use the same seeded geometry and timeline. For still checks, use `?capture=1&aspect=16:9` or `?capture=1&aspect=9:16` and call `window.seekTo(seconds)`. Suggested samples are 2.5, 7, 11, 13.6, 16.5 and 22 seconds.
