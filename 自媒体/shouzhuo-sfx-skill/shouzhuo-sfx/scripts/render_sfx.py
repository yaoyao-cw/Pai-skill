#!/usr/bin/env python3
"""Turn a fixed-timeline code animation's actions into a stereo SFX track and cue sheet."""

import argparse
from array import array
import json
import math
from pathlib import Path
import random
import re
import shutil
import subprocess
import sys
import wave

from synth import mouse_click_sfx_synth as click
from synth import select_sfx_synth as select
from synth import typing_sfx_synth as typing
from synth import whoosh_sfx_synth as whoosh

SAMPLE_RATE = 48_000
LIMITER_THRESH = 10 ** (-3.0 / 20)
LIMITER_CEILING = 10 ** (-1.5 / 20)

CLICK_ACTIONS = {
    "click": "click", "press": "down", "release": "up",
    "double_click": "double", "soft_click": "soft",
}
KEY_ACTIONS = {"typing", "key", "backspace", "enter"}
SELECT_ACTIONS = {
    "select": "select", "expand": "select", "drag_select": "drag_select",
    "hover": "hover", "toggle_on": "toggle_on", "toggle_off": "toggle_off",
}
DEPRECATED_ACTION_ALIASES = {"expand": "select"}
SELECT_RATIO_WARN_MIN_CUES = 5
SELECT_RATIO_WARN_THRESHOLD = 0.35
SELECT_CONSECUTIVE_WARN_THRESHOLD = 3
WHOOSH_ACTIONS = {"swipe", "whoosh", "match_cut", "reverse_in"}
WHOOSH_VARIANTS = {"short", "mid", "long", "reverse_in"}
WHOOSH_DEFAULT_DUR_SEC = {
    "short": 0.66, "mid": 0.74, "long": 2.10, "reverse_in": 0.62,
}
ACTIONS = CLICK_ACTIONS.keys() | KEY_ACTIONS | SELECT_ACTIONS.keys() | WHOOSH_ACTIONS
EASINGS = {
    "ease", "ease-in", "ease-out", "ease-in-out",
    "expo-out", "expo-in-out", "quart-in-out", "cubic-in-out", "sine-in-out",
    "linear", "spring",
}
CSS_NUMBER = r"[-+]?(?:\d+(?:\.\d*)?|\.\d+)"
CUBIC_BEZIER = re.compile(r"cubic-bezier\(\s*" + r"\s*,\s*".join([f"({CSS_NUMBER})"] * 4) + r"\s*\)")
ENGINE_PROFILES = {
    "click": click.DEFAULT_PROFILE,
    "type": typing.DEFAULT_PROFILE,
    "select": select.DEFAULT_PROFILE,
    "whoosh": whoosh.DEFAULT_PROFILE,
}


def number(value, name, minimum=None, maximum=None):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ValueError(f"{name} must be a finite number")
    if minimum is not None and value < minimum:
        raise ValueError(f"{name} must be at least {minimum}")
    if maximum is not None and value > maximum:
        raise ValueError(f"{name} must be at most {maximum}")
    return float(value)


def merge_profile(engine, global_profiles, event_profile):
    base = dict(ENGINE_PROFILES[engine])
    for scope_name, overrides in (("profile." + engine, global_profiles.get(engine)), ("profile", event_profile)):
        if overrides is None:
            continue
        if not isinstance(overrides, dict):
            raise ValueError(f"{scope_name} must be an object")
        for key, value in overrides.items():
            if key not in base:
                valid = ", ".join(sorted(base))
                raise ValueError(f"unknown {scope_name} key {key!r}; valid keys: {valid}")
            base[key] = number(value, f"{scope_name}.{key}", 0, 100)
    return base


