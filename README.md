# 📝 待办事项应用

一个现代化的待办事项管理应用，采用前后端分离架构，提供完整的任务管理功能。

## 🚀 技术栈

### 后端
- **Python 3.13** + **FastAPI 0.88.0**
- **SQLAlchemy 2.0.23** + **SQLite**
- **Pydantic 1.10.13** 数据验证

### 前端
- **React 18.2.0** + **TypeScript 5.2.2**
- **Vite 5.0.8** 构建工具
- **Axios 1.6.0** HTTP客户端

## 📁 项目结构

```
TodoApp01/
├── backend/                 # 后端服务
│   ├── app/
│   │   ├── main.py         # FastAPI应用入口
│   │   ├── database.py     # 数据库配置
│   │   ├── models.py       # 数据模型
│   │   ├── schemas.py      # Pydantic模式
│   │   └── api/
│   │       └── todos.py    # API路由
│   ├── requirements.txt    # Python依赖
│   ├── test_api.py        # API测试
│   └── README.md          # 后端文档
├── front/                  # 前端应用
│   ├── src/
│   │   ├── components/    # React组件
│   │   ├── services/      # API服务
│   │   ├── types/         # TypeScript类型
│   │   ├── styles/        # CSS样式
│   │   ├── App.tsx        # 主应用
│   │   └── main.tsx       # 入口文件
│   ├── package.json       # Node.js依赖
│   └── README.md          # 前端文档
├── 技术架构文档.md        # 技术架构说明
└── README.md              # 项目总览
```

## ✨ 功能特性

### 🎯 核心功能
- ✅ **添加待办事项**: 输入框 + 添加按钮
- ✅ **标记完成/取消**: 复选框切换状态
- ✅ **删除单个**: 删除按钮确认删除
- ✅ **筛选功能**: 全部/未完成/已完成
- ✅ **批量删除**: 清除已完成/清除全部
- ✅ **实时统计**: 显示总数、已完成、未完成

### 🎨 用户体验
- ✅ **现代UI设计**: 渐变背景、圆角卡片、阴影效果
- ✅ **响应式布局**: 适配桌面和移动设备
- ✅ **动画效果**: 滑入动画、悬停效果、按钮反馈
- ✅ **加载状态**: 加载动画、禁用状态
- ✅ **错误处理**: 错误提示、网络错误处理
- ✅ **确认对话框**: 删除操作确认

## 🚀 快速开始

### 1. 克隆项目
```bash
git clone <repository-url>
cd TodoApp01
```

### 2. 启动后端服务
```bash
cd backend
# 安装Python依赖
.\Scripts\pip3.exe install -r requirements.txt

# 启动后端服务
.\Scripts\uvicorn.exe app.main:app --reload --host 127.0.0.1 --port 8000
```

### 3. 启动前端应用
```bash
cd front
# 安装Node.js依赖
npm install

# 启动开发服务器
npm run dev
```

### 4. 访问应用
- **前端应用**: http://localhost:3000
- **后端API**: http://localhost:8000
- **API文档**: http://localhost:8000/docs

## 📚 API接口

### 基础信息
- **Base URL**: `http://localhost:8000`
- **API版本**: v1
- **Content-Type**: `application/json`

### 接口列表
- `GET /api/v1/todos/` - 获取待办事项列表
- `POST /api/v1/todos/` - 创建待办事项
- `PUT /api/v1/todos/{id}` - 更新待办事项
- `DELETE /api/v1/todos/{id}` - 删除单个待办事项
- `DELETE /api/v1/todos/completed` - 批量删除已完成的
- `DELETE /api/v1/todos/all` - 删除所有待办事项

## 🗄️ 数据库

### 表结构
```sql
CREATE TABLE todos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    completed BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## 🧪 测试

### 后端测试
```bash
cd backend
python test_api.py
```

### 前端测试
```bash
cd front
npm run lint
npx tsc --noEmit
```

## 🎨 界面预览

### 主要界面元素
1. **标题栏**: 应用标题和图标
2. **输入表单**: 添加新待办事项
3. **统计信息**: 显示总数、已完成、未完成
4. **筛选按钮**: 全部/未完成/已完成
5. **批量操作**: 清除已完成/清除全部
6. **待办列表**: 显示所有待办事项
7. **操作按钮**: 完成/删除按钮

### 响应式设计
- **桌面端**: 最大宽度800px，居中显示
- **移动端**: 自适应布局，垂直排列
- **平板端**: 中等屏幕优化布局

## 🔧 开发指南

### 后端开发
- 使用 FastAPI 框架
- SQLAlchemy ORM 操作数据库
- Pydantic 进行数据验证
- 完整的错误处理机制

### 前端开发
- React 18 + TypeScript
- 组件化开发
- 响应式设计
- 现代化的UI/UX

### 代码规范
- TypeScript 类型安全
- ESLint 代码检查
- 组件单一职责
- 错误处理完善

## 🚀 部署

### 开发环境
- 后端: `uvicorn app.main:app --reload`
- 前端: `npm run dev`

### 生产环境
- 后端: 使用 Gunicorn 或 Docker
- 前端: `npm run build` 生成静态文件

## 📝 开发日志

### v1.0.0 (2024-01-01)
- ✅ 完成后端API开发
- ✅ 完成前端界面开发
- ✅ 实现所有核心功能
- ✅ 添加完整的文档
- ✅ 响应式设计支持

## 🤝 贡献指南

1. Fork 项目
2. 创建功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 创建 Pull Request

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情

## 📞 支持

如有问题或建议，请：
- 提交 [Issue](../../issues)
- 联系开发团队
- 查看 [技术架构文档](技术架构文档.md)

---

**开发团队**: TodoApp开发组  
**版本**: v1.0.0  
**最后更新**: 2024-01-01 