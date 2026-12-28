#!/usr/bin/env python3
"""
Procedural Mouse Click SFX Synthesizer (Pure Python, Zero External Dependencies)
================================================================================
Default sound profile:
  crisp       = 82  (glossy tactile microswitch)
  hardness    = 78  (tight, solid plastic shell onset & ~5.5ms decay)
  hold_weight = 18  (clean minimal sub-400Hz body; raise for deeper press weight)
  up_level    = 92  (clear authentic button snap-back release)
  up_dark     = 75  (upper-stop release signature, slightly darker than down)
  dbl_speed   = 38  (crisp natural ~115ms double-click cadence)
  dbl_accent  = 45  (subtle organic confirmation lift on 2nd tap)
  soft_level  = 48  (gentle light-press loudness)
  soft_muffle = 42  (clean muted light tactile tap)

Phase-Coherent Multi-Cluster Modal Mouse Switch Engine designed to pair with
typing_sfx_synth.py for HTML/CSS animation & Agent-driven SFX workflows.

Acoustic model:
  1. Solid 3-mode primary housing cluster (840 + 1005 + 1160 Hz, slight relaxation
     glide, ~2.4ms tight exponential decay) -> glossy solid shell, zero sine beepiness.
  2. Secondary plastic cavity cluster (1850 + 2190 + 2400 Hz).
  3. Ultra-brief (<1ms) microswitch leaf-spring snap (3.2k / 3.65k / 5.5k / 8.8k Hz
     + 0.8ms dual-bandpass micro-spark) -> razor-clean tactile click without fuzz.
  4. Soft saturation (tanh) + 24dB/oct dark low-pass + clean Haas micro-stereo & air.

Timeline event types supported (--timeline events.json):
  - "click"  : press down + automatic release up (optional "hold_ms": 118)
  - "down"   : press & hold only (e.g. drag start, hold button)
  - "up"     : release only (e.g. drag end, release button)
  - "double" : organic 2-tap double click
  - "soft"   : gentle/light press or subtle tap

Usage examples:
  python3 mouse_click_sfx_synth.py --demo --out mouse_click_sfx_final.wav
  python3 mouse_click_sfx_synth.py --timeline events.json --out mouse_click.wav
"""

import argparse
import json
import math
import struct
import wave
from pathlib import Path
from typing import Dict, List, Optional, Tuple

SR = 48000

DEFAULT_PROFILE = {
    "crisp": 82.0,
    "hardness": 78.0,
    "hold_weight": 18.0,
    "up_level": 92.0,
    "up_dark": 75.0,
    "dbl_speed": 38.0,
    "dbl_accent": 45.0,
    "soft_level": 48.0,
    "soft_muffle": 42.0,
}


# ---------------------------------------------------------------------------
# Deterministic PRNG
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


