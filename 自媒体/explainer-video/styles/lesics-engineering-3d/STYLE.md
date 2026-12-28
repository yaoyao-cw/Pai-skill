# Lesics 3D Physics & Machine Working

**Lesics 高精密三维电机与物理拆解** · `lesics-engineering-3d` · 24 seconds · 30 fps

A motor’s outer shell turns around six stationary copper windings. Slide the two assemblies apart, show which coils carry current, then follow the shaft to a fan moving air.

## Visual references

The numbered in-video stills from [Brushless DC Motor, How it works?](https://www.youtube.com/watch?v=bCEiOnuODac) show a dark rotor bell against a light gray vignette, colored windings, cyan arrows and three aligned traces. The [DC Motor](https://www.youtube.com/watch?v=LAtPHANEfQo) stills use white space between assemblies and small cyan caption strips. These references guide the original geometry and shot design. The demo loads no images or remote resources.

## Materials and light

| Element | Color | Treatment |
| --- | --- | --- |
| Studio | `#FCFCFC`, `#F2F2F2`, `#E8E8E8`, `#9E9E9E` | Smooth elliptical falloff toward the corners. Use plain white for the exploded pair and fan. |
| Shell and magnets | `#35363A`, `#29292C` | Separate the dark shell lip from the inset magnet faces with thin steel rings. |
| Tooth and shaft | `#BFC1C3`, `#E1E2E3` | Rougher laminated pole shoes surround a polished, keyed shaft. Reflect the studio panels on the cylindrical surfaces. |
| Wire | `#CB733B`, `#B5602B` | Give each tooth two layers of eleven turns. Keep the darker inner layer visible at the bends. |
| Phase A, B, C | `#F4AC19`, `#00C848`, `#FFED16` | Use the same hue on a winding pair, its letter and the corresponding trace. |
| Direction | `#00F2FA`, `#FFCD20`, `#18E83A`, `#00BFE5` | Cyan shows current, gold shows magnetic field, green shows rotation, blue shows exhaust air. |

Set a broad warm key above the front left, cool bounce behind the right edge and a soft hemisphere fill. Use ACES filmic tone mapping, shadowed joints and a procedural reflection map with light panels and dark strips. Keep the background free of horizons, grid lines and surface grain. Material hex values are inputs to the lighting model.

## Five shots

| Time (s) | Frames at 30 fps | Direction |
| --- | --- | --- |
| 0–4.2 | 0–125 | Start inside the open bell. Orbit from 48° to 23° to reveal the stationary coils. Let the N and S marks travel with the magnets. |
| 4.2–8.8 | 126–263 | Cut to white. Slide the bell and stator in opposite directions along the shaft. Ease to a stop and hold the labeled parts apart. |
| 8.8–14.2 | 264–425 | Cut back to the assembled motor. Turn toward the motor face as the phase currents advance through a complete cycle. |
| 14.2–19.4 | 426–581 | Cross the shaft centerline. Restore copper, show field paths across adjacent poles, then add the green rotation arrows as the rotor speeds up. |
| 19.4–24 | 582–719 | Cut along the shaft to reveal the fan. Orbit from 66° to 49° so the swept blades and the departing air are visible together. |

The six-step model uses two conducting phases at a time. Each trace repeats the levels +1, +1, 0, −1, −1, 0, shifted two steps from the previous phase. The current arrows reverse on the opposite tooth. The rotating magnets and fan share one angular position. The arcs illustrate field direction and the air arrows indicate flow. Their spacing and length are schematic.

## Framing and type

- In **1920 × 1080**, place the motor left of its leaders or traces. Show the separated bell on the left and stator on the right. Preserve the safe area from (96, 72) to (1824, 988).
- In **1080 × 1920**, rotate the camera around its optical axis for the separation and fan shots. The shaft runs vertically. Stack the traces below the motor and keep labels between (72, 140) and (1008, 1700).
- Size the camera from the projected rims, shaft and fan envelope. Individual blades and fasteners must never drive the zoom.
- Use Arial or Helvetica. Set descriptive labels at 41–52 px in regular weight, component names in white bold capitals on short cyan strips and pole marks in outlined cyan. Register every label with `st.drawText`.
- Keep cuts direct. Derive the slide, phase cursor, rotor angle and air motion from stage time. Use `editorial_pulse` with light ticks at the switching instants.

## Host review

Check the leaders at 2.8 s, the gap between the two parts at 7.2 s, the traces at 10.2 and 12.6 s, the field arrows at 16.1 s and the fan at 21.9 s. In both aspect ratios, verify that the pole letters stay on the dark rim, individual turns remain distinct and metallic highlights retain detail. Run the repository dual-aspect readcheck on the browser-enabled host.
