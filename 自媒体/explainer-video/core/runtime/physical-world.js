/**
 * explainer-video · core/runtime/physical-world.js
 * Studio-Grade Physical World, ACES Filmic Lighting, Procedural PBR Materials,
 * Monumental Editorial Typography & Fibrous Paper-Tear Transitions.
 *
 * Inspired by physical-metaphor cinema ("The Last Boring Slide" aesthetic):
 * - Every idea is a physical place/object with one motivated light source & real shadows,
 *   NEVER a dark-blue SaaS dashboard of glowing rounded rectangles.
 * - Supports Three.js ACESFilmicToneMapping + PMREM procedural IBL + PCFSoftShadowMap.
 * - Enforces strict editorial typography restraint (monumental type or quiet borderless guide).
 */

import * as THREE from "/node_modules/three/build/three.module.js";
import { clamp, lerp, createRng, noise2D, Easing } from "./motion.js";

export { THREE };

export const WORLD_PRESETS = {
  "gallery-daylight": {
    bgTop: "#FBF9F5",
    bgBottom: "#EAE5DC",
    fogColor: "#EFECE4",
    fogDensity: 0.014,
    exposure: 1.08,
    hemiSky: 0xffffff,
    hemiGround: 0xd6cfc2,
    hemiIntensity: 0.95,
    sunColor: 0xfff6e8,
    sunIntensity: 2.35,
    sunPos: [9, 15, 10],
    rimColor: 0xdbeafe,
    rimIntensity: 0.55,
    rimPos: [-10, 6, -8],
    floorColor: "#ECE7DE",
    isLight: true,
    inkPrimary: "#14161C",
    inkSecondary: "#5A5E6B",
    accent: "#E11D48",
  },
  "stratosphere-noon": {
    bgTop: "#1E4E8C",
    bgBottom: "#DCEAF7",
    fogColor: "#C9DFF2",
    fogDensity: 0.012,
    exposure: 1.12,
    hemiSky: 0xdbeafe,
    hemiGround: 0x94a3b8,
    hemiIntensity: 0.9,
    sunColor: 0xfffbeb,
    sunIntensity: 2.6,
    sunPos: [12, 20, 11],
    rimColor: 0x93c5fd,
    rimIntensity: 0.7,
    rimPos: [-12, 8, -10],
    floorColor: "#E2E8F0",
    isLight: true,
    inkPrimary: "#0F172A",
    inkSecondary: "#334155",
    accent: "#2563EB",
  },
  "desert-monument": {
    bgTop: "#DFC9A6",
    bgBottom: "#F5EDE0",
    fogColor: "#E8D7BC",
    fogDensity: 0.015,
    exposure: 1.10,
    hemiSky: 0xfff3db,
    hemiGround: 0xb89972,
    hemiIntensity: 0.82,
    sunColor: 0xffdf9e,
    sunIntensity: 2.85,
    sunPos: [15, 11, 8],
    rimColor: 0xfde68a,
    rimIntensity: 0.45,
    rimPos: [-10, 5, -9],
    floorColor: "#DECBB1",
    isLight: true,
    inkPrimary: "#1C1917",
    inkSecondary: "#57534E",
    accent: "#C2410C",
  },
  "sunlit-concrete": {
    bgTop: "#F2EFE9",
    bgBottom: "#DDD7CC",
    fogColor: "#E7E2D8",
    fogDensity: 0.013,
    exposure: 1.06,
    hemiSky: 0xfafaf9,
    hemiGround: 0xa8a29e,
    hemiIntensity: 0.78,
    sunColor: 0xfff2d6,
    sunIntensity: 2.75,
    sunPos: [11, 13, 7],
    rimColor: 0xe2e8f0,
    rimIntensity: 0.5,
    rimPos: [-9, 7, -7],
    floorColor: "#E3DED4",
    isLight: true,
    inkPrimary: "#18181B",
    inkSecondary: "#52525B",
    accent: "#DC2626",
  },
  "sunset-ocean": {
    bgTop: "#1A162B",
    bgBottom: "#D97736",
    fogColor: "#2A1F33",
    fogDensity: 0.018,
    exposure: 1.15,
    hemiSky: 0xfdba74,
    hemiGround: 0x091326,
    hemiIntensity: 0.65,
    sunColor: 0xff9e44,
    sunIntensity: 3.1,
    sunPos: [0, 5.5, -18],
    rimColor: 0x38bdf8,
    rimIntensity: 0.65,
    rimPos: [-9, 7, 10],
    floorColor: "#071224",
    isLight: false,
    inkPrimary: "#FAF8F5",
    inkSecondary: "rgba(250,248,245,0.74)",
    accent: "#FDBA74",
  },
  "noir-maquette": {
    bgTop: "#0F1117",
    bgBottom: "#1B1F2A",
    fogColor: "#12151E",
    fogDensity: 0.020,
    exposure: 1.18,
    hemiSky: 0x94a3b8,
    hemiGround: 0x090b10,
    hemiIntensity: 0.42,
    sunColor: 0xfff1d6,
    sunIntensity: 3.2,
    sunPos: [7, 15, 8],
    rimColor: 0x67e8f9,
    rimIntensity: 0.85,
    rimPos: [-10, 6, -9],
    floorColor: "#141720",
    isLight: false,
    inkPrimary: "#F8FAFC",
    inkSecondary: "rgba(226,232,240,0.72)",
    accent: "#F43F5E",
  },
};

