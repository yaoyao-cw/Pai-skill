#!/usr/bin/env node
/**
 * explainer-video · scripts/build-gallery.mjs
 * Builds the 9-Language Spacious Studio Gallery (`docs/index.html`) + SEO assets (`sitemap.xml`, `robots.txt`, `og-cover.png`).
 */

import fs from "node:fs";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { loadAllStyles, groupByStation } from "./build-catalog.mjs";
import { LOCALES, SITE_PACKS } from "./i18n-packs.mjs";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const REPO_ROOT = path.resolve(__dirname, "../..");
const DOCS_DIR = path.join(REPO_ROOT, "docs");
const SITE_URL = "https://doorlessai.github.io/explainer-video/";

function copyDirRecursive(src, dest) {
  fs.mkdirSync(dest, { recursive: true });
  for (const ent of fs.readdirSync(src, { withFileTypes: true })) {
    const s = path.join(src, ent.name);
    const d = path.join(dest, ent.name);
    if (ent.isDirectory()) copyDirRecursive(s, d);
    else fs.copyFileSync(s, d);
  }
}

function collectUsedThreeJsmFiles() {
  const stylesDir = path.join(REPO_ROOT, "styles");
  const jsmRoot = path.join(REPO_ROOT, "node_modules/three/examples/jsm");
  if (!fs.existsSync(jsmRoot)) return [];
  const used = new Set();
  for (const dir of fs.readdirSync(stylesDir)) {
    const htmlPath = path.join(stylesDir, dir, "demo/index.html");
    if (!fs.existsSync(htmlPath)) continue;
    const txt = fs.readFileSync(htmlPath, "utf-8");
    for (const m of txt.matchAll(/\/node_modules\/three\/examples\/jsm\/([^"']+)/g)) {
      used.add(m[1]);
    }
  }
  const queue = [...used];
  while (queue.length > 0) {
    const rel = queue.pop();
    const abs = path.join(jsmRoot, rel);
    if (!fs.existsSync(abs)) continue;
    const src = fs.readFileSync(abs, "utf-8");
    for (const m of src.matchAll(/from\s+["'](\.[^"']+)["']/g)) {
      let dep = path.posix.normalize(path.posix.join(path.posix.dirname(rel), m[1]));
      if (!dep.endsWith(".js")) dep += ".js";
      if (!used.has(dep)) {
        used.add(dep);
        queue.push(dep);
      }
    }
  }
  return [...used].sort();
}

export function buildGallerySite() {
  const styles = loadAllStyles();
  const stations = groupByStation(styles);

  fs.mkdirSync(DOCS_DIR, { recursive: true });
  fs.writeFileSync(path.join(DOCS_DIR, ".nojekyll"), "", "utf-8");

  // 1. Copy runtime & Three.js + JSM addons into docs/runtime and docs/vendor
  copyDirRecursive(path.join(REPO_ROOT, "core/runtime"), path.join(DOCS_DIR, "runtime"));
  fs.mkdirSync(path.join(DOCS_DIR, "vendor"), { recursive: true });
  for (const f of ["three.module.js", "three.core.js"]) {
    const src = path.join(REPO_ROOT, "node_modules/three/build", f);
    if (fs.existsSync(src)) fs.copyFileSync(src, path.join(DOCS_DIR, "vendor", f));
  }
  const jsmFiles = collectUsedThreeJsmFiles();
  for (const rel of jsmFiles) {
    const src = path.join(REPO_ROOT, "node_modules/three/examples/jsm", rel);
    const dst = path.join(DOCS_DIR, "vendor/jsm", rel);
    fs.mkdirSync(path.dirname(dst), { recursive: true });
    fs.copyFileSync(src, dst);
  }

  for (const rtName of fs.readdirSync(path.join(DOCS_DIR, "runtime"))) {
    if (!rtName.endsWith(".js")) continue;
    const absRt = path.join(DOCS_DIR, "runtime", rtName);
    const patched = fs
      .readFileSync(absRt, "utf-8")
      .replace(/(["'])\/node_modules\/three\/build\/three\.module\.js\1/g, "$1../vendor/three.module.js$1")
      .replace(/(["'])\/node_modules\/three\/examples\/jsm\//g, "$1../vendor/jsm/");
    fs.writeFileSync(absRt, patched, "utf-8");
  }

  // 2. Existing WebP cards, README covers/banners, and OG assets live directly in docs/

  // 3. Copy and rewrite each style's demo HTML so relative imports work on GitHub Pages
  const demosOut = path.join(DOCS_DIR, "demos");
  fs.rmSync(demosOut, { recursive: true, force: true });
  fs.mkdirSync(demosOut, { recursive: true });

  const enrichedStyles = styles.map((s) => {
    const srcHtml = path.join(REPO_ROOT, "styles", s.id, "demo/index.html");
    const srcStyleMd = path.join(REPO_ROOT, "styles", s.id, "STYLE.md");
    const outStyleDir = path.join(demosOut, s.id);
    fs.mkdirSync(outStyleDir, { recursive: true });

    if (fs.existsSync(srcHtml)) {
      let html = fs.readFileSync(srcHtml, "utf-8");
      html = html
        .replace(/from\s+(["'])\/core\/runtime\//g, "from $1../../runtime/")
        .replace(/(["'])\/node_modules\/three\/build\/three\.module\.js\1/g, "$1../../vendor/three.module.js$1")
        .replace(/(["'])\/node_modules\/three\/examples\/jsm\//g, "$1../../vendor/jsm/");
      fs.writeFileSync(path.join(outStyleDir, "index.html"), html, "utf-8");
    }

    const styleMd = fs.existsSync(srcStyleMd) ? fs.readFileSync(srcStyleMd, "utf-8") : "";
    const hasCard = fs.existsSync(path.join(DOCS_DIR, "cards", `${s.id}.webp`));
    return { ...s, styleMd, hasCard };
  });

  // 3b. Copy trailer HTML + web-optimized 24s MP4 into docs/trailer/
  const trailerOutDir = path.join(DOCS_DIR, "trailer");
  fs.mkdirSync(trailerOutDir, { recursive: true });
  function writeTrailerIfChanged(name, bytes) {
    const dest = path.join(trailerOutDir, name);
    if (fs.existsSync(dest) && fs.readFileSync(dest).equals(bytes)) return;
    fs.writeFileSync(dest, bytes);
  }
  for (const tf of ["index.html", "finale-stage.html"]) {
    const tSrc = path.join(REPO_ROOT, "core/trailer", tf);
    if (fs.existsSync(tSrc)) {
      const tHtml = fs
        .readFileSync(tSrc, "utf-8")
        .replace(/from\s+(["'])\/core\/runtime\//g, "from $1../runtime/")
        .replace(/(["'])\/node_modules\/three\/build\/three\.module\.js\1/g, "$1../vendor/three.module.js$1")
        .replace(/(["'])\/node_modules\/three\/examples\/jsm\//g, "$1../vendor/jsm/");
      writeTrailerIfChanged(tf, Buffer.from(tHtml));
    }
  }

  // 4. Write SEO sitemap.xml & robots.txt
  const today = new Date().toISOString().slice(0, 10);
  const sitemapUrls = [
    SITE_URL,
    ...LOCALES.filter((l) => l.code !== "en").map((l) => `${SITE_URL}?lang=${l.code}`),
  ];
  const sitemapXml =
    `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n` +
    sitemapUrls.map((u) => `  <url><loc>${u}</loc><lastmod>${today}</lastmod><changefreq>weekly</changefreq><priority>1.0</priority></url>`).join("\n") +
    `\n</urlset>\n`;
  fs.writeFileSync(path.join(DOCS_DIR, "sitemap.xml"), sitemapXml, "utf-8");
  fs.writeFileSync(path.join(DOCS_DIR, "robots.txt"), `User-agent: *\nAllow: /\nSitemap: ${SITE_URL}sitemap.xml\n`, "utf-8");

  // 5. Write catalog JS data
  const dataJs = `window.EXPLAINER_GALLERY_DATA = ${JSON.stringify({ stations, styles: enrichedStyles }, null, 2)};\n`;
  fs.writeFileSync(path.join(DOCS_DIR, "styles-data.js"), dataJs, "utf-8");

  // 6. Write Gallery index.html
  const indexHtml = buildGalleryHtml(enrichedStyles.length);
  fs.writeFileSync(path.join(DOCS_DIR, "index.html"), indexHtml, "utf-8");

  console.log(`Built 9-language studio gallery in docs/ (${enrichedStyles.length} styles, ${jsmFiles.length} JSM modules).`);
}

function buildGalleryHtml(styleCount) {
  const title = "100+ YouTube 3D & Animation Styles in Pure Code | Explainer Video";
  const description = "Replicate 100+ YouTube 3D & animation styles like Vox, Kurzgesagt, Fern, 3Blue1Brown, LEMMiNO and Branch Education. Create 3D launches in pure code at $0 API cost.";
  const hreflangs = LOCALES.map((l) => {
    const url = l.code === "en" ? SITE_URL : `${SITE_URL}?lang=${l.code}`;
    return `  <link rel="alternate" hreflang="${l.htmlLang}" href="${url}" />`;
  }).join("\n");

  const jsonLd = JSON.stringify({
    "@context": "https://schema.org",
    "@type": "SoftwareApplication",
    name: "Explainer Video",
    applicationCategory: "MultimediaApplication",
    operatingSystem: "macOS, Linux, Windows",
    offers: { "@type": "Offer", price: "0", priceCurrency: "USD" },
    license: "https://opensource.org/licenses/MIT",
    url: SITE_URL,
    codeRepository: "https://github.com/doorlessai/explainer-video",
    description,
    featureList: [
      `${styleCount} deterministic Three.js and Canvas templates for YouTube and developer launches`,
      "Native 16:9 and 9:16 rendering at 1080p",
      "Agent skill for Claude Code, Codex, Google Antigravity and Cursor",
    ],
  });

  return `<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>${title}</title>
  <link rel="icon" type="image/svg+xml" href="./logo.svg" />
  <link rel="canonical" href="${SITE_URL}" />
${hreflangs}
  <link rel="alternate" hreflang="x-default" href="${SITE_URL}" />
  <meta name="description" content="${description}" />
  <meta name="keywords" content="YouTube animation, 3D explainer, Vox style, Kurzgesagt style, Fern, 3Blue1Brown, LEMMiNO, Branch Education, Three.js, Canvas, 3D product launch, Claude Code skill, Codex skill" />
  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="Explainer Video" />
  <meta property="og:title" content="${title}" />
  <meta property="og:description" content="${description}" />
  <meta property="og:url" content="${SITE_URL}" />
  <meta property="og:image" content="${SITE_URL}og-cover.png" />
  <meta property="og:image:width" content="1200" />
  <meta property="og:image:height" content="630" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:site" content="@CrazyKaomei" />
  <meta name="twitter:creator" content="@AveryRunsAI" />
  <meta name="twitter:title" content="${title}" />
  <meta name="twitter:description" content="${description}" />
  <meta name="twitter:image" content="${SITE_URL}og-cover.png" />
  <script type="application/ld+json">${jsonLd}</script>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet" />
  <style>
    :root[data-theme="dark"] {
      --bg: #09090b;
      --bg-subtle: #101014;
      --card: #121216;
      --card-hover: #18181e;
      --seg-bg: #16161b;
      --seg-active: #272730;
      --border: rgba(255, 255, 255, 0.08);
      --border-hover: rgba(255, 255, 255, 0.18);
      --ring: rgba(255, 255, 255, 0.04);
      --fg: #fafafa;
      --fg-secondary: #a1a1aa;
      --fg-muted: #71717a;
      --primary-bg: #fafafa;
      --primary-fg: #09090b;
      --dot: #10b981;
      --hero-glow: radial-gradient(ellipse 72% 52% at 50% -12%, rgba(120, 119, 198, 0.15), transparent);
    }
    :root[data-theme="light"] {
      --bg: #f8f7f4;
      --bg-subtle: #f1f0ec;
      --card: #ffffff;
      --card-hover: #fcfbf9;
      --seg-bg: #ebe9e3;
      --seg-active: #ffffff;
      --border: rgba(20, 20, 19, 0.085);
      --border-hover: rgba(20, 20, 19, 0.2);
      --ring: rgba(20, 20, 19, 0.03);
      --fg: #141413;
      --fg-secondary: #575651;
      --fg-muted: #8a8881;
      --primary-bg: #141413;
      --primary-fg: #f8f7f4;
      --dot: #059669;
      --hero-glow: radial-gradient(ellipse 72% 52% at 50% -12%, rgba(20, 20, 19, 0.045), transparent);
    }

    * { box-sizing: border-box; }
    html, body {
      margin: 0;
      padding: 0;
      background: var(--bg);
      color: var(--fg);
      font-family: "Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Hiragino Sans", sans-serif;
      -webkit-font-smoothing: antialiased;
      text-rendering: optimizeLegibility;
      overflow-x: hidden;
    }
    a { color: inherit; text-decoration: none; }
    button, input, select { font-family: inherit; }

    /* Sticky Topbar */
    .topbar-wrap {
      position: sticky;
      top: 0;
      z-index: 50;
      backdrop-filter: blur(18px);
      -webkit-backdrop-filter: blur(18px);
      background: color-mix(in srgb, var(--bg) 84%, transparent);
      border-bottom: 1px solid var(--border);
    }
    .topbar {
      max-width: 1440px;
      margin: 0 auto;
      height: 60px;
      padding: 0 36px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 14px;
    }
    .brand {
      display: inline-flex;
      align-items: center;
      gap: 10px;
      font-size: 15px;
      font-weight: 600;
      letter-spacing: -0.02em;
    }
    .brand-mark {
      width: 24px;
      height: 24px;
      border-radius: 6px;
      background: var(--primary-bg);
      color: var(--primary-fg);
      display: inline-flex;
      align-items: center;
      justify-content: center;
    }
    .brand-tag {
      font-family: "JetBrains Mono", ui-monospace, monospace;
      font-size: 11px;
      font-weight: 500;
      color: var(--fg-muted);
      padding: 3px 8px;
      border-radius: 999px;
      border: 1px solid var(--border);
      background: var(--bg-subtle);
    }
    .nav-actions {
      display: flex;
      align-items: center;
      gap: 10px;
    }
    .lang-select {
      height: 34px;
      padding: 0 28px 0 11px;
      border-radius: 8px;
      border: 1px solid var(--border);
      background-color: var(--card);
      color: var(--fg-secondary);
      font-size: 12.5px;
      font-weight: 500;
      cursor: pointer;
      outline: none;
      appearance: none;
      -webkit-appearance: none;
      background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='12' height='12' viewBox='0 0 24 24' fill='none' stroke='%23888' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='m6 9 6 6 6-6'/%3E%3C/svg%3E");
      background-repeat: no-repeat;
      background-position: right 9px center;
      transition: border-color 0.15s ease, color 0.15s ease;
    }
    .lang-select:hover, .lang-select:focus {
      color: var(--fg);
      border-color: var(--border-hover);
    }
    .icon-btn {
      height: 34px;
      width: 34px;
      border-radius: 8px;
      border: 1px solid var(--border);
      background: var(--card);
      color: var(--fg-secondary);
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      transition: all 0.15s ease;
    }
    .icon-btn:hover { color: var(--fg); border-color: var(--border-hover); }
    .gh-btn {
      height: 34px;
      padding: 0 14px;
      border-radius: 8px;
      background: var(--primary-bg);
      color: var(--primary-fg);
      font-size: 12.5px;
      font-weight: 600;
      display: inline-flex;
      align-items: center;
      gap: 7px;
      transition: opacity 0.15s ease;
    }
    .gh-btn:hover { opacity: 0.9; }

    /* Spacious Split Studio Hero */
    .hero-section {
      background-image: var(--hero-glow);
      border-bottom: 1px solid var(--border);
    }
    .hero {
      max-width: 1440px;
      margin: 0 auto;
      padding: 56px 36px 52px;
      display: grid;
      grid-template-columns: minmax(0, 0.96fr) minmax(0, 1.04fr);
      gap: 56px;
      align-items: center;
    }
    .hero-copy { min-width: 0; }
    .status-pill {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 5px 12px;
      border-radius: 999px;
      border: 1px solid var(--border);
      background: var(--card);
      font-size: 12px;
      font-weight: 500;
      color: var(--fg-secondary);
      margin-bottom: 22px;
    }
    .status-dot {
      width: 6px;
      height: 6px;
      border-radius: 50%;
      background: var(--dot);
      box-shadow: 0 0 8px var(--dot);
    }
    .hero h1 {
      margin: 0 0 16px;
      font-size: clamp(30px, 3.4vw, 46px);
      font-weight: 600;
      letter-spacing: -0.03em;
      line-height: 1.12;
    }
    .hero h1 em {
      font-family: "Instrument Serif", Georgia, serif;
      font-style: italic;
      font-weight: 400;
      letter-spacing: -0.01em;
    }
    .hero-desc {
      margin: 0 0 28px;
      max-width: 500px;
      font-size: 15px;
      line-height: 1.68;
      color: var(--fg-secondary);
    }

    /* Clean Single Quick-Start Card (2 crisp modes instead of 3 stacked boxes) */
    .quick-card {
      max-width: 510px;
      border-radius: 12px;
      border: 1px solid var(--border);
      background: var(--card);
      overflow: hidden;
      box-shadow: 0 8px 28px rgba(0, 0, 0, 0.12);
    }
    .quick-tabs {
      display: flex;
      align-items: center;
      gap: 4px;
      padding: 7px 9px;
      border-bottom: 1px solid var(--border);
      background: var(--bg-subtle);
    }
    .quick-tab {
      padding: 5px 12px;
      border-radius: 6px;
      border: none;
      background: transparent;
      color: var(--fg-muted);
      font-size: 12px;
      font-weight: 500;
      cursor: pointer;
      transition: all 0.15s ease;
    }
    .quick-tab:hover { color: var(--fg); }
    .quick-tab.active {
      background: var(--card);
      color: var(--fg);
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.14);
    }
    .quick-pane {
      padding: 14px 14px 14px 16px;
    }
    .code-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
    }
    .cli-code {
      font-family: "JetBrains Mono", ui-monospace, monospace;
      font-size: 12px;
      color: var(--fg);
      white-space: nowrap;
      overflow-x: auto;
      scrollbar-width: none;
    }
    .cli-code::-webkit-scrollbar { display: none; }
    .copy-icon-btn {
      width: 30px;
      height: 30px;
      flex-shrink: 0;
      border-radius: 7px;
      border: 1px solid var(--border);
      background: var(--bg-subtle);
      color: var(--fg-secondary);
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      transition: all 0.14s ease;
    }
    .copy-icon-btn:hover { color: var(--fg); border-color: var(--border-hover); }
    .repo-pane-row {
      display: flex;
      align-items: center;
      gap: 8px;
      margin-bottom: 10px;
    }
    .repo-input {
      flex: 1;
      min-width: 0;
      height: 34px;
      padding: 0 11px;
      border-radius: 7px;
      border: 1px solid var(--border);
      background: var(--bg-subtle);
      color: var(--fg);
      font-family: "JetBrains Mono", ui-monospace, monospace;
      font-size: 12px;
      outline: none;
    }
    .repo-input:focus { border-color: var(--border-hover); }
    .repo-go-btn {
      height: 34px;
      padding: 0 13px;
      border-radius: 7px;
      border: none;
      background: var(--primary-bg);
      color: var(--primary-fg);
      font-size: 12px;
      font-weight: 600;
      cursor: pointer;
      white-space: nowrap;
    }

    /* Right Hero Stage (24s Trailer Video + Live 60fps 3D Worlds) */
    .hero-stage-card {
      min-width: 0;
      border-radius: 15px;
      padding: 7px;
      background: var(--card);
      border: 1px solid var(--border);
      box-shadow: 0 26px 64px rgba(0, 0, 0, 0.3), 0 0 0 1px var(--ring);
    }
    .hero-stage-viewport {
      position: relative;
      aspect-ratio: 16 / 9;
      border-radius: 10px;
      overflow: hidden;
      background: #060609;
    }
    .hero-stage-viewport video,
    .hero-stage-viewport iframe {
      width: 100%;
      height: 100%;
      border: none;
      display: block;
      object-fit: cover;
    }
    .hero-stage-viewport iframe { pointer-events: none; display: none; }
    .sound-pill {
      position: absolute;
      top: 12px;
      right: 12px;
      z-index: 4;
      height: 30px;
      padding: 0 11px;
      border-radius: 999px;
      border: 1px solid rgba(255, 255, 255, 0.2);
      background: rgba(9, 9, 11, 0.72);
      backdrop-filter: blur(10px);
      color: #fafafa;
      font-size: 11.5px;
      font-weight: 500;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 6px;
    }
    .sound-pill:hover { background: rgba(20, 20, 25, 0.9); }
    .hero-stage-bar {
      padding: 9px 6px 3px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
    }
    .stage-pills {
      display: flex;
      align-items: center;
      gap: 4px;
      overflow-x: auto;
      scrollbar-width: none;
    }
    .stage-pills::-webkit-scrollbar { display: none; }
    .stage-pill {
      padding: 5px 10px;
      border-radius: 7px;
      border: none;
      background: transparent;
      color: var(--fg-muted);
      font-size: 12px;
      font-weight: 500;
      cursor: pointer;
      white-space: nowrap;
      transition: all 0.14s ease;
    }
    .stage-pill:hover { color: var(--fg); }
    .stage-pill.active {
      background: var(--seg-bg);
      color: var(--fg);
      font-weight: 600;
    }
    .stage-expand {
      font-size: 12px;
      font-weight: 500;
      color: var(--fg-muted);
      background: transparent;
      border: none;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 4px;
      padding: 4px 8px;
      flex-shrink: 0;
    }
    .stage-expand:hover { color: var(--fg); }

    /* Spacious Workspace: Airy Left Sidebar + 3-Column Bezel Grid */
    .workspace {
      max-width: 1440px;
      margin: 0 auto;
      padding: 46px 36px 108px;
      display: grid;
      grid-template-columns: 272px minmax(0, 1fr);
      gap: 56px;
      align-items: start;
    }
    .sidebar {
      position: sticky;
      top: 84px;
      display: flex;
      flex-direction: column;
      gap: 24px;
    }
    .search-box {
      position: relative;
      display: flex;
      align-items: center;
    }
    .search-svg {
      position: absolute;
      left: 12px;
      color: var(--fg-muted);
      pointer-events: none;
    }
    .search-input {
      width: 100%;
      height: 38px;
      padding: 0 30px 0 36px;
      border-radius: 9px;
      border: 1px solid var(--border);
      background: var(--card);
      color: var(--fg);
      font-size: 13px;
      outline: none;
      transition: border-color 0.15s ease;
    }
    .search-input::placeholder { color: var(--fg-muted); }
    .search-input:focus { border-color: var(--border-hover); }
    .kbd-slash {
      position: absolute;
      right: 10px;
      font-family: "JetBrains Mono", ui-monospace, monospace;
      font-size: 10.5px;
      color: var(--fg-muted);
      border: 1px solid var(--border);
      background: var(--bg-subtle);
      border-radius: 4px;
      padding: 0 5px;
      line-height: 17px;
      pointer-events: none;
    }
    .nav-group-label {
      font-size: 11px;
      font-weight: 600;
      letter-spacing: 0.06em;
      text-transform: uppercase;
      color: var(--fg-muted);
      padding: 0 12px;
      margin-bottom: 8px;
    }
    .side-nav {
      display: flex;
      flex-direction: column;
      gap: 6px;
    }
    .side-divider {
      height: 1px;
      background: var(--border);
      margin: 10px 12px;
    }
    .side-link {
      width: 100%;
      min-height: 42px;
      padding: 8px 14px;
      border-radius: 10px;
      border: none;
      background: transparent;
      color: var(--fg-secondary);
      font-size: 13.5px;
      font-weight: 500;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      text-align: left;
      transition: background 0.15s ease, color 0.15s ease;
    }
    .side-link:hover {
      background: var(--bg-subtle);
      color: var(--fg);
    }
    .side-link.active {
      background: var(--seg-bg);
      color: var(--fg);
      font-weight: 600;
    }
    .side-label {
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }
    .side-count {
      font-family: "JetBrains Mono", ui-monospace, monospace;
      font-size: 11px;
      color: var(--fg-muted);
      padding: 2px 7px;
      border-radius: 999px;
      background: var(--bg-subtle);
      flex-shrink: 0;
    }
    .side-link.active .side-count {
      background: var(--card);
      color: var(--fg-secondary);
    }

    /* Uncluttered Content Header & Spacious Grid */
    .content-head {
      display: flex;
      align-items: flex-start;
      justify-content: space-between;
      gap: 16px;
      margin-bottom: 24px;
    }
    .content-title {
      margin: 0;
      font-size: 19px;
      font-weight: 600;
      letter-spacing: -0.02em;
    }
    .content-sub {
      display: block;
      font-size: 13.5px;
      color: var(--fg-muted);
      margin-top: 6px;
      line-height: 1.5;
    }
    .result-count {
      font-family: "JetBrains Mono", ui-monospace, monospace;
      font-size: 12px;
      color: var(--fg-muted);
      padding-top: 3px;
      flex-shrink: 0;
    }

    .grid {
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 24px;
    }

    .bezel-card {
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 7px;
      cursor: pointer;
      display: flex;
      flex-direction: column;
      transition: transform 0.2s cubic-bezier(0.16, 1, 0.3, 1), border-color 0.18s ease, background 0.18s ease, box-shadow 0.2s ease;
    }
    .bezel-card:hover {
      background: var(--card-hover);
      border-color: var(--border-hover);
      transform: translateY(-2px);
      box-shadow: 0 18px 40px rgba(0, 0, 0, 0.22);
    }
    .thumb {
      position: relative;
      aspect-ratio: 16 / 9;
      border-radius: 9px;
      overflow: hidden;
      background: var(--bg-subtle);
    }
    .thumb img {
      width: 100%;
      height: 100%;
      object-fit: cover;
      display: block;
      transition: transform 0.35s cubic-bezier(0.16, 1, 0.3, 1);
    }
    .thumb-title {
      position: absolute;
      inset: 0;
      display: grid;
      place-items: center;
      padding: 8%;
      color: #fafafa;
      background: radial-gradient(ellipse at 90% 0%, color-mix(in srgb, var(--accent) 32%, transparent), transparent 75%), #111116;
      font-size: clamp(15px, 1.5vw, 22px);
      font-weight: 600;
      line-height: 1.2;
      text-align: center;
      text-wrap: balance;
    }
    .bezel-card:hover .thumb img { transform: scale(1.02); }
    .play-overlay {
      position: absolute;
      inset: 0;
      background: linear-gradient(to top, rgba(9, 9, 11, 0.58) 0%, transparent 48%);
      opacity: 0;
      transition: opacity 0.18s ease;
      display: flex;
      align-items: flex-end;
      justify-content: space-between;
      padding: 10px;
    }
    .bezel-card:hover .play-overlay { opacity: 1; }
    .play-chip {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      padding: 4px 9px;
      border-radius: 6px;
      background: rgba(9, 9, 11, 0.82);
      backdrop-filter: blur(8px);
      color: #fafafa;
      font-size: 11px;
      font-weight: 500;
      border: 1px solid rgba(255, 255, 255, 0.16);
    }
    .card-info {
      padding: 12px 9px 8px;
      display: flex;
      flex-direction: column;
      gap: 6px;
    }
    .card-row-1 {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
    }
    .card-name {
      font-size: 14px;
      font-weight: 600;
      letter-spacing: -0.015em;
      color: var(--fg);
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }
    .card-action {
      flex-shrink: 0;
      height: 24px;
      padding: 0 8px;
      border-radius: 6px;
      border: 1px solid var(--border);
      background: var(--bg-subtle);
      color: var(--fg-muted);
      font-size: 11px;
      font-weight: 500;
      cursor: pointer;
      transition: all 0.14s ease;
    }
    .card-action:hover {
      color: var(--fg);
      border-color: var(--border-hover);
      background: var(--seg-bg);
    }
    .card-summary {
      margin: 0;
      font-size: 12.5px;
      line-height: 1.5;
      color: var(--fg-muted);
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }
    .benchmark-badge {
      align-self: flex-start;
      max-width: 100%;
      margin-top: 4px;
      padding: 5px 9px;
      border-radius: 8px;
      border: 1px solid var(--border);
      background: var(--bg-subtle);
      color: var(--fg-secondary);
      font-size: 12px;
      font-weight: 500;
      line-height: 1.5;
      overflow-wrap: anywhere;
    }
    .benchmark-badge:hover, .benchmark-badge:focus-visible {
      color: var(--fg);
      border-color: var(--border-hover);
    }
    .benchmark-badge.dev-origin-badge {
      opacity: 0.78;
      cursor: default;
    }

    @media (max-width: 1180px) {
      .grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    }
    @media (max-width: 980px) {
      .topbar { padding: 0 20px; }
      .brand-tag { display: none; }
      .hero {
        grid-template-columns: minmax(0, 1fr);
        gap: 28px;
        padding: 32px 20px;
      }
      .workspace {
        grid-template-columns: minmax(0, 1fr);
        gap: 24px;
        padding: 24px 20px 80px;
      }
      .sidebar { position: static; gap: 14px; }
      .nav-group-label, .side-divider { display: none; }
      .side-nav {
        flex-direction: row;
        overflow-x: auto;
        padding-bottom: 4px;
        gap: 8px;
        scrollbar-width: none;
      }
      .side-nav::-webkit-scrollbar { display: none; }
      .side-link {
        width: auto;
        flex-shrink: 0;
        min-height: 34px;
        padding: 0 12px;
        border: 1px solid var(--border);
        background: var(--card);
        font-size: 12.5px;
      }
      .side-link.active {
        background: var(--primary-bg);
        color: var(--primary-fg);
        border-color: var(--primary-bg);
      }
      .side-link.active .side-count { background: transparent; color: inherit; opacity: 0.75; }
    }
    @media (max-width: 640px) {
      .grid { grid-template-columns: minmax(0, 1fr); }
    }

    .footer {
      border-top: 1px solid var(--border);
      max-width: 1440px;
      margin: 0 auto;
      padding: 28px 36px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 12px;
      font-size: 13px;
      color: var(--fg-muted);
    }

    /* Screening Room Modal */
    .backdrop {
      position: fixed;
      inset: 0;
      z-index: 100;
      background: rgba(5, 5, 8, 0.84);
      backdrop-filter: blur(16px);
      -webkit-backdrop-filter: blur(16px);
      display: none;
      align-items: center;
      justify-content: center;
      padding: 20px;
    }
    .backdrop.open { display: flex; }
    .dialog {
      width: min(1160px, 96vw);
      height: min(820px, 92vh);
      background: var(--card);
      border: 1px solid var(--border-hover);
      border-radius: 15px;
      display: flex;
      flex-direction: column;
      overflow: hidden;
      box-shadow: 0 32px 96px rgba(0, 0, 0, 0.65);
    }
    .dialog-bar {
      min-height: 54px;
      padding: 8px 16px 8px 20px;
      border-bottom: 1px solid var(--border);
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      flex-wrap: wrap;
    }
    .dialog-meta { display: flex; align-items: baseline; gap: 10px; min-width: 0; }
    .dialog-name { font-size: 15px; font-weight: 600; }
    .dialog-id { font-family: "JetBrains Mono", ui-monospace, monospace; font-size: 11.5px; color: var(--fg-muted); }
    .dialog-controls { display: flex; align-items: center; gap: 8px; }
    .segmented {
      display: inline-flex;
      align-items: center;
      padding: 3px;
      border-radius: 8px;
      background: var(--seg-bg);
      border: 1px solid var(--border);
    }
    .seg-item {
      height: 26px;
      padding: 0 11px;
      border-radius: 6px;
      border: none;
      background: transparent;
      color: var(--fg-secondary);
      font-size: 12px;
      font-weight: 500;
      cursor: pointer;
    }
    .seg-item.active {
      background: var(--seg-active);
      color: var(--fg);
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.18);
    }
    .close-btn {
      width: 32px;
      height: 32px;
      border-radius: 8px;
      border: 1px solid var(--border);
      background: transparent;
      color: var(--fg-secondary);
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
    }
    .close-btn:hover { color: var(--fg); border-color: var(--border-hover); }
    .stage-box {
      flex: 1;
      position: relative;
      background: #050507;
      display: flex;
      align-items: center;
      justify-content: center;
      overflow: hidden;
    }
    .stage-iframe { width: 100%; height: 100%; border: none; background: #050507; }
    .stage-video { width: 100%; height: 100%; max-width: 100%; max-height: 100%; display: none; background: #000; }
    .stage-spec {
      display: none;
      width: 100%;
      height: 100%;
      margin: 0;
      overflow-y: auto;
      padding: 28px 34px;
      background: var(--bg);
      color: var(--fg-secondary);
      font-family: "JetBrains Mono", ui-monospace, monospace;
      font-size: 12.5px;
      line-height: 1.65;
      white-space: pre-wrap;
    }
    .dialog-benchmark {
      padding: 10px 16px;
      border-top: 1px solid var(--border);
      font-size: 13px;
      line-height: 1.6;
      color: var(--fg-secondary);
      overflow-wrap: anywhere;
    }
    .dialog-benchmark a {
      color: var(--fg);
      text-decoration: underline;
      text-underline-offset: 3px;
    }
    .thumb-link {display:flex;align-items:center;gap:8px;text-decoration:none;font-size:13px;font-weight:600;color:var(--fg);white-space:nowrap}
    .thumb-link:hover {color:#dc8427}
    .thumb-link[hidden]{display:none}
    .thumb-link img {width:49px;aspect-ratio:16/9;object-fit:cover;border-radius:5px}
    #works{scroll-margin-top:58px}
    #works-mode{display:flex;align-items:center;gap:15px;flex:none}
    #works-mode .result-count{padding:0}
    .hero-section[hidden]{display:none}
    body.covers .workspace{padding-top:32px}
    body.covers .content-title{font-size:23px}
    body.covers .content-head{align-items:center}
    body.covers .content-sub{font-size:13px}
    a.cover-tile{color:inherit;text-decoration:none;padding:0;background:none;border:none;box-shadow:none}
    a.cover-tile .thumb{border-radius:12px;box-shadow:0 2px 8px #0001}
    a.cover-tile .card-info{display:flex;flex-direction:row;justify-content:space-between;align-items:center;gap:9px;padding:11px 1px 3px;min-width:0}
    .cover-tile .card-name{display:block;overflow:hidden;white-space:nowrap;text-overflow:ellipsis;font-size:14px}
    .cover-tile .edit-label{flex:none;font-size:12px;color:var(--fg-muted)}
    .cover-tile:hover .edit-label{color:var(--fg)}
    .cover-tile .thumb img{transition:transform .2s}
    .cover-tile:hover .thumb img{transform:scale(1.035)}
    #works main,.sidebar,.grid > *{min-width:0}
    @media(max-width:740px){.content-head{gap:10px;margin-bottom:18px}body.covers .content-title{font-size:19px}body.covers .content-sub{display:none}#works-mode{gap:10px}body.covers .workspace{padding-top:18px;gap:14px}.dialog-controls{width:100%;justify-content:space-between}.dialog-bar{padding:10px}.dialog-id{display:none}.dialog-controls .seg-item{padding:0 6px}.footer>div{flex-wrap:wrap;overflow-wrap:anywhere}}
    @media(max-width:370px){#works-mode .result-count{display:none}#m-cover img{width:34px!important}}
    .dialog-footer .prompt-field {min-width:0}
    @media(max-width:740px){#m-cover span,.brand .brand-tag{display:none}#m-cover img{width:50px}.nav-actions{gap:7px!important}.topbar{flex-wrap:wrap;gap:5px}}
    .topbar{justify-content:flex-start;gap:clamp(28px,4vw,68px)}
    #media-tabs{display:flex;align-items:stretch;gap:26px;height:100%}
    .media-tab{position:relative;font-size:14px;font-weight:600;display:inline-flex;align-items:center;gap:7px;border:0;background:none;padding:0 3px;cursor:pointer;color:var(--fg-muted);white-space:nowrap;appearance:none;-webkit-appearance:none}
    .media-tab svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:1.65;stroke-linejoin:round}
    .media-tab.active,.media-tab:hover{color:var(--fg)}
    .media-tab.active::after{content:"";position:absolute;bottom:0;left:0;right:0;height:3px;border-radius:4px 4px 0 0;background:#ffb525}
    .nav-actions{margin-left:auto;gap:7px}
    .nav-actions .gh-btn{position:relative;justify-content:center;width:35px;height:35px;padding:0;gap:0;color:var(--fg-secondary);background:transparent;flex:none}
    .gh-btn svg{width:18px;height:18px}
    .nav-actions .gh-btn:hover,.nav-actions .gh-btn:focus-visible{background:var(--seg-bg);color:var(--fg);opacity:1}
    .gh-btn span{position:absolute;right:0;top:calc(100% + 5px);font-size:12px;line-height:1.4;white-space:nowrap;pointer-events:none;visibility:hidden;border-radius:7px;padding:6px 9px;background:var(--primary-bg);color:var(--primary-fg)}
    .gh-btn:is(:hover,:focus-visible) span{visibility:visible}
    .media-tab:focus-visible,.gh-btn:focus-visible,.cover-tile:focus-visible{outline:2px solid #df990b;outline-offset:2px}
    @media(max-width:850px){.topbar{gap:18px;flex-wrap:nowrap}#media-tabs{gap:13px}.media-tab{font-size:13px}}
    @media(max-width:715px){.brand>span:not(.brand-mark),.media-tab svg{display:none}.topbar{gap:12px;padding:0 12px}#media-tabs{gap:8px}.media-tab{padding:0 1px}.nav-actions{gap:3px!important}.nav-actions .gh-btn,.nav-actions .icon-btn{width:32px}.lang-select{max-width:86px;padding-left:7px;padding-right:20px;background-position:right 6px center}}
    @media(max-width:440px){.topbar{gap:8px;padding:0 9px}.nav-actions .lang-select{width:63px;font-size:11px}.media-tab{font-size:12px}.nav-actions .gh-btn{width:29px}#media-tabs{gap:8px}}
    @media(max-width:360px){.nav-actions .lang-select{width:43px;padding-right:3px;background-image:none}.nav-actions .gh-btn{width:26px}.topbar{padding:0 6px}.media-tab{font-size:11px}}
    .dialog-footer {
      padding: 12px 16px;
      border-top: 1px solid var(--border);
      background: var(--bg-subtle);
      display: flex;
      align-items: center;
      gap: 10px;
    }
    .prompt-field {
      flex: 1;
      height: 38px;
      padding: 0 12px;
      border-radius: 8px;
      border: 1px solid var(--border);
      background: var(--card);
      color: var(--fg);
      font-family: "JetBrains Mono", ui-monospace, monospace;
      font-size: 12px;
      outline: none;
    }
    .primary-btn {
      height: 38px;
      padding: 0 16px;
      border-radius: 8px;
      border: none;
      background: var(--primary-bg);
      color: var(--primary-fg);
      font-size: 12.5px;
      font-weight: 600;
      cursor: pointer;
      white-space: nowrap;
    }
  </style>
  <link rel="stylesheet" href="./thumbnails/gallery.css?v=8">
</head>
<body>
  <div class="topbar-wrap">
    <header class="topbar">
      <a class="brand" href="./index.html" aria-label="Explainer Video">
        <span class="brand-mark">
          <svg width="12" height="12" viewBox="0 0 16 16" fill="currentColor"><path d="M4.5 2.8a1 1 0 0 1 1.52-.85l8 5.2a1 1 0 0 1 0 1.7l-8 5.2A1 1 0 0 1 4.5 13.2V2.8Z"/></svg>
        </span>
        <span>Explainer Video</span>
        <span class="brand-tag">MIT · ${styleCount}</span>
      </a>
      <nav id="media-tabs">
            <button class="media-tab" type="button" id="go-video"><svg viewBox="0 0 20 20"><rect x="1.8" y="3.25" width="16.4" height="13.5" rx="3"/><path d="M8 7l5 3-5 3z" fill="currentColor"/></svg><span>Videos</span></button>
            <button class="media-tab" type="button" id="go-thumb"><svg viewBox="0 0 20 20"><rect x="1.8" y="3.25" width="16.4" height="13.5" rx="3"/><path d="M2 14l5-5 4 4 3-3 4 4"/><circle cx="13.5" cy="7" r="1"/></svg><span>Thumbnails</span></button>
          </nav>
      <div class="nav-actions">
        <select class="lang-select" id="lang-select" aria-label="Language"></select>
        <button class="icon-btn" id="theme-btn" type="button" aria-label="Toggle theme">
          <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/></svg>
        </button>
        <a class="gh-btn" aria-label="Telegram community" href="https://t.me/explainerskill" target="_blank" rel="noopener">
          <svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor"><path d="M9.78 18.65l.28-4.23 7.68-6.92c.34-.31-.07-.46-.52-.19L7.74 13.3 3.64 12c-.88-.25-.89-.86.2-1.3l15.97-6.16c.73-.33 1.43.18 1.15 1.3l-2.72 12.81c-.19.91-.74 1.13-1.5.71L12.6 16.3l-1.99 1.93c-.23.23-.42.42-.83.42z"/></svg>
          <span>Community</span>
        </a>
        <a class="gh-btn" aria-label="GitHub" href="https://github.com/doorlessai/explainer-video" target="_blank" rel="noopener">
          <svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor"><path d="M12 .5C5.65.5.5 5.65.5 12c0 5.09 3.29 9.4 7.86 10.92.58.11.79-.25.79-.56 0-.28-.01-1.02-.02-2-3.2.7-3.88-1.54-3.88-1.54-.52-1.33-1.28-1.68-1.28-1.68-1.05-.71.08-.7.08-.7 1.16.08 1.77 1.19 1.77 1.19 1.03 1.76 2.7 1.25 3.36.96.1-.75.4-1.25.73-1.54-2.55-.29-5.24-1.28-5.24-5.68 0-1.26.45-2.28 1.19-3.09-.12-.29-.52-1.46.11-3.05 0 0 .97-.31 3.18 1.18a11.1 11.1 0 0 1 5.8 0c2.2-1.49 3.17-1.18 3.17-1.18.63 1.59.23 2.76.11 3.05.74.81 1.19 1.83 1.19 3.09 0 4.41-2.69 5.39-5.26 5.67.41.36.78 1.06.78 2.14 0 1.55-.01 2.79-.01 3.17 0 .31.21.68.8.56A11.51 11.51 0 0 0 23.5 12C23.5 5.65 18.35.5 12 .5Z"/></svg>
          <span>GitHub</span>
        </a>
      </div>
    </header>
  </div>

  <section class="hero-section">
    <div class="hero">
      <div class="hero-copy">
        <div class="status-pill">
          <span class="status-dot"></span>
          <span id="hero-pill">${SITE_PACKS.en.pill}</span>
        </div>
        <h1 id="hero-h1">${SITE_PACKS.en.h1}</h1>
        <p class="hero-desc" id="hero-desc">${SITE_PACKS.en.desc}</p>

        <div class="quick-card">
          <div class="quick-tabs">
            <button class="quick-tab active" id="qtab-agent" type="button"></button>
            <button class="quick-tab" id="qtab-cli" type="button"></button>
          </div>
          <div class="quick-pane" id="qpane-agent">
            <div class="code-row">
              <div class="cli-code" id="agent-cmd-text"></div>
              <button class="copy-icon-btn" id="agent-copy" type="button" title="Copy">
                <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/></svg>
              </button>
            </div>
          </div>
          <div class="quick-pane" id="qpane-cli" style="display:none;">
            <div class="code-row">
              <div class="cli-code" id="cli-cmd-text">npx skills add doorlessai/explainer-video</div>
              <button class="copy-icon-btn" id="cli-copy" type="button" title="Copy">
                <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/></svg>
              </button>
            </div>
          </div>
        </div>
      </div>

      <div class="hero-stage-card">
        <div class="hero-stage-viewport" id="hero-viewport">
          <video id="hero-video" src="./trailer/launch-trailer-16x9.mp4" poster="./og-cover.png" preload="metadata" muted loop playsinline></video>
          <iframe id="hero-iframe" title="Featured Live 3D Stage"></iframe>
          <button class="sound-pill" id="hero-sound" type="button">
            <span id="hero-sound-label">Sound On</span>
          </button>
        </div>
        <div class="hero-stage-bar">
          <div class="stage-pills" id="stage-pills"></div>
          <button class="stage-expand" id="hero-open" type="button">
            <span id="hero-open-label">Expand</span>
            <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M7 17L17 7M7 7h10v10"/></svg>
          </button>
        </div>
      </div>
    </div>
  </section>

  <div class="workspace" id="works">
    <aside class="sidebar">
      <div class="search-box">
        <svg class="search-svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg>
        <input class="search-input" id="search" type="text" />
        <span class="kbd-slash">/</span>
      </div>
      <div>
        <div class="nav-group-label" id="cat-heading">Collections</div>
        <nav class="side-nav" id="side-nav"></nav>
      </div>
    </aside>

    <main>
      <div class="content-head">
        <div>
          <h2 class="content-title" id="grid-title"></h2>
          <span class="content-sub" id="grid-sub"></span>
        </div>
        <div id="works-mode">
          <span class="result-count" id="grid-count"></span>
          <div class="cover-density" id="cover-density" role="group" hidden>
            <button type="button" id="cover-compact"><svg aria-hidden="true" viewBox="0 0 18 18"><path d="M1 1h4v4H1zM7 1h4v4H7zM13 1h4v4h-4zM1 7h4v4H1zM7 7h4v4H7zM13 7h4v4h-4zM1 13h4v4H1zM7 13h4v4H7zM13 13h4v4h-4z"/></svg></button>
            <button type="button" id="cover-large"><svg aria-hidden="true" viewBox="0 0 18 18"><path d="M1 1h7v7H1zM10 1h7v7h-7zM1 10h7v7H1zM10 10h7v7h-7z"/></svg></button>
          </div>
        </div>
      </div>
      <div class="grid" id="grid"></div>
    </main>
  </div>

  <footer class="footer">
    <span>Explainer Video · MIT Open Source · $0 API Cost</span>
    <div style="display:flex;gap:18px;">
      <a href="https://x.com/AveryRunsAI/status/2129862667384897708" target="_blank" rel="noopener">X Guide ↗</a>
      <a href="https://x.com/AveryRunsAI" target="_blank" rel="noopener">@AveryRunsAI on X ↗</a>
      <a href="https://t.me/explainerskill" target="_blank" rel="noopener">Telegram Community ↗</a>
      <a href="https://github.com/doorlessai/stickman-video-director" target="_blank" rel="noopener">Stickman Video Director (11K+ ★) ↗</a>
      <a href="https://github.com/doorlessai/explainer-video" target="_blank" rel="noopener">github.com/doorlessai/explainer-video ↗</a>
    </div>
  </footer>

  <dialog id="cover-preview" aria-labelledby="cover-name" aria-describedby="cover-material">
    <div class="cover-bar">
      <h2 id="cover-name" aria-live="polite"></h2>
      <button type="button" id="cover-prev"><svg aria-hidden="true" viewBox="0 0 20 20"><path d="m12 5-5 5 5 5"/></svg></button>
      <span id="cover-position"></span>
      <button type="button" id="cover-next"><svg aria-hidden="true" viewBox="0 0 20 20"><path d="m8 5 5 5-5 5"/></svg></button>
      <button type="button" id="cover-close" autofocus><svg aria-hidden="true" viewBox="0 0 20 20"><path d="m5 5 10 10M5 15 15 5"/></svg></button>
    </div>
    <div class="cover-body"><div class="cover-example">
    <img id="cover-image" alt="" width="1280" height="720">
    <img id="cover-mock" hidden alt="">
    <div class="cover-foot">
      <div><strong id="cover-format"></strong><p id="cover-material"></p></div>
      <div class="cover-cta">
        <button type="button" id="cover-compare" hidden></button>
        <a id="cover-download" download><svg aria-hidden="true" viewBox="0 0 20 20"><path d="M10 2v10m-4-4 4 4 4-4M3 13v4h14v-4"/></svg><span></span></a>
        <button type="button" id="cover-use" aria-expanded="false" aria-controls="cover-brief"></button>
      </div>
    </div>
    </div>
    <section id="cover-brief" hidden aria-labelledby="brief-title">
      <h3 id="brief-title"></h3>
      <div class="cover-track"><button type="button" id="cover-skill" aria-pressed="true"></button><button type="button" id="cover-local" aria-pressed="false"></button></div>
      <div id="cover-task">
      <p id="brief-help"></p>
      <label><span id="brief-subject"></span><input type="text" id="cover-topic" maxlength="160" autocomplete="off"></label>
      <label><span id="brief-evidence"></span><textarea id="cover-fact" maxlength="450" rows="2"></textarea></label>
      </div>
      <div id="cover-typeset" hidden>
        <p id="cover-hint"></p>
        <input type="file" id="cover-upload" accept="image/jpeg,image/png,image/webp" hidden>
        <button type="button" id="cover-choose"></button>
        <button type="button" id="cover-plate" hidden></button>
        <button type="button" id="cover-try" hidden></button>
        <div id="cover-plates" hidden></div>
        <label><span id="cover-caption"></span><input type="text" id="cover-hook" maxlength="64" autocomplete="off"></label>
        <select id="cover-hooks" hidden></select>
        <label id="cover-anchor"><span></span><select id="cover-place"><option value="0"></option><option value="1"></option><option value="6"></option><option value="10"></option></select></label>
      </div>
      <div class="cover-size"><button type="button" aria-pressed="true">16:9</button><button type="button" aria-pressed="false">9:16</button></div>
      <details id="cover-instruction"><summary></summary><textarea readonly rows="7" id="cover-text"></textarea></details>
      <button id="cover-copy" type="button"></button>
      <button id="cover-export" type="button" hidden disabled></button>
      <p id="cover-result" role="status"></p>
    </section></div>
  </dialog>

  <div class="backdrop" id="modal-bg">
    <div class="dialog">
      <div class="dialog-bar">
        <div class="dialog-meta">
          <span class="dialog-name" id="m-title"></span>
          <span class="dialog-id" id="m-slug"></span>
        </div>
        <div class="dialog-controls">
          <a id="m-cover" class="thumb-link" hidden><img alt=""><span></span></a>
          <div class="segmented">
            <button class="seg-item" id="m-16" type="button">16:9</button>
            <button class="seg-item" id="m-9" type="button">9:16</button>
            <button class="seg-item" id="m-mp4" type="button" style="display:none;">HD Video</button>
            <button class="seg-item" id="m-spec" type="button">Spec</button>
          </div>
          <button class="close-btn" id="m-close" type="button" aria-label="Close">
            <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M18 6 6 18M6 6l12 12"/></svg>
          </button>
        </div>
      </div>
      <div class="stage-box">
        <iframe class="stage-iframe" id="m-frame" title="Live 60fps Preview"></iframe>
        <video class="stage-video" id="m-video" controls playsinline></video>
        <pre class="stage-spec" id="m-spec-view"></pre>
      </div>
      <section class="dialog-benchmark" id="m-benchmark" hidden></section>
      <div class="dialog-footer">
        <input class="prompt-field" id="m-prompt" type="text" spellcheck="false" />
        <button class="primary-btn" id="m-copy" type="button">Copy prompt</button>
      </div>
    </div>
  </div>

  <script src="./thumbnails/cases.js?v=6"></script>
  <script src="./thumbnails/recipes.js?v=7"></script>
  <script src="./thumbnails/engine.js?v=8"></script>
  <script src="./thumbnails/tryout.js?v=8"></script>
  <script src="./thumbnails/gallery.js?v=8"></script>
  <script src="./styles-data.js"></script>
  <script>
    const DATA = window.EXPLAINER_GALLERY_DATA || { stations: [], styles: [] };
    const LOCALES = ${JSON.stringify(LOCALES)};
    const PACKS = ${JSON.stringify(SITE_PACKS)};

    function resolveInitialLang() {
      const raw = (new URLSearchParams(window.location.search).get("lang") || "").trim();
      if (raw === "zh" || raw === "zh-CN" || raw === "cn") return "zh-CN";
      if (raw === "pt" || raw === "pt-BR") return "pt-BR";
      if (PACKS[raw]) return raw;
      const nav = (navigator.language || "").toLowerCase();
      if (nav.startsWith("zh")) return "zh-CN";
      if (nav.startsWith("ja")) return "ja";
      if (nav.startsWith("ko")) return "ko";
      if (nav.startsWith("es")) return "es";
      if (nav.startsWith("pt")) return "pt-BR";
      if (nav.startsWith("fr")) return "fr";
      if (nav.startsWith("tr")) return "tr";
      if (nav.startsWith("id")) return "id";
      return "en";
    }

    const SHOWCASE_IDS = [
      "trailer",
      "vox-halftone",
      "kurzgesagt-cosmos",
      "wealth-scale-skyscraper",
      "macbook-3d-showcase",
    ];

    function encodePayloadParam(obj) {
      try {
        const bytes = new TextEncoder().encode(JSON.stringify(obj));
        let bin = "";
        bytes.forEach((b) => { bin += String.fromCharCode(b); });
        return btoa(bin).replaceAll("+", "-").replaceAll("/", "_").replaceAll("=", "");
      } catch {
        return "";
      }
    }

    const state = {
      lang: resolveInitialLang(),
      station: DATA.stations.find((st) => "#" + st.id === window.location.hash)?.id || "all",
      query: "",
      showCovers: location.hash === "#thumbnails",
      quickTab: "agent",
      heroId: "trailer",
      customPayload: null,
      activeStyle: null,
      modalMode: "16:9",
      mp4Url: null,
      isTrailerModal: false,
    };

    function T() { return PACKS[state.lang] || PACKS.en; }
    function isZh() { return state.lang === "zh-CN"; }

    // Populate language selector
    const langSelect = document.getElementById("lang-select");
    LOCALES.forEach((l) => {
      const opt = document.createElement("option");
      opt.value = l.code;
      opt.textContent = l.label;
      langSelect.appendChild(opt);
    });
    langSelect.value = state.lang;
    langSelect.onchange = (e) => {
      state.lang = e.target.value;
      const url = new URL(window.location.href);
      if (state.lang === "en") url.searchParams.delete("lang");
      else url.searchParams.set("lang", state.lang);
      window.history.replaceState({}, "", url.toString());
      render();
      if (document.getElementById("modal-bg").classList.contains("open")) updateModal();
    };

    function promptFor(s, aspect = "16:9") {
      const map = {
        "zh-CN": \`用 explainer-video 的 \${s.id}（\${s.titleZh}）风格做一支 \${aspect} 视频，主题：\${s.demoTitleZh}\`,
        ja: \`explainer-video の \${s.id}（\${s.titleEn}）スタイルで \${aspect} 動画を作成：\${s.demoTitleEn}\`,
        ko: \`explainer-video의 \${s.id} (\${s.titleEn}) 스타일로 \${aspect} 영상을 제작해 줘: \${s.demoTitleEn}\`,
        fr: \`Avec explainer-video, crée une vidéo \${aspect} dans le style \${s.id} (\${s.titleEn}) sur : \${s.demoTitleEn}\`,
        "pt-BR": \`Usando explainer-video, crie um vídeo \${aspect} no estilo \${s.id} (\${s.titleEn}) sobre: \${s.demoTitleEn}\`,
        tr: \`explainer-video ile \${s.id} (\${s.titleEn}) stilinde \${aspect} bir video oluştur: \${s.demoTitleEn}\`,
        id: \`Gunakan explainer-video untuk membuat video \${aspect} dengan gaya \${s.id} (\${s.titleEn}) tentang: \${s.demoTitleEn}\`,
        es: \`Usando explainer-video, crea un video \${aspect} con el estilo \${s.id} (\${s.titleEn}) sobre: \${s.demoTitleEn}\`,
      };
      return map[state.lang] || \`Using explainer-video, create a \${aspect} video in the \${s.titleEn} (\${s.id}) style about: \${s.demoTitleEn}\`;
    }

    function syncHeroStage() {
      const t = T();
      const vid = document.getElementById("hero-video");
      const frame = document.getElementById("hero-iframe");
      const soundBtn = document.getElementById("hero-sound");
      const soundLbl = document.getElementById("hero-sound-label");

      if (state.showCovers) { vid.pause(); frame.src = "about:blank"; return; }
      if (state.heroId === "trailer") {
        frame.style.display = "none";
        frame.src = "about:blank";
        vid.style.display = "block";
        soundBtn.style.display = "inline-flex";
        soundLbl.textContent = vid.muted ? t.soundOn : t.soundOff;
        vid.play().catch(() => {});
      } else {
        vid.pause();
        vid.style.display = "none";
        soundBtn.style.display = "none";
        frame.style.display = "block";
        const qExtra = state.customPayload && (state.heroId === "macbook-3d-showcase" || state.heroId === "github-3d-skyline")
          ? \`&payload=\${encodePayloadParam(state.customPayload)}\`
          : "";
        const targetSrc = \`./demos/\${state.heroId}/index.html?aspect=16:9&hud=0\${qExtra}\`;
        if (frame.getAttribute("src") !== targetSrc) {
          frame.src = targetSrc;
        }
      }
    }

    function renderHeroPills() {
      const t = T();
      const wrap = document.getElementById("stage-pills");
      wrap.innerHTML = "";
      SHOWCASE_IDS.forEach((id) => {
        const b = document.createElement("button");
        b.type = "button";
        b.className = "stage-pill" + (state.heroId === id ? " active" : "");
        b.textContent = (t.showcase && t.showcase[id]) || id;
        b.onclick = () => {
          state.heroId = id;
          syncHeroStage();
          renderHeroPills();
        };
        wrap.appendChild(b);
      });
      document.getElementById("hero-open-label").textContent = t.inspect;
    }

    function benchmarkLink(url, label) {
      const link = document.createElement("a");
      link.href = url;
      link.target = "_blank";
      link.rel = "noopener noreferrer";
      link.textContent = label;
      return link;
    }

    function renderBenchmark(channel) {
      const section = document.getElementById("m-benchmark");
      section.replaceChildren();
      section.hidden = !channel;
      if (!channel) return;

      const heading = document.createElement("strong");
      heading.textContent = "Visual Benchmark";
      const credit = benchmarkLink(channel.url, channel.name + " (" + channel.handle + ")");
      section.append(heading, " · Inspired by ", credit);
      // Some benchmarks cite the channel itself instead of a specific video.
      if (channel.referenceVideo && channel.referenceVideo !== channel.url) {
        const video = benchmarkLink(channel.referenceVideo, channel.referenceTitle || "Reference video");
        section.append(document.createElement("br"), "▶ ", video);
      }
    }

    const coversUI = createCoverViewer();
    const coverIndex = new Map((window.ThumbCases || []).map(item => [item.slug,item]));
    for (const id of ["go-video","go-thumb"]) {
      document.getElementById(id).onclick = () => {
        state.showCovers = id === "go-thumb";
        try { history.replaceState(null,"",state.showCovers ? "#thumbnails" : "#videos"); } catch {}
        render();
        if (state.showCovers) window.scrollTo(0,0);
        else document.getElementById("works").scrollIntoView();
      };
    }
    function render() {
      const covers = state.showCovers;
      const t = T();
      const zh = isZh();
      document.body.classList.toggle("covers",covers);
      document.querySelector(".hero-section").hidden = covers;
      coversUI.configure(covers, zh);
      for (const [id,label,on] of [["go-video",zh?"视频模板":"Videos",!covers],["go-thumb",zh?"缩略图":"Thumbnails",covers]]) {
        const b = document.getElementById(id);
        b.querySelector("span").textContent = label;
        b.classList.toggle("active",on);
        b.setAttribute("aria-pressed",String(on));
      }
      const community = document.querySelector(".gh-btn");
      community.setAttribute("aria-label",zh ? "Telegram 社区" : "Telegram community");
      community.querySelector("span").textContent = community.getAttribute("aria-label");
      document.documentElement.lang = state.lang;
      langSelect.value = state.lang;

      document.getElementById("hero-pill").textContent = t.pill;
      document.getElementById("hero-h1").innerHTML = t.h1;
      document.getElementById("hero-desc").textContent = t.desc;
      document.getElementById("qtab-agent").textContent = t.tabAgent;
      document.getElementById("qtab-cli").textContent = t.tabCli;
      document.getElementById("qtab-agent").classList.toggle("active", state.quickTab === "agent");
      document.getElementById("qtab-cli").classList.toggle("active", state.quickTab === "cli");
      document.getElementById("qpane-agent").style.display = state.quickTab === "agent" ? "block" : "none";
      document.getElementById("qpane-cli").style.display = state.quickTab === "cli" ? "block" : "none";
      document.getElementById("agent-cmd-text").textContent = t.agentCmd;
      document.getElementById("search").placeholder = t.search;
      document.getElementById("cat-heading").textContent = t.categories;

      renderHeroPills();
      syncHeroStage();

      const featured = DATA.styles.filter((s) => s.featured);
      const benchmarks = DATA.styles.filter((s) => s.benchmarkChannel);
      const benchmarkLabel = "YouTube Benchmarks";
      const nav = document.getElementById("side-nav");
      nav.innerHTML = "";

      function addFilter(id, label, count) {
        const button = document.createElement("button");
        button.type = "button";
        button.className = "side-link" + (state.station === id ? " active" : "");
        button.setAttribute("aria-pressed", String(state.station === id));
        button.innerHTML = '<span class="side-label"></span><span class="side-count"></span>';
        button.querySelector(".side-label").textContent = label;
        button.querySelector(".side-count").textContent = count;
        button.onclick = () => { state.station = id; render(); };
        nav.appendChild(button);
      }

      if (featured.length) addFilter("featured", t.featuredNav, featured.length);
      addFilter("all", t.allNav, DATA.styles.length);
      addFilter("youtube", benchmarkLabel, benchmarks.length);

      const div = document.createElement("div");
      div.className = "side-divider";
      nav.appendChild(div);

      const stationLabel = (st) => t.stations?.[st.id] || (zh ? st.titleZh : st.titleEn);
      DATA.stations.forEach((st) => addFilter(st.id, stationLabel(st), st.styles.length));

      const activeSt = DATA.stations.find((st) => st.id === state.station);
      let selection = DATA.styles;
      let title = t.allTitle;
      if (state.station === "featured") {
        selection = featured;
        title = t.featuredTitle;
      } else if (state.station === "youtube") {
        selection = benchmarks;
        title = benchmarkLabel;
      } else if (activeSt) {
        selection = DATA.styles.filter((s) => s.station === activeSt.id);
        title = stationLabel(activeSt);
      }

      const q = state.query.trim().toLowerCase();
      const channelQuery = q.replace(/^@/, "");
      const matched = selection
        .filter((s) => {
          if (!q) return true;
          const channel = s.benchmarkChannel;
          if (channel && [channel.name, channel.handle].some((v) => v.toLowerCase().includes(channelQuery))) return true;
          if (q.startsWith("@")) return false;
          const item = coverIndex.get(s.id);
          return [item?.no, item?.topic, ...(item?.hooks || []), s.id, s.titleEn, s.titleZh, s.taglineEn, s.taglineZh, s.stationTitleEn, s.stationTitleZh, ...(s.tech || [])]
            .join(" ")
            .toLowerCase()
            .includes(q);
        })
        .sort((a, b) => {
          if (state.station === "all") {
            const ba = a.benchmarkChannel ? 0 : 1;
            const bb = b.benchmarkChannel ? 0 : 1;
            if (ba !== bb) return ba - bb;
          }
          if (state.station === "all" || state.station === "featured") {
            const fa = a.featured ? (a.featuredRank || 50) : 999 + (a.order || 0);
            const fb = b.featured ? (b.featuredRank || 50) : 999 + (b.order || 0);
            return fa - fb;
          }
          return (a.order || 0) - (b.order || 0);
        });

      document.getElementById("grid-title").textContent = title;
      document.getElementById("grid-sub").textContent = state.station === "featured" ? t.featuredSub : t.allSub;
      document.getElementById("grid-count").textContent = \`\${matched.length} \${t.countSuffix}\`;

      if (covers) {
        if (state.station === "all") document.getElementById("grid-title").textContent = zh ? "缩略图" : "Thumbnails";
        document.getElementById("search").placeholder = zh ? "搜索主题、文案或编号" : "Search topics, hooks or IDs";
        document.getElementById("grid-sub").textContent = zh ? "选一张喜欢的构图，换成你的视频主题，复制制作指令给 Skill。" : "Choose a composition and adapt it to your video with a prompt for the Skill.";
      }
      const grid = document.getElementById("grid");
      grid.innerHTML = "";

      const visibleCovers = [];
      matched.forEach((s) => {
        const item = coverIndex.get(s.id);
        if (covers && item) {
          grid.appendChild(coversUI.tile(visibleCovers, item, zh ? item.topic : s.titleEn));
          return;
        }
        const card = document.createElement("article");
        card.className = "bezel-card";
        const imgHtml = s.hasCard
          ? \`<img src="./cards/\${s.id}.webp" alt="\${s.titleEn}" loading="lazy" />\`
          : '<div class="thumb-title"></div>';
        const durStr = \`0:\${String(s.duration || 20).padStart(2, "0")}\`;

        card.innerHTML = \`
          <div class="thumb">
            \${imgHtml}
            <div class="play-overlay">
              <span class="play-chip">
                <svg width="9" height="9" viewBox="0 0 16 16" fill="currentColor"><path d="M4 2.5l10 5.5-10 5.5V2.5z"/></svg>
                <span>\${t.liveBadge}</span>
              </span>
              <span class="play-chip">\${durStr}</span>
            </div>
          </div>
          <div class="card-info">
            <div class="card-row-1">
              <span class="card-name">\${zh ? s.titleZh : s.titleEn}</span>
            </div>
            <p class="card-summary">\${zh ? s.taglineZh : s.taglineEn}</p>
          </div>
        \`;

        if (!s.hasCard) {
          const cover = card.querySelector(".thumb-title");
          cover.textContent = zh ? s.demoTitleZh : s.demoTitleEn;
          cover.style.setProperty("--accent", s.palette[1]);
        }
        if (s.benchmarkChannel) {
          const { url, handle, subscribersDisplay } = s.benchmarkChannel;
          const subs = subscribersDisplay ? " · " + subscribersDisplay : "";
          const badge = benchmarkLink(url, "▶ Inspired by " + handle + subs);
          badge.className = "benchmark-badge";
          badge.onclick = (event) => event.stopPropagation();
          card.querySelector(".card-info").appendChild(badge);
        } else {
          const badge = document.createElement("span");
          badge.className = "benchmark-badge dev-origin-badge";
          badge.textContent = zh ? "✦ 开发者 / 发布原创模板" : "✦ Dev / Launch Original";
          card.querySelector(".card-info").appendChild(badge);
        }
        card.onclick = () => openModal(s);
        grid.appendChild(card);
      });
    }

    function openTrailerModal() {
      state.isTrailerModal = true;
      state.activeStyle = {
        id: "launch-trailer",
        titleEn: "Official 100+ YouTube Styles Launch Trailer",
        titleZh: "100+ YouTube 爆款频道纯代码复刻官方宣传片",
        demoTitleEn: "${styleCount} Pure-Code Motion Worlds",
        demoTitleZh: "${styleCount} 款纯代码动态影像引擎",
        styleMd: "# Official 100+ YouTube Styles Launch Trailer\\n\\n40s studio-synced 102.86 BPM launch film: 3D Coverflow over 100+ waterfall -> interactive YouTube creator playlist + live 1-Prompt bar -> 100+ 3D ribbon wall finale (-14.01 LUFS).\\n\\nInstall Skill via skills.sh:\\n  npx skills add doorlessai/explainer-video",
      };
      state.mp4Url = "./trailer/launch-trailer-16x9.mp4";
      const mp4Btn = document.getElementById("m-mp4");
      mp4Btn.style.display = "inline-block";
      state.modalMode = "mp4";
      document.getElementById("m-prompt").value = T().agentCmd;
      document.getElementById("hero-video").pause();
      updateModal();
      document.getElementById("modal-bg").classList.add("open");
    }

    function openModal(style) {
      state.isTrailerModal = false;
      state.activeStyle = style;
      state.modalMode = "16:9";
      state.mp4Url = null;
      document.getElementById("m-mp4").style.display = "none";
      document.getElementById("m-prompt").value = promptFor(style, "16:9");
      document.getElementById("hero-video").pause();
      updateModal();
      document.getElementById("modal-bg").classList.add("open");
    }

    function updateModal() {
      const s = state.activeStyle;
      if (!s) return;
      const t = T();
      const zh = isZh();
      document.getElementById("m-title").textContent = zh ? s.titleZh : s.titleEn;
      document.getElementById("m-slug").textContent = s.id;
      const thumb = (window.ThumbCases || []).find((item) => item.slug === s.id);
      const cover = document.getElementById("m-cover");
      cover.hidden = !thumb || state.isTrailerModal;
      if (!cover.hidden) {
        cover.href = "./thumbnails/" + thumb.file;
        cover.setAttribute("aria-haspopup", "dialog");
        cover.onclick = event => coversUI.open(event, [{item: thumb, title: zh ? thumb.topic : s.titleEn}], 0);
        cover.querySelector("img").src = "./thumbnails/" + thumb.proof;
        cover.querySelector("span").textContent = cover.title = zh ? "查看封面" : "View cover";
        cover.setAttribute("aria-label",cover.title);
      }
      renderBenchmark(s.benchmarkChannel);
      document.getElementById("m-16").classList.toggle("active", state.modalMode === "16:9");
      document.getElementById("m-9").classList.toggle("active", state.modalMode === "9:16");
      document.getElementById("m-mp4").classList.toggle("active", state.modalMode === "mp4");
      document.getElementById("m-spec").classList.toggle("active", state.modalMode === "spec");
      document.getElementById("m-copy").textContent = t.copyPrompt;

      const frame = document.getElementById("m-frame");
      const video = document.getElementById("m-video");
      const spec = document.getElementById("m-spec-view");

      if (state.modalMode === "mp4" && state.mp4Url) {
        frame.style.display = "none";
        frame.src = "about:blank";
        spec.style.display = "none";
        video.style.display = "block";
        video.src = state.mp4Url;
        video.muted = false;
        video.play().catch(() => {});
      } else if (state.modalMode === "spec") {
        frame.style.display = "none";
        frame.src = "about:blank";
        video.pause();
        video.style.display = "none";
        spec.style.display = "block";
        spec.textContent = s.styleMd || "";
      } else {
        video.pause();
        video.removeAttribute("src");
        video.style.display = "none";
        spec.style.display = "none";
        frame.style.display = "block";
        const asp = state.modalMode === "9:16" ? "9:16" : "16:9";
        if (state.isTrailerModal) {
          frame.src = \`./trailer/index.html?aspect=\${encodeURIComponent(asp)}\`;
        } else {
          const pExtra = state.customPayload && (s.id === "macbook-3d-showcase" || s.id === "github-3d-skyline" || s.id === "cli-terminal-launch")
            ? \`&payload=\${encodePayloadParam(state.customPayload)}\`
            : "";
          frame.src = \`./demos/\${s.id}/index.html?aspect=\${encodeURIComponent(asp)}\${pExtra}\`;
          document.getElementById("m-prompt").value = promptFor(s, asp);
        }
      }
    }

    document.getElementById("qtab-agent").onclick = () => { state.quickTab = "agent"; render(); };
    document.getElementById("qtab-cli").onclick = () => { state.quickTab = "cli"; render(); };

    function flashCopy(btn, text) {
      navigator.clipboard.writeText(text);
      const old = btn.innerHTML;
      btn.innerHTML = '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="#10b981" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"/></svg>';
      setTimeout(() => { btn.innerHTML = old; }, 1200);
    }
    document.getElementById("agent-copy").onclick = (e) => flashCopy(e.currentTarget, T().agentCmd);
    document.getElementById("cli-copy").onclick = (e) => flashCopy(e.currentTarget, document.getElementById("cli-cmd-text").textContent);

    document.getElementById("hero-sound").onclick = (e) => {
      e.stopPropagation();
      const v = document.getElementById("hero-video");
      v.muted = !v.muted;
      if (!v.muted) v.play().catch(() => {});
      document.getElementById("hero-sound-label").textContent = v.muted ? T().soundOn : T().soundOff;
    };

    document.getElementById("hero-open").onclick = () => {
      if (state.heroId === "trailer") openTrailerModal();
      else {
        const s = DATA.styles.find((x) => x.id === state.heroId) || DATA.styles[0];
        if (s) openModal(s);
      }
    };
    document.getElementById("hero-viewport").onclick = () => {
      if (state.heroId === "trailer") openTrailerModal();
      else {
        const s = DATA.styles.find((x) => x.id === state.heroId) || DATA.styles[0];
        if (s) openModal(s);
      }
    };

    document.getElementById("m-close").onclick = () => {
      document.getElementById("modal-bg").classList.remove("open");
      document.getElementById("m-frame").src = "about:blank";
      const v = document.getElementById("m-video");
      v.pause();
      v.removeAttribute("src");
      if (state.heroId === "trailer") document.getElementById("hero-video").play().catch(() => {});
    };
    document.getElementById("modal-bg").onclick = (e) => {
      if (e.target.id === "modal-bg") document.getElementById("m-close").click();
    };
    document.getElementById("m-16").onclick = () => { state.modalMode = "16:9"; updateModal(); };
    document.getElementById("m-9").onclick = () => { state.modalMode = "9:16"; updateModal(); };
    document.getElementById("m-mp4").onclick = () => { state.modalMode = "mp4"; updateModal(); };
    document.getElementById("m-spec").onclick = () => { state.modalMode = "spec"; updateModal(); };

    document.getElementById("m-copy").onclick = (e) => {
      navigator.clipboard.writeText(document.getElementById("m-prompt").value);
      e.currentTarget.textContent = T().copied;
      setTimeout(() => { e.currentTarget.textContent = T().copyPrompt; }, 1200);
    };
    document.getElementById("theme-btn").onclick = () => {
      const root = document.documentElement;
      root.dataset.theme = root.dataset.theme === "dark" ? "light" : "dark";
    };
    document.getElementById("search").oninput = (e) => {
      state.query = e.target.value;
      render();
    };
    window.addEventListener("keydown", (e) => {
      if (coversUI.isOpen()) return;
      if (e.key === "/" && document.activeElement.tagName !== "INPUT") {
        e.preventDefault();
        document.getElementById("search").focus();
      } else if (e.key === "Escape" && document.getElementById("modal-bg").classList.contains("open")) {
        document.getElementById("m-close").click();
      }
    });

    render();
    const params = new URLSearchParams(location.search);
    const pickedCover = params.get("cover");
    if (state.showCovers && pickedCover) {
      const tile = Array.from(document.querySelectorAll(".cover-tile")).find(t => t.dataset.no === pickedCover);
      if (tile) {
        tile.click();
        if (params.get("preview") !== "1") document.getElementById("cover-use").click();
        if (pickedCover === "014" && params.get("demo") === "1") {
          document.getElementById("cover-local").click();
          document.getElementById("cover-try").click();
        } else if (params.get("edit") === "1" && !document.getElementById("cover-plate").hidden) {
          document.getElementById("cover-local").click();
          document.getElementById("cover-plate").click();
        }
      }
    }
    if (location.hash === "#videos") requestAnimationFrame(() => document.getElementById("works").scrollIntoView());
  </script>
</body>
</html>
`;
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  buildGallerySite();
}
