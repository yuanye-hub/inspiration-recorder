@echo off
echo 启动灵感记录助手...

REM 检查Python
python --version >nul 2>&1
if errorlevel 1 (
    echo 未找到Python，请先安装Python 3.9+
    pause
    exit /b 1
)

REM 检查Node.js
node --version >nul 2>&1
if errorlevel 1 (
    echo 未找到Node.js，请先安装Node.js 16+
    pause
    exit /b 1
)

echo.
echo 启动后端服务...
cd backend

if not exist venv (
    echo 创建Python虚拟环境...
    python -m venv venv
)

call venv\Scripts\activate.bat

if not exist venv\installed (
    echo 安装后端依赖...
    pip install -r requirements.txt
    echo. > venv\installed
)

start "Backend" cmd /k "uvicorn app.main:app --reload"

cd ..
timeout /t 3 /nobreak >nul

echo.
echo 启动前端服务...
cd frontend

if not exist node_modules (
    echo 安装前端依赖...
    call npm install
)

start "Frontend" cmd /k "npm run dev"

cd ..

echo.
echo 服务启动成功！
echo 后端API: http://localhost:8000
echo 前端界面: http://localhost:3000
echo API文档: http://localhost:8000/docs
echo.
echo 关闭此窗口不会停止服务，请在各自的窗口中按Ctrl+C停止
pause
