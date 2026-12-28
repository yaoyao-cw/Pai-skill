# Dopamine Reward Pathway

多巴胺奖赏通路 · 24 seconds · 30 fps · `editorial_pulse`

The opening follows the supplied thumbnail for Alila Medical Media’s [Neuroscience Basics: Dopamine Reward Pathway, Animation.](https://www.youtube.com/watch?v=6J73tzP2zFg). Use a black field, a translucent cobalt nerve terminal and a bright blue receiving membrane. Yellow dots identify dopamine. Green proteins on the sending cell mark the return route. Keep the white title in two lines, with **DOPAMINE** above **Reward Pathway**. The smaller labels follow the anatomy with thin white leaders.

The close-ups take one step at a time, drawing on the concise diagrams in [2-Minute Neuroscience: Dopamine](https://www.youtube.com/watch?v=Wa8_nLwQIpg). The channel records and their observation dates live in `style.json`.

## Shot list

| Seconds | Camera and action | Reading cue |
| --- | --- | --- |
| 0–4 | A shallow orbit reveals the axon terminal, vesicles, mitochondria and two facing membranes. | Match the yellow key to the particles in the gap. Find the green transporter. |
| 4–8 | Push in on one vesicle, then follow the released molecules down toward the receiving cell. | The leader moves from the vesicle to the opening as the label changes to **Fusion pore**. |
| 8–12 | Cut low across the blue membrane. A closer view separates the rows of receptors. | A molecule settles into a pocket and the protein brightens. |
| 12–16 | Reverse the viewing angle toward the underside of the sending cell. | Follow the yellow molecules back through the green transporters. |
| 16–20 | Pull back to the whole synapse. Draw a peach reward response along a time axis. | The trace spikes, dips below the dashed baseline and recovers. |
| 20–24 | Keep the chart fixed while the camera moves around the synapse. | A second, mint trace rises more gradually and stays elevated longer. |

## Direction and timing

- Keep the anatomy schematic. The sequence shows vesicle fusion, receptor binding and transporter-mediated reuptake. See [NIDA’s neurotransmission illustration](https://nida.nih.gov/sites/default/files/1922-the-neurobiology-of-drug-addiction.pdf#page=9) and the [NCBI Bookshelf overview of dopamine](https://www.ncbi.nlm.nih.gov/books/NBK535451/).
- Preserve **Illustrative model** on both chart shots. The shapes in `reward` and `effort` are hypothetical. They carry no measured dopamine levels, clinical thresholds or real-time units. Keep both traces on the same axes.
- Use `cameraCut` for framing. The Three.js perspective camera projects the terminal profile, filaments, attachment sites and particle paths. Canvas draws translucent layers and shades the proteins in depth order. Geometry is generated once from a fixed seed. Motion comes from the requested stage time.
- In 1920 × 1080, reserve the left side for the headline during the close-ups. In 1080 × 1920, place the headline above the target and the comparison graph below the synapse. Keep the caption area clear in both formats.
- Each four-second entry in `shots` supplies one narration cue. Its two phrases form the portrait lines. Use `?nocap=1` to suppress the caption overlay while retaining diagram labels. Check the release callout around 6.02 seconds when changing camera or font settings.

## Color roles

| Element | Color |
| --- | --- |
| Field and type | `#000000` and `#FFFFFF` |
| Nerve terminal and receiving membrane | `#081478` and `#244BFF` |
| Dopamine and transporter | `#FFF576` and `#48C474` |
| Reward and effort | `#FFA36D` and `#81E6CA` |
