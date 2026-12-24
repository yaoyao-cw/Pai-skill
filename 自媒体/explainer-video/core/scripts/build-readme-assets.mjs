#!/usr/bin/env node
/**
 * explainer-video · scripts/build-readme-assets.mjs
 * Renders:
 * 1. Animated 4-act `.webp` preview cards (`assets/readme/cards/<id>.webp`).
 * 2. Minimalist Western editorial Station Header Banners (`assets/readme/stations/<station>-{en,zh}-{dark,light}.webp`).
 * 3. Architectural Dark & Light Hero Covers (`assets/readme/cover-{en,zh}-{dark,light}.webp`).
 */

import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { execFileSync } from "node:child_process";
import { fileURLToPath, pathToFileURL } from "node:url";
import { startStaticServer, REPO_ROOT } from "../render/server.mjs";
import { launchHeadlessBrowser } from "../render/browser.mjs";
import { loadAllStyles, groupByStation } from "./build-catalog.mjs";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const README_ASSETS = path.join(REPO_ROOT, "docs/readme");
const CARDS_DIR = path.join(REPO_ROOT, "docs/cards");
const STATIONS_DIR = path.join(README_ASSETS, "stations");

const STATION_SUBS = {
  "01-product-launch": {
    en: "3D hardware reveals, spatial UI walkthroughs, pricing magnets & MRR milestones",
    zh: "三维硬件实机揭幕、空间毛玻璃导览、高转化定价与增长里程碑",
  },
  "02-viral-shorts": {
    en: "Beat-synced hooks, social threads, quiz countdowns & 30-day trackers",
    zh: "黄金三秒钩子、社交媒体长帖、限时问答与 30 天实测榜",
  },
  "03-ai-tech": {
    en: "Autonomous AI pipelines, old-vs-new workflows, side-hustle ROI & stack blueprints",
    zh: "全自动 AI 工作流、新旧效率对比、副业回报横评与一人团队工具栈",
  },
  "04-documentary": {
    en: "Creator timelines, flight radar, 3D crime rooms & investigative evidence boards",
    zh: "网红兴衰时间线、飞行雷达、三维悬案还原与调查证据板",
  },
  "05-finance-maps": {
    en: "Compound growth, inflation, spotlight maps & shifting borders",
    zh: "复利增长、通胀、聚光灯地缘地图与国界变迁",
  },
  "06-science-3d": {
    en: "3D wealth skyscrapers, cell biology, black holes & machine cutaways",
    zh: "三维财富高塔对比、细胞生物学、黑洞引力透镜与机械剖面",
  },
  "07-courses-books": {
    en: "Illustrated history, ink essays, the 80/20 principle & domino chains",
    zh: "图说历史、极简随笔、二八法则与多米诺骨牌",
  },
  "08-creative-brand": {
    en: "Liquid glass, editorial cutouts, Swiss typography & fluid shaders",
    zh: "液态玻璃、剪纸插画、瑞士网格排版与流体着色器",
  },
};

function pngToWebp(inPng, outWebp, width = 0, quality = 90) {
  const py = `
import sys
from PIL import Image
im = Image.open(sys.argv[1]).convert("RGBA")
w = int(sys.argv[3])
if w > 0 and im.width != w:
    h = round(im.height * (w / im.width))
    im = im.resize((w, h), Image.Resampling.LANCZOS)
im.save(sys.argv[2], format="WEBP", quality=int(sys.argv[4]), method=4)
`;
  execFileSync("python3", ["-c", py, inPng, outWebp, String(width), String(quality)]);
}

function framesToAnimatedWebp(framesDir, outWebp, width = 600, durMs = 85) {
  const py = `
import glob, os, sys
from PIL import Image
files = sorted(glob.glob(os.path.join(sys.argv[1], "f_*.jpg")))
tw = int(sys.argv[3])
dur = int(sys.argv[4])
imgs = []
for f in files:
    im = Image.open(f).convert("RGB")
    if tw > 0 and im.width != tw:
        th = round(im.height * (tw / im.width))
        im = im.resize((tw, th), Image.Resampling.LANCZOS)
    imgs.append(im)
imgs[0].save(
    sys.argv[2],
    format="WEBP",
    save_all=True,
    append_images=imgs[1:],
    duration=dur,
    loop=0,
    quality=74,
    method=3,
)
`;
  execFileSync("python3", ["-c", py, framesDir, outWebp, String(width), String(durMs)]);
}