def motion_options(event, motion_sec, pan_extent):
    result = {}
    if motion_sec is not None:
        result["duration_ms"] = motion_sec * 1_000
    if "easing" in event:
        raw_easing = event["easing"]
        if not isinstance(raw_easing, str):
            raise ValueError("invalid easing")
        easing = raw_easing.strip().lower()
        bezier = CUBIC_BEZIER.fullmatch(easing)
        if easing not in EASINGS and not (bezier and all(0 <= float(bezier[group]) <= 1 for group in (1, 3))):
            raise ValueError(f"invalid easing {raw_easing!r}")
        result["easing"] = easing
    if "peak_ratio" in event:
        result["peak_ratio"] = number(event["peak_ratio"], "peak_ratio", 0.08, 0.92)
    if "velocity_curve" in event:
        curve = event["velocity_curve"]
        if not isinstance(curve, list) or len(curve) < 2:
            raise ValueError("velocity_curve requires at least two normalized speed samples")
        result["velocity_curve"] = [number(point, "velocity sample", 0, 1) for point in curve]
    if "direction" in event:
        direction = event["direction"]
        if direction not in ("ltr", "rtl"):
            raise ValueError("direction must be ltr or rtl")
        pan = pan_extent if direction == "ltr" else -pan_extent
        result.update(pan_from=-pan, pan_to=pan)
    for key in ("pan_from", "pan_to"):
        if key in event:
            result[key] = number(event[key], key, -1, 1)
    return result


def _add_micro_room(mix_l, mix_r, lp_fc, tap1_s, g1, tap2_s, g2, biquad_cls):
    total_n = len(mix_l)
    tap1 = int(tap1_s * SAMPLE_RATE)
    tap2 = int(tap2_s * SAMPLE_RATE)
    ref_l = biquad_cls.lowpass(lp_fc).process(mix_r)
    ref_r = biquad_cls.lowpass(lp_fc).process(mix_l)
    for i in range(total_n):
        if i >= tap1:
            mix_l[i] += ref_l[i - tap1] * g1
            mix_r[i] += ref_r[i - tap1] * g1
        if i >= tap2:
            mix_l[i] += ref_r[i - tap2] * g2
            mix_r[i] += ref_l[i - tap2] * g2


def render_mouse_voice(variant, profile, seed, pan=0.03, hold_ms=None):
    """Synthesize a mouse action while preserving true relative loudness (soft stays soft)."""
    rng = click.PRNG(seed)
    ds = max(0.0, min(1.0, profile["dbl_speed"] / 100.0))
    da = max(0.0, min(1.0, profile["dbl_accent"] / 100.0))

    placements = []
    if variant == "down":
        placements.append((0.0, *click.synth_mouse_down(rng, profile, pan=pan)))
    elif variant == "up":
        placements.append((0.0, *click.synth_mouse_up(rng, profile, pan=pan)))
    elif variant == "soft":
        placements.append((0.0, *click.synth_mouse_soft(rng, profile, pan=pan)))
    elif variant == "double":
        gap_s = (0.092 + ds * 0.072) * rng.uniform(0.97, 1.03)
        up1_s = gap_s * 0.52
        placements.append((
            0.0,
            *click.synth_mouse_down(rng, profile, pan=pan, extra_gain=0.93 - da * 0.08, pitch_bias=0.990),
        ))
        placements.append((up1_s, *click.synth_mouse_up(rng, profile, pan=pan, extra_gain=0.54)))
        placements.append((
            gap_s,
            *click.synth_mouse_down(
                rng, profile, pan=pan + 0.01, extra_gain=0.98 + da * 0.12,
                pitch_bias=1.00 + da * 0.025, crisp_delta=da * 0.035,
            ),
        ))
        placements.append((gap_s + 0.086, *click.synth_mouse_up(rng, profile, pan=pan, extra_gain=0.94)))
    else:  # "click"
        hold = (118.0 if hold_ms is None else hold_ms) / 1000.0
        hold_s = hold * rng.uniform(0.96, 1.04)
        placements.append((0.0, *click.synth_mouse_down(rng, profile, pan=pan)))
        placements.append((hold_s, *click.synth_mouse_up(rng, profile, pan=pan)))

    end_s = max(t + len(v_l) / SAMPLE_RATE for t, v_l, _ in placements) + 0.045
    total_n = max(1, int(math.ceil(end_s * SAMPLE_RATE)))
    mix_l = [0.0] * total_n
    mix_r = [0.0] * total_n
    for t, v_l, v_r in placements:
        click._mix_into(mix_l, mix_r, v_l, v_r, t)

    _add_micro_room(mix_l, mix_r, 900.0, 0.0090, 0.032, 0.0165, 0.018, click.Biquad)
    # Compensate for the -3 dB center pan law while keeping soft clicks quieter.
    pan_comp = 1.41421356
    out_l = [math.tanh(x * pan_comp * 1.04) / 1.04 for x in mix_l]
    out_r = [math.tanh(x * pan_comp * 1.04) / 1.04 for x in mix_r]
    return out_l, out_r


