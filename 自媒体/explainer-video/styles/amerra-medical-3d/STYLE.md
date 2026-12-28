# Amerra Clinical 3D Tissue Cutaway
## Amerra 医疗三维器官与药理剖视

**Inside the Nose • A Droplet’s Journey** follows a spray from a glass vial into a curved passage, then drops to the scale of the lining. The camera changes scale four times. A single droplet landing on the surface connects the dark interior to the bright section.

**《一滴鼻喷雾的旅程》** 先在侧面剖视中交代鼻腔与咽部的位置，再切到喷瓶、鼻孔和内窥镜视角。最后让雾滴落在黏膜表面，镜头下移，露出组织内的血流。

### Reading the reference

The six supplied in-video frames from [Amerra Medical](https://www.youtube.com/@Amerra) establish the visual treatment. The [benchmark film](https://www.youtube.com/watch?v=EyJGwsW6VxU) supplies the high-key cut face, warm surface and cool reflections on metal. The lower row supplies the profile, facial close-up and endoscopic lighting. This original sequence uses the nasal subject throughout. Shot lengths are editorial choices inferred from stills.

The model is an illustration. Droplets and cells are enlarged for visibility. Keep the spray on the surface and the red cells in the vessel. The two motions should remain visually distinct.

### Shot plan · 24 seconds at 30 fps

| Frames inclusive | Seconds | Camera and action |
| --- | --- | --- |
| 0–161 | 0–5.4 | Start at three-quarter profile. Turn toward the sagittal plane as the eye follows the illuminated flow behind the palate. Retain the outer nose and lip contour. |
| 162–287 | 5.4–9.6 | Cut to an upright vial. Orbit the crimp and tilt up the actuator. The stem travels down and a short cone of fine spray clears the nozzle. |
| 288–419 | 9.6–14 | Match the nozzle to the facial close-up. Begin near frontal, bring the bottle up, then hold the contact point for the cut. |
| 420–557 | 14–18.6 | Move the camera and lamp down the curved passage together. The near wall catches light on the left. The folds on the right recede into burgundy. |
| 558–719 | 18.6–24 | Cut across the wet surface. Follow the landing droplet down to a row of cilia, pale connective tissue and tumbling cells in a red vessel. |

### Materials and light

| Surface | Swatches sampled from the reference | How to use them |
| --- | --- | --- |
| Profile background | `#E4FFF6` · `#AADED1` · `#60AA9C` · `#204C3D` | Position a broad white-mint hotspot above and left of the face. Roll into deep green on the far side. |
| Section | `#FDD0C5` · `#FBD4DA` · `#FBEF56` · `#A7364F` | Keep a warm rim around the cut surface, irregular gold lobules, thin pale fibres and a continuous dark lumen. |
| Product | `#745F5E` · `#938F8C` · `#BBDFE6` | Use fine parquet grain and soft contact shadows. Let the crimp reflect broad white lights, a cyan card and brown floor bounce. |
| Endoscope | `#FCB3AA` · `#71363A` · `#502628` · `#0B0F12` | Use wet highlights near the lens, a local pink light, distance fog and a soft elliptical falloff. |

The swatches describe finished frames. Shaded material inputs compensate for lighting. Reserve white specular edges for airways, glass and droplets. Leave large areas of the face matte. The reference montage’s black gutters and channel watermark stay outside the composition.

### Framing and implementation

- In landscape, place the anterior profile toward the left third and leave enough room for the ear. In portrait, pull back to retain the crown and neck. Tighten the later frontal view around the nozzle. Open the vertical field of view for the endoscope.
- Use one small white Arial or Helvetica label in the lower-left safe area. Maintain contrast with a soft shadow. Set `?nocap=1` for a clean plate.
- The local Three.js import map and `ExplainerStage` live in [demo/index.html](demo/index.html). The stage supplies the frame time, dimensions and safe area. Each shot sets its camera and object poses directly from time. Seeded texture and mesh generation runs once.
- Adjust `headRows` and `facePoint` together when changing the profile. Recheck the roof, floor, flow spline and nozzle contact. In the final section, use `ridge` to keep the cilia, surface film and droplet landing positions aligned.
- The sound bed is `minimal_pad`. A subdued pump transient and a soft transition into the lumen mark the two scale changes.

### Host stills for Pass 2

Check **3.4 s** for a readable airway, **6.0 s** for glass and contact shadow, **7.9 s** for the plume, **12.9 s** for nozzle alignment, **16.3 s** for wet highlights and **21.4 s** for separation of the surface film and vessel. In vertical framing, also check that the bottle enters from below and the lower-left label clears the droplet path.
