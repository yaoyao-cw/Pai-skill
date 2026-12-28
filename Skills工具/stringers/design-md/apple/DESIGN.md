# Design System Inspiration of Apple — "iOS 26 Liquid Glass"

> **Provenance (2026-12-05).** This card replaces the web-derived `brands/apple/` ("Hardware Gallery", sampled from apple.com) for anything that is an **iOS app**. It is written against Apple's iOS 26 Human Interface Guidelines (Materials → Liquid Glass, Layout, Color, Typography, Tab bars, Toolbars) and the WWDC25 sessions *Meet Liquid Glass* / *Get to know the new design system* / *Build a SwiftUI app with the new design*. Every SwiftUI API named here was compile-verified with Xcode 26.4.1 against the iOS 26.4 simulator SDK: `GlassEffectContainer`, `.glassEffect(_:in:)`, `Glass.regular / .clear / .tint(_:) / .interactive()`, `.glassEffectID(_:in:)`, `.buttonStyle(.glass / .glassProminent)`, `.safeAreaBar(edge:)`, `.scrollEdgeEffectStyle(_:for:)`, `Tab(_:systemImage:value:)`, `ConcentricRectangle`, `MeshGradient`. Hex values are *design tokens chosen for this card*, not measurements of an Apple product — Apple ships system colors, and Liquid Glass itself has no fixed hex: it samples what is behind it.
>
> Why a new card: the previous Apple card was faithful to **apple.com marketing pages** (`#F5F5F7` wall, one `#0071E3` web-blue capsule). Rendered into a data app it read as an old store page: flat, white, and the web blue looked cheap inside charts and full-width buttons. iOS 26 Apple apps do not look like that any more.

---

## 1. Visual Theme & Atmosphere

iOS 26 is built from **two layers that never mix**:

1. **The content layer** — the user's stuff. Lists, cards, photos, charts, text. It is opaque, calm, legible, and it scrolls. It sits on an *air* background: a pale, slightly luminous field that is never dead white.
2. **The floating glass layer** — the controls. Navigation, the top-right circle buttons, segmented capsules, the floating primary action, the search/composer field and the tab bar. These are **Liquid Glass**: a lens-like material that bends (refracts) and reflects whatever content passes beneath it, catches a thin specular highlight along its rim, and reacts to touch by brightening and flexing like a droplet.

The emotional temperature is **quiet, precise, optical**. Think machined titanium under morning light, a glass paperweight over a printed page. The interface feels expensive because it is restrained: almost monochrome ink on air, one cool green that only ever means "it went up", and glass that you notice only because the content under it shimmers as it slides past.

**The single most important rule: glass floats over content; content never becomes glass.** Cards are not glass. List rows are not glass. Glass is reserved for the thin functional layer, so that every glass element has *something real to refract*. A glass button on a blank white wall is a grey blob; the same button over a scrolling row of app icons is jewellery.

**Spatial density.** Content is denser than marketing pages (it is an app), but the chrome is minimal: the top bar is a title plus two or three circles, the bottom is a floating capsule. Roughly **60–70 % of the screen is content**, 15–25 % is air between plinths, and glass covers ≤ 15 % — always at the edges (top strip, bottom strip, a corner).

**Signature moves to carry into any app:**
- Content **runs edge-to-edge underneath** the top bar and tab bar. Nothing stops above the tab bar; the list keeps going and you see it pass through the glass.
- Top-right actions are **44 pt glass circles**, grouped in one `GlassEffectContainer` so they read as droplets from the same pool.
- The tab bar is a **floating glass capsule** inset from the screen edges, with a soft lens-shaped selection pill — not a full-width bar.
- The primary action is a **dark ink glass capsule** (`.glass` tinted `#111114`) floating above content — never a full-width saturated rectangle.
- Geometry is **concentric**: the device's rounded corners → floating bar capsule → content card (26 pt) → inner tile (concentric radius) → icon. Every nested radius equals the outer radius minus the inset.
- Numbers are the hero of data screens: large, semibold, tabular, in ink. The only color in a feed is the green of a positive multiplier.

---

## 2. Color Palette & Roles

### Core tokens

