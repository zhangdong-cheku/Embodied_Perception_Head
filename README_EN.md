<div align="center">

# Embodied Perception Head

**Open-Source Multi-DOF Animatronic Bionic Robot Head**  
8-Plate Bambu Studio 3MF Print Package · 16-Channel PCA9685 Servo Control · ESP32-S3 Serial Firmware · Python GUI & 11 Facial Expression Scripts

[![License: MIT](https://img.shields.io/badge/License-MIT-f59f00.svg)](./LICENSE)
[![Hardware](https://img.shields.io/badge/Hardware-ESP32--S3%20%2B%20PCA9685-2563eb.svg)](#16-channel-servo-mapping)
[![3D Print](https://img.shields.io/badge/3D%20Print-Bambu%20Studio%208--Plate%203MF-0f766e.svg)](#repository-structure--3mf-note)
[![Ecosystem](https://img.shields.io/badge/MOOC2.AI-ZhangGong%20Garage-7c3aed.svg)](https://mooc2.ai)

[简体中文](./README.md) | **English**

</div>

---

<p align="center">
  <img src="./pictures/仿生头.jpg" alt="Embodied Perception Head Overview" width="680"/>
</p>

## Overview

**Embodied_Perception_Head** is an open-source interactive bionic humanoid head developed by **MOOC2.AI · ZhangGong Garage** under the **MIT License**.

Built around a modular 3D-printed cranial frame and driven by an **ESP32-S3 + PCA9685 16-channel PWM driver**, it delivers coordinated eyeball pitch/yaw tracking, four-eyelid blinking, four-axis eyebrow gestures, expressive upper/lower lip motion, and high-torque neck/jaw actuation—paired with a full **Python Tkinter control studio (`ZS_BOX.py`)** and **11 ready-to-run expression scripts**.

<p align="center">
  <img src="./pictures/仿生头.gif" alt="Bionic Head Facial Expressions Demo" width="680"/>
</p>

---

<!-- AISCAD_SECTION_START -->
## ⚡ AISCAD High-Precision Parametric CAD (`.scadz`) & Multi-Body Simulation (v1.5.0 · AISCAD v0.3.0+)

> **Required CAD & Simulation Tool**: All parametric CAD assets and multi-body mechanism assemblies in this repository have been refactored to **v1.5.0 high-precision native `.scadz` packages** powered by **[AISCAD (v0.3.0+)](https://github.com/zhangdong-cheku/AISCAD)**. Quantitatively verified at **Modeling Fidelity `99.0%` & Simulation Maturity `93.7%` (Overall `96.3%` ≥ 90%)**.

<p align="center">
  <img src="./aiscad/embodied_perception_head_aiscad_sim.gif" alt="Embodied_Perception_Head AISCAD v0.3.0 High-Precision Physics Simulation GIF" width="700"/>
</p>

| Evaluation Metric | v1.5.0 (AISCAD v0.3.0) Verified Score | Architecture & Physics Details |
|---|---|---|
| **Modeling Fidelity** | **`99.0%`** (`21` parts / `27,788` triangles) | 21-part sculpted humanoid head (orbital sockets, nasal bridge, ear pods, hinged U-mandible & lip, socketed irises, concentric eyelids, curved eyebrows, 2-DOF cervical gimbal) + **v0.3.0 front-face camera preset + coupled binocular gaze, symmetric brows & speech/blink timeline** |
| **Simulation Maturity** | **`93.7%`** (`Rapier3D`, `23/27` active nodes) | Overall Maturity **`96.3%`** (zero solver stall, 28-frame live-recorded HQ GIF `761.7 KB`) |

| `.scadz` Archive | Type | How to Open & Simulate |
|---|---|---|
| **[`aiscad/Embodied_Perception_Head_AISCAD_Sim.scadz`](./aiscad/Embodied_Perception_Head_AISCAD_Sim.scadz)** | **⚡ v1.5.0 High-Fidelity Multi-Body Simulation Assembly** (`AISCAD v0.3.0+`) | Open in **[AISCAD v0.3.0+](https://github.com/zhangdong-cheku/AISCAD)** and click **"▶ Start Physics Simulation"** to reproduce the live dynamics above (see [`aiscad/README.md`](./aiscad/README.md)) |
| [`aiscad/bionic_head_assembled_reference.scadz`](./aiscad/bionic_head_assembled_reference.scadz) | Parametric Part/Kit `.scadz` (with `preview.stl`) | Open in AISCAD Customizer & export printable STL |
| [`aiscad/head_neck_mount_and_pca_tray.scadz`](./aiscad/head_neck_mount_and_pca_tray.scadz) | Parametric Part/Kit `.scadz` (with `preview.stl`) | Open in AISCAD Customizer & export printable STL |
| [`cad_parametric/bionic_head_assembled_reference.scadz`](./cad_parametric/bionic_head_assembled_reference.scadz) | Parametric Part/Kit `.scadz` (with `preview.stl`) | Open in AISCAD Customizer & export printable STL |
| [`cad_parametric/head_neck_mount_and_pca_tray.scadz`](./cad_parametric/head_neck_mount_and_pca_tray.scadz) | Parametric Part/Kit `.scadz` (with `preview.stl`) | Open in AISCAD Customizer & export printable STL |

---
<!-- AISCAD_SECTION_END -->

## Key Features

- **16-Channel Expressive Facial & Eye Actuation**: Independent eyelids, dual-axis eyeball motion, paired brow/lip groups, and a 5-second idle servo protection timeout in firmware.
- **Ready-to-Slice 8-Plate 3MF**: [`打印文件/仿生头.3mf`](./打印文件/仿生头.3mf) is pre-arranged across 8 build plates for Bambu Studio.
- **Full Desktop Calibration & Scripting GUI**: [`程序/ServoPY/ZS_BOX.py`](./程序/ServoPY/ZS_BOX.py) provides per-channel sliders, min/mid/max safety limits (`servo_config.json`), CSV motion recording, and scripted animation playback.
- **11 Built-in Expression Scripts**: Neutral, smile, surprise, sad, angry, blink, eyeball tracking, eyebrow demo, lip-sync speech, full showcase, and servo limit test.

---

## Repository Structure & 3MF Note

```text
Embodied_Perception_Head/
├── BOM/
│   └── BOM.xlsx                       # Hardware bill of materials
├── 打印文件/
│   └── 仿生头.3mf                     # Bambu Studio 8-plate print-ready 3MF project
├── 程序/
│   ├── Servo/
│   │   └── Servo.ino                  # ESP32-S3 + PCA9685 16-channel serial firmware
│   └── ServoPY/
│       ├── ZS_BOX.py                  # Python Tkinter desktop control GUI
│       ├── requirements.txt           # Python dependencies (pyserial)
│       ├── servo_config.json          # Per-channel calibrated min/mid/max limits
│       ├── servo_scripts.json         # Expression script registry
│       ├── generate_expression_scripts.py / recalculate_mid_values.py / test_servo_limits.py
│       └── 表情脚本/                  # 11 ready-to-play expression scripts (01–10 + 99)
├── pictures/                          # Hardware photo & animated expression demo
├── QQ群/                              # Community QR code
├── CHANGELOG.md
├── CONTRIBUTING.md
└── LICENSE                            # MIT License
```

> [!NOTE]
> **About `打印文件/仿生头.3mf` Opening as Disassembled Plates (Issue #1)**  
> `仿生头.3mf` is a pre-laid-out **8-plate (Plate 1–Plate 8) Bambu Studio print project** ready for immediate 3D printing rather than an assembled CAD preview. Refer to the hardware photos/GIF and the 16-channel servo map below to assemble modular sub-units (eyes → eyebrows → lips → neck) after centering every servo to neutral.

---

## Bill of Materials (BOM)

| # | Component | Specification | Qty | Notes |
|---:|---|---|---:|---|
| 1 | Micro Servos | MG90S (metal gear) | 14–20 | Channels 2–15 facial actuation (+ spares/extensions) |
| 2 | High-Torque Servos | MG996R | 1–2 | Channels 0–1 neck / jaw actuation |
| 3 | PWM Driver | PCA9685 16-ch I2C (`0x40`) | 1–2 | Chain a 2nd board if expanding beyond 16 channels |
| 4 | Microcontroller | ESP32-S3 (e.g. ESP32-S3-DEV-KIT-NXR8) | 1 | Connects to PC / Raspberry Pi / Banana Pi BPI-F3 |
| 5 | Power & Wiring | 5V ≥ 5A DC PSU + jumper wires | 1 set | Dedicated `V+` power sharing common GND |
| 6 | 3D-Printed Parts | [`打印文件/仿生头.3mf`](./打印文件/仿生头.3mf) | 1 set | 8 print plates (PLA / PETG) |
| 7 | Fasteners | M2 / M3 / M4 screws & M3 / M4 shoulder bolts | Assorted | Frame & linkage hinges |

---

## 16-Channel Servo Mapping

ESP32-S3 (`SDA = GPIO 8`, `SCL = GPIO 9`) → PCA9685 (`0x40`, `50 Hz`):

| Channel | Servo Type | Function | Calibrated Range (`servo_config.json`) |
|---:|---|---|---|
| `0` / `1` | MG996R | Neck / Jaw primary actuators | `79°~103°` / `0°~180°` (mid `90°`) |
| `2` / `3` | MG90S | Right / Left Upper Lip (paired opposite) | `64°~114°` / `84°~131°` |
| `4` / `5` | MG90S | Right / Left Lower Lip (paired opposite) | `46°~119°` / `45°~125°` |
| `6` / `7` | MG90S | Right / Left Upper Eyelid | `47°~107°` / `66°~127°` |
| `8` / `9` | MG90S | Right / Left Lower Eyelid | `71°~119°` / `53°~94°` |
| `10` / `11` | MG90S | Eyeballs Pitch (Up/Down) / Yaw (Left/Right) | `78°~136°` / `71°~108°` |
| `12` / `13` | MG90S | Right Outer / Inner Eyebrow | `23°~101°` / `62°~107°` |
| `14` / `15` | MG90S | Left Outer / Inner Eyebrow | `43°~70°` / `90°~140°` |

---

## Quick Start

1. **Flash ESP32-S3 Firmware**: Install `Adafruit PWM Servo Driver Library` in Arduino IDE, open [`程序/Servo/Servo.ino`](./程序/Servo/Servo.ino) (`SDA=8`, `SCL=9`), and upload. Test via Serial Monitor (`115200 bps`) using `S<ch>,<angle>` (e.g. `S10,90`).
2. **Launch Python Expression GUI**:
   ```bash
   cd 程序/ServoPY
   pip install -r requirements.txt
   python ZS_BOX.py
   ```
   Select your serial port, calibrate per-channel safe min/mid/max limits in `servo_config.json`, then play any script under `表情脚本/`.

---

## Complete Engineering Suite & Turnkey Solution

This repository ships with **optimized firmware/code, AISCAD-compatible parametric CAD, bilingual system specs, a turnkey reproduction guide, machine-readable BOM, and automated `pytest` tests**:

| Deliverable | Path | Highlights |
|---|---|---|
| **English System Spec** | [`docs/SYSTEM_SPEC_EN.md`](./docs/SYSTEM_SPEC_EN.md) | Architecture, mechanical/electrical budgets, protocol & troubleshooting |
| **中文系统技术说明** | [`docs/SYSTEM_SPEC_ZH.md`](./docs/SYSTEM_SPEC_ZH.md) | Full Chinese technical specification |
| **Turnkey Full Solution** | [`docs/FULL_SOLUTION_EN.md`](./docs/FULL_SOLUTION_EN.md) / [中文](./docs/FULL_SOLUTION_ZH.md) | Sourcing, slicing profile, assembly, staged power-up & acceptance checks |
| **Design & Code Optimization** | [`docs/DESIGN_OPTIMIZATION.md`](./docs/DESIGN_OPTIMIZATION.md) | Tolerances, DFM, power/EMI design & firmware/SDK upgrades |
| **Parametric CAD (`.scad`)** | [`cad_parametric/head_neck_mount_and_pca_tray.scad`](./cad_parametric/head_neck_mount_and_pca_tray.scad) | Opens directly in [AISCAD](https://github.com/zhangdong-cheku/AISCAD) for tuning & simulation |
| **Machine-Readable BOM** | [`BOM/BOM.csv`](./BOM/BOM.csv) | Clean UTF-8 CSV ready for spreadsheets & sourcing |
| **Python SDK & Unit Tests** | [`程序/ServoPY/expression_engine.py`](./程序/ServoPY/expression_engine.py) · [`tests/test_expression_engine.py`](./tests/test_expression_engine.py) | Run `pytest -v tests/test_expression_engine.py` |

---

## MOOC2.AI Open-Source Robotics Ecosystem

| Category | Repository | Description |
|---|---|---|
| CAD & Simulation | [AISCAD](https://github.com/zhangdong-cheku/AISCAD) | Parametric 3D CAD, `.scadz` disassembly, MuJoCo/Rapier physics, voxel FEM & offline AI studio |
| Perception & Teleop | **[Embodied_Perception_Head](https://github.com/zhangdong-cheku/Embodied_Perception_Head)** | **This repo**: 16-servo animatronic bionic head (8-plate 3MF + ESP32-S3 + Python GUI) |
| Perception & Teleop | [Embodied_Learning_Operator](https://github.com/zhangdong-cheku/Embodied_Learning_Operator) | 4-channel AS5600 teleoperation leader arm (UDP + PyBullet URDF) |
| Perception & Teleop | [Hand-Vision-Perception-System](https://github.com/zhangdong-cheku/Hand-Vision-Perception-System) | Visual hand pose perception system |
| Perception & Teleop | [Robotic-Arm-Teleoperation-System](https://github.com/zhangdong-cheku/Robotic-Arm-Teleoperation-System) | Remote robotic arm teleoperation architecture |
| Arms & Actuators | [6-DOF_Articulated_Robot_ArmV1](https://github.com/zhangdong-cheku/6-DOF_Articulated_Robot_ArmV1) | Low-cost 3D-printed 6-DOF articulated robotic arm |
| Arms & Actuators | [3D-Printed-Cycloidal-Drive-V1](https://github.com/zhangdong-cheku/3D-Printed-Cycloidal-Drive-V1) | 70.115:1 planetary-cycloidal 3D-printed reducer |
| Arms & Actuators | [3D-Printed-Cycloidal-Drive-V2](https://github.com/zhangdong-cheku/3D-Printed-Cycloidal-Drive-V2) | 225:1 double-cycloidal actuator with SimpleFOC & BLE |
| Arms & Actuators | [MOOC2_ROBOT](https://github.com/zhangdong-cheku/MOOC2_ROBOT) | MOOC2-ROBOT desktop embodied robotic arm |
| End-Effectors | [Multi-Finger-Dexterous-Manipulator](https://github.com/zhangdong-cheku/Multi-Finger-Dexterous-Manipulator) | 10-servo 5-finger dexterous hand |
| End-Effectors | [Rotary_Gripper_EE](https://github.com/zhangdong-cheku/Rotary_Gripper_EE) | Rotary wrist gripper end-effector |
| Mobile Platforms | [VLS-AGV](https://github.com/zhangdong-cheku/VLS-AGV) | Vertical Linear Stage AGV |
| Mobile Platforms | [Dual-Arm_Wheeled_Robot](https://github.com/zhangdong-cheku/Dual-Arm_Wheeled_Robot) | Dual-arm wheeled humanoid robot roadmap |

---

## Acknowledgments & Community

Thanks to **Bowei Lu (陆博伟)** for mechanical design, GUI development, and expression tuning, **Prof. Dong Zhang (张冬)** for guidance, and all team contributors.

<p align="center">
  <img src="./QQ群/QQ群.png" alt="Community QQ Group QR Code" width="320"/>
</p>

## License

Released under the **[MIT License](./LICENSE)**. See [CONTRIBUTING.md](./CONTRIBUTING.md) and [CHANGELOG.md](./CHANGELOG.md).
