# 3D Vehicle Trajectory & Impact Physics

三维车辆动力学与碰撞仿真演练 · 06-science-3d

A yellow coupe clips the tunnel wall. Its front corner folds, the nose swings back across the lane, and loose cones continue down the road. Two replays show how the direction of the blow differs from the direction of travel.

## Look and framing

Use the in-video chase photography from [Need1228](https://www.youtube.com/@need1228) as the reference for the low lens, glossy paint and changing visibility. The cars and road in **Glancing Blow** are original procedural Three.js models. Keep the picture full bleed. The black bands in the reference sheet belong to its framing.

| Element | Colour reference | Treatment |
| --- | --- | --- |
| Coupe | `#D8E233` | Sulfur yellow, clear coat, dark glass, split lamps, polished wheel faces |
| Open road | `#A8D3EA` · `#C4BDB7` | Blue sky, warm concrete, wire fence, grain in the paving and hard shadows |
| Tunnel | `#24272B` · `#5A181F` | Charcoal asphalt, fluorescent ceiling strips and red pools around the brake lamps |
| Contact | `#FBF3B7` · `#A0E9CF` | Hot spark cores against a cool mint force arrow |

Keep the capture free of titles, telemetry and subtitles, as in the supplied stills. The direction signs use arrow symbols. If adding a label in a derivative, use a single short sans-serif line registered through `st.drawText` inside `st.safe`.

## Shot list · 24 seconds at 30 fps

| Time (s) | Lens position and action |
| --- | --- |
| 0–4.4 | Track beside the front wheel on a bank of chevrons. Swing ahead as the bend opens. |
| 4.4–8.4 | Cut to a low head-on view. The nearest patrol car pulls alongside, with another between the two in depth. |
| 8.4–12.4 | Follow the spoiler into the tunnel. Lift off the throttle, strike the barrier at 11.1 s and slow the outgoing motion. |
| 12.4–18.4 | Look down from below the tunnel lights. Twin gold ribbons trace the path. At 14.4 s the mint arrow grows away from the contact point. |
| 18.4–24 | Replay the strike at 19.6 s from road level. Follow the damaged corner as the car turns away and the patrol lamps reappear. |

## Motion and reuse

- In `demo/index.html`, `simulationTime(t)` maps each edit to seconds from contact. All three contact frames share `u = 0`. The models travel along positive Z with Y up.
- `path(u)` supplies lateral displacement, forward motion and yaw. Change the path and the contact point together. The ribbon mesh samples the same function. The arrow shows the direction of the wall reaction. Its length has no force scale.
- The deflection, suspension and panel damage are art-directed approximations. Debris uses seeded launch conditions and ballistic arcs. This demo is illustrative and supplies no measured crash data.
- `direct()` changes lens distance, field of view and aim for portrait. It uses the optical centre of the stage safe area. Keep the replay camera below the ceiling and check the outgoing rear corner after changing the path.
- Preview through the repository server at `/styles/crash-physics-3d/demo/index.html?capture=1&aspect=16:9` or `?capture=1&aspect=9:16`. Use `window.seekTo(seconds)` for frame inspection. Three.js comes from the local import map. No model, texture or font downloads are required.

Suggested host stills at 30 fps are frames **30, 201, 332, 360, 450 and 612**. They cover the bend, pursuit, brake lights, separation, contact vector and low replay.
