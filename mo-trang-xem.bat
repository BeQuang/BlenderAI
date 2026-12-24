@echo off
cd /d "%~dp0"
where node >nul 2>nul
if errorlevel 1 (
  echo Chua co Node.js. Hay cai ban LTS tai https://nodejs.org roi mo lai file nay.
  pause
  exit /b 1
)
node trang-xem\may-chu.mjs
pause
