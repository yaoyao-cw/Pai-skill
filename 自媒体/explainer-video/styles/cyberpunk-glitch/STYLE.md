# 40 · High-Voltage Cyber Yellow Glitch HUD (`cyberpunk-glitch`)

## Visual DNA & Aesthetic Intent
Engineered for **high-speed GPU/AI infrastructure launches, cybersecurity & breach-defense explainers, gaming/esports hardware benchmarks, and high-impact social trailers**, this style channels the razor-sharp industrial graphic punch of *Cyberpunk 2077* and *Edgerunners*.
Rejecting generic dark-navy boxes, this world floods full frames with unmistakable **Cyber Yellow (`#FCEE0A`)** and **Void Black (`#09090B`)** `45°` chamfered tactical plates, animated diagonal caution stripes, vertical industrial barcodes, `#00F0FF` neural-link matrices, and `#FF003C` chromatic RGB slice tears.

Core visual signatures:
- **Cyber Yellow (`#FCEE0A`) & Void Black (`#09090B`) Polarity**: Extreme figure-ground inversions between Act I (full-bleed Cyber Yellow warning frame) and Act II (Void Black + `#00F0FF` neural breach HUD).
- **Strict `45°` Chamfered Geometry**: Zero soft rounded corners—every panel, throughput gauge, and tactical emblem uses clipped `45°` bevels (`chamferPath`), hazard stripes, and barcode telemetry.
- **Deterministic Chromatic Tears**: Seeded `noise2D` horizontal RGB slice displacements in `#00F0FF` cyan and `#FF003C` crimson.

## Palette & Tactical Roles
| Token | Hex | Cybernetic HUD Role |
| :--- | :--- | :--- |
| **Cyber Yellow** | `#FCEE0A` | Full-frame Act I/IV warning substrate, overdrive throughput bar, and caption text. |
| **Void Black** | `#09090B` | Diagonal hazard stripes, chamfered armor plates, Act II HUD void, and brutalist bar. |
| **Neural Cyan** | `#00F0FF` | Hex breach matrix, synthetic data stream waveforms, and left RGB glitch slice. |
| **Crimson Glitch** | `#FF003C` | Threat alerts, target crosshairs, Swiss brutalist tab, and right RGB glitch slice. |
| **Core White** | `#FFFFFF` | Peak telemetry numerals, locked hex nodes, and high-voltage sparks. |

## 4-Act Film Choreography (20 Seconds)
1. **Act I · Full-Screen Cyber Yellow Industrial Warning (`0.0s–5.0s`)**
   - Full-bleed `#FCEE0A` Cyber Yellow frame with scrolling `45°` `#09090B` hazard stripes, scanning vertical barcode telemetry, and giant black chamfered typography (`"HIGH-VOLTAGE NEURAL ENGINE"`).
2. **Act II · Inverted Neural-Link Breach Matrix (`5.0s–10.0s`)**
   - Hard inversion to `#09090B` / `#00F0FF`: a `5×4` hexadecimal breach matrix locks daemon nodes (`BD -> E9 -> 55 -> FF`) alongside live neural waveforms and `"BREACH PROTOCOL: 99.8%"`.
3. **Act III · Threat-vs-Defense Throughput Shockwave (`10.0s–15.0s`)**
   - Split chamfered battle bays pit crimson legacy throttling (`14.2 MB/s`) against an explosive `#FCEE0A` / `#00F0FF` neural overdrive bar surging to `248.0 GB/s (17.5x)` with RGB slice bursts.
4. **Act IV · Chamfered Cybernetic Crest Lockup (`15.0s–20.0s`)**
   - `#FCEE0A` outer tactical armor locks onto an octagonal `#09090B` cybernetic badge featuring twin `#00F0FF` / `#FF003C` vector chevrons and `"MAXIMUM VOLTAGE. ZERO LATENCY."`

## Typography, Audio & Cinema Grammar
- **Typography**: Ultra-bold uppercase industrial grotesque (`Inter, "SF Pro Display", sans-serif`, weight `900`) paired with razor-sharp monospace telemetry (`ui-monospace, Menlo`).
- **Captions**: `drawStyledCaptions(stage, t, CAPTIONS, "swiss_brutal", { bg: "#09090B", accent: "#FF003C", color: "#FCEE0A" })`.
- **Transitions**: `drawCutTransition(stage, t, [5.0, 10.0, 15.0], "glitch")` — high-energy chromatic slice cuts.
- **Audio**: `"cyber_grid"` aggressive synth bass paired with `"glitch"`, `"sub_hit"`, `"impact"`, `"type_tick"`, `"riser"`, and `"ping"` SFX.

## Dual-Aspect Framing Rules (`16:9` & `9:16`)
- Keep all chamfered tactical plates and hazard ribbons inside `[safe.top, floorY]` (`floorY = H - 325` in `9:16`, `H - 155` in `16:9`) so `"swiss_brutal"` captions sit cleanly below.
- In Act II, place the `5×4` Hex Breach Matrix and `99.8%` Telemetry Panel side-by-side on `16:9` and stacked vertically on `9:16`; mark individual background hex cells `decorative: true`.

## Anti-Patterns (Strictly Forbidden)
- **Never** use soft rounded corners (`roundRect(..., 24)`) or pastel gradients—enforce hard `45°` chamfers and stark `#FCEE0A` / `#09090B` / `#00F0FF` / `#FF003C` contrast.
- **Never** call `stage.drawCaptions` or `stage.drawChapterRail`, and **never** use `Math.random()`.

## Verification Checklist
- Run `node core/render/readcheck.mjs cyberpunk-glitch --aspect both` and verify `passed: true` on both `16:9` and `9:16`.
- Confirm Act I and Act IV flood the full viewport with `#FCEE0A` Cyber Yellow framed by scrolling `45°` `#09090B` hazard stripes.
- Confirm Act II inverts cleanly to `#09090B` Void Black + `#00F0FF` Neural Cyan and locks `4/4` hexadecimal breach nodes.
- Confirm Act III throughput battle contrasts crimson `14.2 MB/s` throttling against Cyber Yellow `248.0 GB/s` (`17.5x`) overdrive.
- Confirm all tactical containers use `chamferPath` `45°` beveled corners rather than generic `roundRect` pills.
- Confirm `"swiss_brutal"` captions render `{ bg: "#09090B", accent: "#FF003C", color: "#FCEE0A" }` cleanly below `floorY`.
- Confirm RGB glitch slices use deterministic `noise2D` offsets with zero `Math.random()` calls.
