# 一键启动脚本
Write-Host "=== 待办事项应用启动脚本 ===" -ForegroundColor Cyan
Write-Host ""

# 检查后端依赖
Write-Host "检查后端依赖..." -ForegroundColor Yellow
if (Test-Path ".\backend\Scripts\uvicorn.exe") {
    Write-Host "✅ 后端依赖已安装" -ForegroundColor Green
} else {
    Write-Host "❌ 后端依赖未安装，请先运行: cd backend && .\Scripts\pip.exe install -r requirements.txt" -ForegroundColor Red
    exit 1
}

# 检查前端依赖
Write-Host "检查前端依赖..." -ForegroundColor Yellow
if (Test-Path ".\front\node_modules") {
    Write-Host "✅ 前端依赖已安装" -ForegroundColor Green
} else {
    Write-Host "❌ 前端依赖未安装，请先运行: cd front && npm install" -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "=== 启动说明 ===" -ForegroundColor Cyan
Write-Host "1. 在第一个PowerShell窗口中运行: .\start_backend.ps1" -ForegroundColor White
Write-Host "2. 在第二个PowerShell窗口中运行: .\start_frontend.ps1" -ForegroundColor White
Write-Host "3. 或者分别运行以下命令:" -ForegroundColor White
Write-Host "   后端: cd backend && .\Scripts\uvicorn.exe app.main:app --reload --host 0.0.0.0 --port 8000" -ForegroundColor Gray
Write-Host "   前端: cd front && npm run dev" -ForegroundColor Gray
Write-Host ""
Write-Host "启动成功后访问:" -ForegroundColor Cyan
Write-Host "   前端: http://localhost:3000" -ForegroundColor White
Write-Host "   后端API文档: http://localhost:8000/docs" -ForegroundColor White
Write-Host "" 