const _texCache = new Map();

/**
 * Generates a deterministic procedural bump/roughness grain texture for physical materials.
 */
export function getProceduralGrainTexture(kind = "paper", seed = 101) {
  const key = `${kind}:${seed}`;
  if (_texCache.has(key)) return _texCache.get(key);

  const size = 256;
  const c = document.createElement("canvas");
  c.width = size;
  c.height = size;
  const g = c.getContext("2d");
  const img = g.createImageData(size, size);
  const d = img.data;
  const rng = createRng(seed);

  for (let y = 0; y < size; y++) {
    for (let x = 0; x < size; x++) {
      const i = (y * size + x) * 4;
      let v = 128;
      if (kind === "paper") {
        const n1 = noise2D(x * 0.14, y * 0.14, seed) * 24;
        const fiber = noise2D(x * 0.65, y * 0.08, seed + 7) * 14;
        v = clamp(198 + n1 + fiber + (rng() - 0.5) * 12, 0, 255);
      } else if (kind === "concrete") {
        const n1 = noise2D(x * 0.07, y * 0.07, seed) * 34;
        const pit = rng() > 0.96 ? -38 : 0;
        v = clamp(176 + n1 + pit + (rng() - 0.5) * 18, 0, 255);
      } else if (kind === "brushed") {
        const streak = noise2D(x * 0.03, y * 0.85, seed) * 28;
        v = clamp(185 + streak + (rng() - 0.5) * 8, 0, 255);
      }
      d[i] = v;
      d[i + 1] = v;
      d[i + 2] = v;
      d[i + 3] = 255;
    }
  }
  g.putImageData(img, 0, 0);

  const tex = new THREE.CanvasTexture(c);
  tex.wrapS = THREE.RepeatWrapping;
  tex.wrapT = THREE.RepeatWrapping;
  tex.repeat.set(3, 3);
  _texCache.set(key, tex);
  return tex;
}

/**
 * Builds a procedural studio environment cubemap/PMREM so glass, brass, water & paper
 * exhibit realistic specular & diffuse light response without external HDRI files.
 */
function buildProceduralEnvironment(renderer, preset) {
  const pmrem = new THREE.PMREMGenerator(renderer);
  const envScene = new THREE.Scene();
  envScene.background = new THREE.Color(preset.bgTop);

  // Soft overhead softbox panel
  const topPanel = new THREE.Mesh(
    new THREE.PlaneGeometry(30, 30),
    new THREE.MeshBasicMaterial({ color: preset.sunColor, side: THREE.DoubleSide })
  );
  topPanel.position.set(preset.sunPos[0] * 0.6, 14, preset.sunPos[2] * 0.6);
  topPanel.lookAt(0, 0, 0);
  envScene.add(topPanel);

  // Side cool fill bounce card
  const sidePanel = new THREE.Mesh(
    new THREE.PlaneGeometry(24, 16),
    new THREE.MeshBasicMaterial({ color: preset.rimColor, side: THREE.DoubleSide })
  );
  sidePanel.position.set(-14, 5, -8);
  sidePanel.lookAt(0, 0, 0);
  envScene.add(sidePanel);

  // Ground bounce plane
  const ground = new THREE.Mesh(
    new THREE.PlaneGeometry(40, 40),
    new THREE.MeshBasicMaterial({ color: preset.floorColor, side: THREE.DoubleSide })
  );
  ground.rotation.x = -Math.PI / 2;
  ground.position.y = -6;
  envScene.add(ground);

  const rt = pmrem.fromScene(envScene, 0.04);
  pmrem.dispose();
  return rt.texture;
}

