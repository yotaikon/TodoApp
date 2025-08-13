# 待办事项应用调试指南

## 常见错误及解决方案

### 1. 后端服务无法启动

**错误现象：**
- `TypeError: ForwardRef._evaluate() missing 1 required keyword-only argument: 'recursive_guard'`
- 端口8000被占用
- 数据库初始化失败

**解决方案：**
```bash
# 检查Python版本
python --version

# 重新安装依赖
cd backend
pip install -r requirements.txt

# 启动后端服务
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 2. 前端无法启动

**错误现象：**
- `npm run dev` 失败
- 依赖安装错误
- TypeScript编译错误

**解决方案：**
```bash
# 进入前端目录
cd front

# 清理并重新安装依赖
rm -rf node_modules package-lock.json
npm install

# 启动开发服务器
npm run dev
```

### 3. 前后端连接失败

**错误现象：**
- 前端显示"网络错误，请检查后端服务是否运行"
- API请求返回404或500错误

**解决方案：**
1. 确保后端服务在8000端口运行
2. 检查vite.config.ts中的代理配置
3. 确认API路径正确（已修复为/api）

### 4. 数据库问题

**错误现象：**
- 数据库文件不存在
- 表结构错误

**解决方案：**
```bash
# 删除现有数据库文件
cd backend
rm -f todos.db

# 重新启动后端服务（会自动创建数据库）
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## 调试步骤

### 步骤1：检查后端状态
```bash
# 检查后端是否运行
curl http://localhost:8000/health

# 检查API文档
curl http://localhost:8000/docs
```

### 步骤2：检查前端状态
```bash
# 检查前端是否运行
curl http://localhost:3000

# 检查网络请求
# 在浏览器开发者工具中查看Network标签
```

### 步骤3：测试API接口
```bash
# 创建待办事项
curl -X POST http://localhost:8000/api/todos/ \
  -H "Content-Type: application/json" \
  -d '{"title": "测试任务"}'

# 获取待办事项列表
curl http://localhost:8000/api/todos/
```

## 日志查看

### 后端日志
后端服务启动时会显示：
- 数据库初始化状态
- 服务启动信息
- API请求日志

### 前端日志
在浏览器控制台中查看：
- JavaScript错误
- 网络请求状态
- React组件错误

## 常见问题排查

1. **CORS错误**：后端已配置CORS中间件，允许所有来源
2. **端口冲突**：确保8000和3000端口未被占用
3. **依赖版本冲突**：使用requirements.txt和package.json中的指定版本
4. **文件权限问题**：确保有读写数据库文件的权限

## 联系支持

如果问题仍然存在，请提供：
1. 错误信息截图
2. 控制台日志
3. 网络请求状态
4. 操作系统和Node.js/Python版本信息 