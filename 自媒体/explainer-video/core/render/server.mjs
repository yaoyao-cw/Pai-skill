#!/usr/bin/env node
/**
 * explainer-video · core/render/server.mjs
 * Zero-dependency static HTTP server for deterministic headless rendering & local live preview.
 */

import http from "node:http";
import fs from "node:fs";
import path from "node:path";
import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
export const REPO_ROOT = path.resolve(__dirname, "../..");

export function isDirectCliRun(importMetaUrl) {
  if (!process.argv[1]) return false;
  const selfAbs = path.resolve(fileURLToPath(importMetaUrl));
  const argAbs = path.resolve(process.argv[1]);
  try {
    return fs.realpathSync(selfAbs) === fs.realpathSync(argAbs);
  } catch {
    return process.platform === "win32"
      ? selfAbs.toLowerCase() === argAbs.toLowerCase()
      : selfAbs === argAbs;
  }
}

let cachedPythonAll = null;
let cachedPythonImaging = null;

export function resolvePythonBin({ imaging = false } = {}) {
  const envBin = process.env.EXPLAINER_PYTHON || process.env.PYTHON;
  if (envBin) return envBin;
  if (imaging && cachedPythonImaging) return cachedPythonImaging;
  if (!imaging && cachedPythonAll) return cachedPythonAll;

  const candidates =
    process.platform === "win32" ? ["python", "python3", "py"] : ["python3", "python"];

  for (const bin of candidates) {
    const check = imaging
      ? "import sys, numpy, PIL; assert sys.version_info[0] >= 3"
      : "import sys; assert sys.version_info[0] >= 3";
    const res = spawnSync(bin, ["-c", check], { stdio: "ignore", windowsHide: true });
    if (res.status === 0) {
      if (imaging) cachedPythonImaging = bin;
      else cachedPythonAll = bin;
      return bin;
    }
  }
  return imaging ? resolvePythonBin({ imaging: false }) : (process.platform === "win32" ? "python" : "python3");
}

const MIME_TYPES = {
  ".html": "text/html; charset=utf-8",
  ".js": "text/javascript; charset=utf-8",
  ".mjs": "text/javascript; charset=utf-8",
  ".css": "text/css; charset=utf-8",
  ".json": "application/json; charset=utf-8",
  ".svg": "image/svg+xml",
  ".png": "image/png",
  ".jpg": "image/jpeg",
  ".jpeg": "image/jpeg",
  ".webp": "image/webp",
  ".gif": "image/gif",
  ".mp4": "video/mp4",
  ".wav": "audio/wav",
  ".mp3": "audio/mpeg",
  ".woff2": "font/woff2",
  ".woff": "font/woff",
  ".ttf": "font/ttf",
  ".md": "text/markdown; charset=utf-8",
};

export function startStaticServer({ rootDir = REPO_ROOT, extraMount = null, port = 0, host = "127.0.0.1" } = {}) {
  const server = http.createServer((req, res) => {
    try {
      const parsed = new URL(req.url || "/", `http://${host}`);
      let pathname = decodeURIComponent(parsed.pathname);

      let targetPath = null;
      if (extraMount && pathname.startsWith("/external/")) {
        const rel = pathname.slice("/external/".length);
        targetPath = path.resolve(extraMount, rel);
        if (!targetPath.startsWith(path.resolve(extraMount))) {
          res.writeHead(403);
          res.end("Forbidden");
          return;
        }
      } else {
        const rel = pathname.replace(/^\/+/, "");
        targetPath = path.resolve(rootDir, rel);
        if (!targetPath.startsWith(path.resolve(rootDir))) {
          res.writeHead(403);
          res.end("Forbidden");
          return;
        }
      }

      if (fs.existsSync(targetPath) && fs.statSync(targetPath).isDirectory()) {
        targetPath = path.join(targetPath, "index.html");
      }

      if (!fs.existsSync(targetPath) || !fs.statSync(targetPath).isFile()) {
        if (pathname === "/favicon.ico") {
          const fallbackIcon = path.join(REPO_ROOT, "docs/logo.svg");
          if (fs.existsSync(fallbackIcon)) {
            res.writeHead(200, { "Content-Type": "image/svg+xml" });
            fs.createReadStream(fallbackIcon).pipe(res);
            return;
          }
        }
        res.writeHead(404, { "Content-Type": "text/plain; charset=utf-8" });
        res.end(`Not found: ${pathname}`);
        return;
      }

      const ext = path.extname(targetPath).toLowerCase();
      const mime = MIME_TYPES[ext] || "application/octet-stream";
      res.writeHead(200, {
        "Content-Type": mime,
        "Cache-Control": "no-store",
        "Access-Control-Allow-Origin": "*",
      });
      fs.createReadStream(targetPath).pipe(res);
    } catch (err) {
      res.writeHead(500, { "Content-Type": "text/plain; charset=utf-8" });
      res.end(String(err));
    }
  });

  return new Promise((resolve, reject) => {
    server.on("error", reject);
    server.listen(port, host, () => {
      const addr = server.address();
      const actualPort = typeof addr === "object" && addr ? addr.port : port;
      resolve({
        server,
        port: actualPort,
        baseUrl: `http://${host}:${actualPort}`,
        close: () => new Promise((r) => server.close(() => r())),
      });
    });
  });
}

if (isDirectCliRun(import.meta.url)) {
  const args = process.argv.slice(2);
  const portIdx = args.indexOf("--port");
  const port = portIdx >= 0 ? Number(args[portIdx + 1]) : 4173;
  startStaticServer({ port }).then(({ baseUrl }) => {
    console.log(`Explainer Video dev server running at ${baseUrl}`);
    console.log(`Live Gallery: ${baseUrl}/docs/index.html`);
  });
}
