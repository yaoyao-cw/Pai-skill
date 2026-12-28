#!/usr/bin/env python3
"""
Procedural Typing SFX Synthesizer (Pure Python, Zero External Dependencies)
===========================================================================
Default sound profile:
  type_crisp    = 10   (dark, muffled, warm UI tap)
  type_hardness = 17   (soft, cushioned attack & bloom)
  bs_pitch      = 49   (balanced velvety downward bubble glide)
  bs_level      = 50   (clear yet gentle stereo backspace presence)

Designed for HTML/CSS animation & Agent-driven SFX workflows:
  1. Timeline mode (--timeline events.json): render exact frame-synced SFX from
     an animation event timeline exported by HTML/CSS / Agents.
  2. Script mode   (--script "..."): generate human-like typing cadence from
     text with inline controls ([pause:500], [bs:8], [enter]), exporting both
     a 48kHz stereo WAV and a synced timeline.json.
  3. Demo (--demo-ref): render the 10.13s typing/backspace demo.

Usage examples:
  python3 typing_sfx_synth.py --timeline events.json --out typing.wav
  python3 typing_sfx_synth.py --script "Hello world![pause:600][bs:6]there!" --out out.wav --export-timeline timeline.json
  python3 typing_sfx_synth.py --demo-ref --out typing_sfx_final.wav
"""

import argparse
import json
import math
import random
import struct
import wave
from pathlib import Path
from typing import Dict, List, Optional, Tuple

SR = 48000

DEFAULT_PROFILE = {
    "type_crisp": 10.0,
    "type_hardness": 17.0,
    "bs_pitch": 49.0,
    "bs_level": 50.0,
}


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


# ---------------------------------------------------------------------------
# Typing and Backspace Voices
# ---------------------------------------------------------------------------
def _pan_gains(pan: float) -> Tuple[float, float]:
    """Constant-power stereo panning (-1.0 left .. +1.0 right)."""
    pan = max(-1.0, min(1.0, pan))
    angle = (pan + 1.0) * math.pi * 0.25
    return math.cos(angle), math.sin(angle)


