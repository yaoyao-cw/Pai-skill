# 32 · Cinema IDE Refactor & Flamegraph (`cinema-code-diff`)

## Visual DNA & Aesthetic Direction
Built for **developer tools, AI coding assistants, systems engineering blogs, compiler teams, and high-performance backend case studies**.
Instead of unreadable tiny screenshots of VS Code, this style elevates code refactoring into a kinetic cinema experience inspired by GitHub Dark Dimmed and Tokyo Night Pro.
Every frame pairs crisp syntax-highlighted code with tactile profiler telemetry: pulsing crimson hotspot overlays, physical `-` / `+` git-diff row collapses, live CPU flamegraph compression, memory drop meters, and an animated 148-test CI verification matrix.

## Color Palette & Material System
| Role | Hex | Visual Usage |
| :--- | :--- | :--- |
| **GitHub Dark Canvas** | `#0D1117` | Primary pro editor slate paired with `#161B22` window panes and `#30363D` hairlines |
| **Hotspot Crimson** | `#F85149` | `O(n²)` bottleneck heat pulse, `-` deleted diff rows, and `840ms` slow flamegraph plateau |
| **Benchmark Emerald** | `#3FB950` | `+` vectorized `Map` diff rows, `3.8ms` optimized trace, and `148/148` CI pass matrix |
| **Identifier Sky Blue** | `#58A6FF` | TypeScript types, method calls, diff laser scanline, and heap allocation bars |
| **Keyword Orchid** | `#D2A8FF` | Language keywords (`export`, `function`, `const`, `return`) and speedup callout accents |

## Typography, Audio & Transition Spec
- **Code & Diff Panes**: `ui-monospace` / `"SF Mono"` / `Menlo` `600–700` weight with generous `46px` line pitch and gutter line numbers.
- **Metrics & Headlines**: `Inter` `800–900` weight for dramatic `840ms -> 3.8ms` (`220x SPEEDUP`) counters.
- **Caption Preset**: `"terminal_cli"` timestamped CLI prompt bar along the bottom safe margin.
- **Cut Mode**: `"shutter"` (`#58A6FF` / `#0D1117`) slicing crisply between editor, diff, flamegraph, and CI suite acts.
- **Soundtrack & SFX**: `"editorial_pulse"` BGM synced with `sub_hit`, `type_tick`, `shutter`, `whoosh`, `pop`, `impact`, and `chime`.

## 4-Act Short-Film Choreography (20 Seconds)
1. **Act 0 · Nested `O(n²)` Hotspot Spotlight (`0.0s–5.0s`)**
   - Hero macOS IDE window (`reconcileOrders.ts — Profiler Attached`) reveals a nested loop scanning `orders × fills`.
   - Crimson profiler heat-bands pulse behind lines 14–18 alongside a live `840ms P99 LATENCY` spiking telemetry strip.
2. **Act 1 · Live Git-Diff Sweep (`5.0s–10.0s`)**
   - Unified git-diff animation: crimson `-` nested-loop rows compress and dim while emerald `+` vectorized `HashMap` (`new Map(...)` + `O(1)` lookup) rows slide smoothly into place behind a sweeping `#58A6FF` diff laser.
3. **Act 2 · Side-by-Side CPU Flamegraph & Memory Drop (`10.0s–15.0s`)**
   - Split telemetry view: CPU flamegraph stack collapses `nestedScan() 98.4%` into a razor-thin `hashLookup() 0.45%` sliver.
   - Kinetic latency counter plummets `840.0ms -> 3.8ms` (`220x SPEEDUP`) while heap memory drops `412 MB -> 18 MB`.
4. **Act 3 · CI Benchmark Suite Lockup (`15.0s–20.0s`)**
   - Full-frame verification card lights up a `148`-dot test matrix in sweeping emerald waves beneath a bold **`✓ 148/148 BENCHMARKS PASSED`** badge.

## Dual-Aspect Layout Rules (`16:9` & `9:16`)
- **Landscape (`16:9`, `1920×1080`)**: Wide cinema editor pane (`1560px` wide) in Acts 0–1; side-by-side Flamegraph + Speedup cards in Act 2.
- **Vertical Shorts (`9:16`, `1080×1920`)**: Stacked mobile-first layout — concise code tokens with `maxWidth` protection on top, live profiler/latency card stacked cleanly underneath, keeping `>= 90px` clearance above the `"terminal_cli"` bar (`y < 1580`).
- Syntax-highlighted multi-token lines register a single bounding anchor per row (`decorative: true` on trailing spans) while enforcing strict right-margin bounds.

## Anti-Patterns (Strictly Forbidden)
- **Never** cram 40 lines of microscopic `11px` code; keep code at `21px–25px` cinema legibility with maximum 7–8 focused lines.
- **Never** call legacy `stage.drawCaptions` or `stage.drawChapterRail`.
- **Never** use `Math.random()` or `Date.now()`; all latency jitter, flamegraph widths, and CI dot waves must be 100% deterministic functions of `t`.

## Production Adaptation Checklist
1. Extract only the 4–7 most decisive lines of the real before/after PR diff so every token stays legible on phone screens.
2. Tokenize each code line into `[text, hexColor]` pairs (`#D2A8FF` keywords, `#58A6FF` calls/types, `#3FB950` comments, `#E6EDF3` identifiers).
3. Plug your real P99 latency drop, throughput multiplier (`e.g. 220x`), and memory delta into Act 2's dual flamegraph + counter cards.
4. Set Act 3's test matrix count to match your actual CI benchmark suite total (`e.g. 148/148`).
5. Run `node core/render/readcheck.mjs cinema-code-diff --aspect both` to verify zero gutter or caption collisions.

