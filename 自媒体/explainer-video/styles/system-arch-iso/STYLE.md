# Isometric Cloud Diagram · system-arch-iso

[ByteByteGo’s system design interview guide](https://www.youtube.com/watch?v=i7twT3x5yv8) is the visual reference. Start with a complete, readable map. Follow one request through a few enlarged details, then return to the same map so the viewer can spot which work disappeared. The demo follows two reads of the same user profile.

## Drawing the board

| Element | Treatment |
| --- | --- |
| Title | Black band (#050505), a 16 px mint rule (#71E1BE) and bold white sentence case. Use Arial or Helvetica Neue. Keep the headline fixed as the camera moves. |
| Diagram | White paper with dark, thin directional arrows. A dotted outline groups the API servers. Reserve clear space around each junction. |
| Client | Show the same profile silhouette on a desktop and a phone inside a mint panel. Reuse that silhouette when writing the record. |
| Compute | Stack three blue blades per server. Draw the vents, chip and status lights in the local coordinates of each face. Mint marks the selected server. |
| Storage | Give Redis a red three-layer stack and PostgreSQL a blue cylinder with elliptical caps. Use warm gold (#EED48B) borders for named technologies. |
| Traffic | Blue travels outward, red marks a miss, green carries the successful response. Show direction with arrowheads and state with words so color is optional. |

Keep the map in screen space. For the hardware, use the local Three.js orthographic camera and project the corners of each solid into Canvas. The front, side and lid use different gradients under an upper-left key. A narrow highlight follows the camera. Contact shadows stay on the board as the pieces separate. Keep service names horizontal and outside the projected volumes.

## Shot list · 24 seconds at 30 fps

| Time | Framing and action |
| --- | --- |
| 0–4 s | Full map. Trace the request from Client App through NGINX and API 2 to Redis. Preview the miss. |
| 4–9 s | Cut in to the load balancer. Follow `GET /users/42` down the middle branch. Dim the other two arrows as API 2 takes the request. |
| 9–14 s | Frame API 2 opposite both stores. Separate the cache layers on the miss. Activate the database path only after the miss returns. Lift the platters as the profile comes back. |
| 14–19 s | Push in on the cache write. Keep `user:42` readable while the profile icon travels into Redis. Close the stack and mark the record cached. |
| 19–24 s | Return to the full map. The second lookup hits Redis. Reverse the arrows through API 2 and NGINX to the client. Leave the database branch idle. |

Use `editorial_pulse` under the sequence. Align short clicks with departures, pings with arrivals and the last chime with delivery. The stage exposes narration copy, chapter times and sound cues. The demo works silently.

## Layout and adaptation

- **1920 × 1080** — Keep the 208 px title band above a left-to-right flow. Stack the API servers vertically and split the two stores across the upper and lower lanes. The detail shot gives each store a separate request and response arrow.
- **1080 × 1920** — Use the 363 px band with a deliberate two-line heading. Stack client and balancer above a horizontal row of servers. Place Redis and PostgreSQL side by side. During the miss, put each action between its outbound and return paths.
- Anchor the title to `st.safe`. Draw every word through `st.drawText` with a width limit. Fit the longest localized label before adjusting the camera. Keep the board free of unrelated metrics.
- Drive all motion from the time passed to `ExplainerStage`. Use arc length along curves and cumulative segment length along shared straight runs. A seek to a frame must reproduce the same packet, lighting and selection.
- When adapting the topology, check both the first and the return trip. Inspect the title band, the dotted boundary, arrowheads near labels and the instant each response changes direction. Check both aspects at the cuts and during motion.