# ---------------------------------------------------------------------------
# Pure-Python 64-bit Biquad Filter (Audio EQ Cookbook)
# ---------------------------------------------------------------------------
class Biquad:
    def __init__(self, b0: float, b1: float, b2: float, a1: float, a2: float):
        self.b0 = b0
        self.b1 = b1
        self.b2 = b2
        self.a1 = a1
        self.a2 = a2
        self.x1 = self.x2 = 0.0
        self.y1 = self.y2 = 0.0

    @classmethod
    def lowpass(cls, fc: float, q: float = 0.7071, sr: int = SR) -> "Biquad":
        fc = max(20.0, min(sr * 0.45, fc))
        w0 = 2.0 * math.pi * fc / sr
        cw = math.cos(w0)
        alpha = math.sin(w0) / (2.0 * q)
        a0 = 1.0 + alpha
        return cls(
            (1.0 - cw) * 0.5 / a0,
            (1.0 - cw) / a0,
            (1.0 - cw) * 0.5 / a0,
            (-2.0 * cw) / a0,
            (1.0 - alpha) / a0,
        )

    @classmethod
    def highpass(cls, fc: float, q: float = 0.7071, sr: int = SR) -> "Biquad":
        fc = max(20.0, min(sr * 0.45, fc))
        w0 = 2.0 * math.pi * fc / sr
        cw = math.cos(w0)
        alpha = math.sin(w0) / (2.0 * q)
        a0 = 1.0 + alpha
        return cls(
            (1.0 + cw) * 0.5 / a0,
            -(1.0 + cw) / a0,
            (1.0 + cw) * 0.5 / a0,
            (-2.0 * cw) / a0,
            (1.0 - alpha) / a0,
        )

    @classmethod
    def bandpass(cls, fc: float, q: float = 2.0, sr: int = SR) -> "Biquad":
        fc = max(20.0, min(sr * 0.45, fc))
        w0 = 2.0 * math.pi * fc / sr
        cw = math.cos(w0)
        alpha = math.sin(w0) / (2.0 * q)
        a0 = 1.0 + alpha
        return cls(
            alpha / a0,
            0.0,
            -alpha / a0,
            (-2.0 * cw) / a0,
            (1.0 - alpha) / a0,
        )

    @classmethod
    def peaking(cls, fc: float, q: float, gain_db: float, sr: int = SR) -> "Biquad":
        fc = max(20.0, min(sr * 0.45, fc))
        A = 10.0 ** (gain_db / 40.0)
        w0 = 2.0 * math.pi * fc / sr
        cw = math.cos(w0)
        alpha = math.sin(w0) / (2.0 * q)
        a0 = 1.0 + alpha / A
        return cls(
            (1.0 + alpha * A) / a0,
            (-2.0 * cw) / a0,
            (1.0 - alpha * A) / a0,
            (-2.0 * cw) / a0,
            (1.0 - alpha / A) / a0,
        )

    def process(self, samples: List[float]) -> List[float]:
        b0, b1, b2, a1, a2 = self.b0, self.b1, self.b2, self.a1, self.a2
        x1, x2, y1, y2 = self.x1, self.x2, self.y1, self.y2
        out = [0.0] * len(samples)
        for i, x0 in enumerate(samples):
            y0 = b0 * x0 + b1 * x1 + b2 * x2 - a1 * y1 - a2 * y2
            out[i] = y0
            x2, x1 = x1, x0
            y2, y1 = y1, y0
        self.x1, self.x2, self.y1, self.y2 = x1, x2, y1, y2
        return out


def _clamp(v: float, lo: float, hi: float) -> float:
    return lo if v < lo else (hi if v > hi else v)


def _pan_gains(pan: float) -> Tuple[float, float]:
    pan = _clamp(pan, -1.0, 1.0)
    angle = (pan + 1.0) * math.pi * 0.25
    return math.cos(angle), math.sin(angle)


def _apply_stereo_haas(
    sig: List[float],
    norm_peak: float,
    gain: float,
    pan: float,
    warm_fc: float,
    delay_ms: float = 0.22,
) -> Tuple[List[float], List[float]]:
    """Peak-normalize mono voice and add crisp subtle stereo width without hollowness."""
    pk = max(max(abs(x) for x in sig), 1e-6)
    norm = norm_peak / pk
    delay_samp = int(round((delay_ms / 1000.0) * SR))
    right_warm = Biquad.peaking(warm_fc, q=1.0, gain_db=0.9).process(sig)
    gL, gR = _pan_gains(pan)

    n = len(sig)
    out_len = n + delay_samp
    L = [0.0] * out_len
    R = [0.0] * out_len
    for i in range(n):
        L[i] = sig[i] * norm * gL * gain
        R[i + delay_samp] = right_warm[i] * norm * gR * gain
    return L, R


