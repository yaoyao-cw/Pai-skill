/**
 * explainer-video · core/runtime/repo-payload.js
 * Decodes live repository / product metadata from `?payload=<base64url>` or `postMessage`
 * so flagship launch styles can turn ANY GitHub repo or URL into a personalized 3D launch film in real time.
 */

function trimClean(str, maxLen = 60) {
  if (!str || typeof str !== "string") return "";
  const cleaned = str.replace(/\s+/g, " ").trim();
  if (cleaned.length <= maxLen) return cleaned;
  return cleaned.slice(0, maxLen - 1).trimEnd() + "…";
}

function decodeBase64UrlJson(raw) {
  if (!raw) return null;
  try {
    const b64 = raw.replace(/-/g, "+").replace(/_/g, "/");
    const pad = b64.length % 4 === 0 ? "" : "=".repeat(4 - (b64.length % 4));
    const bin = atob(b64 + pad);
    const bytes = new Uint8Array(bin.length);
    for (let i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
    const txt = new TextDecoder("utf-8").decode(bytes);
    return JSON.parse(txt);
  } catch {
    try {
      return JSON.parse(decodeURIComponent(raw));
    } catch {
      return null;
    }
  }
}

export function normalizeRepoPayload(raw, defaults = {}) {
  if (!raw || typeof raw !== "object") return { ...defaults, isCustom: false };
  const owner = trimClean(raw.owner || defaults.owner || "open-source", 22);
  const name = trimClean(raw.name || defaults.name || "explainer-video", 24);
  const fullName = trimClean(raw.fullName || `${owner}/${name}`, 36);
  const starsNum = Number.isFinite(Number(raw.stars)) ? Math.max(0, Math.round(Number(raw.stars))) : (defaults.stars ?? 30000);
  const language = trimClean(raw.language || defaults.language || "TypeScript", 16);
  const license = trimClean(raw.license || defaults.license || "MIT", 14);
  const tagline = trimClean(
    raw.tagline || raw.description || defaults.tagline || "Deterministic code-driven launch films at 60fps.",
    64
  );
  const installCmd = trimClean(
    raw.installCmd || defaults.installCmd || `git clone https://github.com/${fullName}`,
    54
  );
  const cloneCmd = trimClean(
    raw.cloneCmd || `git clone https://github.com/${fullName}`,
    56
  );
  const version = trimClean(raw.version || defaults.version || "v1.0", 12);
  const pills = Array.isArray(raw.pills) && raw.pills.length >= 3
    ? raw.pills.slice(0, 3).map((p) => trimClean(String(p), 26))
    : [
        starsNum >= 50 ? `★ ${starsNum.toLocaleString("en-US")} GitHub Stars` : `★ ${language} Open Source`,
        `${license} License · ${language}`,
        "16:9 & 9:16 Ready",
      ];

  const captions = Array.isArray(raw.captions) && raw.captions.length === 4
    ? raw.captions.map((c) => trimClean(String(c), 92))
    : [
        `Meet ${name}: ${tagline}`,
        `Built with ${language} and engineered for instant developer workflows.`,
        starsNum >= 100
          ? `Trusted by ${starsNum.toLocaleString("en-US")} GitHub stargazers across the open-source community.`
          : `Open-source under ${license}—crafted for speed, clarity, and zero friction.`,
        `Run ${installCmd} and ship with ${fullName} today.`,
      ];

  return {
    ...defaults,
    isCustom: true,
    owner,
    name,
    fullName,
    stars: starsNum,
    language,
    license,
    version,
    tagline,
    installCmd,
    cloneCmd,
    pills,
    captions,
  };
}

export function bindRepoPayload(stage, defaults = {}, onChange = null) {
  const params = new URLSearchParams(window.location.search);
  const initialRaw = decodeBase64UrlJson(params.get("payload"));
  let state = normalizeRepoPayload(initialRaw, defaults);

  const applyToStage = (nextState) => {
    state = nextState;
    if (state.isCustom && stage && Array.isArray(stage.captions) && stage.captions.length === 4) {
      for (let i = 0; i < 4; i++) {
        stage.captions[i].text = state.captions[i];
      }
      if (stage.meta) {
        stage.meta.title = `${state.fullName} — ${state.tagline}`;
        stage.meta.narration = state.captions.join(" ");
      }
    }
    if (typeof onChange === "function") onChange(state);
  };

  applyToStage(state);

  window.addEventListener("message", (ev) => {
    const msg = ev && ev.data;
    if (!msg || msg.type !== "EXPLAINER_REPO_PAYLOAD") return;
    const next = msg.payload ? normalizeRepoPayload(msg.payload, defaults) : { ...defaults, isCustom: false };
    applyToStage(next);
  });

  return () => state;
}
