# Changelog / 更新日志

本项目遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.0.0/) 风格记录重要变更。

## [v1.1.0] - 2026-12-18

### 整理与升级 / Repository Upgrade & Standardization
- 清理误提交的 Python 字节码缓存（`__pycache__/ZS_BOX.cpython-314.pyc`）与过期备份文件（`generate_expression_scripts.py.txt`）。
- 修复 `程序/Servo/Servo.ino` 中 `servoTypes[16]` 未初始化通道 14–15 及 `servoHoldPosition[16]` 仅初始化首元素的数组缺陷。
- 响应社区 Issue #1：在双语 README 中明确说明 `打印文件/仿生头.3mf` 为 Bambu Studio 8 盘打印排版工程文件，补充完整 16 路 PCA9685 舵机通道映射表、ESP32-S3 接线（SDA=IO8/SCL=IO9）与 `ZS_BOX.py` 上位机及 11 套表情脚本使用指南。
- 新增 `程序/ServoPY/requirements.txt`、`CONTRIBUTING.md`、`CHANGELOG.md`、`.gitignore`、`.gitattributes` 与 `.github/ISSUE_TEMPLATE/`。

## [v1.0.0] - 2025-12 / 2026-01

### 首次开源发布 / Initial Open-Source Release
- 完成 **具身感知头 (Embodied Perception Head)** 初始版本开源归档与基础文档发布。