| Role | Token | HEX | Usage |
|---|---|---|---|
| **Air (base)** | `air` | `#F3F4F6` | Base of every screen. Cool, faintly luminous; never `#FFFFFF`, never the old `#F5F5F7` alone. |
| **Air · ice** | `air-ice` | `#E4ECF4` | Mesh control point, upper area. Gives glass something to tint against. |
| **Air · silver** | `air-silver` | `#F1EEEA` | Mesh control point, warm side. Prevents a sterile blue cast. |
| **Air · mint** | `air-mint` | `#E3F0EA` | Mesh control point, low corner; echoes the accent at 6 % strength. |
| **Content surface** | `surface` | `#FFFFFF` @ 0.86–0.94 | Cards and grouped lists. Near-opaque white; the 6–14 % show-through keeps them part of the room. |
| **Inner tile** | `tile` | `#F4F4F6` | Nested blocks inside cards (stat tiles, icon wells, chart well). |
| **Ink** | `ink` | `#111114` | Headlines, numbers, primary text, sparkline stroke, primary glass tint. |
| **Titanium** | `titanium` | `#63636A` | Secondary text, captions, inactive tab icons, axis labels. |
| **Titanium 2** | `titanium-2` | `#9C9CA3` | Tertiary: timestamps, "from" values, placeholder text. |
| **Hairline** | `hair` | `#111114` @ 0.07 | Separators inside cards. 0.5 pt. |
| **Rim light** | `rim` | `#FFFFFF` @ 0.9 → 0.2 | 0.5–1 pt top-lit stroke on content cards (gradient top→bottom). Mimics the glass rim so cards and glass belong to one light. |
| **Jade (accent)** | `jade` | `#1A9E6F` | **Only** positive change: multipliers (`×10`), the end-dot of a sparkline, "up" deltas. |
| **Jade wash** | `jade-wash` | `#1A9E6F` @ 0.10–0.12 | Background of the multiplier capsule; chart area fill at the very bottom of its gradient. |
| **Ember (alert)** | `ember` | `#D9480F` | Destructive / error only. Expect to use it zero times on a feed. |

### Glass recipes (the material is not a color)

| Recipe | SwiftUI | Where |
|---|---|---|
| **Regular glass** | `.glassEffect(.regular.interactive(), in: .circle / .capsule)` | Circle buttons, segment track, tab bar, input field, secondary actions. Adapts automatically: darker content below → glass flips to light text. |
| **Ink glass (primary)** | `.glassEffect(.regular.tint(Color(hex: 0x111114).opacity(0.86)).interactive(), in: .capsule)` + white label | The one primary action per screen ("问 AI 拆解打法", send). Reads as smoked obsidian: dark, but you still see content moving through it. |
| **Clear glass** | `.glassEffect(.clear.interactive(), in: .circle)` | Only over rich imagery (a hero photo). Needs a dimming layer below; avoid on air. |
| **Scroll edge** | `.scrollEdgeEffectStyle(.soft, for: .top)` + `.safeAreaBar(edge: .top)` | The soft blur-fade where scrolling content meets the top bar. Replaces the old opaque nav background. |

### What happened to blue

`#0071E3` / `#007AFF` are **retired from this card**. iOS 26 Apple apps default their controls to *monochrome* glass (labels in the system label color) and let the app's content and its single semantic accent carry color. Concretely:
- Charts: ink stroke, not blue. Highlight the last point in jade.
- Buttons: ink glass, not blue fill.
- Selected tab / selected segment: ink, not blue (`.tint(ink)` on `TabView`).
- Links in body text: ink + `underline` or a trailing `chevron.right` in titanium.
If a brand truly needs a hue, tint glass at ≤ 0.35 opacity — never paint a solid saturated rectangle.

### Color proportion (strict)

| Layer | Share of pixels |
|---|---|
| Air mesh (`air`, `air-ice`, `air-silver`, `air-mint`) | 30–40 % |
| Content surfaces (white cards, tiles) | 35–45 % |
| Ink + titanium text and strokes | 12–18 % |
| Content imagery (app icons, photos) | 5–10 % |
| Jade | **≤ 2 %** |

### Color no-go zones
- No saturated fill larger than a 32 pt capsule. Ever.
- No gradients *on* controls or cards (the glass makes its own). The only gradients are the air mesh (very low contrast, ΔL < 6) and the chart area fill.
- No pure `#000000` text, no pure `#FFFFFF` page background.
- Jade never decorates (no green icons, no green headers). It is a data signal.

---

## 3. Typography Rules

