@echo off
cd /d "%~dp0..\.."
"C:\Program Files\Blender Foundation\Blender 5.3\blender.exe" -b --factory-startup --python-exit-code 1 -P script-blender\vn26\tour.py
if errorlevel 1 pause
