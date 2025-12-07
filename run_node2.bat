@echo off
REM 以管理员身份运行NODE2的辅助脚本
REM 注意：此脚本需要以管理员身份运行

echo Starting NODE2 components...
echo.

REM 检查管理员权限
net session >nul 2>&1
if %errorLevel% neq 0 (
    echo ERROR: This script must be run as Administrator!
    echo Please right-click and select "Run as administrator"
    pause
    exit /b 1
)

REM 设置NODE2 IP地址（从config.txt读取或使用默认值）
set NODE2_IP=10.20.192.149

REM 启动sniffICMP.py（在后台）
echo Starting sniffICMP.py...
start "sniffICMP" python sniffICMP.py

REM 等待一下让sniffICMP启动
timeout /t 2 /nobreak >nul

REM 启动sendICMP.py（在后台）
echo Starting sendICMP.py...
start "sendICMP" python sendICMP.py

REM 等待一下让sendICMP启动
timeout /t 2 /nobreak >nul

echo.
echo NODE2 Python scripts are running in background windows.
echo You can now run Node2.exe
echo.
echo Press any key to stop the Python scripts and exit...
pause >nul

REM 关闭Python脚本
taskkill /FI "WINDOWTITLE eq sniffICMP*" /T /F >nul 2>&1
taskkill /FI "WINDOWTITLE eq sendICMP*" /T /F >nul 2>&1

echo Scripts stopped.

