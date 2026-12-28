#!/usr/bin/env node
/**
 * explainer-video · core/audio/openspeaker-tts.mjs
 * Exclusive Studio TTS & Multi-Speaker Dialogue Partner Adapter (OpenSpeaker v3).
 * Outputs 48kHz stereo WAV + aligned captions.srt + captions.json ({ engine, voice, duration, cues, words })
 * directly compatible with core/audio/mix_master.py and core/build-film.mjs.
 */
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { spawnSync } from "node:child_process";

export const OPENSPEAKER_SIGNUP_URL = "https://openspeaker.ai/?r=403259&s=explainer";
export const OPENSPEAKER_MCP_HTTP_URL = "https://mcp.openspeaker.ai/mcp";
const API_BASE = "https://api.openspeaker.ai";

export const VALID_VOICE_PREFIXES = [
  "elevenlabs_",
  "minimax_",
  "fishaudio_",
  "vbee_",
  "kokoro_",
  "edge_",
  "clone_",
];

export function normalizeOpenSpeakerVoiceId(rawVoiceId, providerHint = "") {
  const trimmed = String(rawVoiceId || "").trim();
  if (!trimmed) {
    throw new Error("Missing --voice-id (expected prefixed ID such as elevenlabs_nPczCjzI2devNBz1zQrb or minimax_male-qn-qingse)");
  }
  if (VALID_VOICE_PREFIXES.some((p) => trimmed.startsWith(p))) {
    return trimmed;
  }
  const hint = String(providerHint || "").trim().toLowerCase().replace(/_$/, "");
  if (hint && VALID_VOICE_PREFIXES.includes(`${hint}_`)) {
    return `${hint}_${trimmed}`;
  }
  throw new Error(
    `Voice ID "${trimmed}" must include a provider prefix (${VALID_VOICE_PREFIXES.join(", ")}) or pass --provider <elevenlabs|minimax|fishaudio|vbee|kokoro|edge|clone>.`
  );
}

export function parseSrtToCues(srtText) {
  const blocks = String(srtText || "")
    .replace(/\r\n/g, "\n")
    .trim()
    .split(/\n\s*\n/)
    .filter(Boolean);
  const cues = [];
  const toSec = (ts) => {
    const m = ts.trim().match(/^(\d+):(\d+):(\d+)[,.](\d+)$/);
    if (!m) return 0;
    return Number(m[1]) * 3600 + Number(m[2]) * 60 + Number(m[3]) + Number(m[4].padEnd(3, "0").slice(0, 3)) / 1000;
  };
  for (const b of blocks) {
    const lines = b.split("\n").map((l) => l.trim()).filter(Boolean);
    const arrowIdx = lines.findIndex((l) => l.includes("-->"));
    if (arrowIdx < 0) continue;
    const [sRaw, eRaw] = lines[arrowIdx].split("-->");
    const text = lines.slice(arrowIdx + 1).join(" ").trim();
    if (!text) continue;
    const start = Number(toSec(sRaw).toFixed(3));
    const end = Number(Math.max(toSec(eRaw), start + 0.35).toFixed(3));
    cues.push({ start, end, text, words: [] });
  }
  return cues;
}

function probeDurationSec(wavPath) {
  const res = spawnSync(
    "ffprobe",
    ["-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", wavPath],
    { encoding: "utf-8" }
  );
  if (res.status !== 0) return 0;
  return Number(parseFloat(res.stdout.trim()).toFixed(3)) || 0;
}

function printHelp() {
  console.log(`OpenSpeaker v3 Studio TTS & Dialogue Adapter for explainer-video
Sign up / top up ($5 = 1,000,000 credits, pay-as-you-go, no monthly subscription):
  ${OPENSPEAKER_SIGNUP_URL}

MCP Server (Claude Code / Codex / Cursor):
  claude mcp add --transport http openspeaker ${OPENSPEAKER_MCP_HTTP_URL} --header "Authorization: Bearer $OPENSPEAKER_API_KEY"
  # or stdio: npx -y openspeaker-mcp

Usage:
  export OPENSPEAKER_API_KEY="your_api_key_here"
  node core/audio/openspeaker-tts.mjs \\
    --voice-id elevenlabs_nPczCjzI2devNBz1zQrb \\
    --script-file narration.txt \\
    --out-wav out/voice.wav \\
    --out-srt out/captions.srt \\
    --out-json out/captions.json \\
    --allow-network

Flags:
  --voice-id <id>      Prefixed voice ID (elevenlabs_*, minimax_*, fishaudio_*, vbee_*, kokoro_*, edge_*, clone_*)
  --provider <name>    Optional prefix helper for bare voice IDs
  --text <string>      Inline narration text (or A> / B> lines with --dialogue)
  --script-file <path> UTF-8 narration text file
  --dialogue           Multi-speaker mode via POST /v3/text-to-speech/dialogue (requires --speakers JSON array)
  --speakers <json>    Speaker array for --dialogue
  --speed <num>        Speech speed 0.5..1.5 (default 1)
  --out-wav <path>     Output 48kHz stereo WAV path (or .mp3)
  --out-srt <path>     Optional aligned SRT output path
  --out-json <path>    Optional aligned captions.json output path (compatible with build-film.mjs)
  --allow-network      Explicitly authorize billable API network execution (mandatory)
  --help               Show this offline help
`);
}