# ---------------------------------------------------------------------------
# Phase-Coherent Multi-Cluster Mouse Voices
# ---------------------------------------------------------------------------
def synth_mouse_down(
    rng: PRNG,
    profile: Dict[str, float],
    pan: float = 0.03,
    extra_gain: float = 1.0,
    pitch_bias: float = 1.0,
    crisp_delta: float = 0.0,
) -> Tuple[List[float], List[float]]:
    """
    Mouse press-down voice (also used standalone for hold / drag-start).
    Combines damped housing modes with a short microswitch transient.
    """
    c = _clamp(profile["crisp"] / 100.0 + crisp_delta, 0.0, 1.0)
    h = _clamp(profile["hardness"] / 100.0, 0.0, 1.0)
    w = _clamp(profile["hold_weight"] / 100.0, 0.0, 1.0)

    jitter_p = rng.uniform(0.988, 1.012)
    jitter_g = rng.uniform(0.970, 1.030)

    p_scale = (0.76 + c * 0.292) * (0.94 + h * 0.077) * pitch_bias * jitter_p
    dec_scale = 1.24 - h * 0.30
    atk_s = 0.00085 * (0.12 ** h)  # Shorter attack at higher hardness.
    lpf_fc = 1150.0 + (c ** 1.55) * 13500.0

    dur_s = 0.032
    n = int(dur_s * SR)

    noise = [rng.uniform(-1.0, 1.0) for _ in range(n)]
    n_snap1 = Biquad.bandpass(3600.0 * (0.72 + c * 0.34), q=1.3).process(noise)
    n_snap2 = Biquad.bandpass(6600.0 * (0.72 + c * 0.34), q=1.4).process(noise)

    hi = 0.18 + (c ** 1.20) * 1.18
    lo_wt = (0.04 + w * 0.44) * (1.28 - c * 0.90)

    # Phase-coherent damped physical modes: (f0, f1, tau_pitch, tau_amp, amp, init_phase)
    modes = [
        # Primary 3-mode solid housing cluster (840 + 1005 + 1160 Hz)
        (855.0,  815.0,  0.0028, 0.0025 * dec_scale, 0.48, -0.5),
        (1030.0, 960.0,  0.0032, 0.0024 * dec_scale, 0.96,  0.0),
        (1185.0, 1140.0, 0.0026, 0.0021 * dec_scale, 0.46,  0.8),
        (955.0,  935.0,  0.0065, 0.0065 * dec_scale, 0.13,  0.2),
        # Secondary plastic shell cluster (1850 + 2190 + 2400 Hz)
        (1890.0, 1795.0, 0.0024, 0.0022 * dec_scale, 0.30 * (0.45 + c * 0.65), 1.1),
        (2260.0, 2145.0, 0.0024, 0.0025 * dec_scale, 0.68 * (0.35 + c * 0.80), 0.3),
        (2480.0, 2340.0, 0.0020, 0.0020 * dec_scale, 0.32 * (0.30 + c * 0.85), 1.9),
        # Ultra-brief microswitch leaf-spring snap (<1ms decay!)
        (3220.0, 3100.0, 0.0018, 0.0017 * dec_scale, 0.42 * hi, 0.5),
        (3720.0, 3540.0, 0.0012, 0.00095 * dec_scale, 0.82 * hi, 1.4),
        (5540.0, 5320.0, 0.0010, 0.00080 * dec_scale, 0.72 * hi, 0.2),
        (8800.0, 8450.0, 0.0008, 0.00060 * dec_scale, 0.40 * hi, 1.7),
        # Low-frequency press weight, strongest at lower crispness.
        (520.0,  430.0,  0.0034, 0.0034 * dec_scale, lo_wt, 0.0),
    ]
    noise_amt = 0.22 + (c ** 1.15) * 0.85

    phases = [p0 + rng.uniform(-0.10, 0.10) for (_, _, _, _, _, p0) in modes]
    sig = [0.0] * n
    drive = 0.82 + h * 0.28

    for i in range(n):
        t = i / SR
        atk = min(1.0, t / atk_s)
        atk = atk * atk * (3.0 - 2.0 * atk)

        n_env = math.exp(-t / (0.00080 * dec_scale))
        val = (n_snap1[i] * 0.72 + n_snap2[i] * (0.20 + 0.80 * c)) * noise_amt * n_env

        for m_idx, (f0, f1, tp, ta, ma, _) in enumerate(modes):
            if ma <= 1e-4:
                continue
            f_inst = (f1 + (f0 - f1) * math.exp(-t / tp)) * p_scale
            phases[m_idx] += 2.0 * math.pi * f_inst / SR
            val += math.sin(phases[m_idx]) * ma * math.exp(-t / ta)

        sig[i] = math.tanh(val * atk * drive)

    sig = Biquad.highpass(340.0 - w * 110.0 - (1.0 - c) * 90.0, q=0.707).process(sig)
    sig = Biquad.lowpass(lpf_fc, q=0.70).process(sig)
    sig = Biquad.lowpass(lpf_fc * 1.35, q=0.707).process(sig)

    return _apply_stereo_haas(
        sig,
        norm_peak=0.64,
        gain=jitter_g * extra_gain,
        pan=pan,
        warm_fc=540.0 * p_scale,
        delay_ms=0.22,
    )


