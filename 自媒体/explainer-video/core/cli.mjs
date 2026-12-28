#!/usr/bin/env node
/**
 * explainer-video · bin/cli.mjs
 * Unified Developer CLI & Instant Repo-to-3D-Video Generator (`npx explainer-video ...`)
 *
 * Examples:
 *   npx explainer-video vercel/ai
 *   npx explainer-video https://github.com/anthropics/claude-code --style github-3d-skyline
 *   npx explainer-video . --aspect both --voice
 *   npx explainer-video list
 *   npx explainer-video render blackhole-glsl --out out/blackhole.mp4
 *   npx explainer-video studio
 */

import fs from "node:fs";
import path from "node:path";
import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";
import { REPO_ROOT, startStaticServer } from "./render/server.mjs";
import { loadAllStyles, groupByStation } from "./scripts/build-catalog.mjs";
import { resolveRepoOrUrlPayload, encodePayloadBase64Url } from "./repo-ingest.mjs";

const __dirname = path.dirname(fileURLToPath(import.meta.url));

const STYLE_ALIASES = {
  laptop: "macbook-3d-showcase",
  "3d-laptop": "macbook-3d-showcase",
  macbook: "macbook-3d-showcase",
  skyline: "github-3d-skyline",
  "3d-skyline": "github-3d-skyline",
  github: "github-3d-skyline",
  terminal: "cli-terminal-launch",
  cli: "cli-terminal-launch",
};

const LAUNCH_COMPATIBLE_STYLES = new Set([
  "macbook-3d-showcase",
  "github-3d-skyline",
  "cli-terminal-launch",
]);

function printHelp() {
  const styles = loadAllStyles();
  const { version } = JSON.parse(fs.readFileSync(path.join(REPO_ROOT, "package.json"), "utf-8"));
  console.log(`
  ◆ explainer-video v${version} — 100+ YouTube 3D & animation styles + developer 3D launches in pure code

  INSTANT REPO / URL TO 3D LAUNCH VIDEO:
    npx explainer-video <owner/repo>                    Turn any GitHub repo into a 3D launch MP4
    npx explainer-video https://github.com/owner/repo   Full GitHub URL -> 1080p MP4 (-14 LUFS audio)
    npx explainer-video .                               Turn your current local repo into a launch MP4
    npx explainer-video <repo> --style skyline          Choose: macbook (default) | skyline | cli
    npx explainer-video <repo> --aspect both            Export both 16:9 (X/YouTube) & 9:16 (Reels/Shorts)
    npx explainer-video <repo> --voice                  Add neural TTS voiceover + .srt subtitles

  STUDIO & ENGINE COMMANDS:
    npx explainer-video list                            List all ${styles.length} deterministic templates (${groupByStation(styles).length} categories)
    npx explainer-video render <style-id> --out a.mp4   Render any of the ${styles.length} templates or custom HTML
    npx explainer-video studio [--port 4173]            Launch local interactive gallery & live stage
    npx explainer-video trailer                         Render the 24s 128-BPM flagship sizzle trailer

  OPTIONS:
    --style <id>       Launch template: macbook-3d-showcase | github-3d-skyline | cli-terminal-launch
    --aspect <ratio>   16:9 (default) | 9:16 | both
    --out <file.mp4>   Output MP4 file path (default: ./out/<name>-launch.mp4)
    --webp <file.webp> Optional looping animated WebP preview
    --fps <number>     Frame rate (default: 30)
    --duration <sec>   Override clip duration in seconds
    --voice            Synthesize neural TTS narration + .srt captions
    --silent           Skip -14 LUFS BGM & Foley audio mastering
`);
}

function getOpt(args, flag, def = null) {
  const idx = args.indexOf(flag);
  return idx >= 0 && idx + 1 < args.length ? args[idx + 1] : def;
}

function sanitizeSlug(str) {
  return String(str || "launch")
    .toLowerCase()
    .replace(/[^a-z0-9._-]+/g, "-")
    .replace(/^-+|-+$/g, "") || "launch";
}

