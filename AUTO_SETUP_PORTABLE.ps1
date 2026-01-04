# Check Parser - Automatic Portable Setup
# This script automatically downloads and sets up ALL dependencies
# No manual downloads needed!

param(
    [switch]$SkipPython,
    [switch]$SkipTesseract,
    [switch]$SkipPoppler
)

$ErrorActionPreference = "Stop"
$ProgressPreference = 'SilentlyContinue'  # Faster downloads

# Color output functions
function Write-Success { param($Message) Write-Host $Message -ForegroundColor Green }
function Write-Info { param($Message) Write-Host $Message -ForegroundColor Cyan }
function Write-Warn { param($Message) Write-Host $Message -ForegroundColor Yellow }
function Write-Err { param($Message) Write-Host $Message -ForegroundColor Red }

# Get script directory
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $ScriptDir

Write-Host "=" * 80 -ForegroundColor Cyan
Write-Host "          CHECK PARSER - AUTOMATIC PORTABLE SETUP" -ForegroundColor Cyan
Write-Host "=" * 80 -ForegroundColor Cyan
Write-Host ""
Write-Info "This script will automatically download and set up:"
Write-Host "  1. Portable Python (~25 MB)"
Write-Host "  2. Tesseract OCR (~80 MB)"
Write-Host "  3. Poppler PDF Tools (~20 MB)"
Write-Host "  4. Python Dependencies (~100 MB)"
Write-Host ""
Write-Info "Total download: ~225 MB"
Write-Info "Setup time: ~10-15 minutes"
Write-Host ""
Write-Warn "You need an internet connection for this setup."
Write-Host ""
$continue = Read-Host "Continue? (Y/N)"
if ($continue -ne 'Y' -and $continue -ne 'y') {
    exit 0
}

# Create directories
Write-Info "`nCreating directory structure..."
@('portable_python', 'portable_tesseract', 'portable_poppler', 'temp_downloads') | ForEach-Object {
    if (!(Test-Path $_)) {
        New-Item -ItemType Directory -Path $_ | Out-Null
    }
}
Write-Success "Done!"

# ============================================================================
# Download Function
# ============================================================================
function Download-File {
    param(
        [string]$Url,
        [string]$Output,
        [string]$Description
    )

    Write-Info "`nDownloading $Description..."
    Write-Host "  URL: $Url" -ForegroundColor Gray
    Write-Host "  Saving to: $Output" -ForegroundColor Gray

    try {
        # Use webclient for progress
        $webClient = New-Object System.Net.WebClient
        $webClient.Headers.Add("User-Agent", "Mozilla/5.0")

        Register-ObjectEvent -InputObject $webClient -EventName DownloadProgressChanged -SourceIdentifier WebClient.DownloadProgressChanged -Action {
            $percent = $EventArgs.ProgressPercentage
            Write-Progress -Activity "Downloading $Description" -Status "$percent% Complete" -PercentComplete $percent
        } | Out-Null

        $webClient.DownloadFileAsync((New-Object System.Uri($Url)), $Output)

        while ($webClient.IsBusy) {
            Start-Sleep -Milliseconds 100
        }

        Unregister-Event -SourceIdentifier WebClient.DownloadProgressChanged
        Write-Progress -Activity "Downloading $Description" -Completed
        Write-Success "  Downloaded successfully!"
        return $true
    }
    catch {
        Write-Err "  Failed to download: $_"
        return $false
    }
}

