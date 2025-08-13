# 前端启动脚本
Write-Host "正在启动前端服务..." -ForegroundColor Green

# 切换到前端目录
Set-Location ".\front"

# 启动前端服务
Write-Host "启动命令: npm run dev" -ForegroundColor Yellow
npm run dev 