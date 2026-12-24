/**
 * explainer-video · core/repo-ingest.mjs
 * Zero-config repository & URL metadata resolver for `npx explainer-video <repo-or-url>`:
 * - Accepts `owner/repo`, `https://github.com/owner/repo`, local directory (`.` or `/path`), or any HTTPS URL.
 * - Extracts repo name, tagline, star count, primary language, license, and smart install command.
 * - Encodes deterministic UTF-8 base64url `?payload=` query string for live 3D launch templates.
 */

import fs from "node:fs";
import path from "node:path";
import { execFileSync } from "node:child_process";

function cleanText(s, maxLen = 68) {
  if (!s || typeof s !== "string") return "";
  // Strip markdown badges/links and excess whitespace
  const plain = s
    .replace(/!\[[^\]]*\]\([^)]*\)/g, "")
    .replace(/\[([^\]]+)\]\([^)]*\)/g, "$1")
    .replace(/<[^>]+>/g, "")
    .replace(/[`*_#>~]/g, "")
    .replace(/\s+/g, " ")
    .trim();
  if (plain.length <= maxLen) return plain;
  return plain.slice(0, maxLen - 1).trimEnd() + "…";
}

export function encodePayloadBase64Url(obj) {
  const json = JSON.stringify(obj);
  return Buffer.from(json, "utf-8")
    .toString("base64")
    .replace(/\+/g, "-")
    .replace(/\//g, "_")
    .replace(/=+$/g, "");
}

export function parseGitHubSlug(input) {
  if (!input || typeof input !== "string") return null;
  const trimmed = input.trim().replace(/\.git$/i, "").replace(/\/+$/, "");
  const urlMatch = trimmed.match(/^https?:\/\/(?:www\.)?github\.com\/([A-Za-z0-9_.-]+)\/([A-Za-z0-9_.-]+)/i);
  if (urlMatch) return { owner: urlMatch[1], name: urlMatch[2], fullName: `${urlMatch[1]}/${urlMatch[2]}` };
  const slugMatch = trimmed.match(/^([A-Za-z0-9_.-]+)\/([A-Za-z0-9_.-]+)$/);
  if (slugMatch && !fs.existsSync(trimmed)) {
    return { owner: slugMatch[1], name: slugMatch[2], fullName: `${slugMatch[1]}/${slugMatch[2]}` };
  }
  return null;
}

function inferInstallCommand({ fullName, name, language, pkgJson }) {
  if (pkgJson && typeof pkgJson === "object") {
    if (pkgJson.bin && pkgJson.name) return `npx ${pkgJson.name}`;
    if (pkgJson.name && !pkgJson.private) return `npm i ${pkgJson.name}`;
  }
  const lang = (language || "").toLowerCase();
  if (lang === "rust") return `cargo install ${name}`;
  if (lang === "python") return `pip install ${name}`;
  if (lang === "go") return `go install github.com/${fullName}@latest`;
  return `git clone https://github.com/${fullName}`;
}

function extractFirstParagraphFromReadme(md) {
  if (!md) return "";
  const lines = md.split(/\r?\n/);
  for (const raw of lines) {
    const ln = raw.trim();
    if (!ln) continue;
    if (ln.startsWith("#") || ln.startsWith("!") || ln.startsWith("[!") || ln.startsWith("<") || ln.startsWith("|") || ln.startsWith("```") || ln.startsWith("---")) {
      continue;
    }
    const cleaned = cleanText(ln, 64);
    if (cleaned.length >= 16) return cleaned;
  }
  return "";
}

function repositorySlug(url) {
  if (typeof url !== "string") return null;
  return parseGitHubSlug(url.replace(/^git\+/, "").replace(/^git@github\.com:/i, "https://github.com/"));
}

export function inspectLocalRepository(dirPath) {
  const abs = path.resolve(dirPath);
  let origin = null;
  let tagline = "";
  let language = "TypeScript";
  let license = "MIT";
  let version = "v1.0";
  let stars = 0;
  let pkgJson = null;

  try {
    const remote = execFileSync("git", ["-C", abs, "remote", "get-url", "origin"], { encoding: "utf-8", stdio: ["ignore", "pipe", "ignore"] }).trim();
    origin = repositorySlug(remote);
  } catch {}

  const pkgPath = path.join(abs, "package.json");
  if (fs.existsSync(pkgPath)) {
    try {
      pkgJson = JSON.parse(fs.readFileSync(pkgPath, "utf-8"));
      if (pkgJson.description) tagline = cleanText(pkgJson.description, 64);
      if (pkgJson.license) license = cleanText(String(pkgJson.license), 14);
      if (pkgJson.version) version = `v${String(pkgJson.version).replace(/^v/, "")}`;
      const deps = { ...(pkgJson.dependencies || {}), ...(pkgJson.devDependencies || {}) };
      language = deps.typescript || fs.existsSync(path.join(abs, "tsconfig.json")) ? "TypeScript" : "JavaScript";
    } catch {}
  } else if (fs.existsSync(path.join(abs, "Cargo.toml"))) {
    language = "Rust";
  } else if (fs.existsSync(path.join(abs, "pyproject.toml")) || fs.existsSync(path.join(abs, "setup.py"))) {
    language = "Python";
  } else if (fs.existsSync(path.join(abs, "go.mod"))) {
    language = "Go";
  }

  for (const rName of ["README.md", "readme.md", "README.zh-CN.md"]) {
    const rp = path.join(abs, rName);
    if (!tagline && fs.existsSync(rp)) {
      tagline = extractFirstParagraphFromReadme(fs.readFileSync(rp, "utf-8"));
    }
  }

  if (!tagline) tagline = `Production ${language} toolkit engineered for developers.`;
  // A package may live in a differently named monorepo or fork.
  const repo = origin ?? repositorySlug(pkgJson?.repository?.url ?? pkgJson?.repository);
  const owner = repo?.owner ?? "open-source";
  const packageName = typeof pkgJson?.name === "string" && pkgJson.name.replace(/^@[^/]+\//, "");
  const name = packageName || repo?.name || path.basename(abs);
  const fullName = repo?.fullName ?? `${owner}/${name}`;
  const installCmd = inferInstallCommand({ fullName, name, language, pkgJson });

  return buildStructuredPayload({
    owner,
    name,
    fullName,
    tagline,
    stars,
    language,
    license,
    version,
    installCmd,
  });
}

export async function fetchGitHubRepository(slugInfo) {
  const { owner, name, fullName } = slugInfo;
  let data = null;

  // 1. Try public GitHub REST API
  try {
    const headers = {
      Accept: "application/vnd.github+json",
      "User-Agent": "explainer-video-cli/3.0",
    };
    if (process.env.GITHUB_TOKEN) {
      headers.Authorization = `Bearer ${process.env.GITHUB_TOKEN}`;
    }
    const res = await fetch(`https://api.github.com/repos/${owner}/${name}`, {
      headers,
      signal: AbortSignal.timeout(7000),
    });
    if (res.ok) {
      data = await res.json();
    }
  } catch {}

  // 2. Fallback to `gh api` if authenticated locally
  if (!data) {
    try {
      const out = execFileSync("gh", ["api", `repos/${owner}/${name}`], {
        encoding: "utf-8",
        stdio: ["ignore", "pipe", "ignore"],
        timeout: 6000,
      });
      data = JSON.parse(out);
    } catch {}
  }

  // 3. Fallback to scraping GitHub HTML OpenGraph tags if rate-limited
  if (!data) {
    try {
      const htmlRes = await fetch(`https://github.com/${owner}/${name}`, {
        headers: { "User-Agent": "Mozilla/5.0" },
        signal: AbortSignal.timeout(7000),
      });
      if (htmlRes.ok) {
        const html = await htmlRes.text();
        const ogDesc = (html.match(/<meta property="og:description" content="([^"]+)"/i) || [])[1] || "";
        const cleanOg = cleanText(ogDesc.replace(new RegExp(`\\s*-\\s*${owner}/${name}.*$`, "i"), ""), 64);
        data = {
          name,
          full_name: fullName,
          description: cleanOg || `Open-source project by ${owner}`,
          stargazers_count: 0,
          language: "Open Source",
          license: { spdx_id: "MIT" },
        };
      }
    } catch {}
  }

  if (!data) {
    data = {
      name,
      full_name: fullName,
      description: `Ship faster with ${fullName} — open-source developer toolkit.`,
      stargazers_count: 0,
      language: "TypeScript",
      license: { spdx_id: "MIT" },
    };
  }

  const language = cleanText(data.language || "TypeScript", 16);
  const license = cleanText((data.license && data.license.spdx_id && data.license.spdx_id !== "NOASSERTION" ? data.license.spdx_id : "MIT"), 14);
  const stars = Number(data.stargazers_count) || 0;
  const tagline = cleanText(data.description || `Modern ${language} architecture by ${owner}.`, 64);
  const installCmd = inferInstallCommand({ fullName, name: data.name || name, language, pkgJson: null });

  return buildStructuredPayload({
    owner,
    name: data.name || name,
    fullName: data.full_name || fullName,
    tagline,
    stars,
    language,
    license,
    version: "LATEST",
    installCmd,
  });
}

function pageDescription(html) {
  let fallback;
  // Keep quoted values intact, including nested apostrophes or double quotes.
  for (const [tag] of html.matchAll(/<meta\b(?:[^"'<>]|"[^"]*"|'[^']*')*>/gi)) {
    const attrs = Object.create(null);
    for (const [, key, double, single, bare] of tag.matchAll(/\s+([\w:-]+)\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"'=<>]+))/g)) {
      attrs[key.toLowerCase()] = double ?? single ?? bare;
    }
    const content = attrs.content?.trim();
    if (!content) continue;
    if (attrs.property?.toLowerCase() === "og:description") return content;
    if (attrs.name?.toLowerCase() === "description") fallback ??= content;
  }
  return fallback;
}

export async function fetchWebsiteMetadata(urlStr) {
  const u = new URL(urlStr);
  const host = u.hostname.replace(/^www\./, "");
  const name = host.split(".")[0];
  let tagline = `Launch experience for ${host}`;
  try {
    const res = await fetch(urlStr, {
      headers: { "User-Agent": "Mozilla/5.0 (ExplainerVideoBot/3.0)" },
      signal: AbortSignal.timeout(7000),
    });
    if (res.ok) {
      const html = await res.text();
      const desc = pageDescription(html) ||
        (html.match(/<title[^>]*>([^<]+)<\/title>/i) || [])[1] ||
        tagline;
      tagline = cleanText(desc, 64);
    }
  } catch {}

  return buildStructuredPayload({
    owner: host,
    name,
    fullName: host,
    tagline,
    stars: 0,
    language: "Web Platform",
    license: "LIVE",
    version: "LIVE",
    installCmd: `open ${urlStr}`,
  });
}

export function buildStructuredPayload({
  owner,
  name,
  fullName,
  tagline,
  stars = 0,
  language = "TypeScript",
  license = "MIT",
  version = "v1.0",
  installCmd,
}) {
  const cloneCmd = fullName.includes("/") ? `git clone https://github.com/${fullName}` : installCmd;
  const pills = [
    stars >= 50 ? `★ ${stars.toLocaleString("en-US")} GitHub Stars` : `★ ${language} Stack`,
    `${license} · ${language}`,
    "16:9 & 9:16 Ready",
  ];
  const captions = [
    `Meet ${name}: ${tagline}`,
    `Engineered in ${language} for high-velocity developer workflows.`,
    stars >= 100
      ? `Backed by ${stars.toLocaleString("en-US")} GitHub stars across the global community.`
      : `Clean architecture, deterministic execution, and ready to ship.`,
    `Get started in seconds—run ${installCmd}.`,
  ];

  return {
    owner,
    name,
    fullName,
    tagline,
    stars,
    language,
    license,
    version,
    installCmd,
    cloneCmd,
    pills,
    captions,
  };
}

export async function resolveRepoOrUrlPayload(target) {
  if (fs.existsSync(target) && fs.statSync(target).isDirectory()) {
    return inspectLocalRepository(target);
  }
  const gh = parseGitHubSlug(target);
  if (gh) {
    return fetchGitHubRepository(gh);
  }
  if (/^https?:\/\//i.test(target)) {
    return fetchWebsiteMetadata(target);
  }
  return null;
}