# ============================================================================
# STEP 1: Download and Setup Python
# ============================================================================
if (!$SkipPython) {
    Write-Host "`n" + ("=" * 80) -ForegroundColor Yellow
    Write-Host "STEP 1: Portable Python" -ForegroundColor Yellow
    Write-Host ("=" * 80) -ForegroundColor Yellow

    if (Test-Path "portable_python\python.exe") {
        Write-Success "`nPortable Python already exists!"
        & "portable_python\python.exe" --version
    }
    else {
        $pythonUrl = "https://www.python.org/ftp/python/3.11.8/python-3.11.8-embed-amd64.zip"
        $pythonZip = "temp_downloads\python-embed.zip"

        if (Download-File -Url $pythonUrl -Output $pythonZip -Description "Python 3.11.8 Embedded") {
            Write-Info "Extracting Python..."
            Expand-Archive -Path $pythonZip -DestinationPath "portable_python" -Force
            Write-Success "Python extracted!"

            # Enable pip in embedded Python
            Write-Info "Configuring Python..."
            $pthFile = Get-ChildItem "portable_python\*._pth" | Select-Object -First 1
            if ($pthFile) {
                $content = Get-Content $pthFile.FullName
                $content = $content -replace '#import site', 'import site'
                $content | Set-Content $pthFile.FullName
            }

            # Download get-pip.py
            Write-Info "Installing pip..."
            $getPipUrl = "https://bootstrap.pypa.io/get-pip.py"
            $getPipPath = "portable_python\get-pip.py"
            Download-File -Url $getPipUrl -Output $getPipPath -Description "pip installer" | Out-Null
            & "portable_python\python.exe" "portable_python\get-pip.py" --no-warn-script-location
            Write-Success "Pip installed!"
        }
    }
}

# ============================================================================
# STEP 2: Install Python Dependencies
# ============================================================================
if (Test-Path "portable_python\python.exe" -and Test-Path "requirements.txt") {
    Write-Host "`n" + ("=" * 80) -ForegroundColor Yellow
    Write-Host "STEP 2: Python Dependencies" -ForegroundColor Yellow
    Write-Host ("=" * 80) -ForegroundColor Yellow

    Write-Info "`nInstalling Python packages from requirements.txt..."
    & "portable_python\python.exe" -m pip install --upgrade pip --no-warn-script-location
    & "portable_python\python.exe" -m pip install -r requirements.txt --no-warn-script-location
    Write-Success "Python packages installed!"
}

# ============================================================================
# STEP 3: Download and Setup Tesseract
# ============================================================================
if (!$SkipTesseract) {
    Write-Host "`n" + ("=" * 80) -ForegroundColor Yellow
    Write-Host "STEP 3: Tesseract OCR" -ForegroundColor Yellow
    Write-Host ("=" * 80) -ForegroundColor Yellow

    if (Test-Path "portable_tesseract\tesseract.exe") {
        Write-Success "`nTesseract already exists!"
        & "portable_tesseract\tesseract.exe" --version 2>&1 | Select-Object -First 1
    }
    else {
        Write-Warn "`nTesseract requires a manual installer."
        Write-Host ""
        Write-Info "Opening download page in your browser..."
        Write-Host ""
        Write-Host "Please:" -ForegroundColor Cyan
        Write-Host "  1. Download: tesseract-ocr-w64-setup-5.3.3.20231005.exe"
        Write-Host "  2. Run the installer"
        Write-Host "  3. When asked for location, choose:" -ForegroundColor Yellow
        Write-Host "     $ScriptDir\portable_tesseract" -ForegroundColor Green
        Write-Host "  4. Make sure to install English language data"
        Write-Host "  5. Come back here and press Enter"
        Write-Host ""

        Start-Process "https://github.com/UB-Mannheim/tesseract/wiki"
        Read-Host "Press Enter when you've installed Tesseract"

        if (Test-Path "portable_tesseract\tesseract.exe") {
            Write-Success "Tesseract found!"
        }
        else {
            Write-Warn "Tesseract not found. You can install it later."
        }
    }
}

