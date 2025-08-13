# 后端启动脚本
Write-Host "正在启动后端服务..." -ForegroundColor Green

# 切换到后端目录
Set-Location ".\backend"

# 启动后端服务
Write-Host "启动命令: .\Scripts\uvicorn.exe app.main:app --reload --host 0.0.0.0 --port 8000" -ForegroundColor Yellow
.\Scripts\uvicorn.exe app.main:app --reload --host 0.0.0.0 --port 8000 