# 智慧教学平台 — 系统概要报告

## 1. 系统概述

智慧教学平台是一个面向计算机教学的综合管理平台，提供 Python 编程练习、软件测试题库、Selenium 自动化课程、在线编程环境及考试管理等功能。

## 2. 架构设计

采用前后端分离架构：

| 层级 | 技术 | 职责 |
|------|------|------|
| 前端 | Vue 3 + Vite | 组件化 SPA 界面 |
| 后端 | Flask Blueprint | REST API 模块化 |
| 数据 | JSON 文件 | 静态题库与课程数据 |
| 部署 | Docker 多阶段构建 | 生产环境一键部署 |

## 3. 后端模块

| 模块 | 路径 | 说明 |
|------|------|------|
| 统计 | `/api/stats` | 平台数据概览 |
| 练习 | `/api/exercises` | Python 练习题 |
| 项目 | `/api/projects` | 实践与课设项目 |
| 题库 | `/api/questions` | 软件测试题库 |
| 课程 | `/api/selenium` | Selenium 课程 |
| 代码 | `/api/code/run` | 在线代码执行 |
| 考试 | `/api/exams` | 考试 CRUD 与管理 |

## 4. 前端组件结构

```
src/
├── App.vue                 # 根组件（布局 + 路由切换）
├── components/
│   ├── layout/             # AppSidebar, AppHeader
│   ├── common/             # Toast, Modal, Pagination
│   ├── views/              # 7 个功能页面
│   └── selenium/           # VideoPlayerModal
├── api/                    # fetch 封装
├── composables/            # toast、navigate 注入
└── utils/                  # 工具函数
```

## 5. 数据规模

| 模块 | 数量 |
|------|------|
| Python 练习题 | 222 道 |
| 软件测试题 | 576 道 |
| 实践项目 | 15 个 |
| Selenium 视频 | 16 个 |

## 6. 部署信息

- 端口：`3128`
- 命令：`docker compose up -d --build`
- 访问：http://localhost:3128