async function renderStyleCard(browser, baseUrl, style, force = false) {
  const outWebp = path.join(CARDS_DIR, `${style.id}.webp`);
  if (!force && fs.existsSync(outWebp) && fs.statSync(outWebp).size > 5000) {
    return;
  }

  const ctx = await browser.newContext({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 0.5 });
  const page = await ctx.newPage();
  const url = `${baseUrl}/styles/${style.id}/demo/index.html?aspect=16:9&capture=1`;
  await page.goto(url, { waitUntil: "networkidle", timeout: 25000 });
  await page.waitForFunction(() => window.READY === true && typeof window.seekTo === "function", null, { timeout: 12000 });

  const dur = await page.evaluate(() => window.DUR || 20);
  const windows = [
    [dur * 0.08, dur * 0.20],
    [dur * 0.32, dur * 0.44],
    [dur * 0.58, dur * 0.70],
    [dur * 0.80, dur * 0.92],
  ];
  const timestamps = [];
  for (const [a, b] of windows) {
    for (let k = 0; k < 10; k++) {
      timestamps.push(a + (k / 9) * (b - a));
    }
  }

  const tmpDir = fs.mkdtempSync(path.join(os.tmpdir(), `card-${style.id}-`));
  try {
    for (let i = 0; i < timestamps.length; i++) {
      await page.evaluate((t) => window.seekTo(t), timestamps[i]);
      const buf = await page.screenshot({ type: "jpeg", quality: 86 });
      fs.writeFileSync(path.join(tmpDir, `f_${String(i).padStart(3, "0")}.jpg`), buf);
    }
    framesToAnimatedWebp(tmpDir, outWebp, 600, 85);
  } finally {
    fs.rmSync(tmpDir, { recursive: true, force: true });
    await ctx.close();
  }
}

async function renderStationBanners(browser, stations) {
  fs.mkdirSync(STATIONS_DIR, { recursive: true });
  const ctx = await browser.newContext({ viewport: { width: 1200, height: 88 }, deviceScaleFactor: 2 });
  const page = await ctx.newPage();

  for (let idx = 0; idx < stations.length; idx++) {
    const st = stations[idx];
    const num = String(idx + 1).padStart(2, "0");
    const total = String(stations.length).padStart(2, "0");

    for (const lang of ["en", "zh"]) {
      for (const theme of ["dark", "light"]) {
        const isDark = theme === "dark";
        const bg = isDark ? "#0C0C0E" : "#F6F5F1";
        const border = isDark ? "rgba(255,255,255,0.10)" : "rgba(20,20,19,0.11)";
        const text = isDark ? "#FAFAFA" : "#141413";
        const muted = isDark ? "#8E8E96" : "#6B6A65";
        const mono = isDark ? "#71717A" : "#8A8881";
        const title = lang === "zh" ? st.titleZh : st.titleEn;
        const sub = STATION_SUBS[st.id] ? STATION_SUBS[st.id][lang] : "";
        const countLabel = lang === "zh" ? `${st.styles.length} 种风格` : `${st.styles.length} styles`;

        const html = `<!DOCTYPE html><html><body style="margin:0;padding:4px;background:transparent;font-family:Inter,-apple-system,'PingFang SC',sans-serif;-webkit-font-smoothing:antialiased;">
          <div style="height:78px;border-radius:10px;background:${bg};border:1px solid ${border};padding:0 26px;display:flex;align-items:center;justify-content:space-between;">
            <div style="display:flex;align-items:baseline;gap:18px;">
              <span style="color:${mono};font-size:13px;font-weight:500;letter-spacing:0.06em;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;">${num} / ${total}</span>
              <span style="color:${text};font-size:21px;font-weight:600;letter-spacing:-0.025em;">${title}</span>
              <span style="color:${muted};font-size:13.5px;font-weight:400;">${sub}</span>
            </div>
            <span style="color:${mono};font-size:12.5px;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;">${countLabel} →</span>
          </div>
        </body></html>`;

        await page.setContent(html, { waitUntil: "load" });
        const tmpPng = path.join(os.tmpdir(), `st-${st.id}-${lang}-${theme}.png`);
        await page.screenshot({ path: tmpPng, omitBackground: true });
        pngToWebp(tmpPng, path.join(STATIONS_DIR, `${st.id}-${lang}-${theme}.webp`), 1600, 92);
        fs.unlinkSync(tmpPng);
      }
    }
  }
  await ctx.close();
}

