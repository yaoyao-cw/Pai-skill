#!/usr/bin/env python3
"""
Procedural Motion-Adaptive Whoosh SFX Synthesizer (Pure Python, Zero Dependencies)
===================================================================================
Default sound profile:
  tone        = 24  (dark velvety aerodynamic air)
  weight      = 66  (rich tactile low-end pressure mass)
  short_punch = 64  (snappy punchy swipe)
  short_width = 10  (tight centered focus)
  mid_depth   = 76  (velvet deep chest-air swell)
  mid_stereo  = 72  (lush enveloping stereo field)
  long_sub    = 84  (deep cinematic sub-air mass)
  long_swell  = 64  (smooth dramatic rise & fade)
  rev_pull    = 70  (tight accelerating suction pull-in)
  rev_cut     = 76  (crisp clean endpoint stop)

Designed for HTML/CSS / Three.js animation & Agent-driven SFX workflows.

Core Feature — Motion-Driven Adaptive Synthesis:
  Every whoosh event adapts natively to arbitrary animation durations (`duration_ms`)
  and motion curves so the acoustic energy & spectral peak locks onto the exact
  fastest frame of the visual motion:
    1. `easing`         : "ease-in-out", "ease", "ease-out", "ease-in",
                          "cubic-bezier(x1,y1,x2,y2)", "spring", "linear"
    2. `peak_t`         : exact timeline timestamp (seconds) where peak must land
       `peak_ratio`     : normalized peak position within duration (0.08..0.92)
    3. `velocity_curve` : optional list of normalized speed samples [0..1]
    4. `pan_from`/`pan_to`: stereo image tracks actual displacement curve p(t)

Acoustic model:
  1. Dual-density pink turbulence with a high-pass filter to shape the low end.
  2. Layer 1 — Aerodynamic Pressure Core (35-160 Hz): dual cascaded TPT State Variable
     Filters (24 dB/oct) with mono-coherent sub foundation + RMS turbulence stabilizer
     BEFORE motion-envelope shaping, eliminating random low-end lumps so the heard
     peak aligns with surgical accuracy to the animation's fastest frame.
  3. Layer 2 — Mid-Air Velocity Shear (160-2200 Hz): stereo-decorrelated dynamic
     bandpass sweep driven strictly by instantaneous velocity v(t), providing clean
     tactile wind movement on both headphones and laptop speakers.
  4. Layer 3 — Silk High-Air Wisps (900-5800 Hz): velocity^1.75 gated soft air
     whisper that brightens as tone increases.
  5. Gentle analog saturation (tanh) + displacement-tracked constant-power panning.

Action types supported (--timeline events.json):
  - "short"      : crisp compact UI swipe
  - "mid"        : lush stereo transition whoosh
  - "long"       : deep cinematic slow sweep
  - "reverse_in" : back-loaded suction / pull-in transition with clean cut

Usage examples:
  python3 whoosh_sfx_synth.py --demo --out whoosh_sfx_final.wav
  python3 whoosh_sfx_synth.py --timeline events.json --out whoosh.wav
"""

import argparse
import json
import math
import re
import struct
import wave
from pathlib import Path
from typing import Dict, List, Optional, Tuple

SR = 48000
CTRL_BLOCK = 32  # 0.67ms control-rate filter update (1500Hz, zero zipper noise)

DEFAULT_PROFILE: Dict[str, float] = {
    "tone": 24.0,        # 0=ultra-dark velvet air .. 100=sharp crisp wind
    "weight": 66.0,      # 0=light airy breeze     .. 100=heavy sub pressure mass
    "short_punch": 64.0, # 0=gentle pass           .. 100=snappy punchy swipe
    "short_width": 10.0, # 0=centered mono focus   .. 100=wide stereo
    "mid_depth": 76.0,   # 0=airy bright sweep     .. 100=velvet deep swell
    "mid_stereo": 72.0,  # 0=narrow                .. 100=lush wide stereo
    "long_sub": 84.0,    # 0=warm gentle wind      .. 100=cinema deep sub swell
    "long_swell": 64.0,  # 0=even glide            .. 100=dramatic rise & fade
    "rev_pull": 70.0,    # 0=gentle pull-in        .. 100=tight accelerating suction
    "rev_cut": 76.0,     # 0=soft fade end         .. 100=crisp clean endpoint stop
}


# ---------------------------------------------------------------------------
# Deterministic PRNG (Mulberry32)
# ---------------------------------------------------------------------------
class PRNG:
    """Mulberry32 32-bit deterministic PRNG."""

    def __init__(self, seed: int = 42):
        self.state = seed & 0xFFFFFFFF

    def next_float(self) -> float:
        self.state = (self.state + 0x6D2B79F5) & 0xFFFFFFFF
        t = self.state
        t = ((t ^ (t >> 15)) * (t | 1)) & 0xFFFFFFFF
        t = (t ^ (t + (((t ^ (t >> 7)) * (t | 61)) & 0xFFFFFFFF))) & 0xFFFFFFFF
        return ((t ^ (t >> 14)) & 0xFFFFFFFF) / 4294967296.0

    def uniform(self, a: float, b: float) -> float:
        return a + (b - a) * self.next_float()


def _clamp(v: float, lo: float, hi: float) -> float:
    return lo if v < lo else (hi if v > hi else v)


def _pan_gains(pan: float) -> Tuple[float, float]:
    pan = _clamp(pan, -1.0, 1.0)
    angle = (pan + 1.0) * math.pi * 0.25
    return math.cos(angle), math.sin(angle)


