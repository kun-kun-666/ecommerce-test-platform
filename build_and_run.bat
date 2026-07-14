@echo off
echo ============================================
echo   电商系统自动化测试平台 - Docker部署脚本
echo ============================================
echo.

set DOCKER_PATH="C:\Program Files\Docker\Docker\resources\bin\docker.exe"
set DOCKER_COMPOSE_PATH="C:\Program Files\Docker\Docker\resources\bin\docker-compose.exe"

echo 1. 检查Docker是否安装...
%DOCKER_PATH% --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Docker未安装，请先安装Docker Desktop
    echo 下载地址: https://www.docker.com/products/docker-desktop/
    pause
    exit /b 1
)

echo 2. 构建Docker镜像...
%DOCKER_PATH% build -t ecommerce-test-platform .

echo.
echo 3. 运行测试容器...
%DOCKER_COMPOSE_PATH% up

echo.
echo 4. 测试完成！报告已保存到 reports/report.html
echo.
pause