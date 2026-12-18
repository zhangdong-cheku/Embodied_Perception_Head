# `仿生头.3mf` 八盘零件分模块装配索引 / 8-Plate 3MF Sub-Assembly Guide (Issue #1)

针对 Issue #1 社区反馈（`仿生头.3mf` 为 Bambu Studio 打散后的 8 盘切片排版，缺少总装空间相对位置对照），本仓库在 `v1.3.0` 新增了：
1. **完整可交互 3D 总装与五官运动物理仿真包**：[`aiscad/Embodied_Perception_Head_AISCAD_Sim.scadz`](../aiscad/Embodied_Perception_Head_AISCAD_Sim.scadz)（使用 [AISCAD](https://github.com/zhangdong-cheku/AISCAD) 打开即可旋转查看颅骨、颈部云台、双眼球万向架、上下眼睑、眉毛与下颌的完整三维总装关系，并一键启动物理运动仿真）。
2. **总装参考合并 STL**：[`打印文件/assembled_preview/bionic_head_assembled_reference.stl`](./assembled_preview/bionic_head_assembled_reference.stl)（可在任意 STL 查看器或 Bambu Studio 中直接预览整头总装空间布局）。

## 八盘切片零件清单（自动提取自 `仿生头.3mf`）

| 打印盘号 | 零件数量 | 主要包含子模块零件名称 |
|---|---|---|
| 第 1 盘 | 1 件 | `obj_None` |
| 第 2 盘 | 1 件 | `obj_None` |
| 第 3 盘 | 1 件 | `obj_None` |
| 第 4 盘 | 13 件 | `obj_None` |
| 第 5 盘 | 2 件 | `obj_None` |
| 第 6 盘 | 1 件 | `obj_None` |
| 第 7 盘 | 30 件 | `obj_None` |
| 第 8 盘 | 3 件 | `obj_None` |

## 推荐分模块组装顺序 / Sub-Assembly Order

1. **眼球与眼睑模组（`SnapEyemech v20`）**：先将左右眼球万向球铰卡入眼眶底架，装入 `CH10`（上下俯仰）与 `CH11`（左右偏航）2 颗 MG90S 舵机，再扣合上下眼睑（`CH6~CH9`），通电执行 `S10,90;11,90` 居中后再锁紧舵盘螺丝。
2. **眉毛模组（`CH12~CH15`）**：将 4 颗 MG90S 装入额头支架，调节连杆球头使 90° 中位时左右眉弓水平对称。
3. **下颌与口唇模组（`CH0~CH5`）**：`CH0` 与 `CH1` 两颗 MG996R 对向安装于下颌铰链轴两侧（注意固件 `JS<角度>` 自动做 `CH0=angle, CH1=180-angle` 反向同步，严禁单边硬掰！），随后挂接上下唇 4 颗 MG90S（`CH2~CH5`）。
4. **颅骨外壳与电子托盘**：使用 [`cad_parametric/stl/head_neck_mount_and_pca_tray.stl`](../cad_parametric/stl/head_neck_mount_and_pca_tray.stl) 固定 ESP32-S3 与 PCA9685，按通道号插接舵机线束。
