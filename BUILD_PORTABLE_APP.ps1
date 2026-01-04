# ============================================================================
# CHECK PARSER - COMPLETE PORTABLE BUILDER
# ============================================================================
# This script downloads ALL dependencies and creates a 100% portable app
# Run this ONCE on your computer with internet, then copy to flash drive
# The flash drive will work on ANY Windows PC - no installation needed!
# ============================================================================

param(
    [string]$OutputPath = "CheckParser_Portable"
)

$ErrorActionPreference = "Stop"

# Color output
function Write-Step { param($msg) Write-Host "`n[STEP] $msg" -ForegroundColor Cyan }
function Write-OK { param($msg) Write-Host "[OK] $msg" -ForegroundColor Green }
function Write-Fail { param($msg) Write-Host "[FAIL] $msg" -ForegroundColor Red }
function Write-Info { param($msg) Write-Host "[INFO] $msg" -ForegroundColor Yellow }

$script:StepNumber = 0
function Step {
    param($msg)
    $script:StepNumber++
    Write-Host "`n========================================" -ForegroundColor Cyan
    Write-Host "STEP $script:StepNumber : $msg" -ForegroundColor Cyan
    Write-Host "========================================" -ForegroundColor Cyan
}

Clear-Host
Write-Host @"
╔════════════════════════════════════════════════════════════════════╗
║                                                                    ║
║          CHECK PARSER - PORTABLE FLASH DRIVE BUILDER               ║
║                                                                    ║
║     This script creates a 100% portable app with ALL dependencies  ║
║                                                                    ║
╚════════════════════════════════════════════════════════════════════╝

"@ -ForegroundColor Green

Write-Info "This will download and bundle:"
Write-Host "  • Python 3.11 Embedded (~25 MB)"
Write-Host "  • Tesseract OCR (~80 MB)"
Write-Host "  • Poppler PDF Tools (~20 MB)"
Write-Host "  • All Python packages (~100 MB)"
Write-Host "  • Application files"
Write-Host ""
Write-Info "Total download: ~225 MB"
Write-Info "Build time: ~5-10 minutes"
Write-Host ""
Write-Host "Output folder: $OutputPath" -ForegroundColor Yellow
Write-Host ""

$continue = Read-Host "Continue? (Y/N)"
if ($continue -ne 'Y' -and $continue -ne 'y') { exit 0 }

# ============================================================================
# STEP 1: Create directory structure
# ============================================================================
Step "Creating portable directory structure"

$dirs = @(
    $OutputPath,
    "$OutputPath\portable_python",
    "$OutputPath\portable_tesseract",
    "$OutputPath\portable_poppler",
    "$OutputPath\src",
    "$OutputPath\_temp"
)

foreach ($dir in $dirs) {
    if (!(Test-Path $dir)) {
        New-Item -ItemType Directory -Path $dir -Force | Out-Null
    }
}
Write-OK "Directory structure created"

# ============================================================================
# STEP 2: Copy application files
# ============================================================================
Step "Copying application files"

$appFiles = @(
    "launcher.py",
    "main.py",
    "requirements.txt"
)

foreach ($file in $appFiles) {
    if (Test-Path $file) {
        Copy-Item $file "$OutputPath\" -Force
        Write-OK "Copied $file"
    }
}

# Copy src folder
if (Test-Path "src") {
    Copy-Item "src\*" "$OutputPath\src\" -Recurse -Force
    Write-OK "Copied src folder"
}

# ============================================================================
# STEP 3: Download Python Embedded
# ============================================================================
Step "Downloading Python 3.11.8 Embedded"

$pythonUrl = "https://www.python.org/ftp/python/3.11.8/python-3.11.8-embed-amd64.zip"
$pythonZip = "$OutputPath\_temp\python.zip"

Write-Info "Downloading from: $pythonUrl"
try {
    $ProgressPreference = 'SilentlyContinue'
    Invoke-WebRequest -Uri $pythonUrl -OutFile $pythonZip -UseBasicParsing
    Write-OK "Downloaded Python"

    Write-Info "Extracting Python..."
    Expand-Archive -Path $pythonZip -DestinationPath "$OutputPath\portable_python" -Force
    Write-OK "Extracted Python"

    # Enable pip in embedded Python
    Write-Info "Enabling pip..."
    $pthFile = Get-ChildItem "$OutputPath\portable_python\*._pth" | Select-Object -First 1
    if ($pthFile) {
        $content = Get-Content $pthFile.FullName
        $content = $content -replace '#import site', 'import site'
        $content -replace '#import', 'import' | Set-Content $pthFile.FullName
        Write-OK "Configured Python"
    }

    # Download and install pip
    Write-Info "Installing pip..."
    $getPipUrl = "https://bootstrap.pypa.io/get-pip.py"
    $getPipPath = "$OutputPath\_temp\get-pip.py"
    Invoke-WebRequest -Uri $getPipUrl -OutFile $getPipPath -UseBasicParsing

    $pythonExe = "$OutputPath\portable_python\python.exe"
    & $pythonExe $getPipPath --no-warn-script-location 2>&1 | Out-Null
    Write-OK "Pip installed"

} catch {
    Write-Fail "Failed to download/extract Python: $_"
    exit 1
}

