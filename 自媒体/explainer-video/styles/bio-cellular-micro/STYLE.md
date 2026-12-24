# Clinical Anatomy & Cellular Cutaways

**Inside the Pancreas** runs for 24 seconds at 30 fps. The camera starts outside the digestive organs, enters a cluster of secretory cells, then follows pancreatic fluid into the duodenum. The six shots share a warm key light, wet tissue highlights and a consistent orientation of the pancreatic head on screen left.

## Visual reference

The supplied [Nucleus Medical Media thumbnail](https://www.youtube.com/watch?v=axx0z5LY6OY) establishes the opening composition. A large russet liver fills the upper left. The pink stomach crosses above a pale, finely lobulated pancreas. The duodenum curves around the pancreatic head. Red and blue vessels recede toward the spleen on the right. Keep open spaces between the organs so the light blue background can separate their silhouettes. Fill the native frame without the thumbnail's black padding.

The reference has no lettering. Hold the first 1.45 seconds clear, then name one structure at a time in white bold sans serif with a fine leader. [Quick Biochemistry Basics](https://www.youtube.com/watch?v=QFtZFbug1SA) provides a secondary reference for isolating the microscopic subject. Keep the tissue colors and use gold to track the secretion across the change in scale.

| Color | Use |
| --- | --- |
| `#CDE7FA` | Cool background with a soft white center and blue falloff |
| `#9F4225` | Liver with a darker underside and a recessed fissure |
| `#F2ACA3` | Stomach and duodenum with narrow white reflections |
| `#EBC184` | Irregular pancreatic lobules with shaded seams |
| `#922E48` | Spleen, fine arterial branches and warm tissue shadows |
| `#414990` | Deep vessels behind the gland |

## Shot plan

| Time in seconds | Camera and action | Label |
| --- | --- | --- |
| 0–4.5 | Establish the abdomen. Push toward the pancreatic head as the stomach begins to pivot up around the pylorus. | Pancreas |
| 4.5–8.5 | Cut to an oblique view. Track toward the body of the gland until the seams between lobules dominate the image. | Lobules |
| 8.5–13.5 | Cut to an acinus in section. Arc around the central opening. Violet nuclei sit near the broad cell bases, with gold granules near the narrow tips. | Acinar cells, then Lumen |
| 13.5–18.5 | Return to the same organ with the surface opened. Move left along the branching duct as small tracers converge. | Pancreatic duct |
| 18.5–21.5 | Follow the bend toward the mucosal folds. Keep the outlet and the receiving intestine in view together. | Duodenum |
| 21.5–24 | Cut back to the intact gland and pull out as the stomach settles. End on a clean view. | Pancreas |

The cut surfaces, tracer sizes and movement are schematic. The tracers indicate flow direction. The cellular view enlarges the lumen for visibility. The anatomy follows the [NCBI overview of the pancreas](https://www.ncbi.nlm.nih.gov/sites/books/NBK532912/?report=printable) and the [description of acinar cell polarity](https://pmc.ncbi.nlm.nih.gov/articles/PMC7149520/).

## Building and adapting the scene

- Use the local Three.js import map. Render the transparent WebGL layer into the stage canvas before drawing leaders. This keeps the entire frame available to canvas capture.
- Define organ profiles in the 480 × 270 reference field. The visible vertical range runs from 45 to 315. Positive depth points toward the camera. Sweep elliptical rings along a spline and sample their surface again for small branching vessels.
- Use directional shadows, a cool back light and a warm lower bounce. Keep reflections broad on the liver and tighter on smooth intestinal tissue. Reserve fine relief for the pancreas. Check highlights on moving surfaces as the camera crosses the key.
- Derive motion from stage time. Generate the pore texture, lobule relief and granule placement once from fixed seeds. Recompute the camera, organ transforms and tracer positions at each seek.
- In landscape, move the leader origin between lower corners. In portrait, use the upper safe area, a narrower field and a diagonal view down the gland. Project the leader endpoint from the moving model. Register every label with `st.drawText` and cap its width against `st.safe`.
- Use `editorial_pulse` beneath the narration. Keep transition cues short and reserve the closing chime for the return to the full organ view.

## Host review

Inspect the opening at 0 s, the lobule relief at 6.3 s, the acinus at 9.6 s, the duct at 16 s, the outlet at 20 s and the returning wide shot at 22.9 s. In both orientations check for isolated vessel ends, broken leader lines, highlights that erase tissue detail and text outside the safe area.