def synth_type_click(
    rng: random.Random,
    kind: str = "type",
    speed_ema: float = 0.0,
    char_pitch: float = 1.0,
    pan: float = 0.05,
    extra_gain: float = 1.0,
    type_crisp: float = DEFAULT_PROFILE["type_crisp"],
    type_hardness: float = DEFAULT_PROFILE["type_hardness"],
) -> Tuple[List[float], List[float]]:
    """
    Typing click synthesized from damped modes:
      type_crisp    (0..100): 0 = muffled/dark warm, 100 = crisp/bright
      type_hardness (0..100): 0 = soft/cushioned,   100 = tight/hard
    """
    c = max(0.0, min(1.0, type_crisp / 100.0))
    h = max(0.0, min(1.0, type_hardness / 100.0))

    is_space = kind == "space"
    is_punct = kind == "punct"
    is_enter = kind == "enter"

    lpf_mul = 0.84 if is_space else (1.15 if is_punct else (0.78 if is_enter else 1.0))
    pitch_mul = 0.96 if is_space else (1.04 if is_punct else (0.80 if is_enter else 1.0))
    dec_mul = 1.06 if is_space else (0.78 if is_punct else (1.30 if is_enter else 1.0))
    base_gain = 0.58 if is_space else (0.62 if is_punct else (1.08 if is_enter else 1.0))

    base_lpf = (1150.0 + c * 2850.0) * lpf_mul * (1.0 + speed_ema * 0.10)
    base_pitch = (
        (0.84 + h * 0.32)
        * pitch_mul
        * char_pitch
        * (1.0 + speed_ema * 0.030)
        * rng.uniform(0.978, 1.022)
    )
    decay_scale = (1.38 - h * 0.68) * dec_mul * (1.0 - speed_ema * 0.12)
    attack_s = 0.0018 * (0.085 ** h)  # 1.8ms soft -> 0.15ms hard
    tex_level = (0.45 + c * 2.40) * (1.10 if is_punct else 1.0)
    hi_mul = 0.55 + c * 1.10
    lo_mul = 1.35 - c * 0.65
    gain = base_gain * (1.0 - speed_ema * 0.06) * rng.uniform(0.96, 1.04) * extra_gain

    dur_s = 0.022 if is_punct else 0.036
    n = int(dur_s * SR)

    # 1. Filtered tactile noise burst
    noise = [rng.uniform(-1.0, 1.0) for _ in range(n)]
    tex1 = Biquad.bandpass(1285.0 * base_pitch, q=1.7).process(noise)
    tex2 = Biquad.bandpass(1950.0 * base_pitch, q=1.5).process(noise)

    # 2. Physical damped cavity modes
    if is_punct:
        modes = [
            (1350.0, 1255.0, 0.0016, 0.0016 * decay_scale, 1.05 * hi_mul),
            (930.0,  875.0,  0.0020, 0.0020 * decay_scale, 0.42),
            (545.0,  495.0,  0.0025, 0.0022 * decay_scale, 0.18 * lo_mul),
        ]
    else:
        modes = [
            (1345.0, 1245.0, 0.0020, 0.0020 * decay_scale, 1.28 * hi_mul),
            (1135.0, 1085.0, 0.0022, 0.0021 * decay_scale, 0.62 * hi_mul),
            (795.0,  750.0,  0.0028, 0.0031 * decay_scale, 0.72),
            (515.0,  435.0,  0.0035, 0.0038 * decay_scale, 0.68 * lo_mul),
            (335.0,  285.0,  0.0042, 0.0042 * decay_scale, 0.34 * lo_mul),
        ]

    phases = [rng.uniform(-0.20, 0.20) for _ in modes]
    sig = [0.0] * n
    for i in range(n):
        t = i / SR
        atk = min(1.0, t / attack_s)
        atk = atk * atk * (3.0 - 2.0 * atk)
        n_env = math.exp(-t / (0.0020 * decay_scale))
        val = (tex1[i] * 0.95 + tex2[i] * 0.58) * tex_level * n_env

        for m_idx, (f0, f1, tp, ta, ma) in enumerate(modes):
            f_inst = (f1 + (f0 - f1) * math.exp(-t / tp)) * base_pitch
            phases[m_idx] += 2.0 * math.pi * f_inst / SR
            val += math.sin(phases[m_idx]) * ma * math.exp(-t / ta)

        sig[i] = math.tanh(val * atk * 0.85)

    # 3. Sculpting filters
    sig = Biquad.highpass(420.0 if is_punct else 210.0, q=0.707).process(sig)
    sig = Biquad.peaking(1265.0 * base_pitch, q=1.5, gain_db=1.0 + c * 2.0).process(sig)
    sig = Biquad.lowpass(base_lpf, q=0.68).process(sig)
    sig = Biquad.lowpass(base_lpf * 1.25, q=0.707).process(sig)

    # Normalize the voice to its target peak.
    pk = max(max(abs(x) for x in sig), 1e-6)
    norm = 0.52 / pk

    # 4. Natural stereo width (Haas micro-delay ~0.78ms + warm right-ear coloration)
    delay_samp = int(0.00078 * SR)
    right_warm = Biquad.peaking(530.0 * base_pitch, q=1.0, gain_db=2.0).process(sig)
    gL, gR = _pan_gains(pan)

    out_len = n + delay_samp
    L = [0.0] * out_len
    R = [0.0] * out_len
    for i in range(n):
        L[i] = sig[i] * norm * gL * gain
        R[i + delay_samp] = right_warm[i] * norm * gR * gain

    return L, R