# ---------------------------------------------------------------------------
# Cytomic TPT State Variable Filter (unconditionally stable under modulation)
# ---------------------------------------------------------------------------
class SVF:
    """Topology-preserving transform state-variable filter."""

    def __init__(self) -> None:
        self.ic1eq = 0.0
        self.ic2eq = 0.0
        self.a1 = 0.0
        self.a2 = 0.0
        self.a3 = 0.0
        self.k = 1.4142
        self.set_params(1000.0, 0.7071)

    def set_params(self, fc: float, q: float = 0.7071, sr: int = SR) -> None:
        fc = _clamp(fc, 16.0, sr * 0.44)
        q = _clamp(q, 0.35, 8.0)
        g = math.tan(math.pi * fc / sr)
        k = 1.0 / q
        a1 = 1.0 / (1.0 + g * (g + k))
        a2 = g * a1
        a3 = g * a2
        self.a1 = a1
        self.a2 = a2
        self.a3 = a3
        self.k = k

    def step(self, x: float) -> Tuple[float, float, float]:
        """Process one sample; returns (low, band, high)."""
        v3 = x - self.ic2eq
        v1 = self.a1 * self.ic1eq + self.a2 * v3
        v2 = self.ic2eq + self.a2 * self.ic1eq + self.a3 * v3
        self.ic1eq = 2.0 * v1 - self.ic1eq
        self.ic2eq = 2.0 * v2 - self.ic2eq
        return v2, v1, x - self.k * v1 - v2


# ---------------------------------------------------------------------------
# Motion Curve Engine (Easing / Cubic-Bezier / Peak-Aligned / Custom Curve)
# ---------------------------------------------------------------------------
NAMED_BEZIERS: Dict[str, Tuple[float, float, float, float]] = {
    "ease":         (0.25, 0.10, 0.25, 1.00),
    "ease-in-out":  (0.42, 0.00, 0.58, 1.00),
    "ease-out":     (0.16, 1.00, 0.30, 1.00),
    "ease-in":      (0.65, 0.00, 0.85, 0.35),
    "expo-out":     (0.16, 1.00, 0.30, 1.00),
    "expo-in-out":  (0.76, 0.00, 0.24, 1.00),
    "quart-in-out": (0.76, 0.00, 0.24, 1.00),
    "cubic-in-out": (0.65, 0.00, 0.35, 1.00),
    "sine-in-out":  (0.37, 0.00, 0.63, 1.00),
}

_BEZIER_RE = re.compile(
    r"cubic-bezier\(\s*([+-]?[\d.]+)\s*,\s*([+-]?[\d.]+)\s*,\s*([+-]?[\d.]+)\s*,\s*([+-]?[\d.]+)\s*\)"
)


def _solve_cubic_bezier(u: float, x1: float, y1: float, x2: float, y2: float) -> Tuple[float, float]:
    """
    Evaluate CSS cubic-bezier(x1, y1, x2, y2) at normalized time u in [0, 1].
    Returns (displacement p(u), raw speed dp/du).
    """
    u = _clamp(u, 0.0, 1.0)
    cx = 3.0 * x1
    bx = 3.0 * (x2 - x1) - cx
    ax = 1.0 - cx - bx

    cy = 3.0 * y1
    by = 3.0 * (y2 - y1) - cy
    ay = 1.0 - cy - by

    s = u
    for _ in range(8):
        xs = ((ax * s + bx) * s + cx) * s - u
        dxs = (3.0 * ax * s + 2.0 * bx) * s + cx
        if abs(dxs) < 1e-7:
            break
        s = _clamp(s - xs / dxs, 0.0, 1.0)
        if abs(xs) < 1e-7:
            break

    p = ((ay * s + by) * s + cy) * s
    dxs = max(1e-4, (3.0 * ax * s + 2.0 * bx) * s + cx)
    dys = (3.0 * ay * s + 2.0 * by) * s + cy
    v = abs(dys / dxs)
    return p, v


