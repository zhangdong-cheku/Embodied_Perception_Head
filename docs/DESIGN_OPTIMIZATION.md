# 设计优化与代码升级报告 / Design & Code Optimization Guide

> 适用项目：**具身感知头（仿生多舵机头部） (`Embodied_Perception_Head`)** · 开源协议：`MIT` · 参数化 CAD 兼容 **[AISCAD](https://github.com/zhangdong-cheku/AISCAD)**

---

## 一、参数化 CAD 设计优化（AISCAD / OpenSCAD 原生兼容）

- **新增参数化模型**：[`../cad_parametric/head_neck_mount_and_pca_tray.scad`](../cad_parametric/head_neck_mount_and_pca_tray.scad)
- **解决的工程痛点**：ESP32-S3 + 双 PCA9685 散热理线底板与颈部底座安装托盘（M3 铜柱孔位标准化）
- **English Summary**: Ventilated mounting tray for ESP32-S3 + dual PCA9685 boards with standardized M3 standoffs

> [!TIP]
> 直接在 **[AISCAD](https://github.com/zhangdong-cheku/AISCAD)** 中打开 `.scad` 文件，即可实时拖动右侧参数滑块调节公差与尺寸、执行多零件 `.scadz` 拆解与体素 FEM 校核，并一键导出 `.STL` / `.STEP` / `.3MF` 用于 3D 打印。

---

## 二、机械结构、3D 打印 DFM 与电控设计优化（中文）

1. **电子件模块化理线托盘**：新增参数化 [`head_neck_mount_and_pca_tray.scad`](../cad_parametric/head_neck_mount_and_pca_tray.scad)，固定 ESP32-S3 与 1~2 块 PCA9685，消除 16 路杜邦线缠绕导致的松脱与干扰。
2. **分模块预装调试顺序（解决 Issue #1 装配难点）**：严格按 **眼球双轴模组 → 眼睑四连杆 → 眉毛四舵机 → 上下唇角 → 颈部底盘** 的顺序分块装调，每装完一组立即在 `ZS_BOX.py` 中记录安全 `min/mid/max` 写入 `servo_config.json`。
3. **5 秒空闲防烧毁保护**：`Servo.ino` 已内置 `SERVO_PROTECTION_TIMEOUT = 5000 ms`，静止超 5 秒自动卸载保持力矩，大幅降低 MG90S 在极限表情处的温升。
4. **多模态扩展接口**：眼眶/眉心预留微型 USB/CSI 摄像头与 I2S 麦克风阵列安装位，可直接接入语音大语言模型实现口型同步与视线追踪。

### 推荐 3D 打印与加工工艺参数
- `Bambu Studio 打开 仿生头.3mf（8 盘预设）| PLA+ / PETG | 层高 0.16 mm | 眼球与连杆建议树状支撑 + 3 层壁`

---

## 三、Mechanical, DFM & Electrical Optimizations (English)

1. **Electronics Carrier Tray**: Print [`head_neck_mount_and_pca_tray.scad`](../cad_parametric/head_neck_mount_and_pca_tray.scad) to rigidly mount ESP32-S3 and 1–2 PCA9685 boards with tidy cable routing.
2. **Staged Modular Assembly (Issue #1 Guidance)**: Assemble & calibrate in order: **Eyeballs → Eyelids → Eyebrows → Lips → Neck**, saving each group's safe `min/mid/max` into `servo_config.json` before full integration.
3. **Thermal Protection**: Leverage firmware's 5-second idle servo protection timeout to prevent MG90S overheating during sustained poses.
4. **Multimodal Expansion**: Add micro USB/CSI camera + I2S mic array for gaze tracking and LLM lip-sync.

---

## 四、代码架构与安全优化摘要 / Code Optimization Summary

### 中文
- 修复 `程序/Servo/Servo.ino` 中 **3 处真实硬件缺陷**：(1) 修正 `syncJawServos()` 在 PCA9685 自动递增事务中多余写入 `0x0A` 导致通道 1/2 寄存器错位污染的严重 I2C Bug；(2) 补全 `servoTypes[16]` 通道 14–15 的 MG90S 类型声明；(3) 修复 `servoHoldPosition[16]` 仅初始化首元素导致其余通道默认为 `0°` 的问题。
- 新增无界面安全校验与批量指令编译器 [`程序/ServoPY/expression_engine.py`](../程序/ServoPY/expression_engine.py)：加载 `servo_config.json` 对全部 11 套表情脚本进行角度安全越界审计并输出批量帧 `S<ch>,<ang>;...`。
- 新增 3 项 `pytest` 单元测试（[`tests/test_expression_engine.py`](../tests/test_expression_engine.py)）对真实配置文件与全部 11 套表情脚本执行回归校验。

### English
- Fixed **3 real hardware bugs** in `程序/Servo/Servo.ino`: (1) eliminated stray `Wire.write(0x0A)` in `syncJawServos()` that corrupted PCA9685 auto-increment registers for CH1/CH2; (2) initialized CH14–15 as MG90S in `servoTypes[16]`; (3) initialized all 16 entries of `servoHoldPosition[16]` to `90°`.
- Added headless bounds validator & batch frame compiler [`程序/ServoPY/expression_engine.py`](../程序/ServoPY/expression_engine.py) that audits all 11 expression scripts against `servo_config.json`.
- Added 3 `pytest` regression tests in [`tests/test_expression_engine.py`](../tests/test_expression_engine.py).

### 本地自动化测试命令 / Verification Command
```bash
pytest -v tests/test_expression_engine.py
```