def synth_backspace_pop(
    rng: random.Random,
    voice_idx: int,
    extra_gain: float = 1.0,
    bs_pitch: float = DEFAULT_PROFILE["bs_pitch"],
    bs_level: float = DEFAULT_PROFILE["bs_level"],
) -> Tuple[List[float], List[float]]:
    """
    Soft, dark, liquid bubble/water-drop downward pitch glide (~58ms).
    Alternates across 3 stereo-offset voices so rapid backspace feels organic.
    """
    p = max(0.0, min(1.0, bs_pitch / 100.0))
    pitch_mul = 0.70 + p * 0.70
    lpf_mul = 0.75 + p * 0.65
    gain = (0.06 + (max(0.0, min(100.0, bs_level)) / 100.0) * 0.44) * extra_gain

    voices = [
        (420.0, 295.0, 0.28, 0.08, 0.0130, +0.36),  # Warm mid-pop (right)
        (260.0, 206.0, 0.14, 0.24, 0.0150, -0.15),  # Deep sub-pop (left)
        (330.0, 250.0, 0.20, 0.14, 0.0135, -0.25),  # Soft bridge-pop (left-mid)
    ]
    f0b, f1b, sub_r, h2, tau, pan = voices[voice_idx % len(voices)]
    hold_drop = max(0.92, 1.0 - (voice_idx % 8) * 0.008)
    jitter = rng.uniform(0.975, 1.025)
    f0 = f0b * pitch_mul * hold_drop * jitter
    f1 = f1b * pitch_mul * hold_drop * jitter

    dur_s = 0.058
    n = int(dur_s * SR)
    sig = [0.0] * n
    ph = rng.uniform(-0.15, 0.15)
    ph_sub = rng.uniform(-0.15, 0.15)
    atk_s = 0.0075

    for i in range(n):
        t = i / SR
        if t < atk_s:
            env = 0.5 * (1.0 - math.cos(math.pi * t / atk_s))
        else:
            env = math.exp(-(t - atk_s) / tau)
        f_inst = f1 + (f0 - f1) * math.exp(-t / 0.011)
        ph += 2.0 * math.pi * f_inst / SR
        ph_sub += 2.0 * math.pi * (f_inst * 0.68) / SR
        sig[i] = (
            math.sin(ph)
            + sub_r * math.sin(ph_sub) * math.exp(-t / (tau * 1.1))
            + h2 * math.sin(2.0 * ph + 0.25) * math.exp(-t / (tau * 0.65))
        ) * env

    sig = Biquad.highpass(105.0, q=0.707).process(sig)
    sig = Biquad.lowpass(620.0 * lpf_mul, q=0.70).process(sig)
    sig = Biquad.lowpass(780.0 * lpf_mul, q=0.707).process(sig)

    pk = max(max(abs(x) for x in sig), 1e-6)
    norm = 0.60 / pk

    gL, gR = _pan_gains(pan + rng.uniform(-0.04, 0.04))
    L = [x * norm * gL * gain for x in sig]
    R = [x * norm * gR * gain for x in sig]
    return L, R


# ---------------------------------------------------------------------------
# Character + Speed (dt) Mapping & Timeline Renderer
# ---------------------------------------------------------------------------
KEY_PAN_MAP = {
    "q": -0.10, "a": -0.10, "z": -0.09, "w": -0.08, "s": -0.08, "x": -0.07,
    "e": -0.06, "d": -0.06, "c": -0.05, "r": -0.03, "f": -0.03, "v": -0.02,
    "t": -0.01, "g": -0.01, "b":  0.00, "y":  0.02, "h":  0.02, "n":  0.03,
    "u":  0.05, "j":  0.05, "m":  0.06, "i":  0.07, "k":  0.07, "o":  0.09,
    "l":  0.09, "p":  0.10,
}

PUNCT_CHARS = set(",.!?;:'\"()[]{}-_@#$%^&*+=/\\|<>~`")


def infer_event_type(ev: Dict) -> str:
    etype = ev.get("type") or ev.get("action")
    if etype:
        return str(etype).lower()
    ch = ev.get("char", "")
    if ch == " ":
        return "space"
    if ch in ("\n", "\r"):
        return "enter"
    if ch in PUNCT_CHARS:
        return "punct"
    return "type"


