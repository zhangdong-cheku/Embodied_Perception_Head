"""TTS Audio RMS Energy -> Jaw & Lip Servo Trajectory Mapper for Embodied_Perception_Head."""

from __future__ import annotations

import math
import struct
import wave
from pathlib import Path
from typing import Dict, List, Sequence


def compute_pcm16_rms_envelope(pcm16_samples: Sequence[int], window_size: int = 800) -> List[float]:
    """Compute normalized [0.0..1.0] RMS energy envelope over 16-bit signed mono PCM samples."""
    if window_size <= 0:
        raise ValueError("window_size must be positive")
    if not pcm16_samples:
        return []
    out: List[float] = []
    for start in range(0, len(pcm16_samples), window_size):
        chunk = pcm16_samples[start : start + window_size]
        mean_sq = sum(int(s) * int(s) for s in chunk) / len(chunk)
        rms = math.sqrt(mean_sq) / 32768.0
        # Soft speech gain boost (normal speech RMS ~0.05..0.35)
        norm = min(1.0, rms * 3.0)
        out.append(round(norm, 4))
    return out


def rms_to_mouth_channels(
    energy: float,
    jaw_closed_deg: int = 90,
    jaw_open_deg: int = 56,
    lip_closed_deg: int = 90,
    lip_open_deg: int = 122,
    noise_gate: float = 0.04,
) -> Dict[str, int]:
    """Map normalized speech energy [0..1] to synchronized jaw (`JS`) & lower-lip (`CH4`, `CH5`) angles."""
    e = 0.0 if energy < noise_gate else max(0.0, min(1.0, float(energy)))
    jaw = int(round(jaw_closed_deg + (jaw_open_deg - jaw_closed_deg) * e))
    lip_r = int(round(lip_closed_deg + (lip_open_deg - lip_closed_deg) * e))
    lip_l = 180 - lip_r
    return {"jaw_deg": jaw, "ch4_lower_lip_r": lip_r, "ch5_lower_lip_l": lip_l}


def wav_to_mouth_keyframes(wav_path: str | Path, fps: int = 20) -> List[Dict[str, int]]:
    """Read a 16-bit PCM WAV file and emit mouth servo keyframes at `fps` Hz."""
    with wave.open(str(wav_path), "rb") as wf:
        if wf.getsampwidth() != 2:
            raise ValueError("Only 16-bit PCM WAV files are supported")
        n_ch = wf.getnchannels()
        rate = wf.getframerate()
        raw = wf.readframes(wf.getnframes())
    total_samples = len(raw) // 2
    all_samples = struct.unpack(f"<{total_samples}h", raw)
    mono = all_samples[::n_ch] if n_ch > 1 else all_samples
    win = max(1, rate // max(1, fps))
    return [rms_to_mouth_channels(e) for e in compute_pcm16_rms_envelope(mono, win)]
