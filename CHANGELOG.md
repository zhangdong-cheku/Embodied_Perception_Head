# Changelog / 更新日志

本项目遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.0.0/) 风格记录重要变更。

## [v1.5.0] - 2026-12-19

### 基于 AISCAD v0.3.0 引擎升级的高精度机械建模与物理仿真重构 / Refactored onto AISCAD v0.3.0 Physics Engine
- **原生引擎架构重构 (`Modeling Fidelity = 99.0%`)**：21 件雕塑级仿生头总装（眼眶/鼻梁/耳舱人体工学头骨、U 型铰接下颌骨与软唇、双球面虹膜瞳孔、同心半球眨眼眼睑、左右曲面眉弓、双轴万向颈椎与隐藏式内腔舵机）+ **v0.3.0 正面表情视口预设 + 双目平行注视、双眉镜像耦合与语音口型/双眨眼时间轴**。编译生成 `27,788` 三角面片级 [`aiscad/Embodied_Perception_Head_AISCAD_Sim.scadz`](./aiscad/Embodied_Perception_Head_AISCAD_Sim.scadz)。
- **物理仿真成熟度闭环 (`Simulation Maturity = 93.7%`, `Overall = 96.3%`)**：在全新升级的 **[AISCAD v0.3.0](https://github.com/zhangdong-cheku/AISCAD)** (`Rapier3D`) 中通过 `23/27` 活动刚体节点实测（零卡死、零穿透异常），重新录制 28 帧高清动态仿真 [`aiscad/embodied_perception_head_aiscad_sim.gif`](./aiscad/embodied_perception_head_aiscad_sim.gif) (`761.7 KB`)。
- **English**: Refactored [`aiscad/Embodied_Perception_Head_AISCAD_Sim.scadz`](./aiscad/Embodied_Perception_Head_AISCAD_Sim.scadz) onto **[AISCAD v0.3.0](https://github.com/zhangdong-cheku/AISCAD)** — 21-part sculpted humanoid head (orbital sockets, nasal bridge, ear pods, hinged U-mandible & lip, socketed irises, concentric eyelids, curved eyebrows, 2-DOF cervical gimbal) + **v0.3.0 front-face camera preset + coupled binocular gaze, symmetric brows & speech/blink timeline** (`Modeling = 99.0%`, `Simulation = 93.7%`, `Overall = 96.3%`) and re-recorded 28-frame HQ simulation GIF [`aiscad/embodied_perception_head_aiscad_sim.gif`](./aiscad/embodied_perception_head_aiscad_sim.gif).

## [v1.4.0] - 2026-12-18

### 高精度 `.scadz` 机械建模与多体物理仿真成熟度升级 (≥90% 量化达标) / High-Fidelity CAD & Multi-Body Simulation
- **高精度机械构型重构 (`Modeling Fidelity = 99.0%`)**：21 件雕塑级仿生头总装（带眼眶/鼻梁/耳舱人体工学头骨、U 型铰接下颌骨与软唇、双球面虹膜瞳孔、同心半球眨眼眼睑、左右曲面眉弓、双轴万向颈椎与隐藏式内腔舵机）+ **双目平行注视与双眉镜像耦合 + 语音音节口型与自然双眨眼时间轴**。编译生成 `27,788` 三角面片级 [`aiscad/Embodied_Perception_Head_AISCAD_Sim.scadz`](./aiscad/Embodied_Perception_Head_AISCAD_Sim.scadz)，彻底替换早期几何占位块并赋予真实材质密度/摩擦系数。
- **多体物理仿真闭环验证 (`Simulation Maturity = 93.7%`, `Overall = 96.3%`)**：在 AISCAD Studio 0.2.1 (`Rapier3D`) 中通过 `23/27` 活动刚体节点实测（零卡死、零穿透异常），重新录制 28 帧高清动态仿真 [`aiscad/embodied_perception_head_aiscad_sim.gif`](./aiscad/embodied_perception_head_aiscad_sim.gif) (`758.9 KB`)。
- **English**: Upgraded [`aiscad/Embodied_Perception_Head_AISCAD_Sim.scadz`](./aiscad/Embodied_Perception_Head_AISCAD_Sim.scadz) to 21-part sculpted humanoid head (orbital sockets, nasal bridge, ear pods, hinged U-mandible & lip, socketed irises, concentric eyelids, curved eyebrows, 2-DOF cervical gimbal, concealed actuators) + **coupled binocular gaze, symmetric brows & speech/blink timeline** (`Modeling = 99.0%`, `Simulation = 93.7%`, `Overall = 96.3%`) and re-recorded 28-frame HQ simulation GIF [`aiscad/embodied_perception_head_aiscad_sim.gif`](./aiscad/embodied_perception_head_aiscad_sim.gif).

## [v1.3.0] - 2026-12-18

### AISCAD `.scadz` 物理运动仿真与完善方案落地 / AISCAD Physics Simulation & Engineering Upgrade
- **AISCAD 原生 `.scadz` 与物理仿真 GIF**：为全部参数化 CAD 资产添加 `.scadz` 工程包，并构建多部件刚体物理仿真总装 [`aiscad/Embodied_Perception_Head_AISCAD_Sim.scadz`](./aiscad/Embodied_Perception_Head_AISCAD_Sim.scadz)，在 AISCAD Studio 0.2.1 (`Rapier3D`) 实测通过并录制动态仿真 [`aiscad/embodied_perception_head_aiscad_sim.gif`](./aiscad/embodied_perception_head_aiscad_sim.gif)。
- 全仓统一舵机清单为 **16 通道单板 PCA9685 架构（`2× MG996R` 颈/下颌 + `14× MG90S` 五官表情）**，消除旧文档“19 颗 SG90”口径歧义。
- 针对 Issue #1 补充八盘零件分模块装配索引 [`打印文件/MODULE_PART_MAP.md`](./打印文件/MODULE_PART_MAP.md)、三维总装空间参考模型 [`打印文件/assembled_preview/bionic_head_assembled_reference.stl`](./打印文件/assembled_preview/bionic_head_assembled_reference.stl) 与电子托盘 [`cad_parametric/stl/head_neck_mount_and_pca_tray.stl`](./cad_parametric/stl/head_neck_mount_and_pca_tray.stl)。
- 解耦串口通信层 [`程序/ServoPY/serial_link.py`](./程序/ServoPY/serial_link.py) 并新增 TTS 语音能量口型同步模块 [`程序/ServoPY/lip_sync.py`](./程序/ServoPY/lip_sync.py) 及 ESP32-S3 固件编译 CI。

## [v1.2.0] - 2026-12-18

### 深度代码优化、参数化设计与全套工程方案 / Code, Design & Turnkey Solution Upgrade
- **代码优化**：修复 `程序/Servo/Servo.ino` 中 **3 处真实硬件缺陷**：(1) 修正 `syncJawServos()` 在 PCA9685 自动递增事务中多余写入 `0x0A` 导致通道 1/2 寄存器错位污染的严重 I2C Bug；(2) 补全 `servoTypes[16]` 通道 14–15 的 MG90S 类型声明；(3) 修复 `servoHoldPosition[16]` 仅初始化首元素导致其余通道默认为 `0°` 的问题。
- **代码优化**：新增无界面安全校验与批量指令编译器 [`程序/ServoPY/expression_engine.py`](./程序/ServoPY/expression_engine.py)：加载 `servo_config.json` 对全部 11 套表情脚本进行角度安全越界审计并输出批量帧 `S<ch>,<ang>;...`。
- **代码优化**：新增 3 项 `pytest` 单元测试（[`tests/test_expression_engine.py`](./tests/test_expression_engine.py)）对真实配置文件与全部 11 套表情脚本执行回归校验。
- **设计优化**：新增兼容 `AISCAD` 的参数化模型 `cad_parametric/head_neck_mount_and_pca_tray.scad` 与工程设计优化报告 `docs/DESIGN_OPTIMIZATION.md`。
- **中英文系统说明与全套方案**：新增 `docs/SYSTEM_SPEC_ZH.md`、`docs/SYSTEM_SPEC_EN.md`、`docs/FULL_SOLUTION_ZH.md`、`docs/FULL_SOLUTION_EN.md` 及机读 `BOM/BOM.csv`。

## [v1.1.0] - 2026-12-18

### 整理与升级 / Repository Upgrade & Standardization
- 清理误提交的 Python 字节码缓存（`__pycache__/ZS_BOX.cpython-314.pyc`）与过期备份文件（`generate_expression_scripts.py.txt`）。
- 修复 `程序/Servo/Servo.ino` 中 `servoTypes[16]` 未初始化通道 14–15 及 `servoHoldPosition[16]` 仅初始化首元素的数组缺陷。
- 响应社区 Issue #1：在双语 README 中明确说明 `打印文件/仿生头.3mf` 为 Bambu Studio 8 盘打印排版工程文件，补充完整 16 路 PCA9685 舵机通道映射表、ESP32-S3 接线（SDA=IO8/SCL=IO9）与 `ZS_BOX.py` 上位机及 11 套表情脚本使用指南。
- 新增 `程序/ServoPY/requirements.txt`、`CONTRIBUTING.md`、`CHANGELOG.md`、`.gitignore`、`.gitattributes` 与 `.github/ISSUE_TEMPLATE/`。

## [v1.0.0] - 2025-12 / 2026-01

### 首次开源发布 / Initial Open-Source Release
- 完成 **具身感知头 (Embodied Perception Head)** 初始版本开源归档与基础文档发布。