/**
 * Creates a complete ACES-Filmic + Soft-Shadow Three.js physical world synced to ExplainerStage.
 */
export function createPhysicalWorld(presetName = "gallery-daylight", opts = {}) {
  const preset = WORLD_PRESETS[presetName] || WORLD_PRESETS["gallery-daylight"];
  const canvas = document.createElement("canvas");

  const renderer = new THREE.WebGLRenderer({
    canvas,
    antialias: true,
    alpha: true,
    powerPreference: "high-performance",
  });
  renderer.setPixelRatio(1);
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = opts.exposure ?? preset.exposure;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;

  const scene = new THREE.Scene();
  scene.environment = buildProceduralEnvironment(renderer, preset);
  if ((opts.fogDensity ?? preset.fogDensity) > 0) {
    scene.fog = new THREE.FogExp2(preset.fogColor, opts.fogDensity ?? preset.fogDensity);
  }

  const camera = new THREE.PerspectiveCamera(opts.fov || 38, 16 / 9, 0.1, 300);
  camera.position.set(0, 3.2, 11.5);

  const hemi = new THREE.HemisphereLight(preset.hemiSky, preset.hemiGround, preset.hemiIntensity);
  scene.add(hemi);

  const sun = new THREE.DirectionalLight(preset.sunColor, preset.sunIntensity);
  sun.position.set(...preset.sunPos);
  sun.castShadow = true;
  const shadowSpan = opts.shadowSpan || 14;
  sun.shadow.mapSize.width = 2048;
  sun.shadow.mapSize.height = 2048;
  sun.shadow.camera.near = 0.5;
  sun.shadow.camera.far = 85;
  sun.shadow.camera.left = -shadowSpan;
  sun.shadow.camera.right = shadowSpan;
  sun.shadow.camera.top = shadowSpan;
  sun.shadow.camera.bottom = -shadowSpan;
  sun.shadow.bias = -0.0004;
  sun.shadow.normalBias = 0.02;
  scene.add(sun);

  const rim = new THREE.DirectionalLight(preset.rimColor, preset.rimIntensity);
  rim.position.set(...preset.rimPos);
  scene.add(rim);

  let floor = null;
  if (opts.floor !== false) {
    const concreteTex = getProceduralGrainTexture("concrete", 204);
    floor = new THREE.Mesh(
      new THREE.PlaneGeometry(160, 160),
      new THREE.MeshStandardMaterial({
        color: opts.floorColor || preset.floorColor,
        roughness: 0.88,
        metalness: 0.04,
        bumpMap: concreteTex,
        bumpScale: 0.015,
      })
    );
    floor.rotation.x = -Math.PI / 2;
    floor.position.y = opts.floorY ?? 0;
    floor.receiveShadow = true;
    scene.add(floor);
  }

  let lastW = 0;
  let lastH = 0;

  return {
    THREE,
    preset,
    canvas,
    renderer,
    scene,
    camera,
    sun,
    hemi,
    rim,
    floor,
    /**
     * Paints the physical sky/cyclorama backdrop + renders the 3D shadow-lit world onto ExplainerStage.
     */
    renderToStage(st, bgOverride = null) {
      const W = st.w || st.width || 1920;
      const H = st.h || st.height || 1080;
      const pw = Math.round(W * (st.dpr || 1));
      const ph = Math.round(H * (st.dpr || 1));
      if (pw !== lastW || ph !== lastH) {
        lastW = pw;
        lastH = ph;
        renderer.setSize(pw, ph, false);
        camera.aspect = W / H;
        camera.updateProjectionMatrix();
      }

      const { ctx } = st;
      ctx.save();
      const topC = bgOverride?.bgTop || preset.bgTop;
      const botC = bgOverride?.bgBottom || preset.bgBottom;
      const g = ctx.createLinearGradient(0, 0, 0, H);
      g.addColorStop(0, topC);
      g.addColorStop(1, botC);
      ctx.fillStyle = g;
      ctx.fillRect(0, 0, W, H);

      renderer.render(scene, camera);
      ctx.drawImage(canvas, 0, 0, W, H);
      ctx.restore();
    },
    projectWorldToStage(st, vec3) {
      const W = st.w || st.width || 1920;
      const H = st.h || st.height || 1080;
      const v = vec3.clone().project(camera);
      return {
        x: (v.x * 0.5 + 0.5) * W,
        y: (-v.y * 0.5 + 0.5) * H,
        visible: v.z >= -1 && v.z <= 1,
      };
    },
  };
}