def synth_mouse_up(
    rng: PRNG,
    profile: Dict[str, float],
    pan: float = 0.03,
    extra_gain: float = 1.0,
) -> Tuple[List[float], List[float]]:
    """
    Mouse release-up voice (button snapping back against upper stop).
    Emphasizes lower housing resonances alongside a short release transient.
    """
    ul = _clamp(profile["up_level"] / 100.0, 0.0, 1.0)
    if ul <= 0.005:
        return [0.0] * 64, [0.0] * 64

    c_glob = _clamp(profile["crisp"] / 100.0, 0.0, 1.0)
    h = _clamp(profile["hardness"] / 100.0, 0.0, 1.0)
    ud = _clamp(profile["up_dark"] / 100.0, 0.0, 1.0)

    # Blend global body crispness with release-specific brightness
    c_up = _clamp(c_glob * 0.58 + ud * 0.48 - 0.04, 0.0, 1.0)

    jitter_p = rng.uniform(0.988, 1.012)
    jitter_g = rng.uniform(0.970, 1.030)

    p_scale = (0.76 + c_up * 0.285) * (0.94 + h * 0.075) * jitter_p
    dec_scale = 1.20 - h * 0.28
    atk_s = 0.00080 * (0.14 ** (0.45 * h + 0.55 * ud))
    lpf_fc = 1080.0 + (c_up ** 1.50) * 11200.0

    dur_s = 0.030
    n = int(dur_s * SR)

    noise = [rng.uniform(-1.0, 1.0) for _ in range(n)]
    n_snap1 = Biquad.bandpass(3450.0 * (0.72 + c_up * 0.34), q=1.35).process(noise)
    n_snap2 = Biquad.bandpass(6000.0 * (0.72 + c_up * 0.34), q=1.45).process(noise)

    hi = 0.14 + (c_up ** 1.18) * 1.02
    modes = [
        # Upper-stop housing cluster: stronger ~815Hz + ~1008Hz
        (835.0,  795.0,  0.0028, 0.0026 * dec_scale, 0.58, -0.4),
        (1035.0, 965.0,  0.0032, 0.0025 * dec_scale, 0.96,  0.1),
        (1175.0, 1135.0, 0.0026, 0.0021 * dec_scale, 0.44,  0.9),
        (955.0,  935.0,  0.0065, 0.0062 * dec_scale, 0.14,  0.3),
        # Secondary cavity cluster
        (1840.0, 1755.0, 0.0024, 0.0022 * dec_scale, 0.28 * (0.45 + c_up * 0.65), 1.0),
        (2250.0, 2145.0, 0.0024, 0.0025 * dec_scale, 0.66 * (0.36 + c_up * 0.78), 0.5),
        (2440.0, 2340.0, 0.0020, 0.0019 * dec_scale, 0.28 * (0.30 + c_up * 0.80), 1.8),
        # Release upper-stop snap, slightly darker than the press.
        (3180.0, 3080.0, 0.0016, 0.0016 * dec_scale, 0.38 * hi, 0.4),
        (3580.0, 3440.0, 0.0012, 0.00095 * dec_scale, 0.78 * hi, 1.3),
        (5420.0, 5200.0, 0.0010, 0.00078 * dec_scale, 0.60 * hi, 0.7),
        (8400.0, 8100.0, 0.0008, 0.00055 * dec_scale, 0.30 * hi, 1.5),
    ]
    noise_amt = 0.18 + (c_up ** 1.15) * 0.72

    phases = [p0 + rng.uniform(-0.10, 0.10) for (_, _, _, _, _, p0) in modes]
    sig = [0.0] * n
    drive = 0.80 + h * 0.25

    for i in range(n):
        t = i / SR
        atk = min(1.0, t / atk_s)
        atk = atk * atk * (3.0 - 2.0 * atk)

        n_env = math.exp(-t / (0.00075 * dec_scale))
        val = (n_snap1[i] * 0.74 + n_snap2[i] * (0.18 + 0.75 * c_up)) * noise_amt * n_env

        for m_idx, (f0, f1, tp, ta, ma, _) in enumerate(modes):
            if ma <= 1e-4:
                continue
            f_inst = (f1 + (f0 - f1) * math.exp(-t / tp)) * p_scale
            phases[m_idx] += 2.0 * math.pi * f_inst / SR
            val += math.sin(phases[m_idx]) * ma * math.exp(-t / ta)

        sig[i] = math.tanh(val * atk * drive)

    sig = Biquad.highpass(330.0 - (1.0 - c_up) * 75.0, q=0.707).process(sig)
    sig = Biquad.lowpass(lpf_fc, q=0.70).process(sig)
    sig = Biquad.lowpass(lpf_fc * 1.35, q=0.707).process(sig)

    up_gain = (0.10 + ul * 0.94) * jitter_g * extra_gain
    return _apply_stereo_haas(
        sig,
        norm_peak=0.64,
        gain=up_gain,
        pan=pan - 0.015,
        warm_fc=500.0 * p_scale,
        delay_ms=0.20,
    )


