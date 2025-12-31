@echo off
REM Force open browser to Next.js frontend
REM This is a simple fallback if auto-open.js doesn't work

echo.
echo Opening browser to http://localhost:3001...
echo.

start http://localhost:3001

echo.
echo Browser should open now!
echo If not, manually navigate to: http://localhost:3001
echo.

pause