/**
 * Ready-made tactile PBR materials so objects feel physical (paper, stone, glass, gold, water).
 */
export const PhysicalMaterials = {
  paper(color = "#FAF7F0") {
    const tex = getProceduralGrainTexture("paper", 11);
    return new THREE.MeshStandardMaterial({
      color,
      roughness: 0.86,
      metalness: 0.02,
      bumpMap: tex,
      bumpScale: 0.018,
    });
  },
  stone(color = "#E5E0D5") {
    const tex = getProceduralGrainTexture("concrete", 37);
    return new THREE.MeshStandardMaterial({
      color,
      roughness: 0.78,
      metalness: 0.05,
      bumpMap: tex,
      bumpScale: 0.028,
    });
  },
  brushedMetal(color = "#D4AF37", metalness = 0.86, roughness = 0.24) {
    const tex = getProceduralGrainTexture("brushed", 73);
    return new THREE.MeshStandardMaterial({
      color,
      metalness,
      roughness,
      bumpMap: tex,
      bumpScale: 0.008,
    });
  },
  glass(color = "#E0F2FE", opacity = 0.36) {
    return new THREE.MeshPhysicalMaterial({
      color,
      transparent: true,
      opacity,
      roughness: 0.06,
      metalness: 0.05,
      transmission: 0.72,
      ior: 1.48,
      thickness: 1.2,
      clearcoat: 1.0,
      clearcoatRoughness: 0.05,
    });
  },
  matteCeramic(color = "#FFFFFF") {
    return new THREE.MeshPhysicalMaterial({
      color,
      roughness: 0.32,
      metalness: 0.02,
      clearcoat: 0.35,
      clearcoatRoughness: 0.25,
    });
  },
};

/**
 * Draws sculptural, zero-chrome "Monumental Type" (1 dominant word/number integrated into space)
 * while registering clean bounding boxes with `st.drawText` for `readcheck`.
 */
export function drawMonumentType(st, {
  text,
  subtext = "",
  x,
  y,
  size = 96,
  subSize = 26,
  serif = false,
  italic = false,
  align = "left",
  color = "#14161C",
  subColor = "#52525B",
  alpha = 1,
  maxWidth = null,
}) {
  if (alpha <= 0.01 || !text) return;
  const { ctx } = st;
  ctx.save();
  ctx.globalAlpha = clamp(alpha, 0, 1);

  const fontFamily = serif
    ? "Georgia, 'Newsreader', 'Times New Roman', serif"
    : "-apple-system, BlinkMacSystemFont, 'Inter', 'SF Pro Display', sans-serif";

  st.drawText(text, x, y, {
    size,
    weight: serif ? (italic ? 400 : 700) : 800,
    italic,
    family: fontFamily,
    color,
    align,
    baseline: "top",
    maxWidth: maxWidth || st.safe.w * 0.88,
    letterSpacing: serif ? "-0.02em" : "-0.04em",
  });

  if (subtext) {
    st.drawText(subtext, x, y + size * 1.08, {
      size: subSize,
      weight: 500,
      family: "-apple-system, BlinkMacSystemFont, 'Inter', sans-serif",
      color: subColor,
      align,
      baseline: "top",
      maxWidth: maxWidth || st.safe.w * 0.78,
    });
  }
  ctx.restore();
}

/**
 * Draws a whisper-clean borderless editorial caption (adapts to bright daylight vs dark scenes —
 * NEVER a heavy black dashboard rectangle!). Respects `?nocap=1` for trailer sizzle capture.
 */
export function drawPhysicalCaption(st, text, preset, opts = {}) {
  if (!text) return;
  if (typeof window !== "undefined" && new URLSearchParams(window.location.search).get("nocap") === "1") {
    return;
  }
  const isLight = opts.isLight ?? (preset ? preset.isLight : true);
  const { ctx } = st;
  const cx = st.width * 0.5;
  const y = opts.y ?? (st.isPortrait ? st.safe.bottom - 64 : st.safe.bottom - 44);
  const sz = opts.size ?? (st.isPortrait ? 30 : 28);

  ctx.save();
  if (!isLight) {
    ctx.shadowColor = "rgba(0,0,0,0.68)";
    ctx.shadowBlur = 18;
    ctx.shadowOffsetY = 3;
  } else {
    ctx.shadowColor = "rgba(255,255,255,0.85)";
    ctx.shadowBlur = 14;
  }
  st.drawText(text, cx, y, {
    size: sz,
    weight: 600,
    italic: opts.italic ?? false,
    family: opts.serif
      ? "Georgia, 'Times New Roman', serif"
      : "-apple-system, BlinkMacSystemFont, 'Inter', 'PingFang SC', sans-serif",
    color: isLight ? "#14161C" : "#F8FAFC",
    align: "center",
    baseline: "middle",
    maxWidth: st.safe.w * 0.86,
    register: false,
  });
  ctx.restore();
}