### Families
- **SF Pro** (system) for everything Latin and all numerals. Use `.monospacedDigit()` for any number that sits in a column or animates.
- **PingFang SC** is the automatic CJK fallback of the system font — do not name it, just use `.system(size:weight:)`; Chinese renders in PingFang with correct metrics.
- **SF Pro Rounded** (`design: .rounded`) only for very large hero numerals (≥ 44 pt) if you want them softer. Its CJK fallback is still PingFang, so keep Chinese out of rounded runs.
- No Songti, no Kaiti, no web fonts. iOS 26 voice is the system voice.

### Hierarchy (pt, SwiftUI)

| Role | Size / weight / tracking | Notes |
|---|---|---|
| Hero numeral | 56–64 / semibold / −1.5 | Detail screen main metric. Tabular. |
| Large title | 32–34 / bold / −0.6 (Latin), 0 for CJK | Screen title ("什么值得做", "我的"). |
| Ask headline | 34 / bold / line spacing 4 | Empty-state statement, left aligned. |
| Section head | 20–22 / semibold | "今日跃升" — may use two-tone (ink + titanium). |
| Feed number | 26–28 / semibold / −0.5 | The `to` value in a feed card. |
| Card title | 17 / semibold | Product name. |
| Body | 15–16 / regular / line spacing 2–3 | `why`, `what`, sub lines. |
| Caption | 12–13 / medium | Labels ("单日安装"), source, dates; titanium. |
| Tab label | system | Let `TabView` render it. |

### Principles
- Weight contrast does the hierarchy; color only separates *ink* from *titanium*.
- Two-tone headline survives from the old card but is quieter: `今日跃升` ink + `24 个产品正在起量` titanium, same size, one line.
- **CJK spacing**: half-width space between Han and Latin/digits (`修图 App`, `11 月 25 日`), full-width punctuation inside Chinese runs (`：`, `，`). Keep CJK tracking at 0.
- Never letter-space Chinese, never italicise it, never set Chinese below 12 pt.
- Max line length for body: ~22 Chinese characters on phone. Clamp `why` to 2 lines in feeds.

---

## 4. Depth, Geometry & Concentricity

### Concentric corner system

The device corner (~55 pt on iPhone 17 Pro) is the root. Everything nested inside it is concentric:

| Element | Radius | Rule |
|---|---|---|
| Floating bars (tab bar, CTA bar, composer) | Capsule | Inset 16–20 pt from the screen edge; capsule ends visually echo the device corner. |
| Content card | **26 pt**, `.continuous` | Feed cards, data cards, grouped lists. Hero card may go 28. |
| Inner tile in a card with 14 pt padding | **26 − 14 = 12 pt** | App icon in a feed card, chart well, stat tile. |
| Inner tile with 10 pt padding | 16 pt | Larger nested blocks. |
| Settings-row icon well (in a 26 pt group, 12 pt inset) | 9–10 pt | Small rounded squares. |
| Circle buttons | Circle 44 pt | All icon-only glass controls. |
| Chips / multiplier badge | Capsule | |

Formula: **inner radius = outer radius − inset**. In SwiftUI either compute it or use `ConcentricRectangle()` inside a `containerShape(...)`. Always `RoundedRectangle(cornerRadius: r, style: .continuous)` — circular-arc corners look dated next to glass.

### Elevation (three levels only)

| Level | Recipe | Used for |
|---|---|---|
| 0 · Air | mesh gradient | Background. |
| 1 · Content | white @ 0.9, rim-light stroke 0.5 pt, shadow `black 0.05, r 18, y 8` | Cards, groups. |
| 2 · Glass | `.glassEffect` (the system draws its own shadow, rim and refraction) | All floating controls. Do **not** add your own shadow or border to glass. |

### Spacing
- Screen side margin: **16 pt** for cards (so the 26 pt card corner sits concentric with the ~55 pt device corner), 20 pt for free text.
- Gap between feed cards: 12 pt. Between sections: 28–32 pt.
- Card padding: 14 pt (feed), 20 pt (data hero).
- Glass circle cluster spacing: 8 pt inside one `GlassEffectContainer(spacing: 8–12)`.
- Bottom content inset: content must scroll **behind** the tab bar — add a `safeAreaInset`/`safeAreaBar` or bottom padding so the last item can scroll fully clear, but never put a solid background behind the bar.