def keyboard_timeline(event, action, at_sec, motion_sec, runtime):
    if action == "backspace":
        if "key_times_sec" in event:
            times = event["key_times_sec"]
            if not isinstance(times, list) or not times:
                raise ValueError("key_times_sec must be a non-empty list of timestamps")
            times = [number(t, "key time", at_sec, runtime) for t in times]
            if times != sorted(times):
                raise ValueError("key_times_sec must be chronological")
            return [{"t": t - at_sec, "char": "", "type": "backspace"} for t in times]
        if "count" in event:
            count = event["count"]
            if isinstance(count, bool) or not isinstance(count, int) or count < 1:
                raise ValueError("backspace count must be a positive integer")
            if count == 1:
                times = [at_sec]
            else:
                span = motion_sec if motion_sec is not None else (count - 1) * 0.085
                times = [at_sec + span * idx / (count - 1) for idx in range(count)]
                if times[-1] > runtime + 1e-9:
                    raise ValueError("backspace sequence ends outside the scene")
            return [{"t": t - at_sec, "char": "", "type": "backspace"} for t in times]
        return [{"t": 0.0, "char": "", "type": "backspace"}]

    if action != "typing":
        char = event.get("char", "")
        if not isinstance(char, str) or len(char) > 1:
            raise ValueError("char must be a single character")
        return [{"t": 0.0, "char": char, "type": None if action == "key" else action}]

    text = event.get("text")
    if not isinstance(text, str) or not text:
        raise ValueError("typing requires the displayed text")
    if "key_times_sec" in event:
        times = event["key_times_sec"]
        if not isinstance(times, list) or len(times) != len(text):
            raise ValueError("key_times_sec must have one timestamp per character")
        times = [number(t, "key time", at_sec, runtime) for t in times]
        if times != sorted(times):
            raise ValueError("key_times_sec must be chronological")
    elif len(text) == 1:
        times = [at_sec]
    else:
        if motion_sec is None:
            raise ValueError("typing requires duration_sec or explicit key_times_sec")
        times = [at_sec + motion_sec * idx / (len(text) - 1) for idx in range(len(text))]
        if times[-1] > runtime + 1e-9:
            raise ValueError("typing ends outside the scene")

    result = []
    for char, t in zip(text, times):
        if char == "\b":
            result.append({"t": t - at_sec, "char": "", "type": "backspace"})
        else:
            result.append({"t": t - at_sec, "char": char})
    return result


def render_keyboard_voices(keys, profile, seed, bs_counter_start=0):
    """Synthesize typing/backspace events while preserving true relative loudness & backspace voice rotation."""
    rng = random.Random(seed)
    keys = sorted(keys, key=lambda e: float(e["t"]))
    end_t = float(keys[-1]["t"]) + 0.095
    total_n = max(1, int(math.ceil(end_t * SAMPLE_RATE)))
    mix_l = [0.0] * total_n
    mix_r = [0.0] * total_n

    prev_t = None
    speed_ema = 0.0
    bs_counter = bs_counter_start

    for ev in keys:
        t = float(ev["t"])
        etype = typing.infer_event_type(ev)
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

        char_pan = typing.KEY_PAN_MAP.get(ch.lower(), 0.0) * 0.6 + 0.05
        char_pitch = 1.0 + (((ord(ch[0]) % 7) - 3) * 0.004) if ch else 1.0

        if etype == "backspace":
            v_l, v_r = typing.synth_backspace_pop(
                rng=rng,
                voice_idx=bs_counter,
                extra_gain=extra_gain,
                bs_pitch=profile["bs_pitch"],
                bs_level=profile["bs_level"],
            )
            bs_counter += 1
        else:
            v_l, v_r = typing.synth_type_click(
                rng=rng,
                kind=etype,
                speed_ema=speed_ema,
                char_pitch=char_pitch if etype == "type" else 1.0,
                pan=0.04 if etype in ("space", "enter") else char_pan,
                extra_gain=extra_gain,
                type_crisp=profile["type_crisp"],
                type_hardness=profile["type_hardness"],
            )
            bs_counter = 0

        pos = int(round(t * SAMPLE_RATE))
        for i in range(len(v_l)):
            idx = pos + i
            if 0 <= idx < total_n:
                mix_l[idx] += v_l[i]
                mix_r[idx] += v_r[i]

    _add_micro_room(mix_l, mix_r, 850.0, 0.0095, 0.040, 0.0175, 0.022, typing.Biquad)
    # Compensate for the -3 dB center pan law while keeping backspace quieter.
    pan_comp = 1.41421356
    out_l = [math.tanh(x * pan_comp * 1.05) / 1.05 for x in mix_l]
    out_r = [math.tanh(x * pan_comp * 1.05) / 1.05 for x in mix_r]
    return out_l, out_r, bs_counter


