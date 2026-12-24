# 55 · Flight Radar & Black-Box Timeline

航班雷达与黑匣子复盘 · **After the last return** · 24 seconds · 30 fps

Flight 721 vanishes from the scope during a descending turn. The flight data recorder (FDR) shows the jet leveling off, and the cockpit voice recorder (CVR) supplies the crew’s call. The flight, radio dialogue, waveform, map and measurements are fictional.

## Camera and timing

| Film time | Shot | What changes |
| --- | --- | --- |
| 0–4.5 s | Opening radio call | A low tracking camera rolls with the four-engine jet. The stepped quote fills the blue sky opposite the nose. |
| 4.5–8 s | ATC replay | The camera pushes into the coastal chart. The sweep passes N721 as the jet turns northeast. |
| 8–10 s | Last return | At T−36 s the aircraft symbol becomes a red cross. The fix stays at 13,920 ft and 278 kt while the replay clock advances. |
| 10–14 s | Cockpit call | Cut above the wing. A rolling CVR trace and live FDR altitude follow the same clock as the horizon levels. |
| 14–20 s | Recorder close-up | Orbit the orange housing. A single cursor follows altitude, indicated airspeed and cockpit audio past the dashed loss marker. Altitude settles at 12,000 ft. |
| 20–24 s | Reverse angle | The jet crosses the cloud deck in the opposite screen direction. The closing title gives the length of the surviving record. |

## Visual reference

The [Mini Air Crash Investigation thumbnail](https://i.ytimg.com/vi/1DSkPJoYVfc/maxresdefault.jpg) sets the opening composition. Keep the warm white fuselage in hard sunlight, the underside cool and the cloud horizon diagonal. Use heavy white type on vermilion with rounded shoulders where the quote narrows. Reserve a separate block for the flight number. The [News Direct example](https://www.youtube.com/watch?v=YWEFf-QRGIY) is a secondary reference for the cut to a physical reconstruction. Channel counts in the metadata come from the supplied December 12, 2026 snapshot.

The jet uses lofted sections, painted window and wing textures, recessed intakes and shadowed pylons. A seeded cloud field moves at different rates with depth. The camera fits each model’s projected outline to its shot. In portrait, the jet sits between the quote and flight number, the ATC readout sits below the sweep, and the plots move below the recorder.

## Reusing the timeline

- Edit `TRACK` in ascending order. Each row contains recorder seconds, normalized east and north positions, altitude in feet and indicated airspeed in knots. The excerpt ends at zero.
- `LOSS` and `END` are film seconds. `LAST` is the recorder time of the frozen fix. The replay runs at 6× until contact drops, then 3× through the end of the excerpt. Keep the chart window, value ranges, call envelopes in `voice()` and the closing title consistent with new samples.
- The simulated waveform illustrates the call. Narration cues, timed Foley and the `docu_drone` bed are stage metadata for the audio pipeline. The demo loads only local Three.js and runtime modules.
- For a six-still review, sample 2 s, 8.5 s and 17 s in each aspect. Check the wingtip against the quote, the stationary fix against the moving clock, and the shared cursor against both traces.

[Landscape demo](demo/index.html?aspect=16%3A9) · [Portrait demo](demo/index.html?aspect=9%3A16) · [Style metadata](style.json)
