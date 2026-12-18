# Embodied Perception Head — Complete End-to-End Turnkey Project Solution

[中文全套方案](./FULL_SOLUTION_ZH.md) | [English System Spec](./SYSTEM_SPEC_EN.md) | [Design Optimization Guide](./DESIGN_OPTIMIZATION.md) | [Machine-Readable BOM.csv](../BOM/BOM.csv)

---

## Phase 1: BOM Sourcing & Budget

- **Estimated Hardware Budget**: 约 ¥360 ~ ¥430（不含上位机 PC / 树莓派）
- **Machine-Readable BOM**: [`../BOM/BOM.csv`](../BOM/BOM.csv)

| Category | Component | Specification | Qty | Ref Unit Price (CNY) | Notes |
|---|---|---|---:|---:|---|
| 执行器 | MG90S 金属齿轮舵机 | 180度微型舵机 | 16 | ¥9.5 | 14 路表情 + 2 路备用 |
| 执行器 | MG996R 高扭矩舵机 | 180度标准舵机 | 2 | ¥18 | CH0/CH1 颈部与下颌 |
| 驱动板 | PCA9685 16路 PWM 板 | I2C 0x40 | 1 | ¥12 | 扩展 >16 路时备 2 块 |
| 主控 | ESP32-S3 开发板 | DEV-KIT-NXR8 等 | 1 | ¥28 | SDA=8, SCL=9 |
| 电源 | 5V 稳压开关电源 | 5V 8A~10A | 1 | ¥45 | 舵机独立供电 |
| 紧固件 | M2/M3/M4 螺钉与塞打螺丝 | 配套螺母与杜邦线 | 1套 | ¥30 | 详见 BOM/BOM.xlsx |
| 打印件 | 8 盘仿生头 3D 打印件 | PLA+ 约 0.8 kg | 1套 | ¥55 | 打印文件/仿生头.3mf |

---

## Phase 2: 3D Printing, Fabrication & Parametric Tuning

1. Fabricate baseline mechanical parts from the repository's `.SLDPRT` / `.STEP` / `.STL` / `.3MF` files.
2. Open [`../cad_parametric/head_neck_mount_and_pca_tray.scad`](../cad_parametric/head_neck_mount_and_pca_tray.scad) in **[AISCAD](https://github.com/zhangdong-cheku/AISCAD)** or OpenSCAD to customize clearances/dimensions for your printer and export `.STL`.
3. **Recommended Print Profile**: `Bambu Studio 打开 仿生头.3mf（8 盘预设）| PLA+ / PETG | 层高 0.16 mm | 眼球与连杆建议树状支撑 + 3 层壁`

---

## Phase 3: Mechanical Assembly & Lubrication

1. Press-fit brass heat-set inserts vertically at `240–260 °C` and allow full cooling before assembly.
2. Center every servo to `90°` under power **before** fastening horns; lubricate all cycloidal/gear meshes with NLGI #0 grease prior to closing housings.
3. Hand-verify full smooth range of motion with zero binding before energizing motors.

---

## Phase 4: Electrical Wiring & Staged Power-Up

- **Electrical Architecture**: ESP32-S3 (`SDA=GPIO8`, `SCL=GPIO9`) → PCA9685 (`0x40`, `50 Hz`) driving CH0–1 (`MG996R`) and CH2–15 (14× `MG90S`); dedicated `5V ≥ 6A` supply with common GND; USB serial `115200 bps` to PC/SBC.
- **Safe Bring-Up Sequence**:
  1. Continuity-check main power rails for shorts with power off.
  2. Power MCU over USB alone; flash firmware and verify sensor/serial telemetry.
  3. Enable a current-limited DC bench supply on the actuator bus and test each axis at low speed.

---

## Phase 5: Firmware Flashing, SDK & Automated Tests

1. Flash firmware per the main [README_EN.md](../README_EN.md), substituting your local Wi-Fi SSID/password or joint IDs.
2. Run offline automated verification tests:
   ```bash
   python -m pytest -v tests/test_expression_engine.py
   ```
3. Reference SDK module: [`../程序/ServoPY/expression_engine.py`](../程序/ServoPY/expression_engine.py)

---

## Phase 6: Commissioning & Acceptance Checklist

- [ ] 烧录修复后的 `Servo.ino`，发送 `JS90` 确认下颌双舵机同步平顺且通道 2 上唇无任何串扰抖动。
- [ ] 运行 `pytest tests/test_expression_engine.py` 全部通过（3/3）。
- [ ] 启动 `python ZS_BOX.py`，逐通道确认 `servo_config.json` 软限位后再播放 `07_完整表情演示.txt`。
