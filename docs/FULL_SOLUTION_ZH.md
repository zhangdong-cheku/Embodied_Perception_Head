# 具身感知头（仿生多舵机头部） — 完整项目全套实施方案（从零复刻到联调验收）

[English Full Solution](./FULL_SOLUTION_EN.md) | [中文系统说明](./SYSTEM_SPEC_ZH.md) | [设计优化指南](./DESIGN_OPTIMIZATION.md) | [机读 BOM.csv](../BOM/BOM.csv)

---

## 阶段一：物料采购与预算清单

- **整套预估预算**：约 ¥360 ~ ¥430（不含上位机 PC / 树莓派）
- **可导入采购软件的机读清单**：[`../BOM/BOM.csv`](../BOM/BOM.csv)

| 类别 | 器件名称 | 规格型号 | 数量 | 参考单价 | 备注 |
|---|---|---|---:|---:|---|
| 执行器 | MG90S 金属齿轮舵机 | 180度微型舵机 | 16 | ¥9.5 | 14 路表情 + 2 路备用 |
| 执行器 | MG996R 高扭矩舵机 | 180度标准舵机 | 2 | ¥18 | CH0/CH1 颈部与下颌 |
| 驱动板 | PCA9685 16路 PWM 板 | I2C 0x40 | 1 | ¥12 | 扩展 >16 路时备 2 块 |
| 主控 | ESP32-S3 开发板 | DEV-KIT-NXR8 等 | 1 | ¥28 | SDA=8, SCL=9 |
| 电源 | 5V 稳压开关电源 | 5V 8A~10A | 1 | ¥45 | 舵机独立供电 |
| 紧固件 | M2/M3/M4 螺钉与塞打螺丝 | 配套螺母与杜邦线 | 1套 | ¥30 | 详见 BOM/BOM.xlsx |
| 打印件 | 8 盘仿生头 3D 打印件 | PLA+ 约 0.8 kg | 1套 | ¥55 | 打印文件/仿生头.3mf |

---

## 阶段二：3D 打印、机加工与参数化定制

1. **原始 CAD 加工**：使用仓库现有 SolidWorks / `.STEP` / `.STL` / `.3MF` 文件切片或委托机加工。
2. **参数化增强件**：在 **[AISCAD](https://github.com/zhangdong-cheku/AISCAD)** 或 OpenSCAD 中打开 [`../cad_parametric/head_neck_mount_and_pca_tray.scad`](../cad_parametric/head_neck_mount_and_pca_tray.scad)，按实测打印机公差微调并导出 `.STL` 打印。
3. **推荐打印工艺**：`Bambu Studio 打开 仿生头.3mf（8 盘预设）| PLA+ / PETG | 层高 0.16 mm | 眼球与连杆建议树状支撑 + 3 层壁`

---

## 阶段三：机械装配与润滑动调

1. 核对全部轴承、热熔铜螺母、销轴与紧固件数量，先用烙铁（`240°C~260°C`）垂直压入所有热熔螺母并冷却定型。
2. 涉及舵机类关节，**严禁在未上电归中前紧固摇臂**；涉及摆线/齿轮类关节，合盖前务必在齿面和滚子处均匀涂抹低黏度润滑脂（虎头 0#）。
3. 机械总装完成后先手动盘动各自由度，确认全程顺滑无干涉后再接入电机动力。

---

## 阶段四：电气接线与分级上电检查

- **电控方案**：ESP32-S3（`SDA=GPIO8`, `SCL=GPIO9`）→ PCA9685（`0x40`, `50 Hz`）驱动 CH0–1（MG996R）与 CH2–15（14× MG90S）；外接 `5V ≥ 6A` 稳压电源（建议为 MG996R 与 MG90S 分路去耦），PC/树莓派通过 USB 串口 `115200 bps` 控制。
- **分级上电准则**：
  1. 断电状态下使用万用表蜂鸣档确认主电源正负极无短路。
  2. 先仅给主控板 USB 供电，烧录固件并确认串口/传感器读数正常。
  3. 再接入经限流设置的动力电源，空载低速验证每个执行器旋转方向与软限位。

---

## 阶段五：固件烧录、Python SDK 部署与自动化测试

1. 按仓库主 [README.md](../README.md) 及子目录固件说明烧录对应下位机程序（所有 Wi-Fi 凭据与设备 ID 已脱敏为占位符，请按实际环境填写）。
2. 安装 Python 依赖并执行离线回归单元测试：
   ```bash
   python -m pytest -v tests/test_expression_engine.py
   ```
3. 核心 SDK 入口：[`../程序/ServoPY/expression_engine.py`](../程序/ServoPY/expression_engine.py)

---

## 阶段六：整机联调验收清单（Acceptance Checklist）

- [ ] 烧录修复后的 `Servo.ino`，发送 `JS90` 确认下颌双舵机同步平顺且通道 2 上唇无任何串扰抖动。
- [ ] 运行 `pytest tests/test_expression_engine.py` 全部通过（3/3）。
- [ ] 启动 `python ZS_BOX.py`，逐通道确认 `servo_config.json` 软限位后再播放 `07_完整表情演示.txt`。

---

## 阶段七：开源平台维护与同步发布

完成二次开发或硬件改版后，可参考工作区根目录的 `OPEN_SOURCE_PUBLISH_GUIDE.md` 或使用标准 Git 工作流同步至 GitHub / Gitee / GitCode（务必确保不提交 `~$*` 锁文件、`__pycache__` 及个人 Wi-Fi 密码）。