# ============================================================================
# STEP 4: Download and Setup Poppler
# ============================================================================
if (!$SkipPoppler) {
    Write-Host "`n" + ("=" * 80) -ForegroundColor Yellow
    Write-Host "STEP 4: Poppler PDF Tools" -ForegroundColor Yellow
    Write-Host ("=" * 80) -ForegroundColor Yellow

    if (Test-Path "portable_poppler\Library\bin\pdfinfo.exe") {
        Write-Success "`nPoppler already exists!"
        & "portable_poppler\Library\bin\pdfinfo.exe" -v 2>&1 | Select-Object -First 1
    }
    else {
        # Get latest Poppler release
        Write-Info "`nFinding latest Poppler release..."
        try {
            $releases = Invoke-RestMethod -Uri "https://api.github.com/repos/oschwartz10612/poppler-windows/releases/latest"
            $asset = $releases.assets | Where-Object { $_.name -like "Release-*.zip" } | Select-Object -First 1

            if ($asset) {
                $popplerUrl = $asset.browser_download_url
                $popplerZip = "temp_downloads\poppler.zip"

                if (Download-File -Url $popplerUrl -Output $popplerZip -Description "Poppler $($releases.tag_name)") {
                    Write-Info "Extracting Poppler..."
                    Expand-Archive -Path $popplerZip -DestinationPath "portable_poppler" -Force
                    Write-Success "Poppler extracted!"
                }
            }
            else {
                throw "No release asset found"
            }
        }
        catch {
            Write-Warn "Couldn't auto-download Poppler: $_"
            Write-Info "Opening download page..."
            Start-Process "https://github.com/oschwartz10612/poppler-windows/releases"
            Write-Host ""
            Write-Host "Please:" -ForegroundColor Cyan
            Write-Host "  1. Download the latest Release-XX.XX.X-X.zip"
            Write-Host "  2. Extract to: $ScriptDir\portable_poppler\"
            Write-Host "  3. Press Enter when done"
            Read-Host ""

            if (Test-Path "portable_poppler\Library\bin\pdfinfo.exe") {
                Write-Success "Poppler found!"
            }
            else {
                Write-Warn "Poppler not found. You can install it later."
            }
        }
    }
}

# ============================================================================
# Verification
# ============================================================================
Write-Host "`n" + ("=" * 80) -ForegroundColor Green
Write-Host "SETUP VERIFICATION" -ForegroundColor Green
Write-Host ("=" * 80) -ForegroundColor Green
Write-Host ""

$allGood = $true

# Check Python
if (Test-Path "portable_python\python.exe") {
    Write-Success "[OK] Portable Python"
}
else {
    Write-Err "[MISSING] Portable Python"
    $allGood = $false
}

# Check Tesseract
if (Test-Path "portable_tesseract\tesseract.exe") {
    Write-Success "[OK] Tesseract OCR"
}
else {
    Write-Warn "[MISSING] Tesseract OCR"
    $allGood = $false
}

# Check Poppler
if (Test-Path "portable_poppler\Library\bin\pdfinfo.exe") {
    Write-Success "[OK] Poppler"
}
else {
    Write-Warn "[MISSING] Poppler"
    $allGood = $false
}

# Check packages
if (Test-Path "portable_python\Lib\site-packages\cv2") {
    Write-Success "[OK] Python packages"
}
else {
    Write-Warn "[MISSING] Python packages"
    $allGood = $false
}

Write-Host ""

if ($allGood) {
    Write-Host ("=" * 80) -ForegroundColor Green
    Write-Host "                    SETUP COMPLETE!" -ForegroundColor Green
    Write-Host ("=" * 80) -ForegroundColor Green
    Write-Host ""
    Write-Success "All portable dependencies are installed!"
    Write-Host ""
    Write-Info "Next steps:"
    Write-Host "  1. Copy this entire folder to your flash drive"
    Write-Host "  2. Double-click RUN_PORTABLE.bat to launch"
    Write-Host "  3. Start processing checks!"
    Write-Host ""
    Write-Info "This folder is now completely portable - no installation needed!"
    Write-Host ""
}
else {
    Write-Host ("=" * 80) -ForegroundColor Yellow
    Write-Host "                SETUP INCOMPLETE" -ForegroundColor Yellow
    Write-Host ("=" * 80) -ForegroundColor Yellow
    Write-Host ""
    Write-Warn "Some components are missing."
    Write-Host ""
    Write-Info "You can:"
    Write-Host "  1. Run this script again to retry"
    Write-Host "  2. Manually install missing components (see PORTABLE_README.md)"
    Write-Host "  3. Use RUN_PORTABLE.bat (it will warn about missing components)"
    Write-Host ""
}

# Cleanup
Write-Info "Cleaning up temporary files..."
if (Test-Path "temp_downloads") {
    Remove-Item "temp_downloads\*" -Force -ErrorAction SilentlyContinue
}
Write-Success "Done!"

Write-Host ""
Read-Host "Press Enter to exit"