async function runList() {
  const styles = loadAllStyles();
  const groups = groupByStation(styles);
  console.log(`\n  ◆ Explainer Video Catalog — ${styles.length} Deterministic Templates across ${groups.length} Categories`);
  console.log("    100+ YouTube 3D & animation styles + developer 3D launches, CLI demos and Shorts\n");
  for (const g of groups) {
    console.log(`  [${g.id.slice(0, 2)}] ${g.titleEn} (${g.styles.length})`);
    for (const s of g.styles) {
      console.log(`       • ${s.id.padEnd(26)} ${s.titleEn}  [${(s.tech || []).join(", ")}]`);
    }
    console.log("");
  }
}

async function runStudio(args) {
  const port = Number(getOpt(args, "--port", "4173"));
  const srv = await startStaticServer({ rootDir: process.cwd(), port });
  const docsExists = fs.existsSync(path.join(REPO_ROOT, "docs/index.html"));
  if (path.resolve(process.cwd()) !== path.resolve(REPO_ROOT) && docsExists) {
    await srv.close();
    const repoSrv = await startStaticServer({ rootDir: REPO_ROOT, port });
    console.log(`\n  ◆ Explainer Video Studio live at: ${repoSrv.baseUrl}/docs/index.html\n  Press Ctrl+C to stop.\n`);
    return;
  }
  console.log(`\n  ◆ Explainer Video Studio live at: ${srv.baseUrl}/docs/index.html\n  Press Ctrl+C to stop.\n`);
}

async function renderTargetWithOptions(targetSpec, { aspect, fps, duration, outMp4, outWebp, withVoice, silent }) {
  if (!silent && !duration) {
    const { buildCompleteFilm } = await import("./build-film.mjs");
    return buildCompleteFilm({
      target: targetSpec,
      aspect,
      fps,
      outMp4,
      outWebp,
      withVoice,
      skipQa: false,
    });
  }
  const { renderExplainer } = await import("./render/render-video.mjs");
  return renderExplainer({
    target: targetSpec,
    aspect,
    fps,
    duration,
    outMp4,
    outWebp,
  });
}