def render_timeline(
    events: List[Dict],
    total_duration: Optional[float] = None,
    seed: int = 42,
    type_crisp: float = DEFAULT_PROFILE["type_crisp"],
    type_hardness: float = DEFAULT_PROFILE["type_hardness"],
    bs_pitch: float = DEFAULT_PROFILE["bs_pitch"],
    bs_level: float = DEFAULT_PROFILE["bs_level"],
) -> Tuple[List[float], List[float]]:
    """Render typing/backspace event list into 48kHz stereo float buffers."""
    rng = random.Random(seed)
    events = sorted(events, key=lambda e: float(e["t"]))
    if not events:
        n = int((total_duration or 1.0) * SR)
        return [0.0] * n, [0.0] * n

    end_t = max(float(events[-1]["t"]) + 0.35, total_duration or 0.0)
    total_n = int(math.ceil(end_t * SR))
    mixL = [0.0] * total_n
    mixR = [0.0] * total_n

    prev_t: Optional[float] = None
    speed_ema = 0.0
    bs_counter = 0

    for ev in events:
        t = float(ev["t"])
        etype = infer_event_type(ev)
        ch = str(ev.get("char", ""))
        extra_gain = float(ev.get("gain", 1.0))

        if prev_t is not None:
            dt = max(0.015, t - prev_t)
            if dt > 0.45:
                speed_ema *= 0.2
            else:
                inst_speed = max(0.0, min(1.0, (0.22 - dt) / (0.22 - 0.045)))
                speed_ema = 0.55 * speed_ema + 0.45 * inst_speed
        prev_t = t

        char_pan = KEY_PAN_MAP.get(ch.lower(), 0.0) * 0.6 + 0.05
        char_pitch = 1.0 + (((ord(ch[0]) % 7) - 3) * 0.004) if ch else 1.0

        if etype == "backspace":
            vL, vR = synth_backspace_pop(
                rng=rng,
                voice_idx=bs_counter,
                extra_gain=extra_gain,
                bs_pitch=bs_pitch,
                bs_level=bs_level,
            )
            bs_counter += 1
        else:
            vL, vR = synth_type_click(
                rng=rng,
                kind=etype,
                speed_ema=speed_ema,
                char_pitch=char_pitch if etype == "type" else 1.0,
                pan=0.04 if etype in ("space", "enter") else char_pan,
                extra_gain=extra_gain,
                type_crisp=type_crisp,
                type_hardness=type_hardness,
            )
            bs_counter = 0

        pos = int(round(t * SR))
        for i in range(len(vL)):
            idx = pos + i
            if 0 <= idx < total_n:
                mixL[idx] += vL[i]
                mixR[idx] += vR[i]

    # Subtle studio micro-room air (dark early reflections at -27dB)
    tap1 = int(0.0095 * SR)
    tap2 = int(0.0175 * SR)
    refL = Biquad.lowpass(850.0).process(mixR)
    refR = Biquad.lowpass(850.0).process(mixL)
    for i in range(total_n):
        if i >= tap1:
            mixL[i] += refL[i - tap1] * 0.040
            mixR[i] += refR[i - tap1] * 0.040
        if i >= tap2:
            mixL[i] += refR[i - tap2] * 0.022
            mixR[i] += refL[i - tap2] * 0.022

    # Clean master normalization + soft limiter to -4.7 dBFS
    peak = max(max(abs(x) for x in mixL), max(abs(x) for x in mixR), 1e-9)
    scale = 0.58 / peak
    outL = [math.tanh(x * scale * 1.05) / 1.05 for x in mixL]
    outR = [math.tanh(x * scale * 1.05) / 1.05 for x in mixR]
    return outL, outR


