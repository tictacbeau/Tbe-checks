@echo off
REM Simple wrapper to run BUILD.ps1 PowerShell script
REM Double-click this file to build the PDF Merger executable

echo.
echo Starting build process...
echo.

powershell.exe -ExecutionPolicy Bypass -File "%~dp0BUILD.ps1"

pause
