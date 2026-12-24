#!/usr/bin/env node
// explainer-video · scripts/build-catalog.mjs
// Generates `styles/INDEX.md` and `skills/explainer-video/references/style-catalog.md`
// from `styles/<id>/style.json`.

import fs from "node:fs";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const REPO_ROOT = path.resolve(__dirname, "../..");

export function loadAllStyles() {
  const stylesDir = path.join(REPO_ROOT, "styles");
  const dirs = fs.readdirSync(stylesDir, { withFileTypes: true }).filter((d) => d.isDirectory());
  const list = [];
  for (const d of dirs) {
    const p = path.join(stylesDir, d.name, "style.json");
    if (!fs.existsSync(p)) continue;
    const meta = JSON.parse(fs.readFileSync(p, "utf-8"));
    list.push(meta);
  }
  list.sort((a, b) => (a.order || 999) - (b.order || 999));
  return list;
}

export function groupByStation(styles) {
  const map = new Map();
  for (const s of styles) {
    if (!map.has(s.station)) {
      map.set(s.station, {
        id: s.station,
        titleEn: s.stationTitleEn,
        titleZh: s.stationTitleZh,
        styles: [],
      });
    }
    map.get(s.station).styles.push(s);
  }
  return Array.from(map.values());
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const styles = loadAllStyles();
  const stations = groupByStation(styles);

  let indexMd = `# Style Index · 100+ YouTube 3D & Animation Styles and Developer 3D Launches\n\n`;
  indexMd += `> **${styles.length} deterministic templates across ${stations.length} categories**. Render **16:9 YouTube** and **9:16 Shorts** in pure code at **$0 AI generation cost**. Generated from \`styles/*/style.json\`.\n\n`;

  for (const st of stations) {
    indexMd += `## ${st.id.slice(0, 2)} · ${st.titleEn} (${st.titleZh})\n\n`;
    indexMd += `| # | Slug | Style (EN / 中文) | Demo Film | Best For | BGM | YouTube Benchmark |\n`;
    indexMd += `| :---: | :--- | :--- | :--- | :--- | :--- | :--- |\n`;
    for (const s of st.styles) {
      const channel = s.benchmarkChannel;
      const subscribers = channel?.subscribersDisplay;
      const cells = [
        String(s.order).padStart(2, "0"),
        `[\`${s.id}\`](${s.id}/STYLE.md)`,
        `**${s.titleEn}**<br>${s.titleZh}`,
        `*${s.demoTitleEn}*`,
        (s.bestForEn || []).slice(0, 2).join(", "),
        `\`${s.bgm}\``,
        channel ? channel.handle + (subscribers ? ` (${subscribers})` : "") : "-",
      ];
      indexMd += `| ${cells.map((cell) => cell.replaceAll("|", "\\|")).join(" | ")} |\n`;
    }
    indexMd += `\n`;
  }

  fs.writeFileSync(path.join(REPO_ROOT, "styles/INDEX.md"), indexMd, "utf-8");
  fs.mkdirSync(path.join(REPO_ROOT, "skills/explainer-video/references"), { recursive: true });
  fs.writeFileSync(
    path.join(REPO_ROOT, "skills/explainer-video/references/style-catalog.md"),
    indexMd.replace(/\(\.\//g, "(../../../styles/").replace(/\]\(([a-z0-9-]+)\/STYLE\.md\)/g, "](../../../styles/$1/STYLE.md)"),
    "utf-8"
  );

  console.log(`Generated styles/INDEX.md and references/style-catalog.md (${styles.length} styles across ${stations.length} stations).`);
}
