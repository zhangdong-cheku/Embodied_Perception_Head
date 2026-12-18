# AISCAD 原生 `.scadz` 参数化模型与物理运动仿真包

> **专用打开与仿真工具说明**：本目录下的 `.scadz` 工程包需使用 **[AISCAD (v0.2.1+)](https://github.com/zhangdong-cheku/AISCAD)** 打开、拆解编辑、调整打印公差并运行刚体物理仿真（MuJoCo / Rapier 双引擎）。

![AISCAD 物理仿真动画](./embodied_perception_head_aiscad_sim.gif)

## 1. `.scadz` 资产清单 / Asset Manifest

| 文件 / File | 类型 / Type | 用途与测试状态 / Usage & Verification |
|---|---|---|
| [`Embodied_Perception_Head_AISCAD_Sim.scadz`](./Embodied_Perception_Head_AISCAD_Sim.scadz) | **⚡ 多体装配 + 物理运动仿真总装包** (`assembly` + `sim.rigid`) | 已在 AISCAD Studio 0.2.1 实测通过三维编译与动态运动仿真，可直接点击 `▶ 启动物理仿真` |
| [`bionic_head_assembled_reference.scadz`](./bionic_head_assembled_reference.scadz) | 参数化单件/打印套件 `.scadz`（内置 `preview.stl` 与可调参数脚本） | 在 AISCAD 参数面板调整公差后一键导出 STL 切片 |
| [`head_neck_mount_and_pca_tray.scadz`](./head_neck_mount_and_pca_tray.scadz) | 参数化单件/打印套件 `.scadz`（内置 `preview.stl` 与可调参数脚本） | 在 AISCAD 参数面板调整公差后一键导出 STL 切片 |

## 2. 在 AISCAD 中打开与运行物理仿真步骤 / How to Open & Simulate in AISCAD

1. 下载并解压绿色便携版 **[AISCAD Releases](https://github.com/zhangdong-cheku/AISCAD/releases)**（Windows 双击 `AISCAD.exe` 即开即用，无需安装配置环境）。
2. 在 AISCAD 顶栏点击 **「打开工程 / 导入」**（或直接将 [`Embodied_Perception_Head_AISCAD_Sim.scadz`](./Embodied_Perception_Head_AISCAD_Sim.scadz) 拖入窗口），即可加载彩色多部件三维总装体。
3. 点击右侧物理仿真控制面板中的 **「▶ 启动物理仿真」** 按钮：
   - 实时观察各关节执行器、齿轮/摆线啮合、丝杠滑台或连杆夹爪的真实动力学运动；
   - 可在面板中实时拖动舵机角度、电机转速（RPM）、正反转、关节锁止或单步（`1/60 s`）调试；
   - 单击任意零件可在右侧调整尺寸参数，并点击 **「导出 STL」** 直接送入 Bambu Studio / OrcaSlicer 3D 打印。