/**
 * Renders the deliberately dull "Default Boring Corporate Slide" ("The Last Boring Slide" hook!)
 * before tearing it open to reveal the real 3D physical world underneath.
 */
export function drawBoringCorporateSlide(ctx, w, h, {
  title = "Quarterly Overview: Market Trends",
  subtitle = "Prepared by Strategy Operations · Slide 1 of 42",
  bullets = [
    "• Key performance indicators remain aligned with baseline expectations",
    "• Incremental growth observed across legacy reporting segments",
    "• Action item: schedule follow-up alignment sync next Thursday",
  ],
  chartProgress = 0,
} = {}) {
  ctx.save();
  ctx.fillStyle = "#FFFFFF";
  ctx.fillRect(0, 0, w, h);

  // Dull corporate blue header & footer bars
  const isP = h > w;
  const padX = isP ? 76 : 120;
  const topBarH = isP ? 22 : 16;
  ctx.fillStyle = "#2B579A";
  ctx.fillRect(0, 0, w, topBarH);
  ctx.fillStyle = "#E5E7EB";
  ctx.fillRect(0, h - (isP ? 68 : 54), w, isP ? 68 : 54);

  ctx.fillStyle = "#6B7280";
  ctx.font = `${isP ? 20 : 17}px Arial, Helvetica, sans-serif`;
  ctx.fillText("CONFIDENTIAL — INTERNAL DECK TEMPLATE v2.4.pptx", padX, h - (isP ? 26 : 20));
  ctx.fillText("Page 1", w - padX - 70, h - (isP ? 26 : 20));

  // Plain Arial Title & gray rule
  ctx.fillStyle = "#1F2937";
  ctx.font = `bold ${isP ? 46 : 52}px Arial, Helvetica, sans-serif`;
  ctx.fillText(title, padX, isP ? 150 : 128);

  ctx.fillStyle = "#6B7280";
  ctx.font = `${isP ? 24 : 24}px Arial, Helvetica, sans-serif`;
  ctx.fillText(subtitle, padX, isP ? 196 : 172);

  ctx.strokeStyle = "#D1D5DB";
  ctx.lineWidth = 2;
  ctx.beginPath();
  ctx.moveTo(padX, isP ? 228 : 202);
  ctx.lineTo(w - padX, isP ? 228 : 202);
  ctx.stroke();

  // Boring bullets
  ctx.fillStyle = "#374151";
  ctx.font = `${isP ? 26 : 28}px Arial, Helvetica, sans-serif`;
  bullets.forEach((b, idx) => {
    const by = (isP ? 300 : 272) + idx * (isP ? 74 : 62);
    ctx.fillText(b.slice(0, isP ? 44 : 80), padX, by);
  });

  // Tiny cramped Excel box chart whose red line suddenly shoots OFF THE TOP OF THE SLIDE!
  const bx = padX;
  const by = isP ? 620 : 490;
  const bw = w - padX * 2;
  const bh = isP ? 520 : 390;
  ctx.fillStyle = "#F9FAFB";
  ctx.fillRect(bx, by, bw, bh);
  ctx.strokeStyle = "#9CA3AF";
  ctx.lineWidth = 1.5;
  ctx.strokeRect(bx, by, bw, bh);

  ctx.strokeStyle = "#E5E7EB";
  for (let i = 1; i < 5; i++) {
    const gy = by + (bh * i) / 5;
    ctx.beginPath();
    ctx.moveTo(bx, gy);
    ctx.lineTo(bx + bw, gy);
    ctx.stroke();
  }

  if (chartProgress > 0) {
    ctx.strokeStyle = "#DC2626";
    ctx.lineWidth = 5;
    ctx.beginPath();
    const steps = 48;
    const maxI = Math.max(2, Math.floor(steps * clamp(chartProgress, 0, 1)));
    for (let i = 0; i <= maxI; i++) {
      const u = i / steps;
      const px = bx + 28 + u * (bw - 56);
      // Flat at bottom, then explodes right through the slide ceiling!
      const expY = Math.pow(Math.max(0, (u - 0.35) / 0.65), 3.6) * (bh * 1.95);
      const py = by + bh - 28 - u * 26 - expY;
      if (i === 0) ctx.moveTo(px, py);
      else ctx.lineTo(px, py);
    }
    ctx.stroke();
  }
  ctx.restore();
}

