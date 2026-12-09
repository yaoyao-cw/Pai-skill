#!/usr/bin/env python3
"""
Procedural Motion-Adaptive Granular Select SFX Synthesizer (Pure Python, Zero Dependencies)
===========================================================================================
Default sound profile:
  tone         = 38  (warm matte woody-tactile micro-grains)
  body         = 60  (balanced matte droplet fullness)
  select_snap  = 68  (crisp warm confirmation snap at u ~ 0.81)
  select_tight = 54  (natural 166ms accelerating cascade)
  drag_density = 56  (organic tactile matte grain stream)
  drag_lock    = 72  (clear endpoint confirmation lock-in)
  hover_level  = 42  (gentle non-fatiguing hover volume)
  hover_soft   = 62  (velvety soft rollover brush)
  toggle_step  = 58  (clear ascending ON / descending OFF interval)
  toggle_crisp = 60  (precision tactile switch feel)

Acoustic model:
  Clean, phase-coherent downward-chirping matte micro-grains (pure-tone-dominant
  exponential-power chirp droplets with gentle asymmetric bell/pluck envelopes,
  subtle 2nd-harmonic soft-tanh warmth, and crystalline high-air micro-sparks).

  1. `select` confirmation (~166ms):
     Accelerating 5-grain matte tactile cascade:
       - Warm low woody anchor (820 -> 264 Hz)
       - Coupled rising double-swell step (1680 -> 490 Hz -> 610 -> 296 Hz)
       - Delicate mid stepping grain (1820 -> 540 Hz)
       - Crisp dry micro-spark catch (~1.8 kHz pop + 16 kHz micro-dust)
       - Back-loaded confirmation snap (7600 -> 855 Hz, peaking at u ~ 0.81)
       - Whisper settle dust grain (7400 -> 5600 Hz)
  2. Motion-Adaptive `drag_select` (200ms .. 3000ms+):
     Native Motion Curve Engine (identical protocol to whoosh_sfx_synth.py):
       - Individual micro-grains retain true physical size (9-22ms, zero stretching)
       - Grain emission rate, brightness & energy strictly track velocity v(t)
       - Pitch rises gently with displacement p(t); stereo pan tracks p(t)
       - Smooth lock-in confirmation snap lands at endpoint
  3. Feather-Light `hover` (~55ms):
     Whisper-soft 2-grain matte brush for non-fatiguing list/grid scrubbing.
  4. Bipolar `toggle` ("on" / "off", ~105ms):
     Ascending affirmative matte triad vs descending warm release triad.

Usage examples:
  python3 select_sfx_synth.py --demo --out select_sfx_final.wav
  python3 select_sfx_synth.py --timeline events.json --out select.wav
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
CTRL_BLOCK = 32  # 0.67ms control-rate motion curve resolution

DEFAULT_PROFILE: Dict[str, float] = {
    "tone": 38.0,          # 0=ultra-warm matte wood .. 100=crisp bright crystalline grain
    "body": 60.0,          # 0=tiny dry micro-beads  .. 100=plush thick matte droplets
    "select_snap": 68.0,   # 0=even gentle roll      .. 100=punchy crisp confirmation snap
    "select_tight": 54.0,  # 0=relaxed rolling pace  .. 100=tight compact snap
    "drag_density": 56.0,  # 0=sparse tactile ticks  .. 100=dense silky grain stream
    "drag_lock": 72.0,     # 0=pure drag stream      .. 100=strong endpoint lock-in snap
    "hover_level": 42.0,   # 0=barely audible        .. 100=present tactile tick
    "hover_soft": 62.0,    # 0=crisp micro-tap       .. 100=velvet soft brush
    "toggle_step": 58.0,   # 0=minimal pitch shift   .. 100=clear musical on/off interval
    "toggle_crisp": 60.0,  # 0=warm soft switch      .. 100=snappy precision click-grain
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
    return math.cos(angle) * 1.4142, math.sin(angle) * 1.4142


# ---------------------------------------------------------------------------
# Motion Curve Engine (Shared Protocol with whoosh_sfx_synth.py)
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
) -> Tuple[List[float], List[float], float]:
    """Generate block-rate normalized velocity v[k] in [0,1] and displacement p[k] in [0,1]."""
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
        r = _clamp(peak_ratio, 0.08, 0.92)
        s_tot = _clamp(sharpness, 2.0, 12.0)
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
                fade = 0.10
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

            in_ramp = max(3, min(n // 10, 18))
            out_ramp = max(3, min(n // 10, 14))
            for k in range(in_ramp):
                v[k] *= 0.5 * (1.0 - math.cos(math.pi * k / in_ramp))
            for k in range(out_ramp):
                v[n - 1 - k] *= 0.5 * (1.0 - math.cos(math.pi * k / out_ramp))

    v_max = max(v) if v else 1.0
    if v_max > 1e-9:
        v = [x / v_max for x in v]
    pk_idx = max(range(n), key=lambda i: v[i])
    peak_u = pk_idx / max(1, n - 1)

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
# Micro-Chirp Grain and Micro-Spark Primitives
# ---------------------------------------------------------------------------
def _add_chirp_grain(
    outL: List[float],
    outR: List[float],
    start_s: float,
    dur_s: float,
    f_start: float,
    f_end: float,
    pitch_curve: float,
    amp: float,
    env_shape: str = "bell",
    peak_pos: float = 0.45,
    decay_k: float = 2.6,
    rise_pow: float = 1.30,
    fall_pow: float = 1.65,
    end_rebound: float = 1.0,
    h2: float = 0.05,
    pan: float = 0.0,
    stereo_detune: float = 0.005,
) -> None:
    """Mix one phase-coherent matte downward-chirping grain into outL/outR."""
    n_start = int(round(start_s * SR))
    n_len = max(12, int(round(dur_s * SR)))
    total_n = len(outL)
    if n_start >= total_n or n_start + n_len <= 0 or amp <= 1e-6:
        return

    gL, gR = _pan_gains(pan)
    phL = 0.0
    phR = 0.0
    dt = 1.0 / SR
    f_start = _clamp(f_start, 35.0, SR * 0.42)
    f_end = _clamp(f_end, 35.0, SR * 0.42)
    f_ratio = max(0.05, f_start / f_end)

    inv_n = 1.0 / max(1, n_len - 1)
    for i in range(n_len):
        u = i * inv_n
        f_now = f_end * (f_ratio ** ((1.0 - u) ** pitch_curve))
        if end_rebound > 1.001 and u > 0.78:
            ur = (u - 0.78) / 0.22
            f_now *= 1.0 + (end_rebound - 1.0) * (ur * ur)

        phL += 2.0 * math.pi * f_now * dt
        phR += 2.0 * math.pi * f_now * (1.0 + stereo_detune) * dt

        idx = n_start + i
        if 0 <= idx < total_n:
            if env_shape == "pluck":
                if u < peak_pos:
                    env = 0.5 * (1.0 - math.cos(math.pi * u / max(1e-4, peak_pos)))
                else:
                    v = (u - peak_pos) / max(1e-4, 1.0 - peak_pos)
                    tail_w = 1.0 if v < 0.72 else 0.5 * (1.0 + math.cos(math.pi * (v - 0.72) / 0.28))
                    env = math.exp(-decay_k * v) * tail_w
            else:
                if u < peak_pos:
                    x = u / max(1e-4, peak_pos)
                    env = math.sin(0.5 * math.pi * x) ** rise_pow
                else:
                    x = (u - peak_pos) / max(1e-4, 1.0 - peak_pos)
                    env = math.cos(0.5 * math.pi * x) ** fall_pow

            sL = math.sin(phL) + h2 * math.sin(2.0 * phL + 0.25)
            sR = math.sin(phR) + h2 * math.sin(2.0 * phR + 0.25)
            outL[idx] += math.tanh(sL * 1.08) * 0.94 * env * amp * gL
            outR[idx] += math.tanh(sR * 1.08) * 0.94 * env * amp * gR


def _add_micro_spark(
    outL: List[float],
    outR: List[float],
    start_s: float,
    dur_s: float,
    f_core: float,
    f_air: float,
    amp: float,
    pan: float = 0.0,
    rng: Optional[PRNG] = None,
) -> None:
    """Crisp dry tactile micro-spark (brief mid-high pop + crystalline high-air micro-dust)."""
    if amp <= 1e-6:
        return
    _add_chirp_grain(
        outL, outR, start_s, min(0.0028, dur_s * 0.35),
        f_start=f_core * 1.9, f_end=f_core, pitch_curve=1.2,
        amp=amp * 0.95, env_shape="pluck", peak_pos=0.18, decay_k=3.2,
        h2=0.0, pan=pan, stereo_detune=0.01,
    )
    n_start = int(round((start_s + 0.0004) * SR))
    n_len = max(16, int(round(dur_s * SR)))
    total_n = len(outL)
    gL, gR = _pan_gains(pan)
    ph1 = 0.0
    ph2 = 0.0
    dt = 1.0 / SR
    inv_n = 1.0 / max(1, n_len - 1)
    for i in range(n_len):
        idx = n_start + i
        if 0 <= idx < total_n:
            u = i * inv_n
            env = math.sin(math.pi * u) * (
                0.65 * math.exp(-3.5 * u) + 0.45 * math.exp(-((u - 0.65) / 0.22) ** 2)
            )
            jitter = rng.uniform(-0.08, 0.08) if rng else 0.0
            f1 = _clamp(f_air * (1.0 + jitter), 2000.0, SR * 0.43)
            f2 = _clamp(f_air * 0.44 * (1.0 - jitter * 0.5), 1000.0, SR * 0.40)
            ph1 += 2.0 * math.pi * f1 * dt
            ph2 += 2.0 * math.pi * f2 * dt
            s = (0.72 * math.sin(ph1) + 0.28 * math.sin(ph2)) * env * amp * 0.36
            outL[idx] += s * gL
            outR[idx] += s * gR


def _apply_tone_lpf(buf: List[float], fc: float) -> None:
    """Gentle 1-pole zero-overshoot matte warmth rolloff when tone is dialed darker."""
    if fc >= 18500.0:
        return
    a = 1.0 - math.exp(-2.0 * math.pi * _clamp(fc, 600.0, 20000.0) / SR)
    y = 0.0
    for i in range(len(buf)):
        y += (buf[i] - y) * a
        buf[i] = y


# ---------------------------------------------------------------------------
# Voice Synthesizer (All 4 Action Categories + Motion Curve Engine)
# ---------------------------------------------------------------------------
def synth_select(
    rng: PRNG,
    profile: Dict[str, float],
    kind: str = "select",
    state: str = "on",
    duration_ms: Optional[float] = None,
    easing: Optional[str] = None,
    peak_ratio: Optional[float] = None,
    velocity_curve: Optional[List[float]] = None,
    pan_from: Optional[float] = None,
    pan_to: Optional[float] = None,
    extra_gain: float = 1.0,
) -> Tuple[List[float], List[float], float]:
    """
    Synthesize one 48kHz stereo select SFX voice.
    Returns (L, R, peak_offset_seconds).
    """
    k_norm = kind.strip().lower()
    st_norm = state.strip().lower()
    if k_norm in ("confirm", "focus", "grain", "pick", "click_select"):
        k_norm = "select"
    elif k_norm in ("drag", "marquee", "box", "box_select", "brush", "range", "swipe_select"):
        k_norm = "drag_select"
    elif k_norm in ("over", "tick", "touch", "rollover", "scrub"):
        k_norm = "hover"
    elif k_norm in ("toggle_on", "switch_on", "check", "on"):
        k_norm = "toggle"
        st_norm = "on"
    elif k_norm in ("toggle_off", "switch_off", "uncheck", "off", "deselect"):
        k_norm = "toggle"
        st_norm = "off"
    elif k_norm in ("switch", "flip"):
        k_norm = "toggle"

    tone = _clamp(profile["tone"] / 100.0, 0.0, 1.0)
    body = _clamp(profile["body"] / 100.0, 0.0, 1.0)

    # Scale relative to the default tone and body.
    tone_rel = (tone - 0.38) / 0.62  # ~ -0.61 .. +1.0
    body_rel = (body - 0.60) / 0.40  # ~ -1.50 .. +1.0

    # Subtle per-trigger organic jitter (anti-machine-gun)
    jit_f = rng.uniform(0.982, 1.018)
    jit_g = rng.uniform(0.975, 1.025)
    jit_t = rng.uniform(0.985, 1.015)

    pitch_mul = (1.0 + tone_rel * 0.22 - body_rel * 0.14) * jit_f
    size_mul = _clamp(1.0 + body_rel * 0.28 - tone_rel * 0.08, 0.62, 1.42)
    h2_amt = _clamp(0.05 + (1.0 - tone) * 0.03 + body * 0.02, 0.02, 0.12)
    spark_mul = _clamp(0.35 + tone * 1.65, 0.15, 1.85)
    lpf_fc = 2600.0 + (tone ** 1.35) * 18000.0 if tone < 0.36 else 22000.0

    # =======================================================================
    # 1. SELECT
    # =======================================================================
    if k_norm == "select":
        s_snap = _clamp(profile["select_snap"] / 100.0, 0.0, 1.0)
        s_tight = _clamp(profile["select_tight"] / 100.0, 0.0, 1.0)

        # Default duration ~166ms when select_tight=54
        tight_scale = 1.24 - s_tight * 0.44  # 1.24 .. 0.80 (1.00 @ 54)
        dur_ms = duration_ms if duration_ms is not None else (166.0 * tight_scale * jit_t)
        dur_ms = _clamp(dur_ms, 85.0, 650.0)
        dur_s = dur_ms / 1000.0
        time_scale = dur_s / 0.166

        # If peak_ratio or easing is explicitly given, remap grain timeline smoothly
        use_peak = peak_ratio if peak_ratio is not None else 0.813
        use_peak = _clamp(use_peak, 0.25, 0.92)
        confirm_t = dur_s * use_peak - 0.0070 * _clamp(size_mul, 0.8, 1.2)
        confirm_t = max(0.032, confirm_t)
        lead_scale = confirm_t / 0.1278

        p_from = 0.02 if pan_from is None else _clamp(pan_from, -1.0, 1.0)
        p_to = 0.00 if pan_to is None else _clamp(pan_to, -1.0, 1.0)

        def pan_at(u: float) -> float:
            return p_from + (p_to - p_from) * _clamp(u, 0.0, 1.0)

        total_s = max(dur_s + 0.015, confirm_t + 0.042)
        total_n = int(math.ceil(total_s * SR))
        L = [0.0] * total_n
        R = [0.0] * total_n

        # Grain sizes stay physically bounded even if duration_ms stretches
        g_size = size_mul * _clamp(time_scale ** 0.28, 0.78, 1.25)
        roll_g = 1.08 - s_snap * 0.12  # ~1.00 at default 68
        snap_g = 0.62 + s_snap * 0.56  # ~1.00 at default 68
        snap_f_hi = 7600.0 * (0.76 + s_snap * 0.36) * _clamp(0.75 + tone * 0.65, 0.55, 1.45)

        # Grain 1: Warm matte low anchor (820 -> 264 Hz)
        _add_chirp_grain(
            L, R, 0.0010 * lead_scale, 0.031 * g_size,
            f_start=820.0 * pitch_mul, f_end=264.0 * pitch_mul, pitch_curve=3.8,
            amp=0.64 * roll_g, env_shape="pluck", peak_pos=0.12, decay_k=2.55,
            h2=h2_amt, pan=pan_at(0.05), stereo_detune=0.006,
        )

        # Grain 2a + 2b: Coupled rising double-swell step
        _add_chirp_grain(
            L, R, 0.0495 * lead_scale, 0.0072 * g_size,
            f_start=1680.0 * pitch_mul, f_end=490.0 * pitch_mul, pitch_curve=0.90,
            amp=0.45 * roll_g, env_shape="bell", peak_pos=0.60, rise_pow=1.4, fall_pow=1.8,
            h2=h2_amt, pan=pan_at(0.32), stereo_detune=0.004,
        )
        _add_chirp_grain(
            L, R, 0.0562 * lead_scale, 0.0115 * g_size,
            f_start=610.0 * pitch_mul, f_end=296.0 * pitch_mul, pitch_curve=2.0,
            amp=0.65 * roll_g, env_shape="bell", peak_pos=0.42, rise_pow=1.2, fall_pow=1.7,
            h2=h2_amt * 1.15, pan=pan_at(0.38), stereo_detune=0.005,
        )

        # Grain 3: Delicate mid stepping grain
        _add_chirp_grain(
            L, R, 0.0922 * lead_scale, 0.0120 * g_size,
            f_start=1820.0 * pitch_mul, f_end=540.0 * pitch_mul, pitch_curve=1.05,
            amp=0.29 * roll_g, env_shape="bell", peak_pos=0.44, rise_pow=1.5, fall_pow=1.8,
            h2=h2_amt * 0.8, pan=pan_at(0.62), stereo_detune=0.004,
        )

        # Grain 3.5: Dry crystalline micro-spark catch right before confirm snap
        _add_micro_spark(
            L, R, 0.1162 * lead_scale, 0.0092 * _clamp(g_size, 0.75, 1.2),
            f_core=1800.0 * pitch_mul, f_air=16200.0 * _clamp(0.82 + tone * 0.45, 0.65, 1.15),
            amp=0.31 * spark_mul * (0.75 + s_snap * 0.38), pan=pan_at(0.76), rng=rng,
        )

        # Grain 4: MAIN CONFIRMATION SNAP (7600 -> 855 Hz back-loaded swell!)
        _add_chirp_grain(
            L, R, confirm_t, 0.0102 * _clamp(g_size, 0.78, 1.22),
            f_start=snap_f_hi, f_end=855.0 * pitch_mul, pitch_curve=0.56,
            amp=0.84 * snap_g, env_shape="bell", peak_pos=0.68, rise_pow=1.12, fall_pow=1.85,
            end_rebound=1.95, h2=h2_amt, pan=pan_at(0.88), stereo_detune=0.003,
        )

        # Grain 5: Whisper settle dust
        _add_chirp_grain(
            L, R, confirm_t + 0.0308 * _clamp(time_scale, 0.7, 1.25), 0.0060,
            f_start=7400.0 * _clamp(0.78 + tone * 0.55, 0.6, 1.3),
            f_end=5600.0 * _clamp(0.78 + tone * 0.55, 0.6, 1.3),
            pitch_curve=0.95, amp=0.072 * spark_mul, env_shape="bell",
            peak_pos=0.55, rise_pow=1.4, fall_pow=1.6, h2=0.0, pan=pan_at(1.0), stereo_detune=0.012,
        )

        peak_offset_s = confirm_t + 0.0070 * _clamp(g_size, 0.78, 1.22)
        norm_target = 0.84

    # =======================================================================
    # 2. DRAG_SELECT (Motion-Curve Adaptive Granular Stream, 200ms..3000ms+)
    # =======================================================================
    elif k_norm == "drag_select":
        d_dens = _clamp(profile["drag_density"] / 100.0, 0.0, 1.0)
        d_lock = _clamp(profile["drag_lock"] / 100.0, 0.0, 1.0)

        dur_ms = duration_ms if duration_ms is not None else 680.0
        dur_ms = _clamp(dur_ms, 180.0, 5000.0)
        dur_s = dur_ms / 1000.0

        active_n = max(CTRL_BLOCK * 4, int(round(dur_s * SR)))
        tail_n = int(round(0.085 * SR))
        total_n = active_n + tail_n
        num_blocks = max(4, (active_n + CTRL_BLOCK - 1) // CTRL_BLOCK)

        v_curve, p_curve, peak_u = build_motion_curve(
            num_blocks=num_blocks,
            easing=easing or "ease-in-out",
            peak_ratio=peak_ratio,
            sharpness=4.0,
            velocity_curve=velocity_curve,
        )

        p_from = -0.35 if pan_from is None else _clamp(pan_from, -1.0, 1.0)
        p_to = +0.35 if pan_to is None else _clamp(pan_to, -1.0, 1.0)

        L = [0.0] * total_n
        R = [0.0] * total_n

        # Grain emission accumulator driven strictly by instantaneous speed v(t)
        # Peak rate: ~16 .. 46 grains/sec (crisp tactile matte micro-grain stream, never stretched!)
        max_rate = 16.0 + d_dens * 30.0
        min_rate = 2.5 + d_dens * 4.0
        block_dt = CTRL_BLOCK / SR

        # Gentle warm tactile catch right at drag start
        _add_chirp_grain(
            L, R, 0.002, 0.018 * size_mul,
            f_start=720.0 * pitch_mul, f_end=265.0 * pitch_mul, pitch_curve=3.6,
            amp=0.34, env_shape="pluck", peak_pos=0.14, decay_k=3.2,
            h2=h2_amt, pan=p_from, stereo_detune=0.006,
        )

        # Leave a clean 26ms pocket at the very end when drag_lock > 0.15 so lock snap breathes
        lock_margin_s = 0.026 if d_lock > 0.15 else 0.006
        stream_end_s = max(0.05, dur_s - lock_margin_s)

        acc = 0.45
        grain_idx = 0
        for blk in range(num_blocks):
            t_now = blk * block_dt
            if t_now > stream_end_s:
                break
            vk = v_curve[blk]
            pk = p_curve[blk]

            rate_now = min_rate + (max_rate - min_rate) * (vk ** 0.90)
            acc += rate_now * block_dt
            if acc >= 1.0:
                acc -= 1.0
                grain_idx += 1

                # Micro-timing jitter breaks periodicity (feels like organic tactile texture, not synth pulse)
                t_emit = t_now + rng.uniform(-0.0032, 0.0032)
                if t_emit < 0.006 or t_emit > stream_end_s:
                    continue

                pan_now = p_from + (p_to - p_from) * pk + rng.uniform(-0.045, 0.045)

                # Subtle, restrained matte woody pitch range (avoids cartoonish rising "bloop" arpeggio!)
                # Base body sits warmly in 265..420Hz with delicate speed-driven transient brightness
                is_accent = (grain_idx % 4 == 0)
                f_end_g = (260.0 + pk * 135.0 + vk * 65.0) * pitch_mul * rng.uniform(0.88, 1.14)
                if is_accent:
                    # Occasional slightly warmer, deeper woody matte grain
                    f_end_g *= 0.88
                    f_start_g = f_end_g * (2.6 + vk * 1.4 + tone * 0.9)
                    g_dur = _clamp((0.0135 - vk * 0.0035) * size_mul * rng.uniform(0.88, 1.12), 0.007, 0.018)
                    g_amp = (0.09 + 0.34 * (vk ** 1.10)) * rng.uniform(0.85, 1.12)
                    _add_chirp_grain(
                        L, R, t_emit, g_dur, f_start=f_start_g, f_end=f_end_g,
                        pitch_curve=3.2, amp=g_amp, env_shape="pluck", peak_pos=0.14, decay_k=3.6,
                        h2=h2_amt, pan=pan_now, stereo_detune=0.007,
                    )
                else:
                    # Ultra-tight dry micro-tick grain (6..10ms, crisp matte texture)
                    f_start_g = f_end_g * (3.1 + vk * 2.4 + tone * 1.6) * rng.uniform(0.90, 1.12)
                    g_dur = _clamp((0.0088 - vk * 0.0024) * size_mul * rng.uniform(0.82, 1.15), 0.0048, 0.0125)
                    g_amp = (0.06 + 0.24 * (vk ** 1.15)) * rng.uniform(0.76, 1.18)
                    _add_chirp_grain(
                        L, R, t_emit, g_dur, f_start=f_start_g, f_end=f_end_g * 1.35,
                        pitch_curve=1.65, amp=g_amp, env_shape="bell", peak_pos=0.34,
                        rise_pow=1.25, fall_pow=2.1, h2=h2_amt * 0.7, pan=pan_now, stereo_detune=0.006,
                    )

                # Fine crystalline tactile dust flecks track high velocity
                if vk > 0.38 and (grain_idx % 2 == 1):
                    _add_micro_spark(
                        L, R, t_emit + 0.0012, 0.0052,
                        f_core=(1650.0 + vk * 950.0) * pitch_mul,
                        f_air=15000.0 * _clamp(0.82 + tone * 0.42, 0.65, 1.15),
                        amp=0.13 * (vk ** 1.35) * spark_mul, pan=pan_now, rng=rng,
                    )

        # Endpoint confirmation lock-in snap (matches select's signature grain, clearly stands out!)
        if d_lock > 0.03:
            lock_t = max(0.04, dur_s - 0.012)
            _add_micro_spark(
                L, R, max(0.01, lock_t - 0.011), 0.0080,
                f_core=1850.0 * pitch_mul, f_air=15800.0,
                amp=0.26 * d_lock * spark_mul, pan=p_to, rng=rng,
            )
            _add_chirp_grain(
                L, R, lock_t, 0.0104 * _clamp(size_mul, 0.80, 1.20),
                f_start=7400.0 * _clamp(0.75 + tone * 0.65, 0.55, 1.4),
                f_end=860.0 * pitch_mul, pitch_curve=0.58,
                amp=0.82 * d_lock, env_shape="bell", peak_pos=0.66,
                rise_pow=1.15, fall_pow=1.85, end_rebound=1.85,
                h2=h2_amt, pan=p_to, stereo_detune=0.004,
            )
            _add_chirp_grain(
                L, R, lock_t + 0.028, 0.0058,
                f_start=7200.0, f_end=5500.0, pitch_curve=0.95,
                amp=0.06 * d_lock * spark_mul, env_shape="bell",
                peak_pos=0.55, h2=0.0, pan=p_to, stereo_detune=0.012,
            )

        peak_offset_s = peak_u * dur_s
        norm_target = 0.78 if d_lock > 0.15 else 0.54

    # =======================================================================
    # 3. HOVER (Feather-Light Matte Micro-Grain Brush, ~55ms)
    # =======================================================================
    elif k_norm == "hover":
        h_lvl = _clamp(profile["hover_level"] / 100.0, 0.0, 1.0)
        h_soft = _clamp(profile["hover_soft"] / 100.0, 0.0, 1.0)

        dur_ms = duration_ms if duration_ms is not None else (52.0 + h_soft * 22.0) * jit_t
        dur_ms = _clamp(dur_ms, 28.0, 180.0)
        dur_s = dur_ms / 1000.0

        p_from = 0.0 if pan_from is None else _clamp(pan_from, -1.0, 1.0)
        p_to = p_from if pan_to is None else _clamp(pan_to, -1.0, 1.0)

        total_n = int(math.ceil((dur_s + 0.025) * SR))
        L = [0.0] * total_n
        R = [0.0] * total_n

        # Soft damped warm micro-droplet + delicate feather brush grain
        soft_fc_mul = 1.18 - h_soft * 0.42
        g_dur1 = (0.014 + h_soft * 0.010) * size_mul
        _add_chirp_grain(
            L, R, 0.002, g_dur1,
            f_start=1150.0 * soft_fc_mul * pitch_mul,
            f_end=390.0 * pitch_mul, pitch_curve=2.4,
            amp=0.56, env_shape="bell", peak_pos=0.32 + h_soft * 0.14,
            rise_pow=1.5, fall_pow=1.9, h2=h2_amt * 0.6, pan=p_from, stereo_detune=0.008,
        )
        _add_chirp_grain(
            L, R, dur_s * 0.36, (0.009 + h_soft * 0.006) * size_mul,
            f_start=2350.0 * soft_fc_mul * pitch_mul,
            f_end=640.0 * pitch_mul, pitch_curve=1.15,
            amp=0.42 * (1.15 - h_soft * 0.45), env_shape="bell", peak_pos=0.52,
            rise_pow=1.4, fall_pow=1.9, h2=h2_amt * 0.4, pan=p_to, stereo_detune=0.006,
        )
        if h_soft < 0.75:
            _add_micro_spark(
                L, R, dur_s * 0.28, 0.0055,
                f_core=1900.0 * pitch_mul, f_air=13500.0,
                amp=0.14 * (1.0 - h_soft) * spark_mul, pan=p_to, rng=rng,
            )

        peak_offset_s = dur_s * 0.36
        # Hover is intentionally much quieter and gentler than select
        norm_target = 0.20 + h_lvl * 0.38

    # =======================================================================
    # 4. TOGGLE (Bipolar ON Ascending / OFF Descending Tactile Grain Triad)
    # =======================================================================
    else:  # "toggle"
        t_step = _clamp(profile["toggle_step"] / 100.0, 0.0, 1.0)
        t_crisp = _clamp(profile["toggle_crisp"] / 100.0, 0.0, 1.0)
        is_off = st_norm in ("off", "false", "0", "down", "close", "deselect")

        dur_ms = duration_ms if duration_ms is not None else (106.0 if not is_off else 102.0) * jit_t
        dur_ms = _clamp(dur_ms, 55.0, 280.0)
        dur_s = dur_ms / 1000.0
        ts = dur_s / 0.106

        p_from = (-0.06 if not is_off else +0.06) if pan_from is None else _clamp(pan_from, -1.0, 1.0)
        p_to = (+0.06 if not is_off else -0.06) if pan_to is None else _clamp(pan_to, -1.0, 1.0)

        total_n = int(math.ceil((dur_s + 0.032) * SR))
        L = [0.0] * total_n
        R = [0.0] * total_n

        # Musical interval spread controlled by toggle_step
        spread = 0.65 + t_step * 0.85  # ~1.14 @ default 58
        crisp_hi = 0.72 + t_crisp * 0.56

        if not is_off:
            # ON: Warm ascending tactile 3-grain lock (low anchor -> mid step -> bright-warm snap!)
            f1 = 290.0 * pitch_mul
            f2 = (490.0 + 95.0 * spread) * pitch_mul
            f3 = (760.0 + 185.0 * spread) * pitch_mul

            _add_chirp_grain(
                L, R, 0.002, 0.022 * size_mul,
                f_start=f1 * 2.7, f_end=f1, pitch_curve=3.2,
                amp=0.54, env_shape="pluck", peak_pos=0.14, decay_k=2.7,
                h2=h2_amt, pan=p_from, stereo_detune=0.005,
            )
            _add_chirp_grain(
                L, R, 0.036 * ts, 0.012 * size_mul,
                f_start=f2 * 2.5, f_end=f2, pitch_curve=1.35,
                amp=0.46, env_shape="bell", peak_pos=0.45,
                h2=h2_amt, pan=0.5 * (p_from + p_to), stereo_detune=0.005,
            )
            _add_micro_spark(
                L, R, 0.058 * ts, 0.0070,
                f_core=1950.0 * pitch_mul, f_air=15500.0,
                amp=0.24 * crisp_hi * spark_mul, pan=p_to, rng=rng,
            )
            _add_chirp_grain(
                L, R, 0.068 * ts, 0.0102 * _clamp(size_mul, 0.78, 1.2),
                f_start=min(10500.0, f3 * (6.2 * crisp_hi)), f_end=f3, pitch_curve=0.60,
                amp=0.82, env_shape="bell", peak_pos=0.66, rise_pow=1.15, fall_pow=1.85,
                end_rebound=1.75, h2=h2_amt, pan=p_to, stereo_detune=0.004,
            )
            peak_offset_s = 0.075 * ts
            norm_target = 0.78
        else:
            # OFF: Clean descending warm release (crisp upper tap -> mid step -> warm low matte settle)
            f1 = (720.0 + 165.0 * spread) * pitch_mul
            f2 = (460.0 + 60.0 * spread) * pitch_mul
            f3 = max(185.0, 295.0 - 45.0 * spread) * pitch_mul

            _add_chirp_grain(
                L, R, 0.002, 0.0095 * _clamp(size_mul, 0.78, 1.2),
                f_start=min(9000.0, f1 * (4.4 * crisp_hi)), f_end=f1, pitch_curve=0.72,
                amp=0.58, env_shape="bell", peak_pos=0.52, rise_pow=1.2, fall_pow=1.85,
                h2=h2_amt * 0.8, pan=p_from, stereo_detune=0.004,
            )
            _add_chirp_grain(
                L, R, 0.032 * ts, 0.012 * size_mul,
                f_start=f2 * 2.2, f_end=f2, pitch_curve=1.6,
                amp=0.44, env_shape="bell", peak_pos=0.40,
                h2=h2_amt, pan=0.5 * (p_from + p_to), stereo_detune=0.005,
            )
            _add_chirp_grain(
                L, R, 0.062 * ts, 0.025 * size_mul,
                f_start=f3 * 2.6, f_end=f3, pitch_curve=3.2,
                amp=0.76, env_shape="pluck", peak_pos=0.14, decay_k=2.7,
                h2=h2_amt * 1.1, pan=p_to, stereo_detune=0.006,
            )
            peak_offset_s = 0.066 * ts
            norm_target = 0.70

    # Apply a gentle rolloff when tone is darker than the default.
    if lpf_fc < 18500.0:
        _apply_tone_lpf(L, lpf_fc)
        _apply_tone_lpf(R, lpf_fc)

    # Clean peak normalization + subtle warm analog cohesion
    pk = max(max(abs(x) for x in L), max(abs(x) for x in R), 1e-9)
    scale = (norm_target * jit_g * extra_gain) / pk
    outL = [x * scale for x in L]
    outR = [x * scale for x in R]
    return outL, outR, peak_offset_s


# ---------------------------------------------------------------------------
# Timeline Renderer (Supports `t`, `peak_t`, `easing`, `dir`, `pan_from/to`)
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
    Render granular select UI events into 48kHz stereo float buffers.

    Event schema:
      - "type"           : "select" | "drag_select" | "hover" | "toggle"
      - "state"          : "on" | "off" (for "toggle", default "on")
      - "t"              : start time in seconds (optional if "peak_t" is given)
      - "peak_t"         : exact timestamp (seconds) for fastest/confirm frame
      - "duration_ms"    : exact animation duration in ms (optional)
      - "easing"         : "ease", "ease-in-out", "ease-out", "ease-in",
                           "cubic-bezier(x1,y1,x2,y2)", "spring", "linear"
      - "peak_ratio"     : normalized peak position in (0.08..0.92)
      - "velocity_curve" : custom speed sample array [0..1]
      - "pan_from" / "pan_to" : stereo sweep (-1.0 left .. +1.0 right)
      - "dir"            : shorthand "ltr" (-0.45->+0.45) or "rtl" (+0.45->-0.45)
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
        etype = str(ev.get("type") or ev.get("action") or "select").lower()
        state = str(ev.get("state") or "on").lower()
        dur_ms = float(ev["duration_ms"]) if "duration_ms" in ev and ev["duration_ms"] is not None else None
        easing = ev.get("easing")
        peak_ratio = float(ev["peak_ratio"]) if "peak_ratio" in ev and ev["peak_ratio"] is not None else None
        vel_curve = ev.get("velocity_curve")
        gain = float(ev.get("gain", 1.0))

        pan_from = float(ev["pan_from"]) if "pan_from" in ev and ev["pan_from"] is not None else None
        pan_to = float(ev["pan_to"]) if "pan_to" in ev and ev["pan_to"] is not None else None
        direction = str(ev.get("dir", "")).lower()
        if direction == "ltr" and pan_from is None and pan_to is None:
            pan_from, pan_to = -0.45, +0.45
        elif direction == "rtl" and pan_from is None and pan_to is None:
            pan_from, pan_to = +0.45, -0.45

        has_t = "t" in ev and ev["t"] is not None
        has_peak_t = "peak_t" in ev and ev["peak_t"] is not None

        if has_t and has_peak_t and peak_ratio is None:
            t_start_req = float(ev["t"])
            peak_t_req = float(ev["peak_t"])
            est_dur_s = (dur_ms / 1000.0) if dur_ms is not None else (0.68 if etype == "drag_select" else 0.166)
            peak_ratio = _clamp((peak_t_req - t_start_req) / max(0.05, est_dur_s), 0.08, 0.92)

        vL, vR, peak_offset_s = synth_select(
            rng=rng,
            profile=prof,
            kind=etype,
            state=state,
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

    # Clean master normalization + gentle limiter to -1.5 dBFS
    peak = max(max(abs(x) for x in mixL), max(abs(x) for x in mixR), 1e-9)
    target = 0.84
    scale = min(target / peak, 1.25) if peak > 1e-6 else 1.0
    outL = [math.tanh(x * scale * 1.03) / 1.03 for x in mixL]
    outR = [math.tanh(x * scale * 1.03) / 1.03 for x in mixR]
    return outL, outR


def build_demo_timeline() -> List[Dict]:
    """Showcase all 4 actions: select, hover scrub, drag_select (short+long), toggle on/off."""
    return [
        # 1. Single select
        {"t": 0.15, "type": "select"},
        # 2. Rapid 3-item hover scrub (L -> C -> R) -> final select confirm
        {"t": 0.72, "type": "hover", "pan_from": -0.30, "pan_to": -0.25},
        {"t": 0.86, "type": "hover", "pan_from": -0.05, "pan_to": +0.05},
        {"t": 1.00, "type": "hover", "pan_from": +0.25, "pan_to": +0.30},
        {"t": 1.18, "type": "select", "pan_from": +0.25, "pan_to": +0.25},
        # 3. Medium drag_select (680ms ease-in-out L->R)
        {"t": 1.75, "type": "drag_select", "duration_ms": 680, "easing": "ease-in-out", "dir": "ltr"},
        # 4. Long drag_select (1350ms ease-out R->L)
        {"t": 2.85, "type": "drag_select", "duration_ms": 1350, "easing": "ease-out", "dir": "rtl"},
        # 5. Toggle ON -> Toggle OFF
        {"t": 4.65, "type": "toggle", "state": "on"},
        {"t": 5.18, "type": "toggle", "state": "off"},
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
    ap = argparse.ArgumentParser(description="Pure-Python Motion-Adaptive Granular Select SFX Synthesizer")
    ap.add_argument("--timeline", type=str, help="Path to JSON timeline file")
    ap.add_argument("--demo", action="store_true", help="Render multi-action + motion-adaptive demo")
    ap.add_argument("--tone", type=float, default=DEFAULT_PROFILE["tone"], help="Warm matte..crisp bright (0..100)")
    ap.add_argument("--body", type=float, default=DEFAULT_PROFILE["body"], help="Tiny dry beads..plush droplets (0..100)")
    ap.add_argument("--select-snap", type=float, default=DEFAULT_PROFILE["select_snap"], help="Confirm snap strength (0..100)")
    ap.add_argument("--select-tight", type=float, default=DEFAULT_PROFILE["select_tight"], help="Grain cascade tightness (0..100)")
    ap.add_argument("--drag-density", type=float, default=DEFAULT_PROFILE["drag_density"], help="Drag stream grain density (0..100)")
    ap.add_argument("--drag-lock", type=float, default=DEFAULT_PROFILE["drag_lock"], help="Drag endpoint lock weight (0..100)")
    ap.add_argument("--hover-level", type=float, default=DEFAULT_PROFILE["hover_level"], help="Hover loudness (0..100)")
    ap.add_argument("--hover-soft", type=float, default=DEFAULT_PROFILE["hover_soft"], help="Hover softness (0..100)")
    ap.add_argument("--toggle-step", type=float, default=DEFAULT_PROFILE["toggle_step"], help="Toggle on/off pitch spread (0..100)")
    ap.add_argument("--toggle-crisp", type=float, default=DEFAULT_PROFILE["toggle_crisp"], help="Toggle tactile crispness (0..100)")
    ap.add_argument("--seed", type=int, default=42, help="Random seed")
    ap.add_argument("--duration", type=float, default=None, help="Minimum output duration in seconds")
    ap.add_argument("--out", type=str, required=True, help="Output WAV file path")
    args = ap.parse_args()

    profile = {
        "tone": args.tone,
        "body": args.body,
        "select_snap": args.select_snap,
        "select_tight": args.select_tight,
        "drag_density": args.drag_density,
        "drag_lock": args.drag_lock,
        "hover_level": args.hover_level,
        "hover_soft": args.hover_soft,
        "toggle_step": args.toggle_step,
        "toggle_crisp": args.toggle_crisp,
    }

    if args.demo:
        events = build_demo_timeline()
        duration = args.duration or 5.65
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
