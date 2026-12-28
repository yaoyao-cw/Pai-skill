# 33 · Falling toward a black hole

The reference is the helmet view in [ScienceClic English’s black hole thumbnail](https://www.youtube.com/watch?v=4rTv9wvvat8). The boots give the viewer a body and a sense of scale. The brightest light cuts diagonally across the upper right. A white rim separates a deep violet shadow from the disk. Keep the red recording lamp and white **REC** as the only type in the helmet shots.

The demo is a 24-second, 30 fps sequence. The [manifest](style.json) keeps the supplied channel and Astrum Extra comparison records with their observation dates. The [demo](demo/index.html) builds the entire image from geometry and shader code.

## Shot list

| Seconds | Camera and subject | What to watch |
| --- | --- | --- |
| 0–5 | Feet first, looking past a floating left glove. The lens rolls toward level as the shadow expands. | Let the fingers drift independently of the boots. Keep the light on the left sleeve orange and the boot tips cool. |
| 5–11 | Cut wide and rise above the plane of the disk. | Mark the near side first. Bring in the far side as the arch clears the shadow. Both labels follow the same disk radius. |
| 11–16 | Cut to a steeper view and move across the disk. | The receding gas is amber on the left. The approaching gas is brighter and bluer on the right. |
| 16–19 | Cut below the plane. The foreground band moves above the center. | Place “The shadow” in the dark opening and leave the bright rim clear. |
| 19–24 | Return to the suit, then bank and accelerate toward the shadow. | Hold the recording lamp steady as the horizon of the camera tilts. Let the bright disk leave the frame. |

The score is `editorial_pulse`. The cue list in `stage.meta.events` gives the exterior reveal and the return to the suit a low impact. Use the narration field for a voice track. The visible words are feature labels.

## How the image is made

- **Light paths.** In units of the Schwarzschild radius, the fragment shader integrates the null orbit equation `u'' = 1.5u² − u` with `u = Rs/r`. The independent variable is angle in the ray’s orbital plane. RK4 advances by 0.126 radians and records up to three equatorial crossings. Escaping rays sample the sky in their outgoing direction, which bends the star field around the shadow.
- **One luminous disk.** The gas begins at 3 Rs. Layered turbulence follows a radius-dependent orbital speed. The line-of-sight velocity controls a cubed Doppler factor and an exaggerated color shift. The shadow boundary is projected from the critical impact parameter. A narrow optical glow accents it. The boundary should never be labeled as the physical event horizon.
- **Point of view.** The camera path and field of view are directed for the shot. The shader samples static local viewing directions at each radius. This is a visualization of lensing with an illustrative descent, without a free-fall aberration model or calibrated spectral radiometry.
- **Suit.** Profiled cylinders carry actual folds, seams, cuffs and joint rings. Each leg has separately posed thigh, shin and boot meshes. The glove has five rotating digits. Keep enough contrast to read the pocket flaps and the band around the wrist.
- **Exposure.** Use violet-black `#090519` in the shadow, ember `#FF5321` and amber `#FFBF52` on the left, cobalt `#3865FC` through cyan `#8EEBFF` into white on the right. Composite the foreground before sampling the mip chain for light scatter. The hotter visor exposure belongs to the two first-person shots.

## Framing and checks

The short edge sets the optical scale. Landscape places the initial shadow right of center. Portrait lifts the disk above the viewer, pulls the wrist inward, and extends the suit toward the bottom. Both layouts use the full canvas without baked-in letterboxing.

Use bold Arial or Helvetica in white. Keep all type on the stage canvas, after the lens pass. A 78 px recording mark sits inside the upper-left safe corner. Exterior labels use 50 px in landscape and 61 px in portrait. The two leaders occupy opposite corners. Their tips follow rays solved back to 3.65 Rs.

For a capture pass, inspect 1, 8 and 13 seconds in each aspect. Check the glove against the recording lamp, the upper arch against its leader, and the blue limb against its label. Also scrub across 16 and 19 seconds to check the camera cuts. Repeating a seek must reproduce the same pose, star field, film grain and labels. Use the host’s dual-aspect readcheck for final browser text metrics.