def build_motion_curve(
    num_blocks: int,
    easing: Optional[str] = None,
    peak_ratio: Optional[float] = None,
    sharpness: float = 4.2,
    velocity_curve: Optional[List[float]] = None,
    end_cut_blocks: int = 10,
) -> Tuple[List[float], List[float], float]:
    """
    Generate block-rate normalized velocity v[k] in [0, 1] and displacement p[k] in [0, 1].
    Also returns peak_u (normalized time where v reaches 1.0).
    """
    n = max(4, num_blocks)
    v = [0.0] * n
    p = [0.0] * n

    if velocity_curve and len(velocity_curve) >= 2:
        m = len(velocity_curve)
        for k in range(n):
            pos = (k / (n - 1)) * (m - 1)
            i0 = min(m - 2, int(pos))
            frac = pos - i0
            w = 0.5 * (1.0 - math.cos(math.pi * frac))
            v[k] = max(0.0, velocity_curve[i0] * (1.0 - w) + velocity_curve[i0 + 1] * w)

    elif peak_ratio is not None:
        # C2-smooth beta velocity kernel with exact mathematical peak at u = r
        r = _clamp(peak_ratio, 0.08, 0.92)
        s_tot = _clamp(sharpness, 2.2, 12.0)
        a = max(0.55, s_tot * r)
        b = max(0.55, s_tot * (1.0 - r))
        pk_ref = (r ** a) * ((1.0 - r) ** b)
        for k in range(n):
            u = k / (n - 1)
            if u <= 0.0 or u >= 1.0:
                v[k] = 0.0
            else:
                v[k] = ((u ** a) * ((1.0 - u) ** b)) / max(pk_ref, 1e-12)

    else:
        ename = (easing or "ease-in-out").strip().lower()
        if ename == "spring":
            omega = 8.5
            zeta = 0.72
            wd = omega * math.sqrt(max(0.05, 1.0 - zeta * zeta))
            for k in range(n):
                u = k / (n - 1)
                env = math.exp(-zeta * omega * u)
                spd = abs(env * math.sin(wd * u))
                taper = 1.0 if u < 0.85 else 0.5 * (1.0 + math.cos(math.pi * (u - 0.85) / 0.15))
                v[k] = spd * taper
        elif ename == "linear":
            for k in range(n):
                u = k / (n - 1)
                fade = 0.14
                if u < fade:
                    v[k] = 0.5 * (1.0 - math.cos(math.pi * u / fade))
                elif u > 1.0 - fade:
                    v[k] = 0.5 * (1.0 - math.cos(math.pi * (1.0 - u) / fade))
                else:
                    v[k] = 1.0
        else:
            m = _BEZIER_RE.match(ename)
            if m:
                x1, y1, x2, y2 = (float(m.group(i)) for i in range(1, 5))
            else:
                x1, y1, x2, y2 = NAMED_BEZIERS.get(ename, NAMED_BEZIERS["ease-in-out"])

            for k in range(n):
                u = k / (n - 1)
                pk_val, vk = _solve_cubic_bezier(u, x1, y1, x2, y2)
                p[k] = pk_val
                v[k] = vk

            # Soft boundary de-click ramps so ease-out / ease-in start & end cleanly
            in_ramp = max(4, min(n // 8, 24))
            out_ramp = max(4, min(n // 8, end_cut_blocks))
            for k in range(in_ramp):
                w = 0.5 * (1.0 - math.cos(math.pi * k / in_ramp))
                v[k] *= w
            for k in range(out_ramp):
                idx = n - 1 - k
                w = 0.5 * (1.0 - math.cos(math.pi * k / out_ramp))
                v[idx] *= w

    # Normalize v to peak = 1.0 and find exact peak_u
    v_max = max(v) if v else 1.0
    if v_max > 1e-9:
        v = [x / v_max for x in v]
    pk_idx = max(range(n), key=lambda i: v[i])
    peak_u = pk_idx / max(1, n - 1)

    # Integrate v -> monotonic displacement p in [0, 1]
    acc = 0.0
    p_int = [0.0] * n
    for k in range(n):
        acc += v[k]
        p_int[k] = acc
    if acc > 1e-9:
        p = [x / acc for x in p_int]
    else:
        p = [k / max(1, n - 1) for k in range(n)]

    return v, p, peak_u


# ---------------------------------------------------------------------------
# Aerodynamic Whoosh Voice Synthesizer
# ---------------------------------------------------------------------------
def synth_whoosh(
    rng: PRNG,
    profile: Dict[str, float],
    kind: str = "mid",
    duration_ms: Optional[float] = None,
    easing: Optional[str] = None,
    peak_ratio: Optional[float] = None,
    velocity_curve: Optional[List[float]] = None,
    pan_from: Optional[float] = None,
    pan_to: Optional[float] = None,
    extra_gain: float = 1.0,
) -> Tuple[List[float], List[float], float]:
    """
    Synthesize a single motion-adaptive 48kHz stereo whoosh voice.
    Returns (L, R, peak_offset_seconds).
    """
    k_norm = kind.strip().lower()
    if k_norm in ("fast", "swipe", "ui", "light"):
        k_norm = "short"
    elif k_norm in ("medium", "transition", "page", "swipe_mid"):
        k_norm = "mid"
    elif k_norm in ("slow", "cinema", "deep", "camera"):
        k_norm = "long"
    elif k_norm in ("reverse", "rev", "in", "suction", "pull_in"):
        k_norm = "reverse_in"

    tone = _clamp(profile["tone"] / 100.0, 0.0, 1.0)
    weight = _clamp(profile["weight"] / 100.0, 0.0, 1.0)

    # Synthesis parameters for each whoosh variant.
    if k_norm == "short":
        sp = _clamp(profile["short_punch"] / 100.0, 0.0, 1.0)
        sw = _clamp(profile["short_width"] / 100.0, 0.0, 1.0)
        dur_ms = duration_ms if duration_ms is not None else 660.0
        def_peak_ratio = 0.37 - sp * 0.12  # About 0.29 with the default profile.
        sharpness = 2.8 + sp * 1.8
        # Low-frequency pressure with a short midrange sweep.
        core_hp_fc = 44.0 + (1.0 - weight) * 20.0
        base_core_fc = 78.0 + (1.0 - weight) * 40.0 + sp * 16.0
        core_sweep_mul = 1.62 + sp * 0.52
        core_q = 1.04 + sp * 0.28
        brown_mix = 0.16 + weight * 0.16
        mid_gain = (0.055 + (tone ** 1.45) * 0.62) * (0.72 + sp * 0.52)
        mid_fc_lo = 165.0 + tone * 155.0
        mid_fc_hi = 430.0 + tone * 1520.0
        air_gain = (0.004 + (tone ** 1.75) * 0.30) * (0.75 + sp * 0.45)
        core_stereo = sw * 0.35
        mid_stereo = sw * 0.85
        def_pan_from, def_pan_to = -0.06 * sw, +0.06 * sw
        norm_target = 0.82
        inertia_ms = 20.0
        tail_ms = 65.0
        end_cut = 16
        is_reverse = False

    elif k_norm == "long":
        ls = _clamp(profile["long_sub"] / 100.0, 0.0, 1.0)
        lw = _clamp(profile["long_swell"] / 100.0, 0.0, 1.0)
        dur_ms = duration_ms if duration_ms is not None else 2100.0
        def_peak_ratio = 0.46
        sharpness = 2.6 + lw * 2.8
        # Deep low-frequency swell.
        core_hp_fc = 24.0 + (1.0 - ls) * 14.0
        base_core_fc = 42.0 + (1.0 - weight) * 24.0 + (1.0 - ls) * 22.0
        core_sweep_mul = 1.50 + lw * 0.55
        core_q = 1.02 + ls * 0.35
        brown_mix = 0.28 + ls * 0.26
        mid_gain = (0.018 + (tone ** 1.45) * 0.44) * (1.20 - ls * 0.65)
        mid_fc_lo = 120.0 + tone * 130.0
        mid_fc_hi = 320.0 + tone * 1150.0
        air_gain = (0.004 + (tone ** 1.70) * 0.24) * (1.15 - ls * 0.55)
        core_stereo = 0.38
        mid_stereo = 0.82
        def_pan_from, def_pan_to = -0.18, +0.18
        norm_target = 0.83
        inertia_ms = 42.0
        tail_ms = 120.0
        end_cut = 28
        is_reverse = False

    elif k_norm == "reverse_in":
        rp = _clamp(profile["rev_pull"] / 100.0, 0.0, 1.0)
        rc = _clamp(profile["rev_cut"] / 100.0, 0.0, 1.0)
        dur_ms = duration_ms if duration_ms is not None else 620.0
        def_peak_ratio = 0.76 + rp * 0.12  # late accelerating suction peak (0.76..0.88)
        sharpness = 3.8 + rp * 4.2
        core_hp_fc = 44.0 + (1.0 - weight) * 18.0
        base_core_fc = 62.0 + (1.0 - weight) * 34.0
        core_sweep_mul = 1.95 + rp * 0.80
        core_q = 1.08 + rp * 0.36
        brown_mix = 0.14 + weight * 0.16
        mid_gain = (0.12 + tone * 0.58) * (0.75 + rp * 0.50)
        mid_fc_lo = 150.0 + tone * 140.0
        mid_fc_hi = 560.0 + tone * 1550.0
        air_gain = (0.016 + (tone ** 1.45) * 0.28) * (0.75 + rp * 0.55)
        core_stereo = 0.22
        mid_stereo = 0.65
        def_pan_from, def_pan_to = +0.28, 0.0
        norm_target = 0.82
        inertia_ms = 12.0 * (1.20 - rc * 0.65)
        # Clean cosine cut without DC thump (18ms..75ms)
        tail_ms = 18.0 + (1.0 - rc) * 65.0
        end_cut = max(8, int(8 + (1.0 - rc) * 20))
        is_reverse = True

    else:  # "mid"
        md = _clamp(profile["mid_depth"] / 100.0, 0.0, 1.0)
        ms = _clamp(profile["mid_stereo"] / 100.0, 0.0, 1.0)
        dur_ms = duration_ms if duration_ms is not None else 740.0
        def_peak_ratio = 0.65 if (easing is None and peak_ratio is None) else 0.50
        sharpness = 4.6 + md * 2.4
        # Low-frequency pressure with a high-pass filter for sub-bass.
        core_hp_fc = 48.0 + (1.0 - weight) * 16.0 - md * 6.0
        base_core_fc = 60.0 + (1.0 - weight) * 30.0 + (1.0 - md) * 22.0
        core_sweep_mul = 1.50 + (1.0 - md) * 0.50
        core_q = 1.12 + md * 0.38
        brown_mix = 0.18 + weight * 0.18
        mid_gain = (0.008 + (tone ** 1.65) * 0.52) * (1.28 - md * 0.78)
        mid_fc_lo = 125.0 + tone * 145.0
        mid_fc_hi = 310.0 + tone * 1350.0
        air_gain = (0.001 + (tone ** 1.90) * 0.26) * (1.20 - md * 0.75)
        core_stereo = 0.10 + ms * 0.34  # coherent low-end core (corr ~ +0.72 at peak!)
        mid_stereo = 0.20 + ms * 0.72   # lush enveloping stereo air halo
        def_pan_from, def_pan_to = -0.22 * ms, +0.22 * ms
        norm_target = 0.82
        inertia_ms = 26.0
        tail_ms = 85.0
        end_cut = 18
        is_reverse = False

    # Duration-aware physical mass scaling
    dur_ms = _clamp(dur_ms, 100.0, 6000.0)
    dur_s = dur_ms / 1000.0
    dur_pitch_scale = _clamp((0.70 / dur_s) ** 0.20, 0.74, 1.35)

    jitter_fc = rng.uniform(0.978, 1.022)
    jitter_g = rng.uniform(0.975, 1.025)
    fc_scale = dur_pitch_scale * jitter_fc

    active_n = max(CTRL_BLOCK * 4, int(round(dur_s * SR)))
    tail_n = int(round((tail_ms / 1000.0) * SR))
    total_n = active_n + tail_n
    num_blocks = max(4, (active_n + CTRL_BLOCK - 1) // CTRL_BLOCK)

    use_peak_ratio = peak_ratio
    if easing is None and peak_ratio is None and velocity_curve is None:
        use_peak_ratio = def_peak_ratio

    v_curve, p_curve, peak_u = build_motion_curve(
        num_blocks=num_blocks,
        easing=easing,
        peak_ratio=use_peak_ratio,
        sharpness=sharpness,
        velocity_curve=velocity_curve,
        end_cut_blocks=end_cut,
    )

    p_from = def_pan_from if pan_from is None else _clamp(pan_from, -1.0, 1.0)
    p_to = def_pan_to if pan_to is None else _clamp(pan_to, -1.0, 1.0)

    # Filter chains for Left and Right channels
    core_hpL, core_hpR = SVF(), SVF()
    core1L, core2L = SVF(), SVF()
    core1R, core2R = SVF(), SVF()
    mid1L, mid2L = SVF(), SVF()
    mid1R, mid2R = SVF(), SVF()
    airL, airR = SVF(), SVF()

    # Paul Kellet 3-pole pink-noise state (for mid-coherent + decorrelated side streams)
    pm0 = pm1 = pm2 = 0.0
    pl0 = pl1 = pl2 = 0.0
    pr0 = pr1 = pr2 = 0.0
    bm = bl = br = 0.0

    # Stereo decorrelation weights (constant energy)
    c_core_s = math.sqrt(_clamp(core_stereo, 0.0, 1.0))
    c_core_m = math.sqrt(max(0.0, 1.0 - c_core_s * c_core_s))
    c_mid_s = math.sqrt(_clamp(mid_stereo, 0.0, 1.0))
    c_mid_m = math.sqrt(max(0.0, 1.0 - c_mid_s * c_mid_s))

    # Pre-warm filters & RMS stabilizer (30ms silent warmup so t=0 starts smooth & lump-free)
    warmup_n = int(0.030 * SR)
    core_hpL.set_params(core_hp_fc, 0.72)
    core_hpR.set_params(core_hp_fc, 0.72)
    init_fc = _clamp(base_core_fc * fc_scale * 0.72 * (0.85 + tone * 0.60), 26.0, 560.0)
    core1L.set_params(init_fc, core_q)
    core2L.set_params(init_fc * 1.28, 0.78)
    core1R.set_params(init_fc * (1.0 + 0.05 * core_stereo), core_q)
    core2R.set_params(init_fc * 1.28, 0.78)

    rms_sq = 0.025  # running power estimate for turbulence stabilizer
    alpha_rms = 1.0 - math.exp(-1.0 / (0.055 * SR))

    for _ in range(warmup_n):
        wm = rng.uniform(-1.0, 1.0)
        wl = rng.uniform(-1.0, 1.0)
        wr = rng.uniform(-1.0, 1.0)
        pm0 = 0.99765 * pm0 + wm * 0.0990460
        pm1 = 0.96300 * pm1 + wm * 0.2965164
        pm2 = 0.57000 * pm2 + wm * 1.0526913
        p_m = (pm0 + pm1 + pm2 + wm * 0.1848) * 0.22
        pl0 = 0.99765 * pl0 + wl * 0.0990460
        pl1 = 0.96300 * pl1 + wl * 0.2965164
        pl2 = 0.57000 * pl2 + wl * 1.0526913
        p_l = (pl0 + pl1 + pl2 + wl * 0.1848) * 0.22
        pr0 = 0.99765 * pr0 + wr * 0.0990460
        pr1 = 0.96300 * pr1 + wr * 0.2965164
        pr2 = 0.57000 * pr2 + wr * 1.0526913
        p_r = (pr0 + pr1 + pr2 + wr * 0.1848) * 0.22
        bm = 0.990 * bm + p_m * 0.18
        bl = 0.990 * bl + p_l * 0.18
        br = 0.990 * br + p_r * 0.18
        sL = (c_core_m * p_m + c_core_s * p_l) * (1.0 - brown_mix) + (c_core_m * bm + c_core_s * bl) * brown_mix * 2.0
        sR = (c_core_m * p_m + c_core_s * p_r) * (1.0 - brown_mix) + (c_core_m * bm + c_core_s * br) * brown_mix * 2.0
        _, _, sL = core_hpL.step(sL)
        _, _, sR = core_hpR.step(sR)
        c1L, _, _ = core1L.step(sL)
        c2L, _, _ = core2L.step(c1L)
        c1R, _, _ = core1R.step(sR)
        c2R, _, _ = core2R.step(c1R)
        rms_sq += (0.5 * (c2L * c2L + c2R * c2R) - rms_sq) * alpha_rms

    # Aerodynamic inertial envelope state
    tau_air = max(0.005, (inertia_ms / 1000.0) * _clamp(dur_s / 0.72, 0.45, 1.5))
    alpha_air = 1.0 - math.exp(-CTRL_BLOCK / (tau_air * SR))
    v_air = 0.0

    outL = [0.0] * total_n
    outR = [0.0] * total_n
    fade_end_len = max(int(0.018 * SR), int(min(0.045, tail_ms / 1000.0 * 0.6) * SR))
    fade_end_start = total_n - fade_end_len

    total_blocks = (total_n + CTRL_BLOCK - 1) // CTRL_BLOCK
    for blk in range(total_blocks):
        s0 = blk * CTRL_BLOCK
        s1 = min(total_n, s0 + CTRL_BLOCK)

        if blk < num_blocks:
            vk = v_curve[blk]
            pk = p_curve[blk]
        else:
            vk = 0.0
            pk = 1.0

        # Smooth inertial airflow follows instantaneous velocity
        if is_reverse and blk >= num_blocks:
            v_air *= max(0.0, 1.0 - alpha_air * 2.4)
        else:
            v_air += (vk - v_air) * alpha_air

        # Velocity-driven filter cutoffs (core rises cleanly into peak!)
        core_fc = base_core_fc * fc_scale * (0.64 + (core_sweep_mul - 0.64) * (vk ** 0.85))
        core_fc = _clamp(core_fc * (0.86 + tone * 0.58), 28.0, 580.0)
        hp_fc_dyn = _clamp(core_hp_fc * (0.90 + 0.28 * vk), 20.0, core_fc * 0.68)
        q_dyn = core_q * (0.86 + 0.34 * vk)

        core_hpL.set_params(hp_fc_dyn, 0.74)
        core_hpR.set_params(hp_fc_dyn, 0.74)
        core1L.set_params(core_fc, q_dyn)
        core2L.set_params(core_fc * (1.24 + tone * 0.32), 0.78)
        r_detune = 1.0 + 0.055 * core_stereo
        core1R.set_params(core_fc * r_detune, q_dyn)
        core2R.set_params(core_fc * (1.24 + tone * 0.32) / r_detune, 0.78)

        # Mid-air velocity shear (strictly tracks instantaneous speed vk)
        mid_fc = (mid_fc_lo + (mid_fc_hi - mid_fc_lo) * (vk ** 0.85)) * _clamp(fc_scale, 0.78, 1.28)
        mid1L.set_params(mid_fc, 0.95 + tone * 0.40)
        mid2L.set_params(mid_fc * (1.90 + tone * 0.85), 0.7071)
        mid1R.set_params(mid_fc * (1.0 - 0.06 * mid_stereo), 0.95 + tone * 0.40)
        mid2R.set_params(mid_fc * (1.90 + tone * 0.85), 0.7071)

        # Silk high-air whisper
        air_fc = (1200.0 + tone * 2700.0) * (0.65 + 0.55 * vk)
        airL.set_params(air_fc, 0.85)
        airR.set_params(air_fc * (1.0 + 0.05 * mid_stereo), 0.85)

        # Blend instantaneous velocity & air inertia so peak aligns strictly with fastest frame!
        v_core_env = (0.62 * vk + 0.38 * v_air)
        g_core = (v_core_env ** 1.25) * (0.90 + weight * 0.35)
        g_mid = (vk ** 1.32) * mid_gain
        g_air = (vk ** 1.72) * air_gain

        # Pan tracks displacement p(t) smoothly from pan_from -> pan_to
        pan_now = p_from + (p_to - p_from) * pk
        gL_pan, gR_pan = _pan_gains(pan_now)
        gL_pan *= 1.4142
        gR_pan *= 1.4142

        for i in range(s0, s1):
            wm = rng.uniform(-1.0, 1.0)
            wl = rng.uniform(-1.0, 1.0)
            wr = rng.uniform(-1.0, 1.0)

            # 3-pole pink streams (mid + decorrelated L/R side)
            pm0 = 0.99765 * pm0 + wm * 0.0990460
            pm1 = 0.96300 * pm1 + wm * 0.2965164
            pm2 = 0.57000 * pm2 + wm * 1.0526913
            p_m = (pm0 + pm1 + pm2 + wm * 0.1848) * 0.22

            pl0 = 0.99765 * pl0 + wl * 0.0990460
            pl1 = 0.96300 * pl1 + wl * 0.2965164
            pl2 = 0.57000 * pl2 + wl * 1.0526913
            p_l = (pl0 + pl1 + pl2 + wl * 0.1848) * 0.22

            pr0 = 0.99765 * pr0 + wr * 0.0990460
            pr1 = 0.96300 * pr1 + wr * 0.2965164
            pr2 = 0.57000 * pr2 + wr * 1.0526913
            p_r = (pr0 + pr1 + pr2 + wr * 0.1848) * 0.22

            # Subtle brownian component for low-end density
            bm = 0.990 * bm + p_m * 0.18
            bl = 0.990 * bl + p_l * 0.18
            br = 0.990 * br + p_r * 0.18

            # Core stays mostly mono-coherent (solid punch), mid/air gets lush stereo width
            core_inL = (c_core_m * p_m + c_core_s * p_l) * (1.0 - brown_mix) + (c_core_m * bm + c_core_s * bl) * brown_mix * 2.0
            core_inR = (c_core_m * p_m + c_core_s * p_r) * (1.0 - brown_mix) + (c_core_m * bm + c_core_s * br) * brown_mix * 2.0
            mid_inL = c_mid_m * p_m + c_mid_s * p_l
            mid_inR = c_mid_m * p_m + c_mid_s * p_r

            # Layer 1: Clean HP + dual cascaded LP dome + gentle RMS stabilizer
            _, _, core_inL = core_hpL.step(core_inL)
            _, _, core_inR = core_hpR.step(core_inR)
            c1L, _, _ = core1L.step(core_inL)
            c2L, _, _ = core2L.step(c1L)
            c1R, _, _ = core1R.step(core_inR)
            c2R, _, _ = core2R.step(c1R)

            # Soft-knee RMS stabilizer on continuous filtered turbulence (75% leveled, 25% organic flutter)
            inst_p = 0.5 * (c2L * c2L + c2R * c2R)
            rms_sq += (inst_p - rms_sq) * alpha_rms
            rms_est = math.sqrt(rms_sq + 1e-5)
            agc = (0.16 / rms_est) ** 0.72
            agc = _clamp(agc, 0.35, 3.2)
            c2L *= agc
            c2R *= agc

            # Layer 2: Velocity-driven mid-air shear
            _, m1L, _ = mid1L.step(mid_inL)
            m2L, _, _ = mid2L.step(m1L)
            _, m1R, _ = mid1R.step(mid_inR)
            m2R, _, _ = mid2R.step(m1R)

            # Layer 3: Subtle high-air silk wisps
            _, aL, _ = airL.step(mid_inL)
            _, aR, _ = airR.step(mid_inR)

            sigL = c2L * g_core * 1.45 + m2L * g_mid * 1.95 + aL * g_air * 1.60
            sigR = c2R * g_core * 1.45 + m2R * g_mid * 1.95 + aR * g_air * 1.60

            # Smooth cosine end fade (guarantees zero click/thump even on fast reverse_in cut)
            if i >= fade_end_start:
                u_end = (i - fade_end_start) / max(1, fade_end_len)
                ft = 0.5 * (1.0 + math.cos(math.pi * u_end))
                sigL *= ft
                sigR *= ft

            outL[i] = sigL * gL_pan
            outR[i] = sigR * gR_pan

    # Clean voice peak normalization + gentle analog tanh warmth
    pk = max(max(abs(x) for x in outL), max(abs(x) for x in outR), 1e-9)
    scale = (norm_target * jitter_g * extra_gain) / pk
    drive = 1.06 + weight * 0.12
    inv_tanh = 1.0 / math.tanh(drive)
    for i in range(total_n):
        outL[i] = math.tanh(outL[i] * scale * drive) * inv_tanh
        outR[i] = math.tanh(outR[i] * scale * drive) * inv_tanh

    peak_offset_s = peak_u * dur_s
    return outL, outR, peak_offset_s


# ---------------------------------------------------------------------------
# Timeline Renderer (Supports both start-time `t` and peak-frame `peak_t`!)
# ---------------------------------------------------------------------------
def _mix_into(
    mixL: List[float], mixR: List[float], vL: List[float], vR: List[float], offset_s: float
) -> None:
    pos = int(round(offset_s * SR))
    total_n = len(mixL)
    for i in range(len(vL)):
        idx = pos + i
        if 0 <= idx < total_n:
            mixL[idx] += vL[i]
            mixR[idx] += vR[i]


def render_timeline(
    events: List[Dict],
    profile: Optional[Dict[str, float]] = None,
    total_duration: Optional[float] = None,
    seed: int = 42,
) -> Tuple[List[float], List[float]]:
    """
    Render whoosh animation events into 48kHz stereo float buffers.

    Event schema (all timing fields in seconds except duration_ms):
      - "type"           : "short" | "mid" | "long" | "reverse_in" (default "mid")
      - "t"              : start time in seconds (optional if "peak_t" is given)
      - "peak_t"         : exact timestamp (seconds) where animation moves fastest!
                           If both "t" and "peak_t" are provided, peak_ratio is solved
                           automatically as (peak_t - t) / duration_s.
                           If only "peak_t" is provided, start time `t` is placed so
                           the synthesized peak lands strictly on `peak_t`.
      - "duration_ms"    : exact animation duration in ms (optional, overrides type default)
      - "easing"         : "ease", "ease-in-out", "ease-out", "ease-in",
                           "cubic-bezier(x1,y1,x2,y2)", "spring", "linear"
      - "peak_ratio"     : normalized peak position in (0.08..0.92)
      - "velocity_curve" : custom speed sample array [0..1]
      - "pan_from" / "pan_to" : stereo sweep trajectory (-1.0 left .. +1.0 right)
      - "dir"            : shorthand "ltr" (-0.55->+0.55) or "rtl" (+0.55->-0.55)
      - "gain"           : relative gain multiplier (default 1.0)
    """
    prof = dict(DEFAULT_PROFILE)
    if profile:
        prof.update(profile)

    rng = PRNG(seed)
    if not events:
        n = int((total_duration or 1.0) * SR)
        return [0.0] * n, [0.0] * n

    rendered_voices: List[Tuple[float, List[float], List[float]]] = []
    max_end_s = total_duration or 0.0

    for ev in events:
        etype = str(ev.get("type") or ev.get("action") or "mid").lower()
        dur_ms = float(ev["duration_ms"]) if "duration_ms" in ev and ev["duration_ms"] is not None else None
        easing = ev.get("easing")
        peak_ratio = float(ev["peak_ratio"]) if "peak_ratio" in ev and ev["peak_ratio"] is not None else None
        vel_curve = ev.get("velocity_curve")
        gain = float(ev.get("gain", 1.0))

        pan_from = float(ev["pan_from"]) if "pan_from" in ev and ev["pan_from"] is not None else None
        pan_to = float(ev["pan_to"]) if "pan_to" in ev and ev["pan_to"] is not None else None
        direction = str(ev.get("dir", "")).lower()
        if direction == "ltr" and pan_from is None and pan_to is None:
            pan_from, pan_to = -0.55, +0.55
        elif direction == "rtl" and pan_from is None and pan_to is None:
            pan_from, pan_to = +0.55, -0.55

        has_t = "t" in ev and ev["t"] is not None
        has_peak_t = "peak_t" in ev and ev["peak_t"] is not None

        if has_t and has_peak_t and peak_ratio is None:
            t_start_req = float(ev["t"])
            peak_t_req = float(ev["peak_t"])
            est_dur_s = (dur_ms / 1000.0) if dur_ms is not None else 0.74
            peak_ratio = _clamp((peak_t_req - t_start_req) / max(0.08, est_dur_s), 0.08, 0.92)

        vL, vR, peak_offset_s = synth_whoosh(
            rng=rng,
            profile=prof,
            kind=etype,
            duration_ms=dur_ms,
            easing=easing,
            peak_ratio=peak_ratio,
            velocity_curve=vel_curve,
            pan_from=pan_from,
            pan_to=pan_to,
            extra_gain=gain,
        )

        if has_t:
            start_s = float(ev["t"])
        elif has_peak_t:
            start_s = max(0.0, float(ev["peak_t"]) - peak_offset_s)
        else:
            start_s = 0.0

        rendered_voices.append((start_s, vL, vR))
        max_end_s = max(max_end_s, start_s + len(vL) / SR + 0.12)

    total_n = int(math.ceil(max_end_s * SR))
    mixL = [0.0] * total_n
    mixR = [0.0] * total_n

    for start_s, vL, vR in rendered_voices:
        _mix_into(mixL, mixR, vL, vR, start_s)

    # Normalize and apply a gentle soft limiter to -1.5 dBFS.
    peak = max(max(abs(x) for x in mixL), max(abs(x) for x in mixR), 1e-9)
    target = 0.84
    scale = min(target / peak, 1.35) if peak > 1e-6 else 1.0
    outL = [math.tanh(x * scale * 1.04) / 1.04 for x in mixL]
    outR = [math.tanh(x * scale * 1.04) / 1.04 for x in mixR]
    return outL, outR


def build_demo_timeline() -> List[Dict]:
    """Showcase all 4 core categories + 1.5s motion-adaptive ease-in-out demo."""
    return [
        {"t": 0.15, "type": "short",      "duration_ms": 640,  "dir": "ltr"},
        {"t": 1.10, "type": "mid",        "duration_ms": 740,  "dir": "rtl"},
        {"t": 2.20, "type": "mid",        "duration_ms": 1500, "easing": "ease-in-out", "dir": "ltr"},
        {"t": 4.05, "type": "long",       "duration_ms": 2050, "dir": "ltr"},
        {"t": 6.45, "type": "reverse_in", "duration_ms": 620,  "pan_from": 0.35, "pan_to": 0.0},
    ]


def write_wav_stereo_16(path: Path, L: List[float], R: List[float], sr: int = SR) -> None:
    n = min(len(L), len(R))
    buf = bytearray(n * 4)
    for i in range(n):
        sL = max(-32767, min(32767, int(round(L[i] * 32767.0))))
        sR = max(-32767, min(32767, int(round(R[i] * 32767.0))))
        struct.pack_into("<hh", buf, i * 4, sL, sR)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(buf)


def main() -> None:
    ap = argparse.ArgumentParser(description="Pure-Python Motion-Adaptive Whoosh SFX Synthesizer")
    ap.add_argument("--timeline", type=str, help="Path to JSON timeline file")
    ap.add_argument("--demo", action="store_true", help="Render multi-action + 1.5s adaptive demo")
    ap.add_argument("--tone", type=float, default=DEFAULT_PROFILE["tone"], help="Dark velvet..sharp wind (0..100)")
    ap.add_argument("--weight", type=float, default=DEFAULT_PROFILE["weight"], help="Light airy..heavy sub (0..100)")
    ap.add_argument("--short-punch", type=float, default=DEFAULT_PROFILE["short_punch"], help="Short swipe punch (0..100)")
    ap.add_argument("--short-width", type=float, default=DEFAULT_PROFILE["short_width"], help="Short swipe stereo width (0..100)")
    ap.add_argument("--mid-depth", type=float, default=DEFAULT_PROFILE["mid_depth"], help="Mid transition velvet depth (0..100)")
    ap.add_argument("--mid-stereo", type=float, default=DEFAULT_PROFILE["mid_stereo"], help="Mid transition stereo width (0..100)")
    ap.add_argument("--long-sub", type=float, default=DEFAULT_PROFILE["long_sub"], help="Long sweep sub mass (0..100)")
    ap.add_argument("--long-swell", type=float, default=DEFAULT_PROFILE["long_swell"], help="Long sweep dynamic swell (0..100)")
    ap.add_argument("--rev-pull", type=float, default=DEFAULT_PROFILE["rev_pull"], help="Reverse-in suction pull (0..100)")
    ap.add_argument("--rev-cut", type=float, default=DEFAULT_PROFILE["rev_cut"], help="Reverse-in end cut sharpness (0..100)")
    ap.add_argument("--seed", type=int, default=42, help="Random seed for reproducible turbulence")
    ap.add_argument("--duration", type=float, default=None, help="Minimum output duration in seconds")
    ap.add_argument("--out", type=str, required=True, help="Output WAV file path")
    args = ap.parse_args()

    profile = {
        "tone": args.tone,
        "weight": args.weight,
        "short_punch": args.short_punch,
        "short_width": args.short_width,
        "mid_depth": args.mid_depth,
        "mid_stereo": args.mid_stereo,
        "long_sub": args.long_sub,
        "long_swell": args.long_swell,
        "rev_pull": args.rev_pull,
        "rev_cut": args.rev_cut,
    }

    if args.demo:
        events = build_demo_timeline()
        duration = args.duration or 7.35
    elif args.timeline:
        events = json.loads(Path(args.timeline).read_text(encoding="utf-8"))
        duration = args.duration
    else:
        raise SystemExit("Please specify --demo or --timeline <events.json>.")

    L, R = render_timeline(events, profile=profile, total_duration=duration, seed=args.seed)
    out_path = Path(args.out)
    write_wav_stereo_16(out_path, L, R, sr=SR)
    print(f"Rendered {len(events)} events -> {out_path} ({len(L)/SR:.2f}s, {SR}Hz stereo)")


if __name__ == "__main__":
    main()
