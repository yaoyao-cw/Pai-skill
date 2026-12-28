# Contributing to `explainer-video`

Contributions — new pure-code visual styles, reusable `primitives.js` components, procedural Foley sounds, or bug fixes — are warmly welcome under the **MIT License**!

## Adding a New Visual Style

1. Pick one of the 8 stations (`01-editorial` through `08-kinetic`) and create `styles/<your-style-slug>/`:
   - `style.json` — metadata (`id`, `station`, `order`, `titleEn`, `titleZh`, `taglineEn`, `taglineZh`, `palette`, `bgm`, `bestForEn`, `bestForZh`, `demoTitleEn`, `demoTitleZh`, `duration`, `supports: ["16:9", "9:16"]`, `tech`).
   - `STYLE.md` — concise 40–65 line visual & choreography guide for AI coding agents.
   - `demo/index.html` — 12-second, 3-beat deterministic explainer demo built on `/core/runtime/stage.js`.
2. Enforce the **3 Non-Negotiable Quality Gates**:
   - **100% Deterministic**: Never call `Math.random()` or `Date.now()`; use `createRng(seed)` and `noise2D` from `/core/runtime/motion.js`.
   - **Dual-Aspect Native**: Verify both `16:9` (`1920×1080`) and `9:16` (`1080×1920`) layouts via `st.isPortrait` and `st.safe`.
   - **Zero Readcheck Issues**:
     ```bash
     node core/render/readcheck.mjs <your-style-slug> --aspect both
     ```
3. Rebuild the catalog and test suite:
   ```bash
   npm run build:catalog
   npm test
   ```