# ---------------------------------------------------------------------------
# Text Script -> Humanized Timeline Generator
# ---------------------------------------------------------------------------
def script_to_timeline(script: str, wpm: float = 90.0, seed: int = 42) -> List[Dict]:
    """
    Parse text with inline control tags into a natural humanized typing timeline:
      [pause:600]  -> pause 600ms
      [bs:12]      -> backspace 12 characters
      [enter]      -> press Enter
    """
    rng = random.Random(seed)
    base_dt = 60.0 / (wpm * 5.0)
    events: List[Dict] = []
    t = 0.25
    i = 0
    while i < len(script):
        if script[i] == "[":
            end = script.find("]", i)
            if end != -1:
                tag = script[i + 1 : end].strip()
                if tag.startswith("pause:"):
                    t += float(tag.split(":", 1)[1]) / 1000.0
                elif tag.startswith("bs:"):
                    count = int(tag.split(":", 1)[1])
                    for k in range(count):
                        events.append({"t": round(t, 4), "type": "backspace", "char": ""})
                        t += 0.12 if k == 0 else rng.uniform(0.044, 0.056)
                elif tag == "enter":
                    events.append({"t": round(t, 4), "type": "enter", "char": "\n"})
                    t += base_dt * rng.uniform(1.6, 2.2)
                i = end + 1
                continue

        ch = script[i]
        if ch == " ":
            etype = "space"
            step = base_dt * rng.uniform(0.85, 1.35)
        elif ch in PUNCT_CHARS:
            etype = "punct"
            step = base_dt * rng.uniform(1.15, 1.65)
        else:
            etype = "type"
            step = base_dt * rng.uniform(0.55, 1.15)

        events.append({"t": round(t, 4), "type": etype, "char": ch})
        t += step
        i += 1
    return events


