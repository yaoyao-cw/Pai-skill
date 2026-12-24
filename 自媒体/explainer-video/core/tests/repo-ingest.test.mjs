import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import test from "node:test";
import { inspectLocalRepository, fetchWebsiteMetadata } from "../repo-ingest.mjs";

function localRepo(t, pkg, origin) {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), "ingest-"));
  t.after(() => fs.rmSync(dir, { recursive: true, force: true }));
  const git = (...args) => execFileSync("git", ["-C", dir, ...args]);
  git("init", "--quiet");
  if (origin) git("remote", "add", "origin", origin);
  fs.writeFileSync(path.join(dir, "package.json"), JSON.stringify(pkg));
  return inspectLocalRepository(dir);
}

test("a scoped package keeps its install name and clones the actual origin", t => {
  const repo = localRepo(t, { name: "@team/tool", repository: "upstream/tool" },
    "git@github.com:open-source/tool-suite.git");
  assert.equal(repo.name, "tool");
  assert.equal(repo.fullName, "open-source/tool-suite");
  assert.equal(repo.cloneCmd, "git clone https://github.com/open-source/tool-suite");
  assert.equal(repo.installCmd, "npm i @team/tool");
});

test("private package falls back to cloning its monorepo", t => {
  const repo = localRepo(t, { private: true, name: "internal" }, "https://github.com/team/platform.git");
  assert.equal(repo.installCmd, "git clone https://github.com/team/platform");
  assert.equal(repo.cloneCmd, repo.installCmd);
});

test("repository metadata and local names still work without origin", t => {
  const pkg = { name: "@team/cli", bin: "index.js" };
  const repo = localRepo(t, { ...pkg, repository: { url: "git+https://github.com/team/tools.git" } });
  assert.equal(repo.fullName, "team/tools");
  assert.equal(repo.installCmd, "npx @team/cli");
  assert.equal(localRepo(t, pkg).fullName, "open-source/cli");
});

const tagline = async html => (await fetchWebsiteMetadata("data:text/html," + encodeURIComponent(html))).tagline;

test("Open Graph descriptions keep apostrophes and take precedence", async () => {
  assert.equal(await tagline(`<meta name="description" content="fallback">
    <meta property="og:description" content="It's the team's toolkit">`), "It's the team's toolkit");
});

test("description attributes can be reversed and use either delimiter", async () => {
  assert.equal(await tagline(`<META content = 'Press "go" to start' NAME="description">`), 'Press "go" to start');
  assert.equal(await tagline(`<meta name='description' content="Don't stop">`), "Don't stop");
  assert.equal(await tagline(`<meta name="description" data-content="ignore"><title>Backup</title>`), "Backup");
});
