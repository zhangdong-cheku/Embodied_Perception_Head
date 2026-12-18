# 具身感知头（仿生多舵机头部） — 系统技术规格说明书（中文）

[English System Specification](./SYSTEM_SPEC_EN.md) | [完整项目全套方案](./FULL_SOLUTION_ZH.md) | [设计优化指南](./DESIGN_OPTIMIZATION.md) | [返回主页](../README.md)

---

## 1. 系统定位与总体架构

**具身感知头（仿生多舵机头部） (`Embodied_Perception_Head`)** 是 **MOOC2.AI · 墨刻具身工场 · 张工的车库** 开源具身机器人硬件与软件生态的核心组成模块（开源协议：`MIT`）。

```mermaid
flowchart TB
    MECH["机械与结构层<br/>SolidWorks / STEP / STL / 参数化 .scad"] --> ACT["执行与传感层<br/>电机 / 舵机 / 编码器 / 视觉模组"]
    ACT --> MCU["嵌入式控制层<br/>ESP32 / ESP32-S3 / Mega2560 闭环与安全保护"]
    MCU <-->|"串口 / BLE / Wi-Fi UDP"| SDK["上位机与 SDK 层<br/>程序/ServoPY/expression_engine.py + pytest 测试套件"]
    SDK --> ECO["MOOC2.AI 具身生态<br/>AISCAD 仿真 / 遥操作 / 整机集成"]
```

## 2. 机械子系统规范

- **结构与运动学参数**：模块化 3D 打印仿生颅骨与五官连杆骨架（8 盘 Bambu Studio 工程 `打印文件/仿生头.3mf`），包含独立双眼球俯仰/偏航、四眼睑、四眉毛、四唇角与颈部/下颌大扭矩关节。
- **参数化设计优化件**：[`cad_parametric/head_neck_mount_and_pca_tray.scad`](../cad_parametric/head_neck_mount_and_pca_tray.scad)（ESP32-S3 + 双 PCA9685 散热理线底板与颈部底座安装托盘（M3 铜柱孔位标准化））
- **制造与切片工艺**：Bambu Studio 打开 仿生头.3mf（8 盘预设）| PLA+ / PETG | 层高 0.16 mm | 眼球与连杆建议树状支撑 + 3 层壁

## 3. 电气与供电系统规范

- **核心电控与配电**：ESP32-S3（`SDA=GPIO8`, `SCL=GPIO9`）→ PCA9685（`0x40`, `50 Hz`）驱动 CH0–1（MG996R）与 CH2–15（14× MG90S）；外接 `5V ≥ 6A` 稳压电源（建议为 MG996R 与 MG90S 分路去耦），PC/树莓派通过 USB 串口 `115200 bps` 控制。
- **共地与保护规范**：所有执行器动力电源（5V/12V/15V/24V）均须独立供电并与主控逻辑地单点共地；调试阶段优先使用带过流限流保护的直流稳压电源。

## 4. 通信协议与软件栈规范

- **通信协议**：串口 `115200 bps`：单路 `S<ch>,<angle>`、批量 `S<ch1>,<a1>;<ch2>,<a2>`、下颌双舵机同步 `JS<angle>`、全通道归中 `RESET`、状态查询 `STATUS`、调试开关 `DEBUG`。
- **核心 Python SDK**：[`程序/ServoPY/expression_engine.py`](../程序/ServoPY/expression_engine.py)
- **自动化验证套件**：[`tests/test_expression_engine.py`](../tests/test_expression_engine.py)（通过 `pytest` 离线验证核心算法、协议编解码与安全限幅逻辑）

## 5. 安全联锁与故障排查

| 故障现象 | 常见原因 | 排查与解决措施 |
|---|---|---|
| 上电无响应或频繁复位 | 动力电源压降过大或未共地 | 检查独立供电电流裕量并在电源入口并联大容量低 ESR 滤波电容 |
| 机构卡滞、异响或背隙偏大 | 3D 打印孔径收缩、未涂润滑脂或偏心组装 | 按 [设计优化指南](./DESIGN_OPTIMIZATION.md) 调整 `.scad` 间隙并涂抹虎头 0# 润滑脂 |
| 无线/串口断连或误动作 | 波特率不匹配、Wi-Fi 非 2.4GHz 或未设安全限位 | 核对 115200 bps / 2.4GHz 网络；固件与 SDK 均已内置断连保护与软限位 |