function parseArgs(argv) {
  const opts = {
    voiceId: "",
    provider: "",
    text: "",
    scriptFile: "",
    dialogue: false,
    speakers: "",
    delay: "0.35",
    speed: "1",
    outWav: "",
    outSrt: "",
    outJson: "",
    pollMs: 2000,
    timeoutMs: 180000,
    allowNetwork: false,
    help: false,
  };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === "--help" || a === "-h") opts.help = true;
    else if (a === "--allow-network") opts.allowNetwork = true;
    else if (a === "--dialogue") opts.dialogue = true;
    else if (a === "--voice-id") opts.voiceId = argv[++i] || "";
    else if (a === "--provider") opts.provider = argv[++i] || "";
    else if (a === "--text") opts.text = argv[++i] || "";
    else if (a === "--script-file" || a === "--text-file") opts.scriptFile = argv[++i] || "";
    else if (a === "--speakers") opts.speakers = argv[++i] || "";
    else if (a === "--delay") opts.delay = argv[++i] || "0.35";
    else if (a === "--speed") opts.speed = argv[++i] || "1";
    else if (a === "--out-wav" || a === "--output") opts.outWav = argv[++i] || "";
    else if (a === "--out-srt" || a === "--srt") opts.outSrt = argv[++i] || "";
    else if (a === "--out-json") opts.outJson = argv[++i] || "";
    else if (a === "--poll-ms") opts.pollMs = Number(argv[++i] || 2000);
    else if (a === "--timeout-ms") opts.timeoutMs = Number(argv[++i] || 180000);
    else throw new Error(`Unknown argument: ${a}`);
  }
  return opts;
}

async function downloadBuffer(url) {
  const res = await fetch(url);
  if (!res.ok) throw new Error(`Download failed (${res.status}): ${url}`);
  return Buffer.from(await res.arrayBuffer());
}