def render_action(event, runtime, seed, global_profiles, bs_state):
    if not isinstance(event, dict):
        raise ValueError("each action must be an object")
    action = event.get("action")
    if not isinstance(action, str) or action not in ACTIONS:
        raise ValueError(f"unknown action {action!r}; see references/actions.md")

    has_at = "at_sec" in event and event["at_sec"] is not None
    has_peak = "peak_at_sec" in event and event["peak_at_sec"] is not None
    if has_at:
        at_sec = number(event["at_sec"], "at_sec", 0, runtime)
    elif has_peak and (action in WHOOSH_ACTIONS or action in SELECT_ACTIONS):
        at_sec = number(event["peak_at_sec"], "peak_at_sec", 0, runtime)
    else:
        raise ValueError("at_sec is required")

    if at_sec == runtime and action != "match_cut" and not has_peak:
        raise ValueError("at_sec must fall before the end of the scene")

    motion_sec = number(event["duration_sec"], "duration_sec", 0.001) if "duration_sec" in event else None
    event_profile = event.get("profile")
    start = at_sec
    cue = {"action": action, "at_sec": at_sec}
    if "label" in event:
        cue["label"] = event["label"]

    if action in CLICK_ACTIONS:
        variant = CLICK_ACTIONS[action]
        prof = merge_profile("click", global_profiles, event_profile)
        pan = number(event["pan"], "pan", -1, 1) if "pan" in event else 0.03
        hold_ms = motion_sec * 1_000 if (variant == "click" and motion_sec is not None) else None
        left, right = render_mouse_voice(variant, prof, seed=seed, pan=pan, hold_ms=hold_ms)
        default_gain = -5.0
        cue.update(engine="click", variant=variant)

    elif action in KEY_ACTIONS:
        prof = merge_profile("type", global_profiles, event_profile)
        keys = keyboard_timeline(event, action, at_sec, motion_sec, runtime)
        bs_start = 0
        if action == "backspace" and bs_state["last_t"] is not None and 0.0 <= (at_sec - bs_state["last_t"]) <= 0.65:
            bs_start = bs_state["counter"]
        left, right, bs_end = render_keyboard_voices(keys, prof, seed=seed, bs_counter_start=bs_start)
        if action == "backspace":
            bs_state["counter"] = bs_end
            bs_state["last_t"] = at_sec + keys[-1]["t"]
        else:
            bs_state["counter"] = 0
            bs_state["last_t"] = None
        default_gain = -8.0
        cue.update(engine="type", variant=action, key_times_sec=[round(at_sec + key["t"], 6) for key in keys])

    elif action in SELECT_ACTIONS:
        variant = SELECT_ACTIONS[action]
        prof = merge_profile("select", global_profiles, event_profile)
        options = motion_options(event, motion_sec, 0.45)
        peak_sec = number(event["peak_at_sec"], "peak_at_sec", 0, runtime) if has_peak else None
        reshaped = False
        if variant == "drag_select" and has_at and peak_sec is not None and "velocity_curve" not in options and "peak_ratio" not in options:
            est_dur = max(0.18, min(5.0, motion_sec if motion_sec is not None else 0.68))
            ratio = (peak_sec - at_sec) / est_dur
            if 0.08 <= ratio <= 0.92:
                options["peak_ratio"] = ratio
                reshaped = True
        left, right, peak_offset = select.synth_select(select.PRNG(seed), prof, kind=variant, **options)
        if peak_sec is not None and not reshaped:
            start = peak_sec - peak_offset
        cue["model_peak_sec"] = round(start + peak_offset, 6)
        default_gain = -9.0 if action == "hover" else -7.0
        cue.update(engine="select", variant=variant)

    else:  # WHOOSH_ACTIONS
        prof = merge_profile("whoosh", global_profiles, event_profile)
        default_variant = "mid"
        if action == "reverse_in":
            default_variant = "reverse_in"
        elif action == "swipe" or (motion_sec is not None and motion_sec < 0.45):
            default_variant = "short"
        elif motion_sec is not None and motion_sec >= 1.2:
            default_variant = "long"
        variant = event.get("variant", default_variant)
        if not isinstance(variant, str) or variant not in WHOOSH_VARIANTS:
            raise ValueError("variant must be short, mid, long or reverse_in")
        options = motion_options(event, motion_sec, 0.55)
        peak_sec = (
            number(event["peak_at_sec"], "peak_at_sec", 0, runtime)
            if has_peak
            else (at_sec if action == "match_cut" else None)
        )
        reshaped = False
        if (
            action != "match_cut"
            and has_at
            and peak_sec is not None
            and "velocity_curve" not in options
            and "peak_ratio" not in options
        ):
            est_dur = max(0.10, min(6.0, motion_sec if motion_sec is not None else WHOOSH_DEFAULT_DUR_SEC[variant]))
            ratio = (peak_sec - at_sec) / est_dur
            if 0.08 <= ratio <= 0.92:
                options["peak_ratio"] = ratio
                reshaped = True
        left, right, peak_offset = whoosh.synth_whoosh(whoosh.PRNG(seed), prof, kind=variant, **options)
        if peak_sec is not None and not reshaped:
            start = peak_sec - peak_offset
        cue["model_peak_sec"] = round(start + peak_offset, 6)
        default_gain = -6.0
        cue.update(engine="whoosh", variant=variant)

    gain_db = number(event.get("gain_db", default_gain), "gain_db", -60, 18)
    cue.update(status="rendered", start_sec=round(start, 6), duration_sec=round(len(left) / SAMPLE_RATE, 6), gain_db=gain_db)
    return cue, (left, right, round(start * SAMPLE_RATE), 10 ** (gain_db / 20))


