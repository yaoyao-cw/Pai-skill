/**
 * explainer-video · core/render/browser.mjs
 * Cross-platform local Chrome/Chromium discovery & Playwright-Core launcher.
 */

import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { chromium } from "playwright-core";

export function findChromeExecutable() {
  if (process.env.CHROME_PATH && fs.existsSync(process.env.CHROME_PATH)) {
    return process.env.CHROME_PATH;
  }

  const candidates = [];
  const platform = os.platform();

  if (platform === "darwin") {
    candidates.push(
      "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
      "/Applications/Chromium.app/Contents/MacOS/Chromium",
      "/Applications/Google Chrome Canary.app/Contents/MacOS/Google Chrome Canary",
      "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser",
      "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"
    );
  } else if (platform === "linux") {
    candidates.push(
      "/usr/bin/google-chrome",
      "/usr/bin/google-chrome-stable",
      "/usr/bin/chromium",
      "/usr/bin/chromium-browser",
      "/snap/bin/chromium"
    );
  } else if (platform === "win32") {
    const pf = process.env["PROGRAMFILES"] || "C:\\Program Files";
    const pf86 = process.env["PROGRAMFILES(X86)"] || "C:\\Program Files (x86)";
    const local = process.env["LOCALAPPDATA"] || "";
    candidates.push(
      path.join(pf, "Google\\Chrome\\Application\\chrome.exe"),
      path.join(pf86, "Google\\Chrome\\Application\\chrome.exe"),
      path.join(local, "Google\\Chrome\\Application\\chrome.exe"),
      path.join(pf, "Microsoft\\Edge\\Application\\msedge.exe")
    );
  }

  for (const c of candidates) {
    if (c && fs.existsSync(c)) return c;
  }
  return null;
}

export async function launchHeadlessBrowser() {
  const executablePath = findChromeExecutable();
  const launchOpts = {
    headless: true,
    args: [
      "--no-sandbox",
      "--disable-dev-shm-usage",
      "--enable-webgl",
      "--ignore-gpu-blocklist",
      "--use-gl=angle",
      "--font-render-hinting=none",
      "--hide-scrollbars",
      "--mute-audio",
    ],
  };
  if (executablePath) {
    launchOpts.executablePath = executablePath;
  }
  return chromium.launch(launchOpts);
}

export function resolveTargetUrl(input, baseUrl, repoRoot) {
  const qIdx = input.indexOf("?");
  const cleanInput = qIdx >= 0 ? input.slice(0, qIdx) : input;
  const extraQuery = qIdx >= 0 ? input.slice(qIdx + 1) : "";

  // Accept style slug (e.g. "vox-halftone"), relative path, or directory containing index.html
  const styleDemo = path.join(repoRoot, "styles", cleanInput, "demo", "index.html");
  if (fs.existsSync(styleDemo)) {
    return {
      urlPath: `/styles/${cleanInput}/demo/index.html`,
      absHtml: styleDemo,
      extraMount: null,
      extraQuery,
    };
  }

  let abs = path.resolve(cleanInput);
  if (fs.existsSync(abs) && fs.statSync(abs).isDirectory()) {
    if (fs.existsSync(path.join(abs, "demo", "index.html"))) {
      abs = path.join(abs, "demo", "index.html");
    } else {
      abs = path.join(abs, "index.html");
    }
  }

  if (!fs.existsSync(abs)) {
    throw new Error(`Target HTML or style not found: ${cleanInput}`);
  }

  const repoResolved = path.resolve(repoRoot);
  if (abs.startsWith(repoResolved)) {
    const rel = path.relative(repoResolved, abs).split(path.sep).join("/");
    return { urlPath: `/${rel}`, absHtml: abs, extraMount: null, extraQuery };
  }

  const parentDir = path.dirname(abs);
  const fileName = path.basename(abs);
  return {
    urlPath: `/external/${fileName}`,
    absHtml: abs,
    extraMount: parentDir,
    extraQuery,
  };
}
