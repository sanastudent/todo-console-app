@echo off
REM Kill process using port 3001
REM Simple wrapper for kill-port.ps1

echo.
echo ========================================
echo   Killing Process on Port 3001
echo ========================================
echo.

powershell -ExecutionPolicy Bypass -File "%~dp0kill-port.ps1"

echo.
pause
