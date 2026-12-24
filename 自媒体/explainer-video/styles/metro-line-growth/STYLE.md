# 109 · Metro Line Growth / 地铁线路年代生长图

**1900 to 2026: How One Rail Grid Rewired a Megacity** follows the fictional Bay City Metro. The coastline, opening dates and distances illustrate a possible network history. The geographic map and typography take their cues from [@MetroLiner](https://www.youtube.com/@MetroLiner).

## The map

Keep the camera overhead. Give each district its own street bearing and block size. White avenues, pale grey courtyards, muted parkland and blue water make the saturated routes easy to follow. The piers, bridges and twin runways help viewers recognise the same places as the map gets smaller.

Use small white stops edged in the line colour. A second service turns the stop into a larger black ring and sends two pulses across the junction. Reserve the heaviest black type for the year. Set the city name, calendar scale and running totals directly over the bay.

## The 24-second shot

| Time | What changes |
| --- | --- |
| 0–4.6 s | Start on 12 working stations. The blue line crosses the red line at Central. |
| 4.6–9 s | Follow the red tunnel to Eastport as the gold loop closes on the west bank. |
| 9–13.6 s | Violet connects the east bank. The last station label fades as the map widens. |
| 13.6–18 s | Pink crosses the inner loop and orange heads towards the airport. |
| 18–24 s | The outer branches finish at 22.6 s. Hold 2026 on 10 lines, 298 stations and 367.7 km. |

## Adapting the demo

- Edit `SECTIONS` in the HTML. Each row gives a line colour, start and end in seconds, then the control points. Repeat a coordinate to create a shared stop. Multiple sections of one colour can grow in opposite directions.
- Three.js splines supply the measured path for both the moving tip and the distance total. `KM_PER_UNIT` sets the survey scale. A transfer counts once in the station total.
- Landscape places the year at lower left. Portrait turns the survey clockwise and places the year at upper left. Station names have independent screen offsets for each view.
- Use the `editorial_pulse` bed at 30 fps. Keep the opening clicks sparse and let the final chime mark the completed network.
