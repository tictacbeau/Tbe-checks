# ====================================================================
# PDF Merger - Single Executable Builder
# ====================================================================
# This script compiles the PDF Merger tool into a single standalone
# .exe file with all dependencies embedded (no DLLs required).
#
# Requirements:
#   - .NET 6.0 SDK or later installed
#   - Windows PowerShell 5.1+ or PowerShell Core 7+
#
# Usage:
#   .\BUILD.ps1
#
# Output:
#   bin\Release\net6.0-windows\win-x64\publish\PDFMerger.exe
# ====================================================================

# Stop on any error
$ErrorActionPreference = "Stop"

# Display header
Write-Host ""
Write-Host "=============================================" -ForegroundColor Cyan
Write-Host "  PDF Merger - Single File EXE Builder" -ForegroundColor Cyan
Write-Host "=============================================" -ForegroundColor Cyan
Write-Host ""

# Step 1: Check if .NET SDK is installed
Write-Host "[1/5] Checking .NET SDK installation..." -ForegroundColor Yellow

try {
    $dotnetVersion = dotnet --version
    Write-Host "      ✓ .NET SDK version: $dotnetVersion" -ForegroundColor Green
}
catch {
    Write-Host "      ✗ ERROR: .NET SDK not found!" -ForegroundColor Red
    Write-Host ""
    Write-Host "Please install .NET 6.0 SDK or later from:" -ForegroundColor Yellow
    Write-Host "https://dotnet.microsoft.com/download" -ForegroundColor Cyan
    Write-Host ""
    exit 1
}

# Step 2: Clean previous build artifacts
Write-Host ""
Write-Host "[2/5] Cleaning previous build artifacts..." -ForegroundColor Yellow

if (Test-Path "bin") {
    Remove-Item -Path "bin" -Recurse -Force
    Write-Host "      ✓ Removed bin folder" -ForegroundColor Green
}

if (Test-Path "obj") {
    Remove-Item -Path "obj" -Recurse -Force
    Write-Host "      ✓ Removed obj folder" -ForegroundColor Green
}

# Step 3: Restore NuGet packages
Write-Host ""
Write-Host "[3/5] Restoring NuGet packages..." -ForegroundColor Yellow

dotnet restore
if ($LASTEXITCODE -ne 0) {
    Write-Host "      ✗ Package restore failed!" -ForegroundColor Red
    exit 1
}

Write-Host "      ✓ Packages restored successfully" -ForegroundColor Green

# Step 4: Build in Release mode
Write-Host ""
Write-Host "[4/5] Building project in Release mode..." -ForegroundColor Yellow

dotnet build --configuration Release --no-restore
if ($LASTEXITCODE -ne 0) {
    Write-Host "      ✗ Build failed!" -ForegroundColor Red
    exit 1
}

Write-Host "      ✓ Build completed successfully" -ForegroundColor Green

# Step 5: Publish as single-file executable
Write-Host ""
Write-Host "[5/5] Publishing single-file executable..." -ForegroundColor Yellow
Write-Host "      (This may take a minute...)" -ForegroundColor Gray

# Publish command with single-file settings
dotnet publish `
    --configuration Release `
    --runtime win-x64 `
    --self-contained true `
    --output ".\publish" `
    /p:PublishSingleFile=true `
    /p:IncludeNativeLibrariesForSelfExtract=true `
    /p:EnableCompressionInSingleFile=true `
    /p:DebugType=None `
    /p:DebugSymbols=false

if ($LASTEXITCODE -ne 0) {
    Write-Host "      ✗ Publish failed!" -ForegroundColor Red
    exit 1
}

Write-Host "      ✓ Publish completed successfully" -ForegroundColor Green

# Step 6: Display results
Write-Host ""
Write-Host "=============================================" -ForegroundColor Cyan
Write-Host "  BUILD SUCCESSFUL!" -ForegroundColor Green
Write-Host "=============================================" -ForegroundColor Cyan
Write-Host ""

$exePath = ".\publish\PDFMerger.exe"

if (Test-Path $exePath) {
    $fileSize = (Get-Item $exePath).Length
    $fileSizeMB = [math]::Round($fileSize / 1MB, 2)

    Write-Host "Executable created:" -ForegroundColor Yellow
    Write-Host "  Location: $exePath" -ForegroundColor White
    Write-Host "  Size: $fileSizeMB MB" -ForegroundColor White
    Write-Host ""
    Write-Host "This is a completely standalone executable!" -ForegroundColor Green
    Write-Host "  ✓ No installation required" -ForegroundColor Green
    Write-Host "  ✓ No admin rights needed" -ForegroundColor Green
    Write-Host "  ✓ No external DLLs required" -ForegroundColor Green
    Write-Host "  ✓ Works offline" -ForegroundColor Green
    Write-Host ""

    # Ask if user wants to test the executable
    Write-Host "Would you like to run the executable now? (Y/N): " -NoNewline -ForegroundColor Yellow
    $response = Read-Host

    if ($response -eq "Y" -or $response -eq "y") {
        Write-Host ""
        Write-Host "Launching PDFMerger.exe..." -ForegroundColor Cyan
        Start-Process -FilePath $exePath
    }

    Write-Host ""
    Write-Host "To distribute: Copy 'PDFMerger.exe' to any Windows PC" -ForegroundColor Cyan
    Write-Host ""
}
else {
    Write-Host "Warning: PDFMerger.exe not found in expected location!" -ForegroundColor Red
}

# Optional: Keep window open if double-clicked
Write-Host "Press any key to exit..." -ForegroundColor Gray
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
