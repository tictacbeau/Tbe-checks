@echo off
REM ================================================================================
REM Check Parser - Portable Launcher
REM This launcher runs the application with all portable dependencies
REM No installation required - just run from flash drive!
REM ================================================================================

SETLOCAL EnableDelayedExpansion

REM Get the directory where this batch file is located
SET "APP_DIR=%~dp0"
cd /d "%APP_DIR%"

REM Set window title
title Check Parser - Portable

REM ================================================================================
REM Configure Portable Paths
REM ================================================================================

REM Portable Python
SET "PYTHON_HOME=%APP_DIR%portable_python"
SET "PYTHON_EXE=%PYTHON_HOME%\python.exe"

REM Portable Tesseract OCR
SET "TESSERACT_HOME=%APP_DIR%portable_tesseract"
SET "TESSERACT_EXE=%TESSERACT_HOME%\tesseract.exe"

REM Portable Poppler
SET "POPPLER_HOME=%APP_DIR%portable_poppler"
SET "POPPLER_BIN=%POPPLER_HOME%\Library\bin"

REM Add all portable tools to PATH
SET "PATH=%PYTHON_HOME%;%PYTHON_HOME%\Scripts;%TESSERACT_HOME%;%POPPLER_BIN%;%PATH%"

REM Set Tesseract data path
SET "TESSDATA_PREFIX=%TESSERACT_HOME%\tessdata"

REM ================================================================================
REM Verify Dependencies
REM ================================================================================

echo.
echo ================================================================================
echo                         CHECK PARSER - PORTABLE
echo ================================================================================
echo.

REM Check Python
if not exist "%PYTHON_EXE%" (
    echo [ERROR] Portable Python not found!
    echo Expected location: %PYTHON_HOME%
    echo.
    echo Please run SETUP_PORTABLE.bat first to set up the portable environment.
    echo.
    pause
    exit /b 1
)

REM Check Tesseract
if not exist "%TESSERACT_EXE%" (
    echo [WARNING] Portable Tesseract not found!
    echo Expected location: %TESSERACT_HOME%
    echo.
    echo OCR functionality may not work properly.
    echo Please run SETUP_PORTABLE.bat to download Tesseract.
    echo.
)

REM Check Poppler
if not exist "%POPPLER_BIN%\pdfinfo.exe" (
    echo [WARNING] Portable Poppler not found!
    echo Expected location: %POPPLER_HOME%
    echo.
    echo PDF processing may not work properly.
    echo Please run SETUP_PORTABLE.bat to download Poppler.
    echo.
)

REM ================================================================================
REM Launch Application
REM ================================================================================

echo Starting Check Parser...
echo.

REM Check if launcher.py exists
if not exist "launcher.py" (
    echo [ERROR] launcher.py not found!
    echo Please ensure all application files are present.
    pause
    exit /b 1
)

REM Launch the GUI
"%PYTHON_EXE%" launcher.py

REM Check exit code
if errorlevel 1 (
    echo.
    echo [ERROR] Application exited with error code %errorlevel%
    echo.
    echo Check the log file: check_parsing.log
    echo.
    pause
)

exit /b 0
