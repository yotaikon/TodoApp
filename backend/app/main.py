from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import init_db
from .api import todos

# 创建FastAPI应用
app = FastAPI(
    title="待办事项API",
    description="一个现代化的待办事项管理API",
    version="1.0.0"
)

# 配置CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 在生产环境中应该指定具体的域名
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 包含路由
app.include_router(todos.router)

# 根路径
@app.get("/")
def read_root():
    return {
        "message": "欢迎使用待办事项API",
        "version": "1.0.0",
        "docs": "/docs",
        "redoc": "/redoc"
    }

# 健康检查
@app.get("/health")
def health_check():
    return {"status": "healthy"}

# 启动时初始化数据库
@app.on_event("startup")
async def startup_event():
    init_db()
    print("数据库已初始化")

if __name__ == "__main__":
    print("程序开始运行")
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000) 