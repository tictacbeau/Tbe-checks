@echo off
REM ================================================================================
REM Check Parser - Portable Setup Script
REM This script helps you set up the portable environment
REM ================================================================================

SETLOCAL EnableDelayedExpansion

SET "APP_DIR=%~dp0"
cd /d "%APP_DIR%"

title Check Parser - Portable Setup

echo ================================================================================
echo              CHECK PARSER - PORTABLE ENVIRONMENT SETUP
echo ================================================================================
echo.
echo This script will guide you through setting up the portable environment.
echo.
echo You will need to download the following portable packages:
echo   1. Portable Python (WinPython or Python Embedded)
echo   2. Portable Tesseract OCR
echo   3. Portable Poppler
echo.
echo Total size: ~500-800 MB
echo.
pause
echo.

REM ================================================================================
REM Create Directory Structure
REM ================================================================================

echo Creating portable directories...
if not exist "portable_python" mkdir "portable_python"
if not exist "portable_tesseract" mkdir "portable_tesseract"
if not exist "portable_poppler" mkdir "portable_poppler"
if not exist "temp_downloads" mkdir "temp_downloads"
echo Done!
echo.

REM ================================================================================
REM Python Setup
REM ================================================================================

echo ================================================================================
echo STEP 1: Portable Python Setup
echo ================================================================================
echo.

if exist "portable_python\python.exe" (
    echo [OK] Portable Python already installed!
    for /f "delims=" %%i in ('"portable_python\python.exe" --version 2^>^&1') do set PYTHON_VER=%%i
    echo Version: !PYTHON_VER!
) else (
    echo Portable Python not found.
    echo.
    echo Option 1: Python Embedded Distribution (Recommended - 25 MB)
    echo   Download from: https://www.python.org/downloads/windows/
    echo   Look for "Windows embeddable package (64-bit)"
    echo   Latest: https://www.python.org/ftp/python/3.11.8/python-3.11.8-embed-amd64.zip
    echo.
    echo Option 2: WinPython (Full featured - 300 MB)
    echo   Download from: https://winpython.github.io/
    echo.
    echo INSTRUCTIONS:
    echo   1. Download one of the above Python packages
    echo   2. Extract the contents to: %APP_DIR%portable_python\
    echo   3. Run this script again
    echo.
    echo Press any key when you've extracted Python to portable_python folder...
    pause > nul

    REM Check again
    if exist "portable_python\python.exe" (
        echo [OK] Portable Python found!
    ) else (
        echo [WARNING] Python still not found. Please extract to portable_python folder.
    )
)

echo.

REM ================================================================================
REM Install Python Dependencies
REM ================================================================================

if exist "portable_python\python.exe" (
    echo Installing Python dependencies...
    echo.

    REM Get pip for embedded Python if needed
    if not exist "portable_python\Scripts\pip.exe" (
        if not exist "portable_python\Lib\site-packages\pip" (
            echo Setting up pip...
            portable_python\python.exe -m ensurepip --default-pip
        )
    )

    REM Install requirements
    if exist "requirements.txt" (
        echo Installing from requirements.txt...
        portable_python\python.exe -m pip install --upgrade pip
        portable_python\python.exe -m pip install -r requirements.txt --target portable_python\Lib\site-packages
        echo Done!
    ) else (
        echo [WARNING] requirements.txt not found!
    )
) else (
    echo [SKIP] Python not installed yet.
)

echo.
pause

REM ================================================================================
REM Tesseract Setup
REM ================================================================================

echo.
echo ================================================================================
echo STEP 2: Portable Tesseract OCR Setup
echo ================================================================================
echo.