def mix_voice(mix, left, right, start, gain):
    signal_start = max(0, -start)
    signal_end = min(len(left), len(mix) // 2 - start)
    if signal_end <= signal_start:
        return
    fade = min(240, (signal_end - signal_start) // 2)
    for index in range(signal_start, signal_end):
        level = gain
        if fade and signal_start > 0 and index < signal_start + fade:
            level *= (index - signal_start) / fade
        if fade and signal_end < len(left) and index >= signal_end - fade:
            level *= (signal_end - 1 - index) / fade
        destination = 2 * (index + start)
        mix[destination] += left[index] * level
        mix[destination + 1] += right[index] * level


def apply_master_limiter(mix):
    """Transparent below -3.0 dBFS; gentle soft-knee limiting to -1.5 dBFS ceiling."""
    raw_peak = max((abs(x) for x in mix), default=0.0)
    raw_peak_db = round(20.0 * math.log10(raw_peak), 3) if raw_peak > 1e-9 else -120.0
    if raw_peak <= LIMITER_THRESH:
        return 1.0, 0.0, raw_peak_db

    pre_scale = 1.8 / raw_peak if raw_peak > 1.8 else 1.0
    knee = LIMITER_CEILING - LIMITER_THRESH
    for i in range(len(mix)):
        x = mix[i] * pre_scale
        ax = abs(x)
        if ax > LIMITER_THRESH:
            limited = LIMITER_THRESH + knee * math.tanh((ax - LIMITER_THRESH) / knee)
            mix[i] = limited if x >= 0.0 else -limited
        else:
            mix[i] = x

    mix_gain_db = round(20.0 * math.log10(pre_scale), 3)
    return 1.0, mix_gain_db, raw_peak_db


def analyze_mix_balance(cues):
    """Compute per-engine distribution and soft warnings to guard against select overuse."""
    counts = {"click": 0, "type": 0, "select": 0, "whoosh": 0}
    deprecated_hits = {}
    current_select_run = 0
    max_select_run = 0

    for cue in cues:
        engine = cue.get("engine")
        if engine in counts:
            counts[engine] += 1
        action = cue.get("action")
        if action in DEPRECATED_ACTION_ALIASES:
            deprecated_hits[action] = deprecated_hits.get(action, 0) + 1

        if engine == "select" and cue.get("variant") != "hover":
            current_select_run += 1
            if current_select_run > max_select_run:
                max_select_run = current_select_run
        else:
            current_select_run = 0

    total = len(cues)
    ratios = {
        eng: round(cnt / total, 4) if total else 0.0
        for eng, cnt in counts.items()
    }

    warnings = []
    for old_name, hit_count in sorted(deprecated_hits.items()):
        replacement = DEPRECATED_ACTION_ALIASES[old_name]
        warnings.append(
            f"检测到已降级旧别名 '{old_name}'（{hit_count} 次，底层映射到高频 select 引擎）；"
            f"请将常规卡片弹出/落位改用 'click' / 'soft_click'，仅在关键确认/定格帧改用 '{replacement}'。"
        )

    if total >= SELECT_RATIO_WARN_MIN_CUES and ratios["select"] > SELECT_RATIO_WARN_THRESHOLD:
        pct = round(ratios["select"] * 100)
        warnings.append(
            f"select 引擎占比偏高（{counts['select']}/{total}，{pct}% > {round(SELECT_RATIO_WARN_THRESHOLD * 100)}%）。"
            "select 为偏高频中和点缀音色，堆砌过多易显尖锐且缺乏低频实体骨架；"
            "若非纯 UI 选中/开关演示，请将常规弹出与落位改回 'click' / 'soft_click'，仅在关键转折或定格帧保留 select 提亮中和。"
        )

    if max_select_run >= SELECT_CONSECUTIVE_WARN_THRESHOLD:
        warnings.append(
            f"检测到连续 {max_select_run} 个 select 引擎主动作；"
            "建议穿插 'click' / 'soft_click' 或 'whoosh' 建立低中频骨架，避免高频颗粒连续堆叠。"
        )

    summary = {
        "total_cues": total,
        "counts": counts,
        "ratios": ratios,
        "max_consecutive_select_primary": max_select_run,
    }
    return summary, warnings


def render_score(timeline):
    if not isinstance(timeline, dict) or not isinstance(timeline.get("actions"), list):
        raise ValueError("timeline must contain duration_sec and an actions list")
    runtime = number(timeline.get("duration_sec"), "duration_sec", 1 / SAMPLE_RATE)
    seed = timeline.get("seed", 42)
    if isinstance(seed, bool) or not isinstance(seed, int):
        raise ValueError("seed must be an integer")
    global_profiles = timeline.get("profile") or {}
    if not isinstance(global_profiles, dict):
        raise ValueError("profile must be an object keyed by engine name (click, type, select, whoosh)")
    unknown_engines = set(global_profiles) - set(ENGINE_PROFILES)
    if unknown_engines:
        raise ValueError(f"unknown profile engine(s): {', '.join(sorted(unknown_engines))}")

    mix = array("f", [0.0]) * (2 * round(runtime * SAMPLE_RATE))
    cues = []

    indexed_events = list(enumerate(timeline["actions"]))
    indexed_events.sort(key=lambda pair: (
        pair[1].get("at_sec", pair[1].get("peak_at_sec", 0))
        if isinstance(pair[1], dict) and isinstance(pair[1].get("at_sec", pair[1].get("peak_at_sec", 0)), (int, float))
        else 0,
        pair[0],
    ))

    bs_state = {"counter": 0, "last_t": None}
    for orig_index, event in indexed_events:
        try:
            cue, voice = render_action(
                event, runtime, (seed + orig_index * 2654435761) & 0xFFFFFFFF,
                global_profiles, bs_state,
            )
        except ValueError as error:
            raise ValueError(f"actions[{orig_index}]: {error}") from error
        cues.append(cue)
        if voice is not None:
            mix_voice(mix, *voice)

    cues.sort(key=lambda cue: cue["at_sec"])
    scale, mix_gain_db, raw_peak_db = apply_master_limiter(mix)
    engine_summary, warnings = analyze_mix_balance(cues)
    return mix, scale, {
        "duration_sec": len(mix) / (2 * SAMPLE_RATE),
        "sample_rate": SAMPLE_RATE,
        "peak_dbfs_before_limiter": raw_peak_db,
        "mix_gain_db": mix_gain_db,
        "engine_summary": engine_summary,
        "warnings": warnings,
        "cues": cues,
    }


def write_wav(path, mix, scale):
    path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(path), "wb") as wav:
        wav.setnchannels(2)
        wav.setsampwidth(2)
        wav.setframerate(SAMPLE_RATE)
        for start in range(0, len(mix), 32768):
            pcm = array("h", (max(-32767, min(32767, round(value * scale * 32767))) for value in mix[start:start + 32768]))
            if sys.byteorder != "little":
                pcm.byteswap()
            wav.writeframesraw(pcm.tobytes())


def mux_video(video, audio, output):
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        raise ValueError("install ffmpeg and ffprobe to write an MP4")
    info = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=index",
         "-of", "csv=p=0", str(video)],
        capture_output=True, text=True, check=True,
    )
    audio_options = ["-map", "1:a:0", "-af", "apad"]
    if info.stdout.strip():
        audio_options = [
            "-filter_complex",
            "[0:a:0]aformat=sample_rates=48000:channel_layouts=stereo,apad[base];"
            "[1:a:0]aformat=sample_rates=48000:channel_layouts=stereo[effects];"
            "[base][effects]amix=inputs=2:duration=first:normalize=0,"
            "alimiter=limit=0.95:level=false:latency=1[mix]",
            "-map", "[mix]",
        ]
    output.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        ["ffmpeg", "-hide_banner", "-loglevel", "error", "-nostdin", "-y",
         "-i", str(video), "-i", str(audio), "-map", "0:v:0", *audio_options,
         "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
         "-shortest", "-movflags", "+faststart", str(output)],
        check=True,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("timeline", type=Path, help="JSON visual action timeline")
    parser.add_argument("--out", type=Path, required=True, help="output stereo WAV")
    parser.add_argument("--cues", type=Path, help="cue sheet output (defaults to WAV name with .cues.json)")
    parser.add_argument("--video", type=Path, help="input video to add sound to")
    parser.add_argument("--out-video", type=Path, help="output MP4")
    args = parser.parse_args()
    cues_path = args.cues or args.out.with_suffix(".cues.json")
    if bool(args.video) != bool(args.out_video):
        parser.error("--video and --out-video must be supplied together")
    paths = [args.timeline, args.out, cues_path]
    if args.video:
        paths.extend([args.video, args.out_video])
    if len(set(path.resolve() for path in paths)) != len(paths):
        parser.error("input and output paths must be different")
    if args.out.suffix.lower() != ".wav" or (args.out_video and args.out_video.suffix.lower() != ".mp4"):
        parser.error("use a .wav audio output and an .mp4 video output")

    try:
        timeline = json.loads(args.timeline.read_text(encoding="utf-8"))
        mix, scale, score = render_score(timeline)
        write_wav(args.out, mix, scale)
        cues_path.parent.mkdir(parents=True, exist_ok=True)
        cues_path.write_text(json.dumps(score, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        if args.video:
            mux_video(args.video, args.out, args.out_video)
    except (OSError, ValueError, wave.Error, subprocess.CalledProcessError) as error:
        parser.exit(2, f"shouzhuo-sfx: {error}\n")

    rendered = sum(cue["status"] == "rendered" for cue in score["cues"])
    summary = score["engine_summary"]
    counts = summary["counts"]
    sel_pct = round(summary["ratios"]["select"] * 100)
    print(f"{rendered}/{len(score['cues'])} cues · {score['duration_sec']:.3f}s · {args.out}")
    print(
        f"Engines: click={counts['click']} type={counts['type']} "
        f"whoosh={counts['whoosh']} select={counts['select']} ({sel_pct}%)"
    )
    for warning in score["warnings"]:
        print(f"[warn] {warning}")
    print(f"Cue sheet: {cues_path}")
    if args.out_video:
        print(f"Video: {args.out_video}")


if __name__ == "__main__":
    main()
