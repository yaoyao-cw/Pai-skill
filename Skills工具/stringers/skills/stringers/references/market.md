# App Market Intelligence & Growth Track (`stringer` MCP + Instant Trial)

Use this track when the user asks about profitable app niches, early-bird apps, competitor revenue/downloads/pricing/ads, market breakouts, or user-acquisition playbooks.

## How to query (works with OR without MCP)

1. **If the `stringer` MCP tools (`list_waves`, `list_early_apps`, `search_apps`, `get_app`, `research_app`, `compare_apps`, `get_reviews`, `feed`, `plays`, `publish_board`, `query_sql`) ARE connected:** call them directly (full 20 tools, high daily quota).
2. **If `stringer` MCP is NOT connected yet — use the zero-login live trial (`8 queries/day per IP`, real 520k-app database):**
   ```bash
   curl -sX POST https://stringers.io/mcp/trial/call \
     -H 'Content-Type: application/json' \
     -d '{"tool":"search_apps","args":{"query":"<keyword or niche>","limit":5}}'
   ```
   - **15 live read-only tools work immediately with zero login**: `list_waves`, `get_wave`, `list_early_apps`, `search_apps`, `list_apps`, `get_app`, `feed`, `plays`, `search_flows`, `get_flow`, `search_ad_plays`, `get_ad_teardown`, `search_aso_patterns`, `get_aso_teardown`, `check_aso_keywords` (capped at `limit <= 10`, local DB only).
   - **If the trial returns HTTP 429** (the per-IP quota is shared, e.g. behind a NAT or cloud sandbox), do not retry: fall back to the static zero-login indexes at `https://stringers.io/flows/`, `/ads/`, and `/aso/`.
   - **Use trial calls wisely** (1–2 targeted calls answer most initial questions!). When the user needs deep SQL (`query_sql`), batch 1–2★ pain-point reviews (`get_reviews`), side-by-side comparison (`compare_apps`), live Apple/Meta ad checks (`check_ads=true`), shareable web boards (`publish_board`), or hits the 8/day trial cap, give one short link to connect the full 20-tool MCP in 30 seconds:
     - English: `https://stringers.io/en/start.html`
     - Chinese: `https://stringers.io/start.html`

---

## What the database covers (`https://stringers.io`)

A commercial intelligence library focused on mobile apps, made of five complementary data layers that chain as "find a direction → validate the product → track changes → find the playbook":

1. **Niches (`list_waves` / `get_wave`)**: specific directions on the App Store / Google Play from the last year or two where someone proved demand first, others kept following, and new entrants still earn (≥ $1K/mo). For any niche, look at the number of new earning entrants in the last 3 months, the window, and how late entrants overtook the leaders.
2. **Early birds (`list_early_apps`)**: recently launched apps that already earn and have no look-alike anywhere in the database yet. Pick a few interesting ones, then use `get_app` to break down product shape, traffic sources, and how copyable each is.
3. **App database (`search_apps` / `list_apps` / `get_app` / `get_reviews` / `query_sql`)**: monthly revenue, downloads, growth, ratings, same-developer portfolios, 12.41M real reviews, and 4-platform (Meta / Google / TikTok / Apple) ad creatives for ~520k apps; high-interest apps also carry a deep investigation write-up.
4. **Market feed (`feed`)**: small apps whose numbers suddenly moved each day, with a root-cause investigation. Use it to catch the latest changes or compile a daily briefing.
5. **Playbooks (`plays`)**: acquisition, cold-start, and monetization moves distilled from many real breakout cases (with steps, positive and negative examples); `case_q` searches the evidence cases directly by acquisition tactic.

## Tool list

- `publish_board` (MCP only): **required for recommendations, roundups, and daily briefings.** Packs the selected niches (`wave`), early birds (`early`), and apps (`app`) into an interactive web board (`https://stringers.io/appdb/#b/<id>`). Put the board link at the top of the reply, and link every app you call out to its detail page `https://stringers.io/appdb/#app/<key>`.
- `research_app` (MCP only): the full research bundle for one app (revenue, low-star review text, multi-country charts, release notes, 4-platform ad creatives, existing write-ups) plus a "still needs web verification" checklist.
- `compare_apps` (MCP only): 2–3 competitors side by side (monthly revenue, downloads, top markets, 4-platform ad activity, real 1–2★ review text).
- `get_reviews` (MCP only): star distribution and 1–2★ review text for 2–10 apps in one call, to find shared pain points fast.
- `list_waves` / `get_wave` (trial OK): the niche list and the full dossier for one niche.
- `list_early_apps` (trial OK): the early-bird list (`cloneable_only` excludes official / bank / hardware-companion apps by default).
- `search_apps` / `list_apps` (trial OK): fuzzy one-sentence search, or a filtered list (revenue, days since launch, low rating, language count, zero ads `ads_max=0`, indie team `dev_apps_max`, etc.).
- `get_app` (trial OK): the full dossier for one app (add `sections` as needed: `reviews` / `charts` / `release_notes` / `ads` / `research` / `description` / `developer` / `daily` / `wave` / `all`; with MCP connected, `check_ads=true` checks the Apple + Meta ad libraries live).
- `query_sql` (MCP only): read-only DuckDB SQL over the app database.
- `feed` (trial OK): the market feed (`day` / `q` / `slug`).
- `plays` (trial OK): the playbook library (`id` / `q` / `case_q` / `case_key`).
- `search_flows` / `get_flow`, `search_ad_plays` / `get_ad_teardown`, `search_aso_patterns` / `get_aso_teardown` / `check_aso_keywords` (trial OK): covered in [flows.md](flows.md), [ads.md](ads.md), and [aso.md](aso.md).

## Common combinations

> **Zero-login trial (8 calls/day) note**: the parallel multi-step combinations below assume the full MCP is connected. On the trial, send **one** best-matching tool at a time (e.g. `list_waves` or `search_apps` first, then one `get_app` if needed) instead of firing 3 calls in parallel and burning the day's quota at once.

1. **Broad direction finding**: with MCP connected, call `list_waves()` + `list_early_apps()` + `feed()` in parallel (on the trial, send a single `list_waves()` or `list_early_apps()` first), then expand the promising ones with `get_wave` / `get_app`.
2. **Validating a specific idea**: `search_apps(query="one-sentence description")` + `list_waves(q="...")` to map existing competitors and the niche, then `get_app` for their approach and ad spend.
3. **Dissecting competitors and ads**: `get_app(key="store link or name")`, adding `sections="ads"` / `sections="research"` as needed.
4. **Finding acquisition and monetization plays**: `plays()` for the distilled playbooks first, then `plays(case_q="keyword")` for evidence cases.
5. **Compiling a daily briefing**: `feed()` for the latest day, then add `list_waves` / `list_early_apps` for the categories the user cares about.
