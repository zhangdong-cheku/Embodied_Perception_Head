import math
import struct
import sys
import wave
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "程序" / "ServoPY"))

from expression_engine import ServoBounds
from lip_sync import compute_pcm16_rms_envelope, rms_to_mouth_channels, wav_to_mouth_keyframes
from serial_link import HeadSerialClient, build_jaw_sync_command


def test_serial_link_batch_and_jaw_sync():
    sent: list[bytes] = []
    bounds = {ch: ServoBounds(ch, 30, 90, 150) for ch in range(16)}
    client = HeadSerialClient(bounds, writer=sent.append)
    assert client.send_jaw(200) == "JS150\n"
    assert client.send_channels({2: 10, 6: 120}) == "S2,30;6,120\n"
    assert len(sent) == 2
    assert build_jaw_sync_command(75) == "JS75\n"


def test_lip_sync_wav_envelope(tmp_path):
    wav_file = tmp_path / "speech.wav"
    rate = 16000
    # 0.25s silence + 0.25s 440Hz tone
    silence = [0] * (rate // 4)
    tone = [int(18000 * math.sin(2 * math.pi * 440 * i / rate)) for i in range(rate // 4)]
    samples = silence + tone
    with wave.open(str(wav_file), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(rate)
        wf.writeframes(struct.pack(f"<{len(samples)}h", *samples))

    frames = wav_to_mouth_keyframes(wav_file, fps=8)
    assert len(frames) == 4
    assert frames[0]["jaw_deg"] == 90  # silence closed
    assert frames[-1]["jaw_deg"] < 75  # tone opens jaw
    assert compute_pcm16_rms_envelope([]) == []
    assert rms_to_mouth_channels(0.01)["jaw_deg"] == 90
