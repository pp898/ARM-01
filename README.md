# ARM-01

一个基于 ROS 2 的小型双自由度机械臂学习与开发项目。

## 项目简介

ARM-01 是一个用于学习机器人学、运动学和机器人控制的个人项目。

项目从机械臂的 URDF 建模开始，逐步实现运动学计算、仿真和运动控制。

## 开发环境

- Windows 11
- WSL2
- Ubuntu 24.04
- ROS 2
- Python 3.12
- VS Code
- RViz2

## 当前进度

- [x] 搭建 ROS 2 开发环境
- [x] 创建双自由度机械臂 URDF 模型
- [x] 使用 RViz2 显示机械臂
- [x] 使用 Joint State Publisher GUI 控制关节
- [x] 实现基础正运动学计算
- [x] 配置 Git 和 GitHub 版本管理
- [ ] 实现逆运动学
- [ ] 实现 Python 程序控制机械臂运动
- [ ] 进一步完善机械臂模型

## 项目结构

```text
ARM-01/
├── src/
│   └── arm01_description/
│       ├── launch/
│       ├── rviz/
│       ├── scripts/
│       └── urdf/
├── .gitignore
└── README.md
```

## 项目目标

通过实际开发，逐步掌握：

- Python 编程
- ROS 2
- URDF 机器人建模
- 正运动学与逆运动学
- 机器人运动控制
- Git 版本管理

## Project Status

Currently under development.