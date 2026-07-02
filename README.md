# 智慧教学平台

综合性教学管理平台，涵盖 Python 课程练习、软件测试题库、Selenium 自动化测试课程、云端编程环境及智能考试管理。

## 项目结构

```text
3128A/
├── backend/                         # Flask 后端 API
│   ├── app.py                       # 应用入口
│   ├── config.py                    # 路径配置
│   ├── data_store.py                # 数据加载
│   ├── routes/                      # API 路由模块
│   │   ├── exercises.py
│   │   ├── questions.py
│   │   ├── projects.py
│   │   ├── selenium.py
│   │   ├── code.py
│   │   ├── exams.py
│   │   └── stats.py
│   ├── data/                        # JSON 数据
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/                        # Vue 3 前端
│   ├── index.html
│   ├── package.json
│   ├── vite.config.js
│   └── src/
│       ├── App.vue
│       ├── api/                     # API 请求
│       ├── components/
│       │   ├── common/              # 公共组件
│       │   ├── layout/              # 布局组件
│       │   ├── views/               # 页面组件
│       │   └── selenium/            # Selenium 子组件
│       ├── composables/
│       └── utils/
├── docker-compose.yml
├── README.md
└── SystemSummaryReport.md
```

## 技术栈

- **后端**: Python Flask + Blueprint 模块化路由
- **前端**: Vue 3 + Vite 组件化 SPA
- **部署**: Docker 多阶段构建（Node 构建前端 + Python 运行后端）

## 部署

```bash
docker compose up -d --build
```

访问：http://localhost:3128

## 本地开发

**后端 API：**

```bash
pip install -r backend/requirements.txt
cd backend
python app.py
```

**前端（热更新，API 代理到 3128）：**

```bash
cd frontend
npm install
npm run dev
```

浏览器打开 http://localhost:5173

## 前端组件说明

| 组件 | 说明 |
|------|------|
| `AppSidebar.vue` | 左侧导航菜单 |
| `DashboardView.vue` | 数据概览 |
| `ExercisesView.vue` | Python 练习 |
| `ProjectsView.vue` | 实践项目 |
| `QuestionsView.vue` | 测试题库 |
| `SeleniumView.vue` | Selenium 课程 |
| `IdeView.vue` | 云端编程 |
| `ExamsView.vue` | 考试管理 |