def synth_mouse_soft(
    rng: PRNG,
    profile: Dict[str, float],
    pan: float = 0.02,
    extra_gain: float = 1.0,
) -> Tuple[List[float], List[float]]:
    """
    Gentle / light press or soft tactile tap from the exact same physical mouse body
    (phase-coherent clean housing, softer onset, darker micro-snap, no release tail).
    """
    sl = _clamp(profile["soft_level"] / 100.0, 0.0, 1.0)
    if sl <= 0.005:
        return [0.0] * 64, [0.0] * 64

    c_glob = _clamp(profile["crisp"] / 100.0, 0.0, 1.0)
    h = _clamp(profile["hardness"] / 100.0, 0.0, 1.0)
    sm = _clamp(profile["soft_muffle"] / 100.0, 0.0, 1.0)

    c_soft = _clamp(c_glob * 0.42 + sm * 0.56 - 0.10, 0.0, 1.0)

    jitter_p = rng.uniform(0.988, 1.012)
    jitter_g = rng.uniform(0.970, 1.030)

    p_scale = (0.74 + c_soft * 0.24) * (0.94 + sm * 0.08) * jitter_p
    dec_scale = 1.12 - h * 0.24
    atk_s = 0.00145 * (0.16 ** (0.35 * h + 0.65 * sm))
    lpf_fc = 950.0 + (c_soft ** 1.45) * 4800.0

    dur_s = 0.024
    n = int(dur_s * SR)

    noise = [rng.uniform(-1.0, 1.0) for _ in range(n)]
    n_snap = Biquad.bandpass(2300.0 * (0.70 + c_soft * 0.42), q=1.4).process(noise)

    hi = 0.10 + (c_soft ** 1.15) * 0.68
    modes = [
        (540.0,  465.0,  0.0030, 0.0030 * dec_scale, 0.26 * (1.15 - sm * 0.55), 0.0),
        (845.0,  805.0,  0.0026, 0.0023 * dec_scale, 0.56, -0.4),
        (1025.0, 965.0,  0.0028, 0.0021 * dec_scale, 0.88,  0.1),
        (1170.0, 1130.0, 0.0024, 0.0018 * dec_scale, 0.36,  0.8),
        (1840.0, 1760.0, 0.0020, 0.0018 * dec_scale, 0.24 * (0.35 + c_soft * 0.65), 1.1),
        (2210.0, 2110.0, 0.0018, 0.0016 * dec_scale, 0.42 * (0.28 + c_soft * 0.78), 0.4),
        (3450.0, 3300.0, 0.0010, 0.00075 * dec_scale, 0.45 * hi, 1.3),
    ]
    noise_amt = 0.14 + (c_soft ** 1.15) * 0.45

    phases = [p0 + rng.uniform(-0.10, 0.10) for (_, _, _, _, _, p0) in modes]
    sig = [0.0] * n
    drive = 0.74 + sm * 0.24

    for i in range(n):
        t = i / SR
        atk = min(1.0, t / atk_s)
        atk = atk * atk * (3.0 - 2.0 * atk)

        n_env = math.exp(-t / (0.00070 * dec_scale))
        val = n_snap[i] * noise_amt * n_env

        for m_idx, (f0, f1, tp, ta, ma, _) in enumerate(modes):
            if ma <= 1e-4:
                continue
            f_inst = (f1 + (f0 - f1) * math.exp(-t / tp)) * p_scale
            phases[m_idx] += 2.0 * math.pi * f_inst / SR
            val += math.sin(phases[m_idx]) * ma * math.exp(-t / ta)

        sig[i] = math.tanh(val * atk * drive)

    sig = Biquad.highpass(260.0, q=0.707).process(sig)
    sig = Biquad.lowpass(lpf_fc, q=0.70).process(sig)
    sig = Biquad.lowpass(lpf_fc * 1.32, q=0.707).process(sig)

    soft_gain = (0.14 + sl * 0.68) * jitter_g * extra_gain
    return _apply_stereo_haas(
        sig,
        norm_peak=0.48,
        gain=soft_gain,
        pan=pan,
        warm_fc=480.0 * p_scale,
        delay_ms=0.18,
    )