# ============================================================================
# STEP 4: Install Python packages
# ============================================================================
Step "Installing Python packages"

if (Test-Path "$OutputPath\requirements.txt") {
    Write-Info "Installing from requirements.txt..."
    $pythonExe = "$OutputPath\portable_python\python.exe"

    & $pythonExe -m pip install --upgrade pip --no-warn-script-location 2>&1 | Out-Null
    & $pythonExe -m pip install -r "$OutputPath\requirements.txt" --no-warn-script-location

    Write-OK "Python packages installed"
} else {
    Write-Fail "requirements.txt not found!"
}

# ============================================================================
# STEP 5: Download Tesseract OCR
# ============================================================================
Step "Downloading Tesseract OCR"

# Download portable Tesseract
$tessUrl = "https://digi.bib.uni-mannheim.de/tesseract/tesseract-ocr-w64-setup-5.3.3.20231005.exe"
$tessExe = "$OutputPath\_temp\tesseract-setup.exe"

Write-Info "Downloading from: $tessUrl"
try {
    Invoke-WebRequest -Uri $tessUrl -OutFile $tessExe -UseBasicParsing
    Write-OK "Downloaded Tesseract"

    # Extract using 7zip if available, otherwise run installer in silent mode
    Write-Info "Installing Tesseract..."

    # Convert to absolute path for installer
    $tessInstallPath = (Resolve-Path -Path $OutputPath).Path + "\portable_tesseract"

    # Run installer silently (note: /D= must be last argument and path cannot have quotes)
    $installArgs = "/S", "/D=$tessInstallPath"
    Start-Process -FilePath $tessExe -ArgumentList $installArgs -Wait -NoNewWindow

    Write-OK "Tesseract installed"

} catch {
    Write-Fail "Failed to download Tesseract: $_"
    Write-Info "You may need to install Tesseract manually to: $OutputPath\portable_tesseract"
}

# ============================================================================
# STEP 6: Download Poppler
# ============================================================================
Step "Downloading Poppler PDF Tools"

Write-Info "Getting latest Poppler release..."
try {
    $releases = Invoke-RestMethod -Uri "https://api.github.com/repos/oschwartz10612/poppler-windows/releases/latest"
    $asset = $releases.assets | Where-Object { $_.name -like "Release-*.zip" } | Select-Object -First 1

    if ($asset) {
        $popplerUrl = $asset.browser_download_url
        $popplerZip = "$OutputPath\_temp\poppler.zip"

        Write-Info "Downloading from: $popplerUrl"
        Invoke-WebRequest -Uri $popplerUrl -OutFile $popplerZip -UseBasicParsing
        Write-OK "Downloaded Poppler"

        Write-Info "Extracting Poppler..."
        # Extract to temp, then move contents (handles nested folder structure)
        $tempPoppler = "$OutputPath\_temp\poppler_extract"
        Expand-Archive -Path $popplerZip -DestinationPath $tempPoppler -Force

        # Find Library folder and move it
        $libraryFolder = Get-ChildItem -Path $tempPoppler -Recurse -Directory -Filter "Library" | Select-Object -First 1
        if ($libraryFolder) {
            Move-Item -Path $libraryFolder.FullName -Destination "$OutputPath\portable_poppler\" -Force
            Write-OK "Extracted Poppler"
        } else {
            # If no Library subfolder, move everything
            Move-Item -Path "$tempPoppler\*" -Destination "$OutputPath\portable_poppler\" -Force
            Write-OK "Extracted Poppler"
        }
    }
} catch {
    Write-Fail "Failed to download Poppler: $_"
    Write-Info "You may need to download manually from: https://github.com/oschwartz10612/poppler-windows/releases"
}

# ============================================================================
# STEP 7: Create launcher script
# ============================================================================
Step "Creating portable launcher"

$launcherContent = @'
@echo off
REM ============================================================================
REM CHECK PARSER - PORTABLE LAUNCHER
REM 100% Portable - No Installation Required!
REM ============================================================================

SETLOCAL EnableDelayedExpansion
SET "APP_DIR=%~dp0"
cd /d "%APP_DIR%"

title Check Parser - Portable Edition

