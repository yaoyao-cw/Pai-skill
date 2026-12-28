# 22 · Investigative Evidence Board

**Inside the $3.42 Billion Midnight Ledger Trail** follows a single transfer across a cork wall. A numbered mailbox leads to a photograph of Atlas headquarters. The same building appears in the newspaper at the end. The companies, records and story in this demo are fictional.

The [demo](demo/index.html) runs for 24 seconds at 30 fps. Its 720 frames share one Three.js set, with an additional seekable end pose at 24.0 seconds. The [catalog entry](style.json) belongs to station 04, Investigations, Scams & True Crime.

## Shot plan

| Time | Chapter | What to watch | Financial readout |
| --- | --- | --- | --- |
| 0–6 s | Offshore Shell | The yarn reaches the headquarters pin at 1.45 s. On the register, three red branches converge on Box 409. A pencil circles the address from 4.88 to 5.53 s. | Atlas reports $3,420,000,000 in cash. |
| 6–12 s | Phantom Audit | The camera leaves the register for the balance sheet. From 8.05 to 8.96 s a pencil circles the blank signature line. The lamp leads the camera toward the bank. | The full balance remains unverified. |
| 12–18 s | Midnight Wire | After the bank façade, the camera moves in on the wire slip. Both paper copies and the counter rise together from 12.55 to 14.70 s. The POSTED stamp lands at 15.20 s. | The wire reaches $3,420,000,000. |
| 18–24 s | Collapse | The bank copy leads to the morning edition. A red chart falls across the photograph from 19.08 to 21.20 s. The camera pulls back as the arrow lands. | The cash left in the account is $0. |

The `docu_drone` bed sits under shutter, paper, pencil, data tick, stamp and low impact cues. The stage exposes the narration, captions and sound event times to the film builder. The HTML preview needs no audio files or network services.

## Art direction

The oak desk meets the wall at the bottom of the frame. Use the thread spool, stacked folders and pen for scale. Keep the desk dark enough for the lower third to read. A moving tungsten key casts the shadows, while cooler fill separates the edges of the photographs from the cork.

| Swatch | Use |
| --- | --- |
| `#171213` | Obsidian shadows and ebonized oak |
| `#855736` | Cork under the key light |
| `#E7AC51` | Brass caps and desk trim |
| `#F32238` | Editorial rules and the redaction mark |
| `#FFF4DC` | Ivory headlines and numbers |

The lettering on the props belongs to the printed evidence. Keep the key finding readable in the lower third even when the camera passes a document at an angle. Reserve crimson for the trail, editorial marks, annotations and final zero.

## Set and optics

- `city()` draws converging façades, recessed panes and reflected sky. `instant()` mounts each exposure in an ivory border. `frontPage()` crops the tower photograph to the newspaper column before adding the halftone and fold.
- `mount()` separates each paper face from its cut edge and contact shadow. `tack()` converts a point on the rotated mount to a world-space anchor. `installPins()` instances the lathed brass heads and shafts after all anchors are in place.
- `thread()` bends each strand slightly between collars. `trace(t)` sets the indexed draw ranges of the yarn and its glow together. Keep the side anchors on the print margins so the line clears the evidence.
- `annotated()` starts from a clean master on every change in reveal progress. Both circles, the stamp and the chart unwind during a backward seek. `transferAt(t)` supplies the amount to the slip, bank copy and counter.
- `dolly()` sets the time, aim, framing and orientation at each camera position. `shot()` shares the velocity between adjacent moves to ease through each discovery. The wide camera frames by height and the portrait camera frames by width.
- `direct()` moves the light ahead of the lens. `expose()` renders color and depth into a local target, resolves focus in linear light, then applies ACES and the display transform before drawing the result on the stage. The dust uses seeded positions in the light cone.

## Framing and type

| Format | Camera | Lower third |
| --- | --- | --- |
| 1920 × 1080 | A 33° vertical field of view tracks the height of each exhibit. The final pullback holds the wire and newspaper together. | Headline and caption on the left, right-aligned figure on the right. Safe bounds run from (96, 72) to (1824, 988). |
| 1080 × 1920 | A 49° vertical field of view fits the width of the active print. The closing shot stays centered on the newspaper. | The figure and its label share a row below the caption. Safe bounds run from (72, 140) to (1008, 1700). |

`lowerThird()` draws all screen typography through `st.drawText()`. Use `?aspect=9:16&safe=1` for the portrait guide during preview. Add `nocap=1` to omit the narrative sentence when a separate subtitle track will supply it.

## Adapting the investigation

1. Change `acts` and `total` together. The report, wire slip and counter share the amount. Match any new entity names across `registry()`, `wire()`, the mounted photos and the newspaper.
2. Adjust `centers`, `leads` and `sides` to restage the paper. Check the four corners of each hero print during its closest approach. Preserve breathing room around the signature line and the wire timestamp.
3. Retune the spans in `dolly()` for each format independently. Keep `events` aligned with the thread arrivals and ink marks. If changing chapter lengths, update the caption intervals, camera handoffs, event times and catalog duration together.

For browser QA, run `node core/render/readcheck.mjs magnates-corkboard --aspect both` and `npm test` from the repository root. Check the register heading at 6.00 s and the audit margins at 9.27 s. Compare both copies with the counter at 15.00 s. Seek back from 15.40 s to 15.00 s to verify the stamp disappears while the value stays fixed. At 19.50 s the chart should already show a decline. At 22.80 s the wide shot should include the entire wire and newspaper together, while the portrait shot holds on the headline.