---

## 5. Mobile Component Blueprints (SwiftUI, iOS 26)

### Layer stack (every screen)
```swift
ZStack {
  AirBackground()                      // MeshGradient, ignoresSafeArea
  ScrollView { content }               // content layer, runs under bars
    .scrollEdgeEffectStyle(.soft, for: .top)
    .safeAreaBar(edge: .top) { GlassTopBar() }     // floating glass layer
    .safeAreaBar(edge: .bottom) { GlassActionBar() } // when no tab bar
}
```
With a `TabView`, let the system draw the Liquid Glass tab bar; your content simply extends under it.

### Air background
`MeshGradient(width: 3, height: 3)` with `air-ice` top, `air` center, `air-silver` and `air-mint` low corners. ΔL between points ≤ 6. Optional: one blurred 300 pt circle of `air-mint` @ 0.5 behind an empty state ("空气微光").

### Glass top bar
- Left: large title (and an optional caption line above it in titanium).
- Right: 2 circle glass buttons (`magnifyingglass`, `bell` / `square.and.arrow.up`, `ellipsis`) in one `GlassEffectContainer(spacing: 8)`, symbols 17 pt medium in ink.
- Pushed screens: back circle (`chevron.left`) left, grouped actions right.
- No bar background; scroll edge effect provides the blur when content arrives.

### Segmented capsule
One regular-glass capsule track (height 40) holding the options as text; the selected option is an **ink capsule** (solid `#111114` @ 0.92 inside the glass, white semibold label). Unselected labels titanium medium 15. Do not nest glass in glass.

### Feed card (榜单)
- Card 26 pt, padding 14, white @ 0.9.
- Row 1: app icon 52 pt, radius 12 (concentric) with 0.5 pt hairline; name 17 semibold + tagline 14 titanium (1 line each); trailing caption = source (12 titanium-2).
- Row 2: `why`, 15 regular ink @ 0.82, 2 lines max.
- Row 3 inside an inner tile (radius 12): `from` 15 titanium-2 → `to` 26 semibold ink, a jade-wash capsule with `×10` 14 semibold jade, label caption, and a 84×32 sparkline on the right.

### Sparkline / line chart
- Stroke **ink** 1.6 pt (sparkline) / 2 pt (detail), round caps and joins, Catmull-Rom smoothing.
- Area fill: linear gradient `ink @ 0.08` at the line → `jade @ 0` at the baseline — reads as a soft shadow, not a colored area.
- Last point: 6 pt jade dot with a 14 pt jade @ 0.18 halo. That is the only jade in the chart.
- Grid: 3 horizontal hairlines (ink @ 0.06), no vertical grid, no axis lines. Axis captions 11 titanium-2: "14 天前" left, "今天" right.

### Data hero card (详情)
Card 28 pt, padding 20. Caption label (单日安装) → hero numeral 60 semibold → `从 3 · ×10` line → chart well (inner tile radius 16 inside 12 inset ≈ concentric) 170 pt tall. Below, a two-tile stat row (起点 / 今日) with radius 16.

### Primary action
Floating capsule, 54 pt tall, ink glass, white 17 semibold label with a leading SF Symbol (`sparkles`). Paired on its left with a regular glass circle (`bookmark`) inside one `GlassEffectContainer(spacing: 10)`. Inset 20 pt from screen sides, sits above the home indicator. Content keeps scrolling behind it.

### Composer (问一问)
`GlassEffectContainer(spacing: 10)`: regular glass capsule (height 52) with `plus` glyph + placeholder "问点什么…" in titanium-2, and a 52 pt ink-glass circle with `arrow.up`. Floats directly above the tab bar (12 pt gap).

### Suggestion card
White @ 0.9 card radius 22, padding 16: title 16 semibold ink, sub 13 titanium, trailing 32 pt tile-circle with `arrow.up.right` in ink. Stack vertically with 10 pt gaps.

### Grouped list (我的)
Inset group card radius 26, rows 56 pt, icon well 32 pt radius 9 (`tile` fill, ink glyph 15 pt), title 16 regular, trailing value 15 titanium + `chevron.right` 13 titanium-2. Hairline separators inset to the text column.

