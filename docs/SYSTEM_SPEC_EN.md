# Embodied Perception Head — System Technical Specification (English)

[中文系统说明](./SYSTEM_SPEC_ZH.md) | [Complete Turnkey Solution](./FULL_SOLUTION_EN.md) | [Design Optimization Guide](./DESIGN_OPTIMIZATION.md) | [Back to README](../README_EN.md)

---

## 1. System Scope & Architecture

**Embodied Perception Head (`Embodied_Perception_Head`)** is an open-source robotics module in the **MOOC2.AI · ZhangGong Garage** ecosystem (License: `MIT`).

```mermaid
flowchart TB
    MECH["Mechanical Layer<br/>SolidWorks / STEP / STL / Parametric .scad"] --> ACT["Actuation & Sensing Layer<br/>Motors / Servos / Encoders / Cameras"]
    ACT --> MCU["Embedded Firmware Layer<br/>ESP32 / ESP32-S3 / Mega2560 + Failsafes"]
    MCU <-->|"Serial / BLE / Wi-Fi UDP"| SDK["Host SDK & Testing Layer<br/>程序/ServoPY/expression_engine.py + pytest Suite"]
    SDK --> ECO["MOOC2.AI Ecosystem<br/>AISCAD Simulation / Teleop / Full-Body Integration"]
```

## 2. Mechanical Subsystem Specification

- **Structure & Kinematics**: Modular 3D-printed animatronic skull & facial linkage frame (8-plate Bambu Studio `仿生头.3mf`) with dual-axis eyes, 4 eyelids, 4 brow actuators, 4 lip actuators, and MG996R neck/jaw joints.
- **Parametric CAD Add-on**: [`cad_parametric/head_neck_mount_and_pca_tray.scad`](../cad_parametric/head_neck_mount_and_pca_tray.scad) (Ventilated mounting tray for ESP32-S3 + dual PCA9685 boards with standardized M3 standoffs)
- **Fabrication Profile**: `Bambu Studio 打开 仿生头.3mf（8 盘预设）| PLA+ / PETG | 层高 0.16 mm | 眼球与连杆建议树状支撑 + 3 层壁`

## 3. Electrical & Power Subsystem

- **Electronics & Power Budget**: ESP32-S3 (`SDA=GPIO8`, `SCL=GPIO9`) → PCA9685 (`0x40`, `50 Hz`) driving CH0–1 (`MG996R`) and CH2–15 (14× `MG90S`); dedicated `5V ≥ 6A` supply with common GND; USB serial `115200 bps` to PC/SBC.
- **Grounding & Protection**: Always power high-current actuators from a dedicated DC rail sharing a single-point common GND with the microcontroller. Use a current-limited bench PSU during initial bring-up.

## 4. Communication Protocol & Software Stack

- **Protocol Specification**: Serial `115200 bps`: single `S<ch>,<deg>`, batch `S<c1>,<a1>;<c2>,<a2>`, synchronized jaw `JS<deg>`, `RESET`, `STATUS`, and `DEBUG`.
- **Reference Python SDK**: [`程序/ServoPY/expression_engine.py`](../程序/ServoPY/expression_engine.py)
- **Automated Test Suite**: [`tests/test_expression_engine.py`](../tests/test_expression_engine.py) (`pytest` verified offline)

## 5. Safety Interlocks & Troubleshooting

| Symptom | Likely Cause | Corrective Action |
|---|---|---|
| MCU resets during motion | Power rail brownout or missing common GND | Use dedicated high-current PSU + bulk low-ESR capacitor on power bus |
| Mechanical binding or backlash | Printer tolerance shrinkage or missing grease | Tune clearance in `.scad` per [DESIGN_OPTIMIZATION.md](./DESIGN_OPTIMIZATION.md) and apply NLGI #0 grease |
| Serial / BLE / UDP timeout | Baud/subnet mismatch or missing 2.4GHz Wi-Fi | Verify `115200 bps` / 2.4GHz SSID; firmware & SDK include disconnect failsafes & soft limits |
