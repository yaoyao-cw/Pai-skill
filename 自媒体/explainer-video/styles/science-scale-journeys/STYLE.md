# Science Time 3D Tech & Cosmic Scale

前沿科学飞跃与星际尺度三维演进 · [Beyond the Cloud Tops](demo/index.html) / 云海之上

A polished research aircraft catches the sun above a cloud bank. A change of scale turns that glint into a solar prominence, then into the luminous center of a galaxy. A small Earth gives the audience a familiar measure before the camera leaves the Sun.

The visual reference is [Science Time](https://www.youtube.com/@ScienceTime24), including the [benchmark video](https://www.youtube.com/watch?v=YiHrDjFKM5s) listed in the metadata. The demo uses original geometry and procedural textures. The aviation sequence is fictional.

## Shot score

| Seconds | Camera and action | Lighting cue |
| --- | --- | --- |
| 0–4.4 | Track the aircraft from the forward quarter toward broadside. Let the near wing sweep across the cloud tops. | Cool sky on the upper skin, warm ground reflection under the cabin. |
| 4.4–8.8 | Cut to the opposite side. Orbit toward the nose as a narrow cyan section passes over the airframe. | Backlight the propellers and carry the wing glint into a warm wipe. |
| 8.8–14 | Pull back from rising loops of plasma. Bring in Earth and its label together. | Black sky, deep red limb and yellow-white filament cores. |
| 14–19.4 | Pull through the tilted stellar disk until both enclosing shells come into view. | A white core scatters light into violet dust and cyan knots. |
| 19.4–24 | Cut to a dim blue horizon and ease the camera to a near hold. | Leave the center dark for the final comparison. |

Use the `docu_drone` bed. The chapter and Foley times live in the stage constructor. Keep the first cut sharp and save the two light wipes for changes of scale.

## Color and type

- Pair cloud grey `#525E69` with high haze `#CFD4C4` and sunlit silver `#F9F6E8`. Reflect the horizon along the curved fuselage. Keep the moving schematic attached to its surface.
- Build the solar limb from `#B1110C` and `#E87F36` against black. Retain dark gaps between strands even at peak brightness.
- Carry `#483C6C` and `#3D84B2` into the wide field. Reduce the last shell to a faint `#112732` rim.
- Use a light, tracked sans serif beside Earth and a heavy condensed white face for the closing line. Keep both on the image, free of backing panels or persistent titles. All text goes through `st.drawText`.

## Camera and scale controls

- The local Three.js camera projects the aircraft meshes. The demo shades their visible surfaces into a software depth buffer. Station coordinates drive the seams and scan, and the projected rotor axes drive the shutter arcs.
- Change `span`, `az` and `el` together when replacing the aircraft. Portrait uses a higher viewpoint and rolls the camera so the wings run diagonally through the tall frame.
- The Sun and the Earth share a zoom factor and a radius ratio of approximately 109 to 1. The Earth marker compares sizes only. Its placement does not represent orbital distance. The later shells are conceptual illustrations.
- In portrait, place Earth above the plasma and split the conclusion before the comparison sign. In landscape, place Earth to the upper right and keep the conclusion on one line. Fit type to `st.safe` in either orientation.
- Keep the seeds and camera functions independent of playback history. Test a backward seek through each cut as well as normal playback. The demo runs for 720 frames at 30 fps in either 1920×1080 or 1080×1920.