async function main() {
  const args = process.argv.slice(2);
  if (!args.length || args[0] === "--help" || args[0] === "-h" || args[0] === "help") {
    printHelp();
    return;
  }

  const sub = args[0];

  if (sub === "list" || sub === "ls") {
    await runList();
    return;
  }

  if (sub === "studio" || sub === "serve" || sub === "preview") {
    await runStudio(args.slice(1));
    return;
  }

  if (sub === "trailer") {
    const trailerScript = path.join(REPO_ROOT, "core/scripts/build-launch-trailer.mjs");
    const res = spawnSync(process.execPath, [trailerScript, ...args.slice(1)], { stdio: "inherit" });
    process.exit(res.status ?? 0);
  }

  const fps = Number(getOpt(args, "--fps", "30"));
  const durationOpt = getOpt(args, "--duration");
  const duration = durationOpt ? Number(durationOpt) : null;
  const aspectArg = getOpt(args, "--aspect", "16:9");
  const outArg = getOpt(args, "--out", null);
  const webpArg = getOpt(args, "--webp", null);
  const withVoice = args.includes("--voice") || args.includes("--with-voice");
  const silent = args.includes("--silent") || args.includes("--no-audio");

  // Explicit `render <style-or-html>` subcommand
  if (sub === "render") {
    const target = args[1];
    if (!target) {
      console.error("Usage: npx explainer-video render <style-id-or-html> [--out out/video.mp4]");
      process.exit(1);
    }
    const aspects = aspectArg === "both" ? ["16:9", "9:16"] : [aspectArg];
    for (const asp of aspects) {
      const suf = asp === "9:16" ? "9x16" : "16x9";
      const outMp4 =
        aspects.length > 1 && outArg
          ? outArg.replace(/\.mp4$/i, `-${suf}.mp4`)
          : outArg || path.resolve(process.cwd(), "out", `${sanitizeSlug(target)}-${suf}.mp4`);
      console.log(`  ◆ Rendering ${target} (${asp}) -> ${outMp4}`);
      await renderTargetWithOptions(target, { aspect: asp, fps, duration, outMp4, outWebp: webpArg, withVoice, silent });
      console.log(`  ✓ Saved ${outMp4}`);
    }
    return;
  }

  // Check if `sub` is a built-in style ID (when no repo slash/URL)
  const directStylePath = path.join(REPO_ROOT, "styles", sub, "demo", "index.html");
  if (fs.existsSync(directStylePath) && !sub.includes("/") && sub !== ".") {
    const aspects = aspectArg === "both" ? ["16:9", "9:16"] : [aspectArg];
    for (const asp of aspects) {
      const suf = asp === "9:16" ? "9x16" : "16x9";
      const outMp4 =
        aspects.length > 1 && outArg
          ? outArg.replace(/\.mp4$/i, `-${suf}.mp4`)
          : outArg || path.resolve(process.cwd(), "out", `${sub}-${suf}.mp4`);
      console.log(`  ◆ Rendering template ${sub} (${asp}) -> ${outMp4}`);
      await renderTargetWithOptions(sub, { aspect: asp, fps, duration, outMp4, outWebp: webpArg, withVoice, silent });
      console.log(`  ✓ Saved ${outMp4}`);
    }
    return;
  }

  // Instant Repo / Directory / URL -> Personalized 3D Launch Video!
  const rawStyle = getOpt(args, "--style", "macbook-3d-showcase");
  const chosenStyle = STYLE_ALIASES[rawStyle] || rawStyle;
  const templateId = LAUNCH_COMPATIBLE_STYLES.has(chosenStyle) ? chosenStyle : "macbook-3d-showcase";

  const payload = await resolveRepoOrUrlPayload(sub);
  if (!payload) {
    console.error(`Could not resolve repository, URL, or template: "${sub}". Run "npx explainer-video --help" for usage.`);
    process.exit(1);
  }

  const encoded = encodePayloadBase64Url(payload);
  const targetWithPayload = `${templateId}?payload=${encoded}`;
  const aspects = aspectArg === "both" ? ["16:9", "9:16"] : [aspectArg];

  console.log(`\n  ◆ explainer-video v4.0.0 — Instant Repo-to-Film Compiler`);
  console.log(`    Repository  ${payload.fullName}${payload.stars ? ` (★ ${payload.stars.toLocaleString("en-US")})` : ""} · ${payload.language} · ${payload.license}`);
  console.log(`    Tagline     ${payload.tagline}`);
  console.log(`    Template    ${templateId}`);
  console.log(`    Audio       ${silent ? "Silent MP4" : withVoice ? "Neural TTS + Foley + -14 LUFS Master" : "Studio Score + Foley SFX (-14 LUFS)"}`);

  for (const asp of aspects) {
    const suf = asp === "9:16" ? "9x16" : "16x9";
    const defaultName = aspects.length > 1 ? `${sanitizeSlug(payload.name)}-launch-${suf}.mp4` : `${sanitizeSlug(payload.name)}-launch.mp4`;
    const outMp4 =
      aspects.length > 1 && outArg
        ? outArg.replace(/\.mp4$/i, `-${suf}.mp4`)
        : outArg || path.resolve(process.cwd(), "out", defaultName);

    console.log(`    Rendering   ${asp} -> ${outMp4} ...`);
    await renderTargetWithOptions(targetWithPayload, {
      aspect: asp,
      fps,
      duration,
      outMp4,
      outWebp: webpArg,
      withVoice,
      silent,
    });
    console.log(`  ✓ Ship-ready MP4 saved: ${outMp4}\n`);
  }
}

main().catch((err) => {
  console.error("explainer-video error:", err.message || err);
  process.exit(1);
});