### Tab bar
Native `TabView` with `Tab(...)` items; `.tint(ink)` so the selection is ink, not blue. The system draws the floating Liquid Glass capsule, the lens selection and the minimize behaviour. Symbols: `chart.line.uptrend.xyaxis` 榜单, `bubble.left.and.text.bubble.right` 问一问, `person.crop.circle` 我的.

---

## 6. Composing a Real App in This Style

### Global frame
iPhone 17 Pro, 402 × 874 pt, light appearance. Status bar over air. Every screen: air mesh → content scroll → glass layer. Exactly one ink-glass primary per screen (or none).

### 1 · 榜单 (boards)
- Top glass bar: caption `11 月 25 日 星期三` (13 titanium) above `什么值得做` (32 bold); trailing glass circles `magnifyingglass` + `bell`.
- Segmented capsule (`动态` selected in ink) under the title, full width minus 16 margins.
- Section head: `今日跃升` ink + `24 个产品正在起量` titanium.
- Feed cards stacked with 12 pt gaps; **≥ 3 complete cards above the fold**; the 4th card must continue under the glass tab bar so the bar visibly refracts icons and text.

### 2 · 详情 (detail, `Fixture.feed[0]`)
- Glass back circle top-left; `square.and.arrow.up` + `ellipsis` pair top-right.
- Header: 76 pt icon (radius 17), name 28 bold, tagline 16 titanium, meta chips (`Google Play`, `2026 年 7 月上架`) as tile capsules.
- Data hero card (above). Then `为什么涨` card (`why`) and `它是什么` card (`what`), each with a 13 pt titanium caption head.
- Floating action bar: bookmark glass circle + ink glass capsule `问 AI 拆解打法`. Last card scrolls behind it.

### 3 · 问一问 (ask)
- Quiet: air with a soft jade-ice glow behind the upper third.
- A 64 pt glass orb (regular glass circle with `sparkles` in ink) as the only "illustration".
- Headline 34 bold three lines; the last line in titanium. Sub 15 titanium.
- Three suggestion cards. Composer floats above the tab bar.

### 4 · 我的 (me)
- Large title `我的`. Login card: 52 pt glass avatar circle with `person.fill`, `登录` 17 semibold + `手机号 + 验证码` 14 titanium, trailing small ink capsule `登录`.
- Group card: `对话记录`, `接进我的 agent` (trailing `安装 skill`), `关于` (trailing `1.0.1`).
- Footer `什么值得做 · Stringers` 12 titanium-2 centered.

---

## 7. Do's & Don'ts

### Do (hard requirements)
- Put **every** control on the glass layer and **nothing else** there.
- Let content scroll under the top and bottom glass. Screenshots must show at least one place where content passes beneath glass.
- Group adjacent glass elements in a single `GlassEffectContainer` so they share light and can morph.
- Use `.interactive()` on every tappable glass element.
- Keep jade ≤ 2 % and only for positive data.
- Keep radii concentric; use `.continuous`.
- Verify CJK spacing and that Chinese never falls into a rounded/mono run.

### Don't (anti-slop bans)
- No `#0071E3` / `#007AFF` fills, blue charts or blue selected states.
- No full-width rectangular buttons. No solid saturated buttons at all.
- No glass cards, glass list rows, or glass-on-glass stacks.
- No drop shadows or borders added to glass.
- No opaque nav bar or tab bar background; no hard divider under the top bar.
- No pure white page, no flat grey page — air must have a little light in it.
- No emoji, no illustrations, no decorative gradients on content.
- No more than one primary action per screen.

---

## 8. Quick AI Prompt

> iOS 26 Liquid Glass app. Two layers: a calm content layer of near-opaque white cards (26 pt continuous corners, concentric inner tiles 12 pt, rim-light stroke, very soft shadow) on a pale air mesh (cool `#F3F4F6` with ice `#E4ECF4`, warm silver `#F1EEEA`, faint mint `#E3F0EA`); and a floating Liquid Glass layer — `GlassEffectContainer` + `.glassEffect(.regular.interactive(), in: .circle/.capsule)` — for the top circle buttons, segmented capsule, composer and native tab bar, with content scrolling visibly underneath. Near-monochrome type: ink `#111114`, titanium `#63636A`, SF Pro / PingFang, big tabular semibold numbers. Charts in ink with a single jade `#1A9E6F` end dot; jade only for positive multipliers. Primary action = smoked ink glass capsule, never blue, never full-width. No `#0071E3`.