async function renderHeroCovers(browser, baseUrl, styles) {
  const candidateIds = [
    "wealth-scale-skyscraper",
    "vox-halftone",
    "domino-chain-3d",
    "kurzgesagt-cosmos",
    "fern-3d-crime-room",
    "macbook-3d-showcase",
  ];
  for (const id of candidateIds) {
    if (!fs.existsSync(path.join(REPO_ROOT, "styles", id, "demo/index.html"))) {
      throw new Error(`Missing hero cover demo for ${id}`);
    }
  }

  const stillDataUrls = [];
  const capCtx = await browser.newContext({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 0.45 });
  const capPage = await capCtx.newPage();
  for (const id of candidateIds) {
    await capPage.goto(`${baseUrl}/styles/${id}/demo/index.html?aspect=16:9&capture=1`, { waitUntil: "networkidle" });
    await capPage.waitForFunction(() => window.READY === true && typeof window.seekTo === "function", null, { timeout: 12000 });
    const d = await capPage.evaluate(() => window.DUR || 20);
    await capPage.evaluate((sec) => window.seekTo(sec), d * 0.36);
    const jpg = await capPage.screenshot({ type: "jpeg", quality: 88 });
    stillDataUrls.push(`data:image/jpeg;base64,${jpg.toString("base64")}`);
  }
  await capCtx.close();

  const ctx = await browser.newContext({ viewport: { width: 1280, height: 500 }, deviceScaleFactor: 2 });
  const page = await ctx.newPage();

  for (const lang of ["en", "zh"]) {
    for (const theme of ["dark", "light"]) {
      const isDark = theme === "dark";
      const bg = isDark ? "#09090B" : "#F6F5F1";
      const border = isDark ? "rgba(255,255,255,0.11)" : "rgba(20,20,19,0.12)";
      const gridLine = isDark ? "rgba(255,255,255,0.035)" : "rgba(20,20,19,0.04)";
      const text = isDark ? "#FAFAFA" : "#141413";
      const secondary = isDark ? "#A1A1AA" : "#575651";
      const mono = isDark ? "#71717A" : "#8A8881";
      const cardBorder = isDark ? "rgba(255,255,255,0.14)" : "rgba(20,20,19,0.14)";

      const eyebrow =
        lang === "zh"
          ? "OPEN-SOURCE AGENT SKILL  ·  MIT LICENSE"
          : "OPEN-SOURCE AGENT SKILL  ·  MIT LICENSE";
      const h1Html =
        lang === "zh"
          ? `Explainer Video<br/><span style="font-family:Georgia,'Times New Roman',serif;font-style:italic;font-weight:400;color:${secondary};font-size:44px;">动态影像，由代码书写。</span>`
          : `Explainer Video<br/><span style="font-family:Georgia,'Times New Roman',serif;font-style:italic;font-weight:400;color:${secondary};font-size:46px;">Motion graphics, written in code.</span>`;
      const lead =
        lang === "zh"
          ? `用纯代码复刻 100+ 爆款 YouTube 3D 与动画频道画风，涵盖 Vox、Kurzgesagt、Fern 等。含开发者 3D 发布模板在内，共 ${styles.length} 款确定性模板，AI 生图与视频生成费用为 $0。`
          : `Replicate 100+ YouTube 3D & animation styles (${styles.length} total deterministic templates), from Vox and Kurzgesagt to Fern. Create developer 3D launches in pure code at $0 AI generation cost.`;
      const specs =
        lang === "zh"
          ? `${styles.length} STYLES   ·   16:9 & 9:16   ·   NEURAL VOICE & -14 LUFS   ·   READCHECK QA`
          : `${styles.length} STYLES   ·   16:9 & 9:16   ·   NEURAL VOICE & -14 LUFS   ·   READCHECK QA`;

      const imgsHtml = stillDataUrls
        .map(
          (src) =>
            `<div style="border-radius:8px;overflow:hidden;border:1px solid ${cardBorder};box-shadow:0 16px 36px rgba(0,0,0,${isDark ? "0.45" : "0.12"});aspect-ratio:16/9;background:#09090b;">
              <img src="${src}" style="width:100%;height:100%;object-fit:cover;display:block;" />
            </div>`
        )
        .join("");

      const html = `<!DOCTYPE html><html><body style="margin:0;padding:6px;background:transparent;font-family:Inter,-apple-system,'PingFang SC',sans-serif;-webkit-font-smoothing:antialiased;">
        <div style="height:486px;border-radius:16px;background:${bg};background-image:linear-gradient(to right,${gridLine} 1px,transparent 1px),linear-gradient(to bottom,${gridLine} 1px,transparent 1px);background-size:48px 48px;border:1px solid ${border};padding:44px 52px;display:grid;grid-template-columns:1.06fr 0.94fr;gap:42px;align-items:center;box-sizing:border-box;overflow:hidden;position:relative;">
          <div>
            <div style="color:${mono};font-size:11.5px;font-weight:500;letter-spacing:0.10em;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;margin-bottom:20px;">
              ${eyebrow}
            </div>
            <div style="color:${text};font-size:52px;font-weight:600;letter-spacing:-0.035em;line-height:1.08;margin-bottom:20px;">
              ${h1Html}
            </div>
            <div style="color:${secondary};font-size:15.5px;line-height:1.62;font-weight:400;margin-bottom:28px;max-width:520px;">
              ${lead}
            </div>
            <div style="padding-top:18px;border-top:1px solid ${border};color:${mono};font-size:11px;letter-spacing:0.06em;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;">
              ${specs}
            </div>
          </div>
          <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;">
            ${imgsHtml}
          </div>
        </div>
      </body></html>`;

      await page.setContent(html, { waitUntil: "load" });
      const tmpPng = path.join(os.tmpdir(), `cover-${lang}-${theme}.png`);
      await page.screenshot({ path: tmpPng, omitBackground: true });
      pngToWebp(tmpPng, path.join(README_ASSETS, `cover-${lang}-${theme}.webp`), 1800, 92);
      fs.unlinkSync(tmpPng);
    }
  }
  await ctx.close();
}

async function main() {
  const force = process.argv.includes("--force");
  fs.mkdirSync(CARDS_DIR, { recursive: true });
  fs.mkdirSync(STATIONS_DIR, { recursive: true });

  const styles = loadAllStyles();
  const stations = groupByStation(styles);
  const srv = await startStaticServer({ rootDir: REPO_ROOT });
  const browser = await launchHeadlessBrowser();

  try {
    console.log(`Checking animated WebP preview cards for ${styles.length} styles...`);
    const concurrency = 4;
    for (let i = 0; i < styles.length; i += concurrency) {
      const batch = styles.slice(i, i + concurrency);
      await Promise.all(batch.map((s) => renderStyleCard(browser, srv.baseUrl, s, force)));
    }

    console.log(`Rendering ${stations.length} × 4 editorial station dividers...`);
    await renderStationBanners(browser, stations);

    console.log(`Rendering 4 architectural hero covers...`);
    await renderHeroCovers(browser, srv.baseUrl, styles);

    console.log("All README visual assets built successfully!");
  } finally {
    await browser.close();
    await srv.close();
  }
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  main().catch((err) => {
    console.error(err);
    process.exit(1);
  });
}
