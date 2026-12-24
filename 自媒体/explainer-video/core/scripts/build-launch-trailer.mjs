#!/usr/bin/env node
/**
 * explainer-video · scripts/build-launch-trailer.mjs
 * Compiles the 24.0-Second (128 BPM) 16:9 Official Launch Trailer ("The Last Boring Explainer"):
 * - 0.00s–2.81s: Fourth-Wall Meta Hook! Dull white Arial corporate PPT -> red curve pierces ceiling ->
 *   fibrous 3D paper tear reveals sunlit $1B Skyscraper world!
 * - 2.81s–11.25s: 9-World Day-and-Night 3D Physical-World Montage.
 * - 11.25s–15.00s: Instant Repo-to-3D-Film (`$ npx explainer-video shadcn-ui/ui` -> Studio 3D MacBook & Skyline).
 * - 15.00s–17.81s: Clean 4×3 Gallery Living 12-World Pull-Back -> Optical Portal Zoom-Through!
 * - 17.81s–24.00s: Dedicated Three.js 3D Apple-Keynote Finale (`trailer/finale-stage.html`) — orbiting titanium
 *   & refractive crystal halo, sweeping horizon key-light, staggered metallic title reveal, live-typed CLI command,
 *   arpeggiated Cmaj9 piano/pad resolution chord, and 3.5s resonant decay into velvet black (zero abruptness!).
 */

import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { execFileSync } from "node:child_process";
import { fileURLToPath } from "node:url";
import { renderExplainer } from "../render/render-video.mjs";
import { launchHeadlessBrowser } from "../render/browser.mjs";
import { encodePayloadBase64Url } from "../repo-ingest.mjs";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const REPO_ROOT = path.resolve(__dirname, "../..");
const SHOWCASE_DIR = path.join(REPO_ROOT, "out/showcase");

const SHADCN_PAYLOAD = encodePayloadBase64Url({
  owner: "shadcn-ui",
  name: "shadcn/ui",
  fullName: "shadcn-ui/ui",
  tagline: "Beautifully designed components built with Radix & Tailwind.",
  stars: 86400,
  language: "TypeScript",
  license: "MIT",
  version: "v2.4",
  installCmd: "npx shadcn@latest init",
  cloneCmd: "git clone https://github.com/shadcn-ui/ui",
  pills: ["86,400 GitHub Stars", "MIT · TypeScript", "16:9 & 9:16 Ready"],
});

async function captureCleanClips(clipDir) {
  fs.mkdirSync(clipDir, { recursive: true });
  fs.mkdirSync(SHOWCASE_DIR, { recursive: true });

  const legacy9 = path.join(SHOWCASE_DIR, "launch-trailer-9x16.mp4");
  if (fs.existsSync(legacy9)) fs.unlinkSync(legacy9);

  // Always re-render `finale3d.mp4` so edits to `trailer/finale-stage.html` take effect immediately!
  const finaleClip = path.join(clipDir, "finale3d.mp4");
  if (fs.existsSync(finaleClip)) fs.unlinkSync(finaleClip);

  const specs16 = [
    { key: "tower", target: "wealth-scale-skyscraper?nocap=1", start: 7.5, dur: 4.0 },
    { key: "vox", target: "vox-halftone?nocap=1", start: 6.5, dur: 3.8 },
    { key: "domino", target: "domino-chain-3d?nocap=1", start: 7.5, dur: 3.8 },
    { key: "processor", target: "branch-hardware-3d?nocap=1", start: 6.3, dur: 3.8 },
    { key: "crystal", target: "kurzgesagt-cosmos?nocap=1", start: 10.0, dur: 3.8 },
    { key: "dossier", target: "lemmino-noir-dossier?nocap=1", start: 10.2, dur: 3.8 },
    { key: "attention", target: "llm-transformer-3d?nocap=1", start: 8.5, dur: 3.8 },
    { key: "crime", target: "fern-3d-crime-room?nocap=1", start: 7.5, dur: 3.8 },
    { key: "mapspot", target: "spotlight-map-flyover?nocap=1", start: 7.5, dur: 3.8 },
    { key: "glass", target: "liquid-glass-manifesto?nocap=1", start: 7.0, dur: 3.8 },
    { key: "lever", target: "pareto-80-20-lever?nocap=1", start: 8.0, dur: 3.8 },
    { key: "shadcn_mac", target: `macbook-3d-showcase?nocap=1&payload=${SHADCN_PAYLOAD}`, start: 6.5, dur: 3.8 },
    { key: "shadcn_sky", target: `github-3d-skyline?nocap=1&payload=${SHADCN_PAYLOAD}`, start: 10.2, dur: 3.8 },
    { key: "finale3d", target: path.join(REPO_ROOT, "core/trailer/finale-stage.html"), start: 0.0, dur: 6.2 },
  ];

  const browser = await launchHeadlessBrowser();
  try {
    const concurrency = 4;
    for (let i = 0; i < specs16.length; i += concurrency) {
      const batch = specs16.slice(i, i + concurrency);
      await Promise.all(
        batch.map(async (sp) => {
          const out = path.join(clipDir, `${sp.key}.mp4`);
          if (fs.existsSync(out)) return;
          console.log(`  • Capturing clean 16:9 3D shot: ${sp.key}`);
          await renderExplainer({
            target: sp.target,
            aspect: "16:9",
            fps: 30,
            startTime: sp.start,
            duration: sp.dur,
            outMp4: out,
            browserInstance: browser,
          });
        })
      );
    }
  } finally {
    await browser.close();
  }
}

