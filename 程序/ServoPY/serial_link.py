"""Modular Serial Protocol Transport for Embodied_Perception_Head (`Servo.ino`).

Decouples serial framing (`S<ch>,<deg>;...`, `JS<deg>`, `HOLD`, `RELEASE`) from `ZS_BOX.py` Tkinter UI.
"""

from __future__ import annotations

from typing import Callable, Dict, List, Optional

from expression_engine import SERVO_COUNT, ServoBounds, compile_batch_serial_command


def build_jaw_sync_command(jaw_deg: int, min_deg: int = 45, max_deg: int = 125) -> str:
    """Build synchronized dual-MG996R jaw command `JS<angle>\n` (CH0=angle, CH1=180-angle in Servo.ino)."""
    clamped = max(min_deg, min(max_deg, int(round(jaw_deg))))
    return f"JS{clamped}\n"


class HeadSerialClient:
    """Hardware-agnostic serial link supporting real `pyserial` ports or an injected writer callback."""

    def __init__(
        self,
        bounds: Dict[int, ServoBounds],
        writer: Optional[Callable[[bytes], None]] = None,
    ) -> None:
        self.bounds = bounds
        self._writer = writer
        self.tx_history: List[str] = []

    def send_raw(self, cmd: str) -> str:
        line = cmd if cmd.endswith("\n") else cmd + "\n"
        self.tx_history.append(line)
        if self._writer is not None:
            self._writer(line.encode("utf-8"))
        return line

    def send_channels(self, channel_angles: Dict[int, int]) -> str:
        cmd = compile_batch_serial_command(channel_angles, self.bounds)
        return self.send_raw(cmd)

    def send_jaw(self, jaw_deg: int) -> str:
        b0 = self.bounds.get(0)
        lo = b0.min_deg if b0 else 45
        hi = b0.max_deg if b0 else 125
        return self.send_raw(build_jaw_sync_command(jaw_deg, lo, hi))
