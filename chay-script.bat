@echo off
cd /d "%~dp0"
set "BL="
for /d %%D in ("%ProgramFiles%\Blender Foundation\Blender *") do if exist "%%D\blender.exe" set "BL=%%D\blender.exe"
if not defined BL (
  echo Khong tim thay Blender trong "%ProgramFiles%\Blender Foundation".
  pause
  exit /b 1
)
set "S=%~1"
if not defined S set "S=%~dp0script-blender\tao_nghe_con.py"
echo Dang chay %S%
"%BL%" --background --factory-startup --python-exit-code 1 --python "%S%"
if errorlevel 1 (echo CO LOI, xem thong bao o tren.) else (echo Xong. Trang xem se tu cap nhat.)
pause
