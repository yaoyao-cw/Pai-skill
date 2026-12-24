#!/usr/bin/env node
/**
 * explainer-video · scripts/build-readmes.mjs
 * Generates the high-converting, SEO-optimized 9-language README suite:
 *   README.md, README.en.md, README.zh-CN.md, README.ja.md, README.ko.md,
 *   README.fr.md, README.pt-BR.md, README.tr.md, README.id.md, README.es.md
 */

import fs from "node:fs";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { loadAllStyles, groupByStation } from "./build-catalog.mjs";
import { LOCALES, SITE_PACKS, README_PACKS } from "./i18n-packs.mjs";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const REPO_ROOT = path.resolve(__dirname, "../..");
const PAGES_ASSET_BASE = "https://doorlessai.github.io/explainer-video";

function escapeHtml(value) {
  return value.replaceAll("&", "&amp;").replaceAll("<", "&lt;").replaceAll(">", "&gt;").replaceAll('"', "&quot;");
}

function buildThemedPicture(darkUrl, lightUrl, alt) {
  return `<picture>\n    <source media="(prefers-color-scheme: dark)" srcset="${darkUrl}" />\n    <source media="(prefers-color-scheme: light)" srcset="${lightUrl}" />\n    <img src="${lightUrl}" width="100%" alt="${alt}" />\n  </picture>`;
}

function buildLangBar(activeLocale) {
  const fromRoot = activeLocale === "en";
  return LOCALES.map((l) => {
    if (l.code === activeLocale) return `**${l.label}**`;
    if (l.code === "en") return `[${l.label}](../../README.md)`;
    const target = fromRoot ? `docs/i18n/README.${l.code}.md` : `README.${l.code}.md`;
    return `[${l.label}](${target})`;
  }).join(" · ");
}

function buildStyleGrid(stylesList, locale, galleryUrl, repoRel = "") {
  const useZh = locale === "zh-CN";
  let html = `<table width="100%">\n`;
  for (let i = 0; i < stylesList.length; i += 2) {
    html += `  <tr>\n`;
    for (let k = i; k < i + 2; k++) {
      if (k < stylesList.length) {
        const s = stylesList[k];
        const title = escapeHtml(useZh ? s.titleZh : s.titleEn);
        const tagline = escapeHtml(useZh ? s.taglineZh : s.taglineEn);
        html += `    <td width="50%" valign="top">\n`;
        if (s.hasCard) {
          html += `      <a href="${galleryUrl}"><img src="${PAGES_ASSET_BASE}/cards/${s.id}.webp" width="100%" alt="${title}" /></a><br/>\n`;
        } else {
          const demo = escapeHtml(useZh ? s.demoTitleZh : s.demoTitleEn);
          html += `      <a href="${PAGES_ASSET_BASE}/demos/${s.id}/index.html">▶ ${demo}</a><br/>\n`;
        }
        html += `      <a href="${repoRel}styles/${s.id}/STYLE.md"><b>${title}</b></a><br/>\n`;
        html += `      <sub>${tagline}</sub>`;
        if (s.benchmarkChannel) {
          const { url, handle, subscribersDisplay } = s.benchmarkChannel;
          const link = `<a href="${escapeHtml(url)}">${escapeHtml(handle)}</a>`;
          const subs = subscribersDisplay && escapeHtml(subscribersDisplay);
          const credit = useZh
            ? `视觉对标 ${link}${subs ? `（${subs} 订阅）` : ""}`
            : `Inspired by ${link}${subs ? ` (${subs})` : ""}`;
          html += `<br/>\n      <sub>${credit}</sub>`;
        }
        html += "\n";
        html += `    </td>\n`;
      } else {
        html += `    <td width="50%"></td>\n`;
      }
    }
    html += `  </tr>\n`;
  }
  html += `</table>\n\n`;
  return html;
}

const README_TOP12_IDS = [
  "desktop-stickman-studio",
  "kurzgesagt-cosmos",
  "teded-editorial-cutout",
  "vox-halftone",
  "llm-transformer-3d",
  "geopolitics-chokepoint",
  "lemmino-noir-dossier",
  "fern-3d-crime-room",
  "machine-cutaway-3d",
  "3d-globe-network",
  "branch-hardware-3d",
  "wealth-scale-skyscraper",
];