# ---------------------------------------------------------------------------
# Event Expansion & Timeline Renderer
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
    Render mouse action events into 48kHz stereo float buffers.
    Each event: {"t": seconds, "type": "click"|"down"|"up"|"double"|"soft", ...}
    Optional per-event fields: "gain" (float), "pan" (float), "hold_ms" (float for click).
    """
    prof = dict(DEFAULT_PROFILE)
    if profile:
        prof.update(profile)

    rng = PRNG(seed)
    events = sorted(events, key=lambda e: float(e["t"]))
    if not events:
        n = int((total_duration or 1.0) * SR)
        return [0.0] * n, [0.0] * n

    end_t = max(float(events[-1]["t"]) + 0.45, total_duration or 0.0)
    total_n = int(math.ceil(end_t * SR))
    mixL = [0.0] * total_n
    mixR = [0.0] * total_n

    ds = _clamp(prof["dbl_speed"] / 100.0, 0.0, 1.0)
    da = _clamp(prof["dbl_accent"] / 100.0, 0.0, 1.0)

    for ev in events:
        t = float(ev["t"])
        etype = str(ev.get("type") or ev.get("action") or "click").lower()
        gain = float(ev.get("gain", 1.0))
        pan = float(ev.get("pan", 0.03))

        if etype in ("down", "hold", "drag_start"):
            vL, vR = synth_mouse_down(rng, prof, pan=pan, extra_gain=gain)
            _mix_into(mixL, mixR, vL, vR, t)

        elif etype in ("up", "release", "drag_end"):
            vL, vR = synth_mouse_up(rng, prof, pan=pan, extra_gain=gain)
            _mix_into(mixL, mixR, vL, vR, t)

        elif etype in ("soft", "light", "hover", "tap"):
            vL, vR = synth_mouse_soft(rng, prof, pan=pan, extra_gain=gain)
            _mix_into(mixL, mixR, vL, vR, t)

        elif etype in ("double", "dblclick", "double_click"):
            gap_s = (0.092 + ds * 0.072) * rng.uniform(0.97, 1.03)
            up1_s = gap_s * 0.52

            vL, vR = synth_mouse_down(
                rng, prof, pan=pan, extra_gain=gain * (0.93 - da * 0.08), pitch_bias=0.990
            )
            _mix_into(mixL, mixR, vL, vR, t)

            vL, vR = synth_mouse_up(rng, prof, pan=pan, extra_gain=gain * 0.54)
            _mix_into(mixL, mixR, vL, vR, t + up1_s)

            vL, vR = synth_mouse_down(
                rng,
                prof,
                pan=pan + 0.01,
                extra_gain=gain * (0.98 + da * 0.12),
                pitch_bias=1.00 + da * 0.025,
                crisp_delta=da * 0.035,
            )
            _mix_into(mixL, mixR, vL, vR, t + gap_s)

            vL, vR = synth_mouse_up(rng, prof, pan=pan, extra_gain=gain * 0.94)
            _mix_into(mixL, mixR, vL, vR, t + gap_s + 0.086)

        else:  # "click" (down + short up)
            hold_ms = float(ev.get("hold_ms", 118.0))
            hold_s = (hold_ms / 1000.0) * rng.uniform(0.96, 1.04)

            vL, vR = synth_mouse_down(rng, prof, pan=pan, extra_gain=gain)
            _mix_into(mixL, mixR, vL, vR, t)

            vL, vR = synth_mouse_up(rng, prof, pan=pan, extra_gain=gain)
            _mix_into(mixL, mixR, vL, vR, t + hold_s)

    # Subtle dark micro-room early reflections (-29 dB, cohesive with typing_sfx_synth.py)
    tap1 = int(0.0090 * SR)
    tap2 = int(0.0165 * SR)
    refL = Biquad.lowpass(900.0).process(mixR)
    refR = Biquad.lowpass(900.0).process(mixL)
    for i in range(total_n):
        if i >= tap1:
            mixL[i] += refL[i - tap1] * 0.032
            mixR[i] += refR[i - tap1] * 0.032
        if i >= tap2:
            mixL[i] += refR[i - tap2] * 0.018
            mixR[i] += refL[i - tap2] * 0.018

    # Clean master normalization + gentle soft limiter to -3.8 dBFS
    peak = max(max(abs(x) for x in mixL), max(abs(x) for x in mixR), 1e-9)
    scale = 0.65 / peak
    outL = [math.tanh(x * scale * 1.04) / 1.04 for x in mixL]
    outR = [math.tanh(x * scale * 1.04) / 1.04 for x in mixR]
    return outL, outR


def build_demo_timeline() -> List[Dict]:
    """Showcase all 4 core categories in sequence: Click, Hold+Release, Double, Soft."""
    return [
        {"t": 0.18, "type": "click",  "hold_ms": 124},
        {"t": 0.72, "type": "click",  "hold_ms": 96},
        {"t": 1.35, "type": "down"},                    # press & hold / drag start
        {"t": 1.85, "type": "up"},                      # release after 500ms hold
        {"t": 2.40, "type": "double"},                  # double click
        {"t": 3.15, "type": "soft"},                    # gentle tap 1
        {"t": 3.45, "type": "soft"},                    # gentle tap 2
        {"t": 3.85, "type": "click",  "hold_ms": 105},  # final confirm click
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
    ap = argparse.ArgumentParser(description="Pure-Python Procedural Mouse Click SFX Synthesizer")
    ap.add_argument("--timeline", type=str, help="Path to JSON timeline file")
    ap.add_argument("--demo", action="store_true", help="Render 4.4s all-actions showcase demo")
    ap.add_argument("--crisp", type=float, default=DEFAULT_PROFILE["crisp"], help="Global muffled..crisp (0..100)")
    ap.add_argument("--hardness", type=float, default=DEFAULT_PROFILE["hardness"], help="Global soft..tight (0..100)")
    ap.add_argument("--hold-weight", type=float, default=DEFAULT_PROFILE["hold_weight"], help="Down/hold press weight (0..100)")
    ap.add_argument("--up-level", type=float, default=DEFAULT_PROFILE["up_level"], help="Release up presence (0..100)")
    ap.add_argument("--up-dark", type=float, default=DEFAULT_PROFILE["up_dark"], help="Release muffled..bright (0..100)")
    ap.add_argument("--dbl-speed", type=float, default=DEFAULT_PROFILE["dbl_speed"], help="Double-click tight..relaxed (0..100)")
    ap.add_argument("--dbl-accent", type=float, default=DEFAULT_PROFILE["dbl_accent"], help="Double-click 2nd tap accent (0..100)")
    ap.add_argument("--soft-level", type=float, default=DEFAULT_PROFILE["soft_level"], help="Soft tap loudness (0..100)")
    ap.add_argument("--soft-muffle", type=float, default=DEFAULT_PROFILE["soft_muffle"], help="Soft tap muffled..clear (0..100)")
    ap.add_argument("--seed", type=int, default=42, help="Random seed for reproducible humanization")
    ap.add_argument("--duration", type=float, default=None, help="Minimum output duration in seconds")
    ap.add_argument("--out", type=str, required=True, help="Output WAV file path")
    args = ap.parse_args()

    profile = {
        "crisp": args.crisp,
        "hardness": args.hardness,
        "hold_weight": args.hold_weight,
        "up_level": args.up_level,
        "up_dark": args.up_dark,
        "dbl_speed": args.dbl_speed,
        "dbl_accent": args.dbl_accent,
        "soft_level": args.soft_level,
        "soft_muffle": args.soft_muffle,
    }

    if args.demo:
        events = build_demo_timeline()
        duration = args.duration or 4.35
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
