# 学生信息管理系统

## 项目介绍

本项目是一个基于Vue 3和Flask的学生信息管理系统，用于管理学生的基本信息，包括新增、查询、修改、删除学生信息，以及学生信息统计和数据可视化。

## 技术栈

- **前端**：Vue 3 + Element Plus + Vue Router + Axios
- **后端**：Flask + SQLite
- **数据库**：SQLite（本地文件数据库）

## 项目结构

```
PythonProject1212/
├── backend/            # 后端代码
│   ├── app.py          # Flask应用主文件
│   ├── init_db.py      # 数据库初始化文件
│   ├── requirements.txt # 后端依赖
│   └── student_management.db # SQLite数据库文件
├── frontend/           # 前端代码
│   ├── public/         # 静态资源
│   ├── src/            # 源代码
│   │   ├── components/ # 组件
│   │   ├── views/      # 页面
│   │   ├── router/     # 路由
│   │   ├── api/        # API请求
│   │   ├── App.vue     # 根组件
│   │   └── main.js     # 入口文件
│   ├── index.html      # HTML入口
│   ├── package.json    # 前端依赖
│   └── vite.config.js  # Vite配置
└── README.md           # 项目说明文档
```

## 功能模块

1. **登录模块**：用户登录和权限管理
2. **学生管理模块**：学生信息的增删改查
3. **统计分析模块**：学生信息统计和数据可视化

## 运行步骤

### 1. 前端运行

1. 进入前端目录
   ```bash
   cd frontend
   ```

2. 安装依赖
   ```bash
   npm install
   ```

3. 启动开发服务器
   ```bash
   npm run dev
   ```

4. 访问地址：http://localhost:3000

### 2. 后端运行（可选）

1. 进入后端目录
   ```bash
   cd backend
   ```

2. 安装依赖
   ```bash
   pip install Flask Flask-CORS
   ```

3. 初始化数据库
   ```bash
   python init_db.py
   ```

4. 启动后端服务器
   ```bash
   python app.py
   ```

5. 后端API地址：http://localhost:5000

## 登录信息

- 用户名：admin
- 密码：admin123

## 功能说明

1. **登录页面**：输入用户名和密码进行登录
2. **学生管理页面**：
   - 查看学生列表
   - 新增学生信息
   - 编辑学生信息
   - 删除学生信息
   - 搜索学生信息
3. **统计分析页面**：
   - 总学生数统计
   - 男女比例统计
   - 平均年龄统计
   - 专业分布统计

## 注意事项

1. 本项目使用SQLite数据库，数据存储在本地文件中
2. 前端默认使用模拟数据，如需使用后端API，请修改前端代码中的API调用
3. 本项目仅用于学习和教学目的，实际生产环境需要添加更多安全措施

## 项目特点

1. 界面美观整洁，使用Element Plus组件库
2. 功能完整，包含学生信息的全生命周期管理
3. 响应式设计，适配不同屏幕尺寸
4. 代码结构清晰，注释齐全
5. 支持本地部署和运行

## 后续优化方向

1. 添加更多数据验证和错误处理
2. 实现用户权限分级管理
3. 添加更多统计分析图表
4. 优化数据库性能
5. 添加导出和导入功能