function buildCompositedTrailerAndAudio(clipDir) {
  const pyScript = path.join(clipDir, "compose_24s_v7.py");
  const out16 = path.join(SHOWCASE_DIR, "launch-trailer-16x9.mp4");

  const pyCode = `
import math, os, subprocess, sys
import numpy as np
from scipy import signal
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

sys.path.insert(0, ${JSON.stringify(path.join(REPO_ROOT, "core/audio"))})
from synth_audio import SR, synth_sfx, write_wav_stereo

CLIP_DIR = ${JSON.stringify(clipDir)}
OUT_16 = ${JSON.stringify(out16)}

DUR = 24.0
FPS = 30
TOTAL_FRAMES = int(DUR * FPS)  # 720 frames (24.0s)
BEAT = 60.0 / 128.0            # 0.46875s per beat @ 128 BPM
FINALE_SEC = 38 * BEAT         # 17.8125s -> 24.00s (6.19s luxurious 3D Finale!)

def load_sf(size, weight=800):
    f = ImageFont.truetype("/System/Library/Fonts/SFNS.ttf", size)
    try:
        f.set_variation_by_axes([100, min(96, max(17, size)), 400, weight])
    except Exception:
        pass
    return f

def load_serif_italic(size, bold=False):
    p = "/System/Library/Fonts/Supplemental/Georgia Bold Italic.ttf" if bold else "/System/Library/Fonts/Supplemental/Georgia Italic.ttf"
    return ImageFont.truetype(p, size)

def load_arial(size, bold=False):
    p = "/System/Library/Fonts/Supplemental/Arial Bold.ttf" if bold else "/System/Library/Fonts/Supplemental/Arial.ttf"
    return ImageFont.truetype(p, size)

def load_mono(size):
    return ImageFont.truetype("/System/Library/Fonts/SFNSMono.ttf", size)

# ---------------------------------------------------------------------------
# 1. Audio Score: 60Hz Hum -> Paper Rip -> 128 BPM Sizzle -> Arpeggiated Cmaj9 Keynote Finale!
# ---------------------------------------------------------------------------
def build_128bpm_tear_audio(out_wav):
    n = int(DUR * SR)
    mix = np.zeros((n, 2), dtype=np.float64)
    rng = np.random.default_rng(2029)

    # 0.00s - 1.50s: Deadpan office hum before the slide rips
    hum_end = int(1.52 * SR)
    ht = np.arange(hum_end) / SR
    hum = (np.sin(2 * np.pi * 60.0 * ht) * 0.032 + np.sin(2 * np.pi * 120.0 * ht) * 0.018) * np.minimum(1.0, ht / 0.1)
    mix[:hum_end, 0] += hum
    mix[:hum_end, 1] += hum

    # Fibrous paper-rip burst at t = 1.48s..2.05s
    rip_i = int(1.48 * SR)
    rip_l = int(0.55 * SR)
    rt = np.arange(rip_l) / SR
    rnoise = rng.standard_normal(rip_l)
    br, ar = signal.butter(2, [1200 / (SR / 2), 7500 / (SR / 2)], btype="band")
    crackle = (rng.random(rip_l) > 0.82).astype(np.float64) * 1.4 + 0.35
    rip_wave = signal.lfilter(br, ar, rnoise * crackle) * np.sin(np.pi * (rt / 0.55)) * 0.50
    mix[rip_i:rip_i+rip_l, 0] += rip_wave
    mix[rip_i:rip_i+rip_l, 1] += np.roll(rip_wave, 24)

    # 128 BPM driving sizzle groove from Beat 4 (1.875s) up to Beat 38 (17.8125s)
    # 128 BPM driving C-minor electronic groove across the ENTIRE body AND seamless half-time Cm9 outro!
    # Zero jarring genre/key switch at 17.8s: same 128 BPM pulse, same C-minor harmonic DNA throughout!
    all_beats = int(DUR / BEAT) + 1
    for b in range(4, all_beats):
        bt = b * BEAT
        idx = int(bt * SR)
        if idx >= n:
            break
        in_outro = bt >= FINALE_SEC - 0.02
        # In the outro (Beats 38..45, 17.81s..21.56s), switch seamlessly to half-time kick (every 2 beats)
        # with gentle envelope taper so the groove carries straight through the transition instead of cutting dead!
        drum_fade = max(0.0, 1.0 - max(0.0, (bt - 20.6) / 2.2))

        play_kick = (not in_outro) or (b % 2 == 0 and bt < 21.8)
        if play_kick and drum_fade > 0.02:
            kl = min(int(0.26 * SR), n - idx)
            kt = np.arange(kl) / SR
            f_env = 52.0 + 138.0 * np.exp(-kt * 34.0)
            phase = 2 * np.pi * np.cumsum(f_env) / SR
            kick = np.sin(phase) * np.exp(-kt * 9.0) * 0.64
            click = np.sin(2 * np.pi * 1800 * kt) * np.exp(-kt * 95.0) * (0.12 if in_outro else 0.18)
            k_wave = np.tanh((kick + click) * 1.35) * 0.56 * drum_fade
            mix[idx:idx+kl, 0] += k_wave
            mix[idx:idx+kl, 1] += k_wave

        if (not in_outro) and (b % 2 == 1):
            cl = min(int(0.16 * SR), n - idx)
            ct = np.arange(cl) / SR
            noise = rng.standard_normal(cl)
            b_filt, a_filt = signal.butter(2, [950 / (SR / 2), 5000 / (SR / 2)], btype="band")
            clap = signal.lfilter(b_filt, a_filt, noise) * np.exp(-ct * 26.0) * 0.42
            mix[idx:idx+cl, 0] += clap * 1.05
            mix[idx:idx+cl, 1] += np.roll(clap, 18) * 0.98

        for sub in range(4):
            st = bt + sub * (BEAT / 4.0)
            si = int(st * SR)
            if si >= n or st >= 22.4:
                continue
            hat_scale = (0.55 * drum_fade) if in_outro else 1.0
            if sub in (1, 2, 3) and hat_scale > 0.03:
                hl = min(int(0.055 * SR), n - si)
                ht2 = np.arange(hl) / SR
                hnoise = rng.standard_normal(hl)
                bh, ah = signal.butter(2, 6500 / (SR / 2), btype="high")
                hat = signal.lfilter(bh, ah, hnoise) * np.exp(-ht2 * (55.0 if sub == 2 else 85.0)) * (0.14 if sub == 2 else 0.08) * hat_scale
                pan = 0.18 if sub % 2 == 0 else -0.18
                mix[si:si+hl, 0] += hat * (1 - pan)
                mix[si:si+hl, 1] += hat * (1 + pan)

            # Continuous C-minor saw-bass across BOTH body and outro (tapers gently in outro so zero drop at 17.8s!)
            bass_scale = (0.58 * drum_fade) if in_outro else 1.0
            if bass_scale > 0.03:
                prog_notes = [65.41, 77.78, 58.27, 65.41]  # C2 -> Eb2 -> Bb1 -> C2 (C minor!)
                root_f = prog_notes[(b // 4) % 4] * (1.0 if in_outro else (2.0 if sub == 2 else 1.0))
                bl = min(int((BEAT / 4.0) * 0.92 * SR), n - si)
                bt_arr = np.arange(bl) / SR
                saw = 2.0 * ((bt_arr * root_f) % 1.0) - 1.0
                bb, ab = signal.butter(2, (340 if in_outro else 430) / (SR / 2), btype="low")
                bass = signal.lfilter(bb, ab, saw) * np.exp(-bt_arr * (9.5 if in_outro else 12.0)) * 0.28 * bass_scale
                mix[si:si+bl, 0] += bass
                mix[si:si+bl, 1] += bass

    # -----------------------------------------------------------------------
    # COHESIVE C-MINOR (Cm9) ANALOG SYNTH PAD — Pre-swells at 15.0s so 17.8s is 100% seamless!
    # -----------------------------------------------------------------------
    pad_start = int(15.00 * SR)
    pad_l_len = n - pad_start
    pt = np.arange(pad_l_len) / SR  # 0.0s (at t=15.0s) -> 9.0s (at t=24.0s)
    # Exact C-minor-9th voicing matching the track's C-Eb-Bb bassline: C2, G2, C3, Eb3, G3, Bb3, D4!
    cm9_freqs = [65.41, 98.00, 130.81, 155.56, 196.00, 233.08, 293.66]
    syn_l = np.zeros(pad_l_len)
    syn_r = np.zeros(pad_l_len)

    # Gradual pre-swell from t=15.0s..17.8s (0.0 -> 0.55), cresting smoothly at 17.8s..21.0s (1.0),
    # then silky 2.8s filter/volume fade out to velvet silence at 24.0s!
    rise = np.clip(pt / 2.81, 0.0, 1.0) ** 1.6
    tail_fade = np.clip((9.0 - pt) / 2.6, 0.0, 1.0)
    tail_smooth = tail_fade * tail_fade * (3.0 - 2.0 * tail_fade)
    syn_env = rise * tail_smooth

    for ci, pf in enumerate(cm9_freqs):
        det = 0.0028 * np.sin(2 * np.pi * (0.38 + ci * 0.06) * pt)
        s_l = np.sin(2 * np.pi * pf * (1.0 + det) * pt) * 0.7 + (2.0 * ((pt * pf * 1.001) % 1.0) - 1.0) * 0.3
        s_r = np.sin(2 * np.pi * pf * (1.0 - det) * pt + 0.5) * 0.7 + (2.0 * ((pt * pf * 0.999) % 1.0) - 1.0) * 0.3
        gain = 0.075 if ci >= 2 else 0.105
        syn_l += s_l * gain
        syn_r += s_r * gain

    b_lp, a_lp = signal.butter(2, 1150 / (SR / 2), btype="low")
    syn_l = signal.lfilter(b_lp, a_lp, syn_l) * syn_env
    syn_r = signal.lfilter(b_lp, a_lp, syn_r) * syn_env
    mix[pad_start:, 0] += syn_l
    mix[pad_start:, 1] += syn_r

    # Subtle keystrokes during finale live CLI typing (zero jarring genre/sfx switch!)
    for ki in range(6):
        kt_sec = FINALE_SEC + 1.24 + ki * 0.19
        si = int(kt_sec * SR)
        s = synth_sfx("type_tick", seed=90 + ki)
        el = min(n, si + len(s))
        if el > si:
            mix[si:el] += s[:el - si] * 0.24

    cut_sfx = [
        (0.78, "riser", 0.70),
        (1.86, "sub_hit", 0.95),
        (2.81, "impact", 0.80),
        (3.75, "shutter", 0.62), (4.69, "whoosh", 0.65), (5.62, "shutter", 0.62),
        (6.56, "pop", 0.62), (7.50, "whoosh", 0.65), (8.44, "shutter", 0.62),
        (9.38, "impact", 0.68), (10.31, "shutter", 0.62),
        (11.25, "whoosh", 0.82), (11.55, "type_tick", 0.68), (11.90, "ping", 0.72),
        (13.12, "shutter", 0.75),
        (15.00, "whoosh", 0.82),
    ]
    for sec, kind, gain in cut_sfx:
        si = int(sec * SR)
        s = synth_sfx(kind, seed=int(sec * 100) + 13)
        el = min(n, si + len(s))
        if el > si:
            mix[si:el] += s[:el - si] * gain

    # Final 0.35s ultra-clean zero-crossing guard
    tail = int(0.35 * SR)
    mix[-tail:] *= np.linspace(1.0, 0.0, tail)[:, None]
    peak = np.max(np.abs(mix))
    if peak > 0.95:
        mix *= (0.93 / peak)

    raw_wav = os.path.join(CLIP_DIR, "sizzle_raw.wav")
    write_wav_stereo(raw_wav, mix)
    subprocess.run([
        "ffmpeg", "-y", "-i", raw_wav,
        "-af", "loudnorm=I=-14:TP=-1.5:LRA=9",
        "-ar", "48000", "-ac", "2", out_wav
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

# ---------------------------------------------------------------------------
# 2. Decode 16:9 3D Clips (Including 190-frame Three.js Finale!)
# ---------------------------------------------------------------------------
def decode_frames(mp4_path, w, h, max_frames=195):
    cmd = [
        "ffmpeg", "-i", mp4_path,
        "-vf", f"scale={w}:{h},fps={FPS}",
        "-frames:v", str(max_frames),
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-"
    ]
    raw = subprocess.check_output(cmd, stderr=subprocess.DEVNULL)
    frame_sz = w * h * 3
    cnt = len(raw) // frame_sz
    return [Image.frombytes("RGB", (w, h), raw[i*frame_sz:(i+1)*frame_sz]) for i in range(cnt)]

print("  • Decoding 16:9 3D physical-world & Three.js Finale clips into memory...")
CLIPS_16 = {
    k: decode_frames(os.path.join(CLIP_DIR, f"{k}.mp4"), 1920, 1080, max_frames=(195 if k == "finale3d" else 125))
    for k in [
        "tower", "vox", "domino", "processor", "crystal", "dossier",
        "attention", "crime", "mapspot", "glass", "lever",
        "shadcn_mac", "shadcn_sky", "finale3d"
    ]
}

def build_alabaster_canvas():
    rng = np.random.default_rng(99)
    w, h = 1920, 1080
    yy = np.linspace(0.0, 1.0, h)[:, None]
    xx = np.linspace(0.0, 1.0, w)[None, :]
    dist = np.sqrt((xx - 0.5) ** 2 * 0.8 + (yy - 0.32) ** 2)
    base = np.zeros((h, w, 3), dtype=np.float64)
    base[:, :, 0] = 252.0 - dist * 12.0
    base[:, :, 1] = 250.0 - dist * 13.0
    base[:, :, 2] = 245.0 - dist * 16.0
    grain = rng.normal(0.0, 1.35, (h, w, 1))
    arr = np.clip(base + grain, 0, 255).astype(np.uint8)
    return Image.fromarray(arr)

ALABASTER_BG = build_alabaster_canvas()

def render_boring_ppt(w, h, chart_u):
    im = Image.new("RGB", (w, h), (255, 255, 255))
    d = ImageDraw.Draw(im)
    px = 130
    f_title = load_arial(52, True)
    f_sub = load_arial(24, False)
    f_bul = load_arial(27, False)
    f_foot = load_arial(17, False)

    d.rectangle((0, 0, w, 16), fill=(43, 87, 154))
    fh = 52
    d.rectangle((0, h - fh, w, h), fill=(229, 231, 235))
    d.text((px, h - fh + 16), "CONFIDENTIAL — Q3_Explainer_Deck_FINAL_v9.pptx", font=f_foot, fill=(107, 114, 128))
    d.text((w - px - 90, h - fh + 16), "Slide 1 / 42", font=f_foot, fill=(107, 114, 128))

    d.text((px, 92), "The Future of Video Explainers", font=f_title, fill=(31, 41, 55))
    d.text((px, 156), "Agenda & Key Takeaways  |  Default Slide Template", font=f_sub, fill=(107, 114, 128))
    d.line((px, 196, w - px, 196), fill=(209, 213, 219), width=2)

    bullets = [
        "• Bullet 1: Generic slideshows lose 74% of viewers in 3 seconds",
        "• Bullet 2: AI video models still garble real text, numbers, and code",
        "• Bullet 3: Please stay awake for the remaining 41 slides...",
    ]
    for bi, btxt in enumerate(bullets):
        d.text((px, 232 + bi * 50), btxt, font=f_bul, fill=(55, 65, 81))

    bx0, by0 = px, 420
    bx1, by1 = w - px, h - fh - 64
    d.rectangle((bx0, by0, bx1, by1), fill=(249, 250, 251), outline=(156, 163, 175), width=2)
    for gi in range(1, 5):
        gy = by0 + (by1 - by0) * gi // 5
        d.line((bx0, gy, bx1, gy), fill=(229, 231, 235), width=1)

    pts = []
    steps = 60
    max_s = max(2, int(steps * min(1.0, chart_u)))
    bw = (bx1 - bx0) - 56
    bh = (by1 - by0) - 48
    for i in range(max_s + 1):
        u = i / steps
        x = bx0 + 28 + u * bw
        spike = (max(0.0, (u - 0.36) / 0.64) ** 3.7) * (bh * 2.35)
        y = by1 - 24 - u * 22 - spike
        pts.append((x, y))
    if len(pts) >= 2:
        d.line(pts, fill=(220, 38, 38), width=6)
    return im

def composite_paper_tear(world_im, ppt_im, tear_p):
    if tear_p <= 0.001:
        return ppt_im.copy()
    if tear_p >= 0.999:
        return world_im.copy()
    w, h = world_im.size
    out = world_im.convert("RGBA")
    ease = tear_p * tear_p * (3.0 - 2.0 * tear_p)

    segs = 44
    seam = []
    for i in range(segs + 1):
        v = i / segs
        jag = math.sin(v * 19.0 + 1.3) * (w * 0.026) + math.cos(v * 47.0 + 0.7) * (w * 0.011) + math.sin(v * 97.0) * (w * 0.004)
        seam.append((w * 0.5 + jag, v * h))

    for side in (-1, 1):
        layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        fiber_poly = []
        ink_poly = []
        if side < 0:
            fiber_poly.append((0, 0))
            ink_poly.append((0, 0))
            for idx, (sx, sy) in enumerate(seam):
                fiber_poly.append((sx + 13 + (idx % 3) * 3, sy))
                ink_poly.append((sx, sy))
            fiber_poly.append((0, h))
            ink_poly.append((0, h))
        else:
            fiber_poly.append((w, 0))
            ink_poly.append((w, 0))
            for idx, (sx, sy) in enumerate(seam):
                fiber_poly.append((sx - 13 - (idx % 3) * 3, sy))
                ink_poly.append((sx, sy))
            fiber_poly.append((w, h))
            ink_poly.append((w, h))

        ld.polygon(fiber_poly, fill=(242, 238, 229, 255))
        mask = Image.new("L", (w, h), 0)
        ImageDraw.Draw(mask).polygon(ink_poly, fill=255)
        layer.paste(ppt_im.convert("RGBA"), (0, 0), mask)

        dx = int(side * ease * w * 0.68)
        dy = int(ease * h * 0.07)
        angle = -side * ease * 12.0
        rot = layer.rotate(angle, resample=Image.Resampling.BILINEAR, center=(0 if side < 0 else w, int(h * 0.85)))

        alpha_ch = rot.split()[3]
        sh = Image.new("RGBA", (w, h), (8, 12, 22, 0))
        sh.putalpha(alpha_ch.point(lambda a: int(a * 0.44 * (1.0 - tear_p * 0.45))))
        sh = sh.filter(ImageFilter.GaussianBlur(16))
        out.alpha_composite(sh, dest=(dx + side * 14, dy + 22))
        out.alpha_composite(rot, dest=(dx, dy))

    return out.convert("RGB")

def get_zoomed_frame(frames, idx, zoom=1.0, target_size=(1920, 1080)):
    im = frames[min(idx, len(frames) - 1) if zoom == 1.0 and len(frames) > 150 else (idx % len(frames))]
    tw, th = target_size
    if im.size != (tw, th):
        iw, ih = im.size
        sc = max(tw / iw, th / ih) * zoom
        nw, nh = int(round(iw * sc)), int(round(ih * sc))
        resized = im.resize((nw, nh), Image.Resampling.BILINEAR)
        x0 = (nw - tw) // 2
        y0 = (nh - th) // 2
        return resized.crop((x0, y0, x0 + tw, y0 + th))
    if abs(zoom - 1.0) < 0.002:
        return im.copy()
    cw = int(round(tw / zoom))
    ch = int(round(th / zoom))
    x0 = (tw - cw) // 2
    y0 = (th - ch) // 2
    return im.crop((x0, y0, x0 + cw, y0 + ch)).resize((tw, th), Image.Resampling.BILINEAR)

def paste_gallery_tile(base, sub_img, x, y, radius=14, border_col=(20, 20, 19, 26), shadow=False):
    w, h = sub_img.size
    if shadow:
        sh = Image.new("RGBA", (w + 56, h + 56), (0, 0, 0, 0))
        sd = ImageDraw.Draw(sh)
        sd.rounded_rectangle((28, 34, 28 + w, 34 + h), radius=radius, fill=(15, 23, 42, 46))
        sh = sh.filter(ImageFilter.GaussianBlur(16))
        base.paste(sh, (x - 28, y - 28), sh)
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, w - 1, h - 1), radius=radius, fill=255)
    base.paste(sub_img, (x, y), mask)
    rim = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(rim).rounded_rectangle((0, 0, w - 1, h - 1), radius=radius, outline=border_col, width=2)
    base.paste(rim, (x, y), rim)

F_HEAD_16 = load_sf(48, 800)
F_HEAD_IT_16 = load_serif_italic(50, False)
F_PILL_16 = load_mono(19)
F_CMD_16 = load_mono(26)

PHYSICAL_9 = [
    ("vox",     "01 · MAPPING VANCOUVER",         True),
    ("domino",  "02 · 1.3 KM DESERT DOMINOES",    True),
    ("processor", "03 · INSIDE A PROCESSOR",      False),
    ("crystal",   "04 · A RAINBOW IN A CRYSTAL",  True),
    ("dossier",   "05 · THE GEORGE YARD DOSSIER", False),
    ("attention", "06 · INSIDE A TRANSFORMER",    False),
    ("crime",   "07 · 3D CRIME ROOM MAQUETTE",    False),
    ("mapspot", "08 · ALPINE RELIEF SEARCHLIGHT", False),
    ("glass",   "09 · REFRACTIVE SERIF SCULPTURE",True),
]

WALL_12 = [
    "tower", "vox", "domino", "processor",
    "crystal", "dossier", "attention", "crime",
    "mapspot", "lever", "glass", "shadcn_mac"
]

def build_wall_frame(f_idx):
    wall = Image.new("RGB", (1920, 1080), (7, 9, 14))
    cw, ch = 452, 328
    gap_x, gap_y = 22, 22
    start_x = (1920 - (4 * cw + 3 * gap_x)) // 2
    start_y = (1080 - (3 * ch + 2 * gap_y)) // 2
    for wi, wkey in enumerate(WALL_12):
        r, c = wi // 4, wi % 4
        wx = start_x + c * (cw + gap_x)
        wy = start_y + r * (ch + gap_y)
        tile = get_zoomed_frame(CLIPS_16[wkey], f_idx + wi * 3, zoom=1.0, target_size=(cw, ch))
        paste_gallery_tile(wall, tile, wx, wy, radius=14, border_col=(255, 255, 255, 42), shadow=False)
    return wall

def render_16x9(audio_wav):
    print("  • Compositing 720 frames (24.0s) of 16:9 'The Last Boring Explainer' Master Trailer...")
    proc = subprocess.Popen([
        "ffmpeg", "-y",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1920x1080", "-r", str(FPS), "-i", "-",
        "-i", audio_wav,
        "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
        OUT_16
    ], stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    for f in range(TOTAL_FRAMES):
        t = f / FPS

        # SECTION 1 (0.00s - 2.8125s): Boring White Corporate PPT -> Red Curve Pierces Ceiling -> Physical Paper Tear!
        if t < 6 * BEAT:
            chart_u = min(1.0, max(0.0, (t - 0.15) / 1.28))
            ppt = render_boring_ppt(1920, 1080, chart_u)
            world_u = max(0.0, (t - 1.45) / (6 * BEAT - 1.45))
            world = get_zoomed_frame(CLIPS_16["tower"], int(world_u * 38), zoom=1.0 + 0.06 * world_u)
            tear_p = min(1.0, max(0.0, (t - 1.48) / 0.72))
            frame = composite_paper_tear(world, ppt, tear_p)

        # SECTION 2 (2.8125s - 11.25s): 9-World Day/Night Physical-Cinema Montage
        elif t < 24 * BEAT:
            lt = t - 6 * BEAT
            seg_dur = 2 * BEAT
            s_idx = min(8, int(lt / seg_dur))
            su = (lt - s_idx * seg_dur) / seg_dur
            ckey, label_str, is_light = PHYSICAL_9[s_idx]
            frame = get_zoomed_frame(CLIPS_16[ckey], int(su * 28) + 4, zoom=1.0 + 0.055 * su)

            txt_layer = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
            td = ImageDraw.Draw(txt_layer)
            if is_light:
                td.text((68, 1012), label_str, font=F_PILL_16, fill=(20, 22, 28, 215))
            else:
                td.text((69, 1014), label_str, font=F_PILL_16, fill=(0, 0, 0, 160))
                td.text((68, 1012), label_str, font=F_PILL_16, fill=(248, 250, 252, 230))
            frame = Image.alpha_composite(frame.convert("RGBA"), txt_layer).convert("RGB")

        # SECTION 3 (11.25s - 15.00s): Museum-Alabaster Split Studio (npx explainer-video shadcn-ui/ui -> 3D MacBook & Skyline)
        elif t < 32 * BEAT:
            lt = t - 24 * BEAT
            is_second = lt >= 4 * BEAT
            sub_t = lt - (4 * BEAT if is_second else 0.0)
            src_key = "shadcn_sky" if is_second else "shadcn_mac"
            sub_idx = int(sub_t * FPS)

            frame = ALABASTER_BG.copy()
            d = ImageDraw.Draw(frame)
            d.text((108, 228), "INSTANT REPO COMPILER", font=F_PILL_16, fill=(120, 113, 108))
            d.text((104, 274), "One command.", font=F_HEAD_16, fill=(20, 20, 19))
            d.text((104, 336), "Any repo to 3D film.", font=F_HEAD_IT_16, fill=(87, 83, 78))

            cmd_full = "npx explainer-video shadcn-ui/ui"
            typed_n = min(len(cmd_full), max(1, int((lt / 0.72) * len(cmd_full))))
            d.line((108, 434, 680, 434), fill=(214, 211, 205), width=2)
            d.text((108, 462), "$ " + cmd_full[:typed_n], font=F_CMD_16, fill=(20, 20, 19))
            d.line((108, 518, 680, 518), fill=(214, 211, 205), width=2)

            if lt > 0.60:
                d.text((108, 558), "86,400 GitHub Stars  ·  ACESFilmic 3D", font=F_PILL_16, fill=(87, 83, 78))
                d.text((108, 596), "-14 LUFS Studio Score  ·  $0.00 API Cost", font=F_PILL_16, fill=(120, 113, 108))

            vid_sub = get_zoomed_frame(CLIPS_16[src_key], sub_idx, zoom=1.0 + 0.04 * (sub_t / 1.9), target_size=(1040, 585))
            paste_gallery_tile(frame, vid_sub, 776, 248, radius=18, border_col=(20, 20, 19, 34), shadow=True)

        # SECTION 4 (15.00s - 17.8125s): 4x3 Living 12-World Pull-Back -> Optical Portal Dive into 3D Finale!
        elif t < FINALE_SEC:
            lt = t - 32 * BEAT
            dur_s4 = FINALE_SEC - 32 * BEAT  # 2.8125s
            f_idx = int(lt * FPS)
            wall = build_wall_frame(f_idx)

            if lt < dur_s4 - 0.52:
                pu = min(1.0, lt / (dur_s4 - 0.52))
                ease = 1.0 - (1.0 - pu) ** 3
                z = 1.48 - 0.48 * ease
                cw_z, ch_z = int(1920 / z), int(1080 / z)
                frame = wall.crop(((1920 - cw_z)//2, (1080 - ch_z)//2, (1920 + cw_z)//2, (1080 + ch_z)//2)).resize((1920, 1080), Image.Resampling.BILINEAR)
            else:
                # Optical portal dive forward (1.00x -> 1.95x + smooth cross-dissolve into Three.js 3D Finale frame 0!)
                du = min(1.0, (lt - (dur_s4 - 0.52)) / 0.52)
                dease = du * du * (3.0 - 2.0 * du)
                z = 1.0 + 0.95 * (du ** 2.2)
                cw_z, ch_z = int(1920 / z), int(1080 / z)
                zoomed_wall = wall.crop(((1920 - cw_z)//2, (1080 - ch_z)//2, (1920 + cw_z)//2, (1080 + ch_z)//2)).resize((1920, 1080), Image.Resampling.BILINEAR)
                if du > 0.25:
                    zoomed_wall = zoomed_wall.filter(ImageFilter.GaussianBlur(du * 10.0))
                fin0 = CLIPS_16["finale3d"][0]
                frame = Image.blend(zoomed_wall, fin0, dease)

        # SECTION 5 (17.8125s - 24.00s): Dedicated Three.js 3D Apple-Keynote Finale Stage!
        else:
            fin_t = t - FINALE_SEC
            fin_idx = min(len(CLIPS_16["finale3d"]) - 1, int(round(fin_t * FPS)))
            frame = CLIPS_16["finale3d"][fin_idx]

        proc.stdin.write(frame.tobytes())

    proc.stdin.close()
    proc.wait()
    if proc.returncode != 0:
        raise RuntimeError("16:9 trailer FFmpeg encode failed")

wav_path = os.path.join(CLIP_DIR, "sizzle_tear_24s.wav")
print("  • Synthesizing 24.0s score (office hum -> paper rip -> 128 BPM groove -> arpeggiated Cmaj9 Keynote finale, -14 LUFS)...")
build_128bpm_tear_audio(wav_path)
render_16x9(wav_path)
print("  ✓ 24.0s 16:9 'The Last Boring Explainer' Master Trailer built successfully!")
`;

  fs.writeFileSync(pyScript, pyCode, "utf-8");
  execFileSync("python3", [pyScript], { stdio: "inherit" });
}

async function main() {
  console.log("◆ Building 24.0s 16:9 'The Last Boring Explainer' Master Launch Trailer...");
  const clipDir = path.join(os.tmpdir(), "explainer-sizzle-cache-v6");
  await captureCleanClips(clipDir);
  buildCompositedTrailerAndAudio(clipDir);
}

main().catch((err) => {
  console.error("Trailer build failed:", err);
  process.exit(1);
});