/**
 * Physically rips an overlay slide (`drawCoverFn`) down the center/diagonal with fibrous jagged paper edges,
 * curled back-paper lip, and realistic cast drop shadows over the already-drawn 3D world on `ctx`!
 */
export function drawPaperTearOverlay(ctx, w, h, tearProgress, drawCoverFn, seed = 77) {
  const p = clamp(tearProgress, 0, 1);
  if (p >= 0.999) return;

  // Render the cover slide to an offscreen canvas once per call
  const off = document.createElement("canvas");
  off.width = w;
  off.height = h;
  const octx = off.getContext("2d");
  drawCoverFn(octx, w, h);

  if (p <= 0.001) {
    ctx.drawImage(off, 0, 0);
    return;
  }

  const ease = Easing.easeInOutCubic(p);
  const segs = 44;
  const seamPts = [];
  for (let i = 0; i <= segs; i++) {
    const v = i / segs;
    const jag = noise2D(v * 9.5, seed * 0.13, seed) * (w * 0.038) + noise2D(v * 28.0, 3.1, seed + 5) * (w * 0.012);
    seamPts.push({ x: w * 0.5 + jag, y: v * h });
  }

  const spread = ease * w * 0.78;
  const tilt = ease * 0.16;

  for (const side of [-1, 1]) {
    ctx.save();
    const pivotX = side < 0 ? 0 : w;
    const pivotY = h * 0.85;
    ctx.translate(pivotX + side * spread, pivotY + ease * h * 0.08);
    ctx.rotate(side * tilt);
    ctx.translate(-pivotX, -pivotY);

    // Cast shadow onto the 3D world underneath
    ctx.save();
    ctx.beginPath();
    if (side < 0) {
      ctx.moveTo(-80, -80);
      seamPts.forEach((pt) => ctx.lineTo(pt.x + 18, pt.y + 24));
      ctx.lineTo(-80, h + 80);
    } else {
      ctx.moveTo(w + 80, -80);
      seamPts.forEach((pt) => ctx.lineTo(pt.x - 18, pt.y + 24));
      ctx.lineTo(w + 80, h + 80);
    }
    ctx.closePath();
    ctx.fillStyle = `rgba(10, 14, 24, ${(0.42 * (1 - p * 0.35)).toFixed(3)})`;
    ctx.filter = "blur(18px)";
    ctx.fill();
    ctx.restore();

    // White fibrous torn paper core (extends 11px beyond printed slide edge!)
    ctx.beginPath();
    if (side < 0) {
      ctx.moveTo(0, 0);
      seamPts.forEach((pt, idx) => ctx.lineTo(pt.x + 10 + (idx % 2) * 3, pt.y));
      ctx.lineTo(0, h);
    } else {
      ctx.moveTo(w, 0);
      seamPts.forEach((pt, idx) => ctx.lineTo(pt.x - 10 - (idx % 2) * 3, pt.y));
      ctx.lineTo(w, h);
    }
    ctx.closePath();
    ctx.fillStyle = "#F3EFE6";
    ctx.fill();

    // Clip and draw half of the printed slide
    ctx.save();
    ctx.beginPath();
    if (side < 0) {
      ctx.moveTo(0, 0);
      seamPts.forEach((pt) => ctx.lineTo(pt.x, pt.y));
      ctx.lineTo(0, h);
    } else {
      ctx.moveTo(w, 0);
      seamPts.forEach((pt) => ctx.lineTo(pt.x, pt.y));
      ctx.lineTo(w, h);
    }
    ctx.closePath();
    ctx.clip();
    ctx.drawImage(off, 0, 0);

    // Subtle curled-paper highlight gradient near the tear seam
    const curlGrad = ctx.createLinearGradient(w * 0.5 - side * 90, 0, w * 0.5, 0);
    curlGrad.addColorStop(0, "rgba(0,0,0,0)");
    curlGrad.addColorStop(0.75, "rgba(0,0,0,0.06)");
    curlGrad.addColorStop(1, "rgba(255,255,255,0.55)");
    ctx.fillStyle = curlGrad;
    ctx.fillRect(0, 0, w, h);
    ctx.restore();

    ctx.restore();
  }
}