if exist "portable_tesseract\tesseract.exe" (
    echo [OK] Portable Tesseract already installed!
    for /f "delims=" %%i in ('"portable_tesseract\tesseract.exe" --version 2^>^&1') do (
        echo Version: %%i
        goto :tesseract_done
    )
    :tesseract_done
) else (
    echo Tesseract not found.
    echo.
    echo Download Portable Tesseract:
    echo   URL: https://digi.bib.uni-mannheim.de/tesseract/
    echo   File: tesseract-ocr-w64-setup-5.3.3.20231005.exe (portable installer)
    echo.
    echo Alternative - UB Mannheim Repository:
    echo   https://github.com/UB-Mannheim/tesseract/wiki
    echo.
    echo INSTRUCTIONS:
    echo   1. Download the Tesseract installer
    echo   2. Run the installer
    echo   3. During installation, choose custom location:
    echo      %APP_DIR%portable_tesseract
    echo   4. Make sure to install "Tesseract" and "English language data"
    echo.
    echo OR extract manually:
    echo   1. Install Tesseract normally on any PC
    echo   2. Copy the entire installation folder to portable_tesseract\
    echo      (usually from C:\Program Files\Tesseract-OCR)
    echo.
    echo Press any key when you've set up Tesseract...
    pause > nul

    if exist "portable_tesseract\tesseract.exe" (
        echo [OK] Tesseract found!
    ) else (
        echo [WARNING] Tesseract still not found.
    )
)

echo.
pause

REM ================================================================================
REM Poppler Setup
REM ================================================================================

echo.
echo ================================================================================
echo STEP 3: Portable Poppler Setup
echo ================================================================================
echo.

if exist "portable_poppler\Library\bin\pdfinfo.exe" (
    echo [OK] Portable Poppler already installed!
    for /f "delims=" %%i in ('"portable_poppler\Library\bin\pdfinfo.exe" -v 2^>^&1') do (
        echo Version: %%i
        goto :poppler_done
    )
    :poppler_done
) else (
    echo Poppler not found.
    echo.
    echo Download Portable Poppler:
    echo   URL: https://github.com/oschwartz10612/poppler-windows/releases
    echo   File: Release-XX.XX.X-X.zip (Latest release)
    echo   Example: Release-24.02.0-0.zip
    echo.
    echo INSTRUCTIONS:
    echo   1. Download the latest Release ZIP file
    echo   2. Extract the contents to: %APP_DIR%portable_poppler\
    echo   3. Ensure the folder structure is:
    echo      portable_poppler\Library\bin\pdfinfo.exe
    echo.
    echo Press any key when you've extracted Poppler...
    pause > nul

    if exist "portable_poppler\Library\bin\pdfinfo.exe" (
        echo [OK] Poppler found!
    ) else (
        echo [WARNING] Poppler still not found.
    )
)

echo.

REM ================================================================================
REM Verification
REM ================================================================================

echo ================================================================================
echo SETUP VERIFICATION
echo ================================================================================
echo.

SET "ALL_OK=1"

REM Check Python
if exist "portable_python\python.exe" (
    echo [OK] Portable Python: Found
) else (
    echo [MISSING] Portable Python: Not found
    SET "ALL_OK=0"
)

REM Check Tesseract
if exist "portable_tesseract\tesseract.exe" (
    echo [OK] Tesseract OCR: Found
) else (
    echo [MISSING] Tesseract OCR: Not found
    SET "ALL_OK=0"
)

REM Check Poppler
if exist "portable_poppler\Library\bin\pdfinfo.exe" (
    echo [OK] Poppler: Found
) else (
    echo [MISSING] Poppler: Not found
    SET "ALL_OK=0"
)

REM Check Python packages
if exist "portable_python\Lib\site-packages\cv2" (
    echo [OK] Python packages: Installed
) else (
    echo [MISSING] Python packages: Not installed
    SET "ALL_OK=0"
)

echo.

if "%ALL_OK%"=="1" (
    echo ================================================================================
    echo                           SETUP COMPLETE!
    echo ================================================================================
    echo.
    echo All portable dependencies are installed and ready!
    echo.
    echo You can now run the application by double-clicking:
    echo   RUN_PORTABLE.bat
    echo.
    echo This folder can be copied to a flash drive and run on any Windows PC!
    echo No installation required!
    echo.
) else (
    echo ================================================================================
    echo                        SETUP INCOMPLETE
    echo ================================================================================
    echo.
    echo Some dependencies are missing. Please follow the instructions above
    echo and run this script again.
    echo.
    echo For detailed instructions, see: PORTABLE_README.md
    echo.
)

echo Press any key to exit...
pause > nul