def build_reference_demo_timeline() -> List[Dict]:
    return [
        {"t": 0.355, "type": "type",      "char": "W"},
        {"t": 0.505, "type": "type",      "char": "h"},
        {"t": 0.593, "type": "type",      "char": "a"},
        {"t": 0.697, "type": "type",      "char": "t"},
        {"t": 0.786, "type": "space",     "char": " "},
        {"t": 0.847, "type": "type",      "char": "c"},
        {"t": 0.964, "type": "type",      "char": "a"},
        {"t": 1.160, "type": "type",      "char": "n"},
        {"t": 1.234, "type": "type",      "char": "I"},
        {"t": 1.303, "type": "type",      "char": "h"},
        {"t": 1.427, "type": "type",      "char": "e"},
        {"t": 1.501, "type": "type",      "char": "l"},
        {"t": 1.625, "type": "space",     "char": " "},
        {"t": 1.699, "type": "type",      "char": "y"},
        {"t": 1.773, "type": "type",      "char": "o"},
        {"t": 1.919, "type": "type",      "char": "u"},
        {"t": 2.049, "type": "backspace", "char": ""},
        {"t": 2.173, "type": "type",      "char": "w"},
        {"t": 2.241, "type": "backspace", "char": ""},
        {"t": 2.317, "type": "type",      "char": "t"},
        {"t": 2.392, "type": "type",      "char": "o"},
        {"t": 2.467, "type": "type",      "char": "d"},
        {"t": 2.601, "type": "type",      "char": "?"},
        {"t": 4.296, "type": "backspace", "char": ""},
        {"t": 4.389, "type": "backspace", "char": ""},
        {"t": 4.485, "type": "backspace", "char": ""},
        {"t": 4.536, "type": "backspace", "char": ""},
        {"t": 4.640, "type": "backspace", "char": ""},
        {"t": 4.744, "type": "backspace", "char": ""},
        {"t": 4.845, "type": "backspace", "char": ""},
        {"t": 4.945, "type": "backspace", "char": ""},
        {"t": 5.050, "type": "backspace", "char": ""},
        {"t": 5.198, "type": "backspace", "char": ""},
        {"t": 5.245, "type": "backspace", "char": ""},
        {"t": 5.327, "type": "backspace", "char": ""},
        {"t": 5.408, "type": "backspace", "char": ""},
        {"t": 5.486, "type": "backspace", "char": ""},
        {"t": 5.541, "type": "backspace", "char": ""},
        {"t": 5.589, "type": "backspace", "char": ""},
        {"t": 5.640, "type": "backspace", "char": ""},
        {"t": 5.685, "type": "backspace", "char": ""},
        {"t": 5.733, "type": "backspace", "char": ""},
        {"t": 6.496, "type": "type",      "char": "T"},
        {"t": 6.525, "type": "punct",     "char": "shift"},
        {"t": 6.627, "type": "type",      "char": "h"},
        {"t": 6.763, "type": "space",     "char": " "},
        {"t": 6.893, "type": "type",      "char": "i"},
        {"t": 6.942, "type": "space",     "char": " "},
        {"t": 7.016, "type": "type",      "char": "w"},
        {"t": 7.091, "type": "type",      "char": "o"},
        {"t": 7.163, "type": "type",      "char": "r"},
        {"t": 7.233, "type": "type",      "char": "k"},
        {"t": 7.308, "type": "type",      "char": "i"},
        {"t": 7.421, "type": "punct",     "char": "!"},
        {"t": 7.464, "type": "type",      "char": "g"},
        {"t": 9.188, "type": "backspace", "char": ""},
        {"t": 9.240, "type": "backspace", "char": ""},
        {"t": 9.284, "type": "backspace", "char": ""},
        {"t": 9.333, "type": "backspace", "char": ""},
        {"t": 9.428, "type": "backspace", "char": ""},
        {"t": 9.524, "type": "backspace", "char": ""},
        {"t": 9.630, "type": "backspace", "char": ""},
        {"t": 9.740, "type": "backspace", "char": ""},
        {"t": 9.834, "type": "backspace", "char": ""},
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
    ap = argparse.ArgumentParser(description="Pure-Python Procedural Typing SFX Synthesizer")
    ap.add_argument("--timeline", type=str, help="Path to JSON timeline file")
    ap.add_argument("--script", type=str, help="Text script with optional [pause:ms], [bs:n], [enter]")
    ap.add_argument("--demo-ref", action="store_true", help="Render the 10.13s typing demo")
    ap.add_argument("--wpm", type=float, default=90.0, help="Typing speed for --script mode")
    ap.add_argument("--type-crisp", type=float, default=DEFAULT_PROFILE["type_crisp"], help="Typing muffled..crisp (0..100)")
    ap.add_argument("--type-hardness", type=float, default=DEFAULT_PROFILE["type_hardness"], help="Typing soft..hard (0..100)")
    ap.add_argument("--bs-pitch", type=float, default=DEFAULT_PROFILE["bs_pitch"], help="Backspace deep..light (0..100)")
    ap.add_argument("--bs-level", type=float, default=DEFAULT_PROFILE["bs_level"], help="Backspace level (0..100)")
    ap.add_argument("--seed", type=int, default=42, help="Random seed for reproducible humanization")
    ap.add_argument("--duration", type=float, default=None, help="Minimum output duration in seconds")
    ap.add_argument("--out", type=str, required=True, help="Output WAV file path")
    ap.add_argument("--export-timeline", type=str, default=None, help="Optionally export JSON timeline")
    args = ap.parse_args()

    if args.demo_ref:
        events = build_reference_demo_timeline()
        duration = args.duration or 10.133
    elif args.timeline:
        events = json.loads(Path(args.timeline).read_text(encoding="utf-8"))
        duration = args.duration
    elif args.script:
        events = script_to_timeline(args.script, wpm=args.wpm, seed=args.seed)
        duration = args.duration
    else:
        raise SystemExit("Please specify one of --demo-ref, --timeline, or --script.")

    if args.export_timeline:
        Path(args.export_timeline).write_text(
            json.dumps(events, ensure_ascii=False, indent=2), encoding="utf-8"
        )

    L, R = render_timeline(
        events,
        total_duration=duration,
        seed=args.seed,
        type_crisp=args.type_crisp,
        type_hardness=args.type_hardness,
        bs_pitch=args.bs_pitch,
        bs_level=args.bs_level,
    )
    out_path = Path(args.out)
    write_wav_stereo_16(out_path, L, R, sr=SR)
    print(f"Rendered {len(events)} events -> {out_path} ({len(L)/SR:.2f}s, {SR}Hz stereo)")


if __name__ == "__main__":
    main()
