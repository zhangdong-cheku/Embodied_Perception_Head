<div align="center">

# Embodied Perception Head

**开源多自由度仿生具身感知头**  
8 盘 Bambu Studio 3MF 打印工程 · 16 路 PCA9685 舵机表情控制 · ESP32-S3 串口固件 · Python 图形上位机与 11 套表情脚本

[![License: MIT](https://img.shields.io/badge/License-MIT-f59f00.svg)](./LICENSE)
[![Hardware](https://img.shields.io/badge/Hardware-ESP32--S3%20%2B%20PCA9685-2563eb.svg)](#16-路舵机通道映射表)
[![3D Print](https://img.shields.io/badge/3D%20Print-Bambu%20Studio%208--Plate%203MF-0f766e.svg)](#目录结构与-3mf-打印说明)
[![Ecosystem](https://img.shields.io/badge/MOOC2.AI-张工的车库-7c3aed.svg)](https://mooc2.ai)

**简体中文** | [English](./README_EN.md)

</div>

---

<p align="center">
  <img src="./pictures/仿生头.jpg" alt="具身感知头实物外观" width="680"/>
</p>

## 项目简介

**Embodied_Perception_Head（具身感知头）** 是由 **墨刻具身工场 · 张工的车库 · [MOOC2.AI](https://mooc2.ai)** 开源的可交互仿生机器人头部平台（基于 **MIT 协议** 开源）。

系统采用模块化 3D 打印机械骨架，通过 **ESP32-S3 + PCA9685（16 路 PWM 驱动板）** 驱动眼球上下/左右联动、四眼睑独立眨眼、四路眉毛表情、上下唇口型与颈部/下颌大扭矩运动，并附带完整的 **Python Tkinter 上位机（`ZS_BOX.py`）与 11 套预设表情动画脚本**，适用于人机交互（HRI）、情感计算、语音口型同步与具身智能教学科研。

<p align="center">
  <img src="./pictures/仿生头.gif" alt="具身感知头面部表情动态演示" width="680"/>
</p>

---

<!-- AISCAD_SECTION_START -->
## ⚡ AISCAD 参数化 CAD (`.scadz`) 与物理运动仿真 (v1.3.0)

> **专用打开与物理仿真软件**：本仓库所有参数化 CAD 资产及整机多体运动机构均已提供原生 **`.scadz`** 工程包，需使用 **[AISCAD (v0.2.1+)](https://github.com/zhangdong-cheku/AISCAD)** 打开、调参拆解并运行刚体物理仿真（已通过 Manifold 几何编译与 `Rapier3D` `18` 刚体节点动态仿真测试）。

<p align="center">
  <img src="./aiscad/embodied_perception_head_aiscad_sim.gif" alt="Embodied_Perception_Head AISCAD 物理运动仿真动画" width="680"/>
</p>

| `.scadz` 资产路径 | 类型 | 打开与测试说明 |
|---|---|---|
| **[`aiscad/Embodied_Perception_Head_AISCAD_Sim.scadz`](./aiscad/Embodied_Perception_Head_AISCAD_Sim.scadz)** | **⚡ 多部件物理运动仿真总装包** (`assembly` + `sim.rigid`) | 用 **[AISCAD](https://github.com/zhangdong-cheku/AISCAD)** 打开后点击右侧 **「▶ 启动物理仿真」** 即可复现上方 GIF 运动（详细说明见 [`aiscad/README.md`](./aiscad/README.md)） |
| [`aiscad/bionic_head_assembled_reference.scadz`](./aiscad/bionic_head_assembled_reference.scadz) | 参数化零件/套件 `.scadz`（内置 `preview.stl`） | AISCAD 打开调参并一键导出 STL 3D 打印 |
| [`aiscad/head_neck_mount_and_pca_tray.scadz`](./aiscad/head_neck_mount_and_pca_tray.scadz) | 参数化零件/套件 `.scadz`（内置 `preview.stl`） | AISCAD 打开调参并一键导出 STL 3D 打印 |
| [`cad_parametric/bionic_head_assembled_reference.scadz`](./cad_parametric/bionic_head_assembled_reference.scadz) | 参数化零件/套件 `.scadz`（内置 `preview.stl`） | AISCAD 打开调参并一键导出 STL 3D 打印 |
| [`cad_parametric/head_neck_mount_and_pca_tray.scadz`](./cad_parametric/head_neck_mount_and_pca_tray.scadz) | 参数化零件/套件 `.scadz`（内置 `preview.stl`） | AISCAD 打开调参并一键导出 STL 3D 打印 |

### v1.3.0 工程升级要点
- 全仓统一舵机清单为 **16 通道单板 PCA9685 架构（`2× MG996R` 颈/下颌 + `14× MG90S` 五官表情）**，消除旧文档“19 颗 SG90”口径歧义。
- 针对 Issue #1 补充八盘零件分模块装配索引 [`打印文件/MODULE_PART_MAP.md`](./打印文件/MODULE_PART_MAP.md)、三维总装空间参考模型 [`打印文件/assembled_preview/bionic_head_assembled_reference.stl`](./打印文件/assembled_preview/bionic_head_assembled_reference.stl) 与电子托盘 [`cad_parametric/stl/head_neck_mount_and_pca_tray.stl`](./cad_parametric/stl/head_neck_mount_and_pca_tray.stl)。
- 解耦串口通信层 [`程序/ServoPY/serial_link.py`](./程序/ServoPY/serial_link.py) 并新增 TTS 语音能量口型同步模块 [`程序/ServoPY/lip_sync.py`](./程序/ServoPY/lip_sync.py) 及 ESP32-S3 固件编译 CI。

---
<!-- AISCAD_SECTION_END -->

## 核心特性

- **16 路细腻面部表情与眼动**：支持双眼球俯仰/偏航联动、四眼睑独立眨眼、四路眉毛挑动/皱眉以及四路唇角口型控制，并内置舵机 5 秒空闲保护机制。
- **开箱即用的 8 盘 3MF 打印包**：[`打印文件/仿生头.3mf`](./打印文件/仿生头.3mf) 已针对 Bambu Studio 排好 8 盘打印布局，打开即可直接切片。
- **功能完善的桌面控制上位机**：[`程序/ServoPY/ZS_BOX.py`](./程序/ServoPY/ZS_BOX.py) 提供 16 通道独立/联动滑块、中位/限位安全边界校准、动作录制导出（CSV）与脚本回放。
- **11 套开箱表情脚本**：内置中性、微笑、惊讶、悲伤、愤怒、眨眼、眼球运动、眉毛演示、说话口型、完整表情演示及舵机极限自检脚本。

---

## 目录结构与 3MF 打印说明

```text
Embodied_Perception_Head/
├── BOM/
│   └── BOM.xlsx                       # 硬件物料清单（舵机、PCA9685、紧固件）
├── 打印文件/
│   └── 仿生头.3mf                     # Bambu Studio 8 盘排版 3D 打印工程文件
├── 程序/
│   ├── Servo/
│   │   └── Servo.ino                  # ESP32-S3 + PCA9685 16 路串口舵机控制固件
│   └── ServoPY/
│       ├── ZS_BOX.py                  # Python Tkinter 仿生头桌面控制上位机
│       ├── requirements.txt           # Python 依赖清单（pyserial）
│       ├── servo_config.json          # 16 路舵机限位（min/mid/max）校准配置
│       ├── servo_scripts.json         # 上位机内置动作脚本索引
│       ├── generate_expression_scripts.py  # 表情脚本批量生成工具
│       ├── recalculate_mid_values.py / update_expression_scripts.py / test_servo_limits.py
│       └── 表情脚本/                  # 01_中性表情 ~ 10_说话口型演示 & 99_舵机极限测试
├── pictures/                          # 外观图与表情动作 GIF
├── QQ群/                              # 开源社区交流群二维码
├── CHANGELOG.md
├── CONTRIBUTING.md
└── LICENSE                            # MIT 开源许可证
```

> [!NOTE]
> **关于 `打印文件/仿生头.3mf` 在 Bambu Studio 中显示为分盘打散件（响应 Issue #1）**  
> `仿生头.3mf` 是为 **直接 3D 打印** 而预先排版的 **8 盘（Plate 1 ~ Plate 8）切片工程文件**，因此打开后会以平铺待打印零件形态分布于 8 个打印盘上，而非总装预览形态。装配时建议先对照上方实物照片/GIF 与下方 16 路舵机通道表按模块（眼部模组 → 眉毛模组 → 唇部模组 → 颈部支架）逐一组装并在上电归中后再紧固摇臂。

---

## 硬件物料清单（BOM）

> 整理自 [`BOM/BOM.xlsx`](./BOM/BOM.xlsx) 与固件实际硬件配置：

| 序号 | 器件名称 | 规格型号 | 数量 | 说明 |
|---:|---|---|---:|---|
| 1 | 微型舵机 | MG90S（90s 金属齿轮） | 14~20 | 表情驱动核心（单块 PCA9685 占通道 2~15，共 14 路；预留备用与扩展） |
| 2 | 高扭矩舵机 | MG996R | 1~2 | 通道 0~1，用于颈部/下颌大负载关节 |
| 3 | PWM 驱动板 | PCA9685（16 路 I2C） | 1~2 | 默认地址 `0x40`（扩展超过 16 路时级联第 2 块） |
| 4 | 主控板 | ESP32-S3（推荐 ESP32-S3-DEV-KIT-NXR8） | 1 | 运行 `Servo.ino`，可外接 PC / 树莓派 / Banana Pi BPI-F3 |
| 5 | 电源与线材 | 5V 大电流稳压电源（建议 ≥ 5A）+ 杜邦线 | 1 套 | PCA9685 `V+` 独立供电并与 ESP32-S3 共地 |
| 6 | 3D 打印件 | 见 [`打印文件/仿生头.3mf`](./打印文件/仿生头.3mf) | 1 套 | 共 8 盘打印件（推荐 PLA / PETG） |
| 7 | 紧固件 | M2 / M3 / M4 螺钉及 M3 / M4 塞打螺丝 | 若干 | 关节铰接与壳体紧固 |

---

## 16 路舵机通道映射表

固件与上位机采用统一的 **ESP32-S3（`SDA = GPIO 8`, `SCL = GPIO 9`）→ PCA9685（`0x40`, `50 Hz`）** 通道定义：

| PCA9685 通道 | 舵机型号 | 对应部位 | 默认校准范围（`servo_config.json`） |
|---:|---|---|---|
| `0` | MG996R | 颈部 / 下颌主关节 0 | `79° ~ 103°`（中位 `90°`） |
| `1` | MG996R | 颈部 / 下颌主关节 1 | `0° ~ 180°`（中位 `90°`） |
| `2` / `3` | MG90S | 右上唇 / 左上唇（成对反向联动） | `64°~114°` / `84°~131°` |
| `4` / `5` | MG90S | 右下唇 / 左下唇（成对反向联动） | `46°~119°` / `45°~125°` |
| `6` / `7` | MG90S | 右上眼睑 / 左上眼睑 | `47°~107°` / `66°~127°` |
| `8` / `9` | MG90S | 右下眼睑 / 左下眼睑 | `71°~119°` / `53°~94°` |
| `10` / `11` | MG90S | 左右眼球上下 / 左右眼球左右 | `78°~136°` / `71°~108°` |
| `12` / `13` | MG90S | 右眉毛外 / 右眉毛内 | `23°~101°` / `62°~107°` |
| `14` / `15` | MG90S | 左眉毛外 / 左眉毛内 | `43°~70°` / `90°~140°` |

---

## 快速开始

### 1. 烧录 ESP32-S3 固件
1. 在 Arduino IDE 中安装 `Adafruit PWM Servo Driver Library`。
2. 打开 [`程序/Servo/Servo.ino`](./程序/Servo/Servo.ino)，确认 I2C 引脚（`SDA_PIN = 8`, `SCL_PIN = 9`）并烧录至 ESP32-S3。
3. 串口监视器（`115200 bps`）支持直接调试指令：`S<通道号>,<角度>`（例如 `S10,90`），发送 `DEBUG` 可开关调试日志。

### 2. 启动 Python 表情控制上位机
```bash
cd 程序/ServoPY
pip install -r requirements.txt
python ZS_BOX.py
```
1. 在界面顶部选择 ESP32-S3 对应串口并点击连接。
2. 首次装配务必先通过单通道滑块微调并保存每个舵机的最小/中位/最大角度至 `servo_config.json`，再运行 `表情脚本/` 中的预设动画（如 `02_微笑表情.txt`、`06_眨眼动画.txt`、`10_说话口型演示.txt`）。

---

## 完整项目全套方案与工程文档

本项目已配备 **代码优化、参数化设计优化（兼容 AISCAD）、中英文系统规格说明书、全套复刻方案与自动化单元测试**：

| 交付模块 | 路径 | 说明 |
|---|---|---|
| **中文系统技术说明** | [`docs/SYSTEM_SPEC_ZH.md`](./docs/SYSTEM_SPEC_ZH.md) | 总体架构、机械/电气供电规范、通信协议帧格式与故障排查 |
| **English System Spec** | [`docs/SYSTEM_SPEC_EN.md`](./docs/SYSTEM_SPEC_EN.md) | Full English architecture, power budget, protocol & safety spec |
| **完整项目全套方案** | [`docs/FULL_SOLUTION_ZH.md`](./docs/FULL_SOLUTION_ZH.md) / [English](./docs/FULL_SOLUTION_EN.md) | 采购预算、打印工艺、分步装配、分级上电与整机验收清单 |
| **设计与代码优化报告** | [`docs/DESIGN_OPTIMIZATION.md`](./docs/DESIGN_OPTIMIZATION.md) | 公差补偿、DFM、散热配电与固件/软件优化详解 |
| **参数化 CAD 模型** | [`cad_parametric/head_neck_mount_and_pca_tray.scad`](./cad_parametric/head_neck_mount_and_pca_tray.scad) | 可在 [AISCAD](https://github.com/zhangdong-cheku/AISCAD) 中直接调参仿真与导出 STL |
| **机读物料清单** | [`BOM/BOM.csv`](./BOM/BOM.csv) | UTF-8 BOM 格式，Excel 直接打开无乱码 |
| **Python SDK 与单测** | [`程序/ServoPY/expression_engine.py`](./程序/ServoPY/expression_engine.py) · [`tests/test_expression_engine.py`](./tests/test_expression_engine.py) | 运行 `pytest -v tests/test_expression_engine.py` 一键验收 |

---

## MOOC2.AI · 墨刻具身工场开源生态

| 类别 | 开源仓库 | 简介 |
|---|---|---|
| 参数化 CAD & 仿真 | [AISCAD](https://github.com/zhangdong-cheku/AISCAD) | 开源参数化 3D CAD、`.scadz` 多零件拆装、MuJoCo/Rapier 物理仿真、FEM 与离线 AI 建模工作台 |
| 感知与遥操作 | **[Embodied_Perception_Head](https://github.com/zhangdong-cheku/Embodied_Perception_Head)** | **本项目**：16 路舵机仿生具身感知头（8 盘 3MF + ESP32-S3 + Python 表情上位机） |
| 感知与遥操作 | [Embodied_Learning_Operator](https://github.com/zhangdong-cheku/Embodied_Learning_Operator) | 4 路 AS5600 具身学习操控器（ESP32-S3 UDP + PyBullet URDF） |
| 感知与遥操作 | [Hand-Vision-Perception-System](https://github.com/zhangdong-cheku/Hand-Vision-Perception-System) | 手部视觉姿态感知与人机交互系统 |
| 感知与遥操作 | [Robotic-Arm-Teleoperation-System](https://github.com/zhangdong-cheku/Robotic-Arm-Teleoperation-System) | 机械臂远程遥操作系统 |
| 机械臂与关节 | [6-DOF_Articulated_Robot_ArmV1](https://github.com/zhangdong-cheku/6-DOF_Articulated_Robot_ArmV1) | 低成本 3D 打印六自由度关节式机械臂 |
| 机械臂与关节 | [3D-Printed-Cycloidal-Drive-V1](https://github.com/zhangdong-cheku/3D-Printed-Cycloidal-Drive-V1) | 70.115:1 行星摆线复合减速机 |
| 机械臂与关节 | [3D-Printed-Cycloidal-Drive-V2](https://github.com/zhangdong-cheku/3D-Printed-Cycloidal-Drive-V2) | 225:1 双摆线关节执行器 |
| 机械臂与关节 | [MOOC2_ROBOT](https://github.com/zhangdong-cheku/MOOC2_ROBOT) | 木克兔桌面具身机械臂 |
| 末端执行器 | [Multi-Finger-Dexterous-Manipulator](https://github.com/zhangdong-cheku/Multi-Finger-Dexterous-Manipulator) | 10 舵机五指灵巧操作手 |
| 末端执行器 | [Rotary_Gripper_EE](https://github.com/zhangdong-cheku/Rotary_Gripper_EE) | 旋转手腕开合夹爪末端执行器 |
| 移动与整机平台 | [VLS-AGV](https://github.com/zhangdong-cheku/VLS-AGV) | 垂直滑台自主机器人小车 |
| 移动与整机平台 | [Dual-Arm_Wheeled_Robot](https://github.com/zhangdong-cheku/Dual-Arm_Wheeled_Robot) | 双臂轮式具身机器人整机路线图 |

---

## 致谢与社区

感谢项目组成员 **陆博伟** 在项目结构设计、表情控制软件与调试中做出的贡献，感谢 **张冬老师** 在项目方案上的精准指导，也感谢项目组其他成员的通力协作。

<p align="center">
  <img src="./QQ群/QQ群.png" alt="开源社区交流 QQ 群二维码" width="320"/>
</p>

## 开源协议

本项目基于 **[MIT License](./LICENSE)** 开源。详情请参阅 [CONTRIBUTING.md](./CONTRIBUTING.md) 与 [CHANGELOG.md](./CHANGELOG.md)。