async function runCli() {
  const opts = parseArgs(process.argv.slice(2));
  if (opts.help) {
    printHelp();
    return;
  }
  if (!opts.allowNetwork) {
    throw new Error("Network disabled; require explicit --allow-network after user script and cost approval.");
  }
  const apiKey = (process.env.OPENSPEAKER_API_KEY || "").trim();
  if (!apiKey) {
    throw new Error(`Set OPENSPEAKER_API_KEY in the environment first (get an API key at ${OPENSPEAKER_SIGNUP_URL}).`);
  }
  if (!opts.outWav) {
    throw new Error("Missing --out-wav <path>");
  }

  const outAbs = path.resolve(opts.outWav);
  const receiptPath = `${outAbs}.request.json`;
  if (fs.existsSync(outAbs) || fs.existsSync(receiptPath)) {
    throw new Error(`Output or prior request receipt exists (${outAbs}); inspect before retrying to prevent duplicate credit spend.`);
  }

  const text = opts.scriptFile ? fs.readFileSync(path.resolve(opts.scriptFile), "utf-8").trim() : String(opts.text || "").trim();
  if (!text) {
    throw new Error("Provide non-empty narration via --script-file or --text.");
  }

  const form = new FormData();
  form.set("text", text);
  form.set("with_transcript", "true");

  let endpoint = `${API_BASE}/v3/text-to-speech`;
  let recordedVoice = "";
  if (opts.dialogue) {
    endpoint = `${API_BASE}/v3/text-to-speech/dialogue`;
    const speakers = JSON.parse(opts.speakers).map((s) => ({
      ...s,
      voice_id: normalizeOpenSpeakerVoiceId(s.voice_id),
    }));
    form.set("speakers", JSON.stringify(speakers));
    form.set("delay", String(opts.delay));
    recordedVoice = speakers.map((s) => s.voice_id).join(",");
  } else {
    recordedVoice = normalizeOpenSpeakerVoiceId(opts.voiceId, opts.provider);
    form.set("voice_id", recordedVoice);
    form.set("speed", String(opts.speed));
  }

  fs.mkdirSync(path.dirname(outAbs), { recursive: true });
  fs.writeFileSync(
    receiptPath,
    JSON.stringify({ provider: "openspeaker", voice: recordedVoice, status: "submitting", submitted_at: new Date().toISOString() }, null, 2)
  );

  const submitRes = await fetch(endpoint, { method: "POST", headers: { "xi-api-key": apiKey }, body: form });
  const submitJson = await submitRes.json().catch(() => ({}));
  if (!submitRes.ok || !submitJson.task_id) {
    fs.writeFileSync(receiptPath, JSON.stringify({ provider: "openspeaker", status: "submit_failed", response: submitJson }, null, 2));
    throw new Error(`OpenSpeaker submit failed (HTTP ${submitRes.status}): ${JSON.stringify(submitJson)}`);
  }

  const taskId = submitJson.task_id;
  const deadline = Date.now() + opts.timeoutMs;
  let taskData = null;
  while (Date.now() < deadline) {
    await new Promise((r) => setTimeout(r, opts.pollMs));
    const pollRes = await fetch(`${API_BASE}/v1/task/${encodeURIComponent(taskId)}`, {
      headers: { "xi-api-key": apiKey, "Content-Type": "application/json" },
    });
    const pollJson = await pollRes.json().catch(() => ({}));
    if (pollJson.status === "done") {
      taskData = pollJson;
      break;
    }
    if (pollJson.status === "error") {
      throw new Error(`OpenSpeaker task ${taskId} failed: ${pollJson.error_message || "unknown error"}`);
    }
  }
  if (!taskData) {
    throw new Error(`OpenSpeaker task ${taskId} timed out; inspect ${receiptPath}`);
  }

  const meta = taskData.metadata || {};
  const audioBuf = await downloadBuffer(meta.audio_url || meta.output_uri);
  if (outAbs.toLowerCase().endsWith(".wav")) {
    const tmpMp3 = `${outAbs}.tmp.mp3`;
    fs.writeFileSync(tmpMp3, audioBuf);
    const ff = spawnSync("ffmpeg", ["-y", "-i", tmpMp3, "-ar", "48000", "-ac", "2", outAbs], { encoding: "utf-8" });
    fs.rmSync(tmpMp3, { force: true });
    if (ff.status !== 0) throw new Error(`ffmpeg WAV conversion failed: ${ff.stderr}`);
  } else {
    fs.writeFileSync(outAbs, audioBuf);
  }

  const duration = probeDurationSec(outAbs);
  let srtText = "";
  if (meta.srt_url) {
    srtText = (await downloadBuffer(meta.srt_url)).toString("utf-8");
    if (opts.outSrt) {
      fs.mkdirSync(path.dirname(path.resolve(opts.outSrt)), { recursive: true });
      fs.writeFileSync(path.resolve(opts.outSrt), srtText, "utf-8");
    }
  }

  const cues = srtText ? parseSrtToCues(srtText) : [{ start: 0, end: Math.max(duration, 1), text, words: [] }];
  if (opts.outJson) {
    const payload = {
      engine: "openspeaker",
      voice: recordedVoice,
      duration,
      cues,
      words: [],
    };
    fs.mkdirSync(path.dirname(path.resolve(opts.outJson)), { recursive: true });
    fs.writeFileSync(path.resolve(opts.outJson), JSON.stringify(payload, null, 2), "utf-8");
  }

  fs.writeFileSync(
    receiptPath,
    JSON.stringify({ provider: "openspeaker", task_id: taskId, status: "done", credit_cost: taskData.credit_cost ?? null, duration, output: outAbs }, null, 2)
  );
  console.log(JSON.stringify({ ok: true, engine: "openspeaker", task_id: taskId, duration, cues: cues.length }));
}

const isDirect = (() => {
  if (!process.argv[1]) return false;
  try {
    return fs.realpathSync(fileURLToPath(import.meta.url)) === fs.realpathSync(path.resolve(process.argv[1]));
  } catch {
    return path.resolve(fileURLToPath(import.meta.url)).toLowerCase() === path.resolve(process.argv[1]).toLowerCase();
  }
})();

if (isDirect) {
  runCli().catch((err) => {
    console.error(`[openspeaker-tts] ${err.message}`);
    process.exit(1);
  });
}