function buildLocaleReadme(locale, styles, stations) {
  const pack = README_PACKS[locale] || README_PACKS.en;
  const sitePack = SITE_PACKS[locale] || SITE_PACKS.en;
  const useZhAssets = locale === "zh-CN";
  const assetLang = useZhAssets ? "zh" : "en";
  const repoRel = locale === "en" ? "" : "../../";
  const galleryUrl = locale === "en" ? `${PAGES_ASSET_BASE}/` : `${PAGES_ASSET_BASE}/?lang=${locale}`;

  const byId = new Map(styles.map((s) => [s.id, s]));
  const featured = README_TOP12_IDS.map((id) => byId.get(id)).filter(Boolean);

  const featuredBlock =
    featured.length > 0
      ? `${pack.featuredHeading}\n\n${pack.featuredQuote}\n\n` + buildStyleGrid(featured, locale, galleryUrl, repoRel) + `---\n\n`
      : "";

  const sponsorUrlHtml = "https://renoise.ai/?utm_medium=github&amp;utm_source=explainer-video-chen-202612";
  const openSpeakerUrlHtml = "https://openspeaker.ai/?r=403259&amp;s=explainer";
  const openSpeakerRow = pack.sponsorOpenSpeakerHtml
    ? `\n<tr>\n<td width="140" align="center" valign="middle"><a id="sponsor-openspeaker"></a><a href="${openSpeakerUrlHtml}"><img src="${PAGES_ASSET_BASE}/readme/sponsors/openspeaker.png" alt="OpenSpeaker" width="64"><br><strong>OpenSpeaker</strong></a></td>\n<td>${pack.sponsorOpenSpeakerHtml}</td>\n</tr>`
    : "";
  const sponsorBlock = pack.sponsorRenoiseHtml
    ? `<!-- project-sponsor:start -->\n<a id="project-sponsor"></a>\n\n#### ${pack.sponsorHeading} · [${pack.sponsorSupportCta}](https://telegram.me/CrazyKaomei)\n\n<table>\n<tr>\n<td width="140" align="center" valign="middle"><a id="sponsor-renoise"></a><a href="${sponsorUrlHtml}"><img src="${PAGES_ASSET_BASE}/readme/sponsors/renoise.png" alt="Renoise" width="64"><br><strong>Renoise</strong></a></td>\n<td>${pack.sponsorRenoiseHtml}</td>\n</tr>${openSpeakerRow}\n</table>\n\n<!-- project-sponsor:end -->\n\n---\n\n`
    : "";

  let stationBlocks = "";
  for (let i = 0; i < stations.length; i++) {
    const st = stations[i];
    const num = String(i + 1).padStart(2, "0");
    const label = (sitePack.stations && sitePack.stations[st.id]) || (useZhAssets ? st.titleZh : st.titleEn);
    const handles = st.styles
      .filter((s) => s.benchmarkChannel?.handle)
      .sort((a, b) => (b.benchmarkChannel.subscribers || 0) - (a.benchmarkChannel.subscribers || 0))
      .slice(0, 3)
      .map((s) => escapeHtml(s.benchmarkChannel.handle));
    if (handles.length === 0) {
      handles.push(useZhAssets ? "3D MacBook" : "3D MacBook", useZhAssets ? "空间毛玻璃" : "Spatial Glass", useZhAssets ? "开源天际线" : "Commit Skyline");
    } else if (st.id === "08-creative-brand") {
      handles.push(useZhAssets ? "液态毛玻璃" : "Liquid Glass");
    }
    const highlights = handles.join(" · ");
    const banner = st.styles.every((s) => s.hasCard)
      ? buildThemedPicture(
          `${PAGES_ASSET_BASE}/readme/stations/${st.id}-${assetLang}-dark.webp`,
          `${PAGES_ASSET_BASE}/readme/stations/${st.id}-${assetLang}-light.webp`,
          `${num} · ${label}`
        )
      : `<img src="${PAGES_ASSET_BASE}/logo.svg" width="18" alt="" /> ${st.styles.length} ${sitePack.countSuffix} · ${pack.nav[0]}`;

    stationBlocks += `<a id="${st.id}"></a>\n<details>\n`;
    stationBlocks += `<summary><b>${num} · ${escapeHtml(label)}</b> &nbsp;<code>${st.styles.length} ${escapeHtml(sitePack.countSuffix)}</code> &nbsp;<sub>${highlights}</sub></summary>\n\n<br/>\n\n`;
    stationBlocks += `<p align="center">\n  <a href="${galleryUrl}#${st.id}">\n  ${banner}\n  </a>\n</p>\n\n`;
    stationBlocks += buildStyleGrid(st.styles, locale, galleryUrl, repoRel);
    stationBlocks += `</details>\n\n`;
  }

  const faqBlocks = pack.faqs
    .map(([q, a], idx) => `<details${idx < 2 ? " open" : ""}>\n<summary><b>${q}</b></summary>\n\n${a}\n\n</details>`)
    .join("\n\n");

  const badgesBar = `<p align="center">
  <a href="https://github.com/doorlessai/explainer-video/stargazers"><img src="https://img.shields.io/github/stars/doorlessai/explainer-video?style=flat-square&logo=github&color=18181b" alt="GitHub Stars" /></a>
  <a href="#styles"><img src="https://img.shields.io/badge/YouTube_Styles-100%2B-ef4444?style=flat-square&logo=youtube&logoColor=white" alt="100+ YouTube Styles" /></a>
  <a href="${repoRel}LICENSE"><img src="https://img.shields.io/badge/License-MIT-16a34a?style=flat-square" alt="MIT License" /></a>
</p>`;

  return `<div align="center">

${buildLangBar(locale)}

# Explainer Video

**${pack.studioLead}**

${badgesBar}

${pack.workflowLine}

<br/>

${pack.studioSub}

[${pack.nav[1]}](#quick-start) · [${pack.guideNav}](https://x.com/AveryRunsAI/status/2129862667384897708) · [${pack.nav[2]}](#styles) · [${pack.nav[3]}](#faq) · [${pack.nav[5]}](#community)

[**${pack.watchWithSound}**](${galleryUrl})

<br/>

<a href="${galleryUrl}">
  <img src="${PAGES_ASSET_BASE}/readme/trailer-hero.webp" width="100%" alt="Explainer Video — Official Launch Trailer" />
</a>

</div>

---

${pack.whyHeading}

${pack.whyTable}

---

${featuredBlock}${sponsorBlock}<a id="quick-start"></a>

${pack.quickHeading}

${pack.quickIntro}

${pack.step1Title}

${pack.step1Desc}

\`\`\`text
${pack.installPrompt}
\`\`\`

${pack.skillsShDesc}

\`\`\`bash
npx skills add doorlessai/explainer-video
\`\`\`

${pack.step2Title}

**${pack.promptYoutubeLabel}**

\`\`\`text
${pack.createPrompt}
\`\`\`

**${pack.promptLaunchLabel}**

\`\`\`text
${pack.launchCreatePrompt}
\`\`\`

<details>
<summary><b>${pack.manualDetailsSummary}</b></summary>

\`\`\`bash
# One-line CLI install via skills.sh (Claude Code / Codex / Cursor / Antigravity)
npx skills add doorlessai/explainer-video

# Or manual full-engine clone
git clone https://github.com/doorlessai/explainer-video.git
cd explainer-video
npm install

# Google Antigravity (loads Skill + Explainer Studio side-pane + director agent)
agy plugin install .

# Claude Code
ln -s "$PWD/skills/explainer-video" ~/.claude/skills/explainer-video

# OpenAI Codex / Cursor
ln -s "$PWD/skills/explainer-video" ~/.codex/skills/explainer-video
\`\`\`

</details>

---

<a id="styles"></a>

${pack.catalogHeading}

${pack.catalogIntro}

${stationBlocks}---

<a id="faq"></a>

${pack.faqHeading}

${faqBlocks}

---

<a id="community"></a>

${pack.communityHeading}

${pack.communityBody}

${pack.sisterText}

${pack.licenseHeading}

${pack.licenseText.replace("(LICENSE)", `(${repoRel}LICENSE)`)}
`;
}

export function buildReadmes() {
  const styles = loadAllStyles().map((s) => ({
    ...s,
    hasCard: fs.existsSync(path.join(REPO_ROOT, "docs/cards", `${s.id}.webp`)),
  }));
  const stations = groupByStation(styles);

  const i18nDir = path.join(REPO_ROOT, "docs/i18n");
  fs.mkdirSync(i18nDir, { recursive: true });

  const written = [];
  for (const loc of LOCALES) {
    const content = buildLocaleReadme(loc.code, styles, stations);
    if (loc.code === "en") {
      fs.writeFileSync(path.join(REPO_ROOT, "README.md"), content, "utf-8");
      written.unshift("README.md");
    } else {
      const relPath = path.join("docs/i18n", `README.${loc.code}.md`);
      fs.writeFileSync(path.join(REPO_ROOT, relPath), content, "utf-8");
      written.push(relPath);
    }
  }
  console.log(`Generated ${written.length} localized READMEs (${written.join(", ")}) for ${styles.length} styles.`);
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  buildReadmes();
}
