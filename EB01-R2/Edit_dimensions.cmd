@echo off
setlocal
cd /d "%~dp0"
where uv >nul 2>nul
if errorlevel 1 (
 echo Install uv or follow the Python instructions in START_HERE.html.
 pause
 exit /b 1
)
uv run --no-project --python 3.12 --with-requirements requirements.txt python editor.py
if errorlevel 1 pause
