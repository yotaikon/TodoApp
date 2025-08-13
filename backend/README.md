# 待办事项应用 - 后端服务

## 📋 项目简介

这是一个基于 FastAPI 和 SQLite 的现代化待办事项管理后端服务，提供完整的 RESTful API 接口。

## 🚀 技术栈

- **Python**: 3.8+
- **FastAPI**: 现代化、高性能的 Web 框架
- **SQLAlchemy**: ORM 框架
- **Pydantic**: 数据验证和序列化
- **SQLite**: 轻量级数据库
- **Uvicorn**: ASGI 服务器

## 📁 项目结构

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI 应用入口
│   ├── database.py          # 数据库配置
│   ├── models.py            # 数据模型
│   ├── schemas.py           # Pydantic 模式
│   └── api/
│       ├── __init__.py
│       └── todos.py         # 待办事项 API 路由
├── requirements.txt         # Python 依赖
├── test_api.py             # API 测试脚本
├── todo.db                 # SQLite 数据库文件（自动生成）
└── README.md               # 项目文档
```

## 🛠️ 安装和运行

### 1. 环境要求

- Python 3.8 或更高版本
- pip 包管理器

### 2. 安装依赖

```bash
cd backend
pip install -r requirements.txt
```

### 3. 启动服务

```bash
# 开发模式启动
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# 或者直接运行
python -m app.main
```

### 4. 访问服务

- **API 文档**: http://localhost:8000/docs
- **ReDoc 文档**: http://localhost:8000/redoc
- **健康检查**: http://localhost:8000/health
- **根路径**: http://localhost:8000/

## 📚 API 接口文档

### 基础信息

- **Base URL**: `http://localhost:8000`
- **Content-Type**: `application/json`
- **API 版本**: v1

### 接口列表

#### 1. 获取待办事项列表

```http
GET /api/v1/todos
```

**查询参数**:
- `status` (可选): `all` | `completed` | `pending`

**响应示例**:
```json
{
    "success": true,
    "data": [
        {
            "id": 1,
            "title": "学习 React",
            "completed": false,
            "created_at": "2024-01-01T10:00:00",
            "updated_at": "2024-01-01T10:00:00"
        }
    ],
    "total": 1
}
```

#### 2. 创建待办事项

```http
POST /api/v1/todos
```

**请求体**:
```json
{
    "title": "新的待办事项"
}
```

**响应示例**:
```json
{
    "success": true,
    "data": {
        "id": 2,
        "title": "新的待办事项",
        "completed": false,
        "created_at": "2024-01-01T10:00:00",
        "updated_at": "2024-01-01T10:00:00"
    }
}
```

#### 3. 更新待办事项

```http
PUT /api/v1/todos/{id}
```

**请求体**:
```json
{
    "title": "更新的标题",
    "completed": true
}
```

#### 4. 删除单个待办事项

```http
DELETE /api/v1/todos/{id}
```

#### 5. 批量删除已完成的待办事项

```http
DELETE /api/v1/todos/completed
```

#### 6. 删除所有待办事项

```http
DELETE /api/v1/todos/all
```

## 🧪 测试

### 运行测试

```bash
# 确保服务正在运行
python test_api.py
```

### 测试内容

- ✅ 健康检查
- ✅ 创建待办事项
- ✅ 获取待办事项列表
- ✅ 筛选待办事项
- ✅ 更新待办事项
- ✅ 删除单个待办事项
- ✅ 批量删除已完成待办事项
- ✅ 删除所有待办事项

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

### 数据库文件

- 数据库文件: `todo.db`
- 位置: `backend/todo.db`
- 类型: SQLite

## 🔧 开发

### 代码结构说明

#### `app/main.py`
- FastAPI 应用主文件
- 配置 CORS 中间件
- 注册路由
- 启动事件处理

#### `app/database.py`
- 数据库连接配置
- SQLAlchemy 引擎和会话
- 数据库依赖注入

#### `app/models.py`
- SQLAlchemy 数据模型
- 定义数据库表结构

#### `app/schemas.py`
- Pydantic 数据验证模式
- 请求和响应数据格式定义

#### `app/api/todos.py`
- 待办事项相关的 API 路由
- 实现所有 CRUD 操作

### 添加新功能

1. 在 `app/models.py` 中添加数据模型
2. 在 `app/schemas.py` 中添加 Pydantic 模式
3. 在 `app/api/` 目录下创建新的路由文件
4. 在 `app/main.py` 中注册新路由

## 🚀 部署

### 开发环境

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 生产环境

```bash
# 使用 Gunicorn
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000

# 或使用 Docker
docker build -t todo-backend .
docker run -p 8000:8000 todo-backend
```

## 🔒 安全考虑

- 输入验证和清理
- SQL 注入防护
- CORS 配置
- 错误处理

## 📝 日志

应用启动时会自动初始化数据库，控制台会显示：
```
数据库已初始化
```

## 🤝 贡献

1. Fork 项目
2. 创建功能分支
3. 提交更改
4. 推送到分支
5. 创建 Pull Request

## 📄 许可证

MIT License

## 📞 支持

如有问题，请提交 Issue 或联系开发团队。

---

**版本**: 1.0.0  
**最后更新**: 2024-01-01 