REM Set up portable paths
SET "PATH=%APP_DIR%portable_python;%APP_DIR%portable_python\Scripts;%APP_DIR%portable_tesseract;%APP_DIR%portable_poppler\Library\bin;%PATH%"
SET "TESSDATA_PREFIX=%APP_DIR%portable_tesseract\tessdata"

REM Launch the application
"%APP_DIR%portable_python\python.exe" "%APP_DIR%launcher.py"

if errorlevel 1 (
    echo.
    echo Application exited with error. Check check_parsing.log for details.
    pause
)
'@

$launcherContent | Out-File "$OutputPath\RUN.bat" -Encoding ASCII
Write-OK "Created RUN.bat launcher"

# ============================================================================
# STEP 8: Create README for flash drive
# ============================================================================
Step "Creating flash drive README"

$readmeContent = @'
╔════════════════════════════════════════════════════════════════════╗
║                                                                    ║
║                CHECK PARSER - PORTABLE EDITION                     ║
║                                                                    ║
║                    100% Portable - No Install Needed!              ║
║                                                                    ║
╚════════════════════════════════════════════════════════════════════╝


HOW TO USE:
-----------

1. Double-click: RUN.bat

2. The Check Parser GUI will open

3. Add your check files (PDF, TIFF, images)

4. Choose output location for Excel file

5. Click "Process Checks"

6. Done! Excel file created with check data


WHAT IT DOES:
-------------

Extracts from check images:
  ✓ Check Number
  ✓ Check Amount
  ✓ Payor (who the check is for)

Output: Excel file with 3 columns


SYSTEM REQUIREMENTS:
-------------------

✓ Windows 7/8/10/11 (64-bit)
✓ No installation needed
✓ No admin rights needed
✓ Works from flash drive


TROUBLESHOOTING:
---------------

Problem: Nothing happens when clicking RUN.bat
Solution: Check that all portable_* folders exist

Problem: "Python not found" error
Solution: Ensure portable_python\python.exe exists

Problem: Low accuracy
Solution: Increase DPI to 400-600 in launcher settings


Version: 1.0.0 Portable
Ready to use on any Windows PC!
'@

$readmeContent | Out-File "$OutputPath\README_FLASHDRIVE.txt" -Encoding ASCII
Write-OK "Created README_FLASHDRIVE.txt"

# ============================================================================
# STEP 9: Cleanup
# ============================================================================
Step "Cleaning up temporary files"

if (Test-Path "$OutputPath\_temp") {
    Remove-Item "$OutputPath\_temp" -Recurse -Force
    Write-OK "Cleaned up temporary files"
}

# ============================================================================
# STEP 10: Verify everything
# ============================================================================
Step "Verifying portable build"

$allGood = $true

# Check Python
if (Test-Path "$OutputPath\portable_python\python.exe") {
    Write-OK "Python installed"
} else {
    Write-Fail "Python missing"
    $allGood = $false
}

# Check Tesseract
if (Test-Path "$OutputPath\portable_tesseract\tesseract.exe") {
    Write-OK "Tesseract installed"
} else {
    Write-Fail "Tesseract missing"
    $allGood = $false
}

# Check Poppler
if (Test-Path "$OutputPath\portable_poppler\Library\bin\pdfinfo.exe") {
    Write-OK "Poppler installed"
} else {
    Write-Fail "Poppler missing"
    $allGood = $false
}

# Check app files
if (Test-Path "$OutputPath\launcher.py") {
    Write-OK "Application files present"
} else {
    Write-Fail "Application files missing"
    $allGood = $false
}

# Check Python packages
if (Test-Path "$OutputPath\portable_python\Lib\site-packages\cv2") {
    Write-OK "Python packages installed"
} else {
    Write-Fail "Python packages missing"
    $allGood = $false
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Green
if ($allGood) {
    Write-Host "         BUILD SUCCESSFUL!" -ForegroundColor Green
    Write-Host "========================================" -ForegroundColor Green
    Write-Host ""
    Write-OK "100% Portable app created at: $OutputPath"
    Write-Host ""
    Write-Info "NEXT STEPS:"
    Write-Host "  1. Copy the '$OutputPath' folder to your flash drive"
    Write-Host "  2. On any Windows PC, double-click RUN.bat"
    Write-Host "  3. Start processing checks!"
    Write-Host ""
    Write-Info "No installation needed on target PC!"
    Write-Info "No admin rights needed!"
    Write-Info "Works on any Windows 7/8/10/11 PC!"
    Write-Host ""
} else {
    Write-Host "         BUILD INCOMPLETE" -ForegroundColor Yellow
    Write-Host "========================================" -ForegroundColor Yellow
    Write-Host ""
    Write-Fail "Some components are missing"
    Write-Host ""
    Write-Info "Missing components need to be added manually."
    Write-Info "See README.md for instructions."
    Write-Host ""
}

Write-Host ""
Read-Host "Press Enter to exit"
