@echo off
REM Check Parser - Windows Launcher
REM This batch file launches the Check Parser GUI

cd /d "%~dp0"

REM Check if virtual environment exists
if exist "venv\Scripts\activate.bat" (
    call venv\Scripts\activate.bat
    python launcher.py
) else (
    REM Try running with system Python
    python launcher.py
)

pause
