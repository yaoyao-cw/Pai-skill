#!/usr/bin/env node
/**
 * explainer-video · core/render/readcheck.mjs
 * Automated Visual QA Gate:
 * 1. Verifies text bounding boxes stay inside viewport bounds (no clipped edges) on BOTH 16:9 and 9:16.
 * 2. Detects accidental text-on-text overlap collisions.
 * 3. Verifies frame motion variance (catches blank/black renders and frozen slideshows).
 */

import { execFileSync } from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { startStaticServer, REPO_ROOT, isDirectCliRun, resolvePythonBin } from "./server.mjs";
import { launchHeadlessBrowser, resolveTargetUrl } from "./browser.mjs";

function overlapMetrics(a, b) {
  const ix0 = Math.max(a.x0, b.x0);
  const iy0 = Math.max(a.y0, b.y0);
  const ix1 = Math.min(a.x1, b.x1);
  const iy1 = Math.min(a.y1, b.y1);
  const iw = Math.max(0, ix1 - ix0);
  const ih = Math.max(0, iy1 - iy0);
  const inter = iw * ih;
  if (inter <= 0) return 0;
  const areaA = Math.max(1, (a.x1 - a.x0) * (a.y1 - a.y0));
  const areaB = Math.max(1, (b.x1 - b.x0) * (b.y1 - b.y0));
  return inter / Math.min(areaA, areaB);
}

export async function runReadcheck({
  target,
  aspects = ["16:9", "9:16"],
  samples = 8,
  browserInstance = null,
} = {}) {
  const resolved = resolveTargetUrl(target, "", REPO_ROOT);
  const srv = await startStaticServer({ rootDir: REPO_ROOT, extraMount: resolved.extraMount });
  const ownBrowser = !browserInstance;
  const browser = browserInstance || (await launchHeadlessBrowser());

  const report = {
    target,
    passed: true,
    aspects: {},
  };

  try {
    for (const aspect of aspects) {
      const baseW = aspect === "9:16" ? 1080 : 1920;
      const baseH = aspect === "9:16" ? 1920 : 1080;
      const context = await browser.newContext({ viewport: { width: baseW, height: baseH }, deviceScaleFactor: 0.5 });
      const page = await context.newPage();

      const pageErrors = [];
      page.on("pageerror", (e) => pageErrors.push(e.message));

      const extraQ = resolved.extraQuery ? `&${resolved.extraQuery}` : "";
      const url = `${srv.baseUrl}${resolved.urlPath}?aspect=${encodeURIComponent(aspect)}&capture=1${extraQ}`;
      await page.goto(url, { waitUntil: "networkidle", timeout: 25000 });
      await page.waitForFunction(() => window.READY === true && typeof window.__EXPLAINER_READCHECK__ === "function", null, {
        timeout: 12000,
      });

      const dur = await page.evaluate(() => window.DUR || 12);
      const issues = [];
      if (pageErrors.length) {
        issues.push(...pageErrors.map((m) => `JS pageerror: ${m}`));
      }

      const tmpDir = fs.mkdtempSync(path.join(os.tmpdir(), "readcheck-"));
      const shotPaths = [];

      for (let i = 0; i < samples; i++) {
        const t = Number((((i + 0.45) / samples) * dur).toFixed(2));
        const snap = await page.evaluate((sec) => window.__EXPLAINER_READCHECK__(sec), t);

        const edgePad = 14;
        for (const box of snap.texts) {
          if (box.alpha < 0.45) continue;
          if (box.x0 < edgePad || box.x1 > snap.width - edgePad || box.y0 < edgePad || box.y1 > snap.height - edgePad) {
            issues.push(
              `[t=${t}s ${aspect}] Text out of frame bounds: "${box.text.slice(0, 32)}" (${box.x0},${box.y0})-(${box.x1},${box.y1}) vs ${snap.width}x${snap.height}`
            );
          }
        }

        for (let a = 0; a < snap.texts.length; a++) {
          for (let b = a + 1; b < snap.texts.length; b++) {
            const ta = snap.texts[a];
            const tb = snap.texts[b];
            if (ta.alpha < 0.55 || tb.alpha < 0.55) continue;
            if (ta.role === "stamp" || tb.role === "stamp") continue;
            const ratio = overlapMetrics(ta, tb);
            if (ratio > 0.32) {
              issues.push(
                `[t=${t}s ${aspect}] Text collision (${Math.round(ratio * 100)}%): "${ta.text.slice(0, 24)}" overlaps "${tb.text.slice(0, 24)}"`
              );
            }
          }
        }

        if (i === 1 || i === Math.floor(samples / 2) || i === samples - 1) {
          const p = path.join(tmpDir, `s_${i}.jpg`);
          fs.writeFileSync(p, await page.screenshot({ type: "jpeg", quality: 75 }));
          shotPaths.push(p);
        }
      }

      // Check image variance & motion delta via Python + Pillow/NumPy
      const visualStats = checkImageMotionAndContrast(shotPaths);
      fs.rmSync(tmpDir, { recursive: true, force: true });

      if (visualStats.minStd < 4.5) {
        issues.push(`[${aspect}] Blank or near-uniform frame detected (pixel std=${visualStats.minStd.toFixed(2)})`);
      }
      if (visualStats.maxDiff < 1.2) {
        issues.push(`[${aspect}] Frozen/static output detected across timeline (motion diff=${visualStats.maxDiff.toFixed(2)})`);
      }

      const aspectPassed = issues.length === 0;
      if (!aspectPassed) report.passed = false;

      report.aspects[aspect] = {
        passed: aspectPassed,
        duration: dur,
        minPixelStd: Number(visualStats.minStd.toFixed(2)),
        maxMotionDiff: Number(visualStats.maxDiff.toFixed(2)),
        issues,
      };

      await context.close();
    }

    return report;
  } finally {
    if (ownBrowser) await browser.close();
    await srv.close();
  }
}

function checkImageMotionAndContrast(paths) {
  const py = `
import json, sys
import numpy as np
from PIL import Image

paths = sys.argv[1:]
arrs = [np.asarray(Image.open(p).convert("L"), dtype=np.float32) for p in paths]
stds = [float(a.std()) for a in arrs]
diffs = [float(np.abs(arrs[i+1] - arrs[i]).mean()) for i in range(len(arrs)-1)] if len(arrs) > 1 else [10.0]
print(json.dumps({"minStd": min(stds) if stds else 0.0, "maxDiff": max(diffs) if diffs else 0.0}))
`;
  const out = execFileSync(resolvePythonBin({ imaging: true }), ["-c", py, ...paths], { encoding: "utf-8" });
  return JSON.parse(out.trim());
}

if (isDirectCliRun(import.meta.url)) {
  const args = process.argv.slice(2);
  if (!args.length) {
    console.error("Usage: node core/render/readcheck.mjs <style-or-html> [--aspect 16:9|9:16|both]");
    process.exit(1);
  }
  const target = args[0];
  const aspectIdx = args.indexOf("--aspect");
  const aspectOpt = aspectIdx >= 0 ? args[aspectIdx + 1] : "both";
  const aspects = aspectOpt === "both" ? ["16:9", "9:16"] : [aspectOpt];

  runReadcheck({ target, aspects })
    .then((rep) => {
      console.log(JSON.stringify(rep, null, 2));
      if (!rep.passed) process.exit(1);
    })
    .catch((err) => {
      console.error("Readcheck error:", err.message);
      process.exit(1);
    });
}
