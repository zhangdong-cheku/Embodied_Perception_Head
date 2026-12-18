"""Headless-safe servo limit validator & expression script compiler for Embodied Perception Head."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Tuple

SERVO_COUNT = 16
SERVO_NAMES: Dict[int, str] = {
    0: "颈部/下颌0",
    1: "颈部/下颌1",
    2: "右上唇",
    3: "左上唇",
    4: "右下唇",
    5: "左下唇",
    6: "右上眼睑",
    7: "左上眼睑",
    8: "右下眼睑",
    9: "左下眼睑",
    10: "左右眼球上下",
    11: "左右眼球左右",
    12: "右眉毛外",
    13: "右眉毛内",
    14: "左眉毛外",
    15: "左眉毛内",
}


@dataclass(frozen=True)
class ServoBounds:
    channel: int
    min_deg: int
    mid_deg: int
    max_deg: int

    def clamp(self, angle: int) -> int:
        return max(self.min_deg, min(self.max_deg, int(angle)))


def load_servo_bounds(config_path: str | Path) -> Dict[int, ServoBounds]:
    data = json.loads(Path(config_path).read_text(encoding="utf-8"))
    bounds: Dict[int, ServoBounds] = {}
    for ch in range(SERVO_COUNT):
        lo = int(data.get(f"servo_{ch}_min", 0))
        hi = int(data.get(f"servo_{ch}_max", 180))
        mid = int(data.get(f"servo_{ch}_mid", 90))
        if lo > hi:
            lo, hi = hi, lo
        bounds[ch] = ServoBounds(ch, lo, max(lo, min(hi, mid)), hi)
    return bounds


def compile_batch_serial_command(channel_angles: Dict[int, int], bounds: Dict[int, ServoBounds]) -> str:
    """Compile safe multi-channel batch command compatible with Servo.ino ('S0,90;2,80;...')."""
    if not channel_angles:
        raise ValueError("channel_angles cannot be empty")
    parts: List[str] = []
    for ch in sorted(channel_angles):
        if ch not in bounds:
            raise ValueError(f"Channel {ch} out of range 0..{SERVO_COUNT - 1}")
        safe_deg = bounds[ch].clamp(channel_angles[ch])
        parts.append(f"{ch},{safe_deg}")
    return "S" + ";".join(parts) + "\n"


def validate_expression_script(script_path: str | Path, bounds: Dict[int, ServoBounds]) -> Tuple[int, List[str]]:
    """Audit an expression script file and report out-of-bounds servo angle warnings."""
    text = Path(script_path).read_text(encoding="utf-8", errors="replace")
    warnings: List[str] = []
    cmd_count = 0
    pattern = re.compile(r"(?:舵机|S)\s*(\d+)\s*[,:\s]\s*(\d+)")
    for lineno, line in enumerate(text.splitlines(), start=1):
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        m = pattern.search(stripped)
        if not m:
            continue
        ch, deg = int(m.group(1)), int(m.group(2))
        cmd_count += 1
        if ch in bounds:
            b = bounds[ch]
            if not (b.min_deg <= deg <= b.max_deg):
                warnings.append(
                    f"L{lineno}: ch{ch} ({SERVO_NAMES.get(ch, '')}) angle {deg} outside [{b.min_deg}, {b.max_deg}]"
                )
    return cmd_count, warnings
