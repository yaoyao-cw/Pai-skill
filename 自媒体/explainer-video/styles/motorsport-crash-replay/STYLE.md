# Motorsport Crash Replay · 赛车事故三维复盘

[Turn 4 Apex: 4.8G Slipstream Replay](demo/index.html) follows red car 27 as it leaves the wake of blue car 08 and clips its right rear. This fictional incident uses an illustrative 4.8 G peak. The model estimates approach speed from the racing spline. The contact pulse, slide loads and wake are authored for the replay.

## Direction

- Use the motorsport thumbnail from [@3dcrash](https://www.youtube.com/@3dcrash) as the visual reference. Set lacquered scarlet and cobalt bodywork against granular grey asphalt. Cool daylight picks out the exposed suspension, yellow tyre bands and blue fence posts.
- Frame the action low enough to read the wheel overlap. Rise above the bank to separate the two paths. Keep the red and white kerb visible as a reference for the spin.
- Set heavy italic white capitals over a dark lower edge. Separate the smaller line from the headline with a thin white rule. Reserve pale blue for airflow and gold for the impact vector.
- In landscape the cars run across the frame with telemetry at lower right. In portrait the camera turns along the track and the instruments move above the action. Both layouts fit the car silhouettes before projecting the callouts.

## Shot timing

| Seconds | Camera and action |
| --- | --- |
| 0–3 | Open alongside both cars and show the contact in slow motion. |
| 3–7.5 | Cut back 3.35 seconds in race time. Follow the shrinking gap through the twin wake ribbons. |
| 7.5–11.5 | Crane over the chicane as 27 breaks right and takes the inside line. |
| 11.5–14 | Cut to a low front view, then rise as the final 0.20 seconds play out. |
| 14–18.2 | Hold the cars still. Orbit the touching sidewalls and project the approach and lateral impact arrows. |
| 18.2–24 | Follow 27 over the kerb. Cut to the gravel bed at 21.4 seconds to see the nose swing round. |

At 30 fps the 24-second demo has 720 frames. The music cue is `cyber_grid`. When adapting the scene, keep `raceTime(t)` shared by the vehicles, instruments and debris. Check that the left front of 27 and right rear of 08 still meet at race time zero after changing either racing line.
