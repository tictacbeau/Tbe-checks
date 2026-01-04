# Create Desktop Shortcut - PowerShell Script
# This script automatically creates a desktop shortcut for Check Parser

Write-Host "=====================================" -ForegroundColor Cyan
Write-Host "Check Parser - Desktop Shortcut Creator" -ForegroundColor Cyan
Write-Host "=====================================" -ForegroundColor Cyan
Write-Host ""

# Get the script directory (where this PS1 file is located)
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path

# Desktop path
$DesktopPath = [Environment]::GetFolderPath("Desktop")

# Shortcut path
$ShortcutPath = Join-Path $DesktopPath "Check Parser.lnk"

# VBS launcher path
$VbsPath = Join-Path $ScriptDir "Check_Parser.vbs"

# Check if VBS file exists
if (-not (Test-Path $VbsPath)) {
    Write-Host "Error: Check_Parser.vbs not found!" -ForegroundColor Red
    Write-Host "Expected location: $VbsPath" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host "Creating desktop shortcut..." -ForegroundColor Green
Write-Host "  Source: $VbsPath" -ForegroundColor Gray
Write-Host "  Destination: $ShortcutPath" -ForegroundColor Gray
Write-Host ""

try {
    # Create WScript Shell object
    $WScriptShell = New-Object -ComObject WScript.Shell

    # Create shortcut
    $Shortcut = $WScriptShell.CreateShortcut($ShortcutPath)
    $Shortcut.TargetPath = "wscript.exe"
    $Shortcut.Arguments = "`"$VbsPath`""
    $Shortcut.WorkingDirectory = $ScriptDir
    $Shortcut.Description = "Check Parser - Parse check information from documents"
    $Shortcut.IconLocation = "shell32.dll,71"  # Document icon
    $Shortcut.Save()

    Write-Host "Success! Desktop shortcut created!" -ForegroundColor Green
    Write-Host ""
    Write-Host "Shortcut location: $ShortcutPath" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "You can now double-click the 'Check Parser' icon on your desktop!" -ForegroundColor Yellow
    Write-Host ""

    # Ask if user wants to change the icon
    $ChangeIcon = Read-Host "Would you like to customize the icon? (y/n)"
    if ($ChangeIcon -eq 'y' -or $ChangeIcon -eq 'Y') {
        Write-Host ""
        Write-Host "To change the icon:" -ForegroundColor Cyan
        Write-Host "  1. Right-click the 'Check Parser' shortcut on your desktop" -ForegroundColor White
        Write-Host "  2. Select 'Properties'" -ForegroundColor White
        Write-Host "  3. Click 'Change Icon'" -ForegroundColor White
        Write-Host "  4. Browse to C:\Windows\System32\shell32.dll" -ForegroundColor White
        Write-Host "  5. Select your preferred icon" -ForegroundColor White
        Write-Host "  6. Click OK" -ForegroundColor White
        Write-Host ""
    }

    # Ask if user wants to pin to taskbar
    $PinTaskbar = Read-Host "Would you like instructions to pin to taskbar? (y/n)"
    if ($PinTaskbar -eq 'y' -or $PinTaskbar -eq 'Y') {
        Write-Host ""
        Write-Host "To pin to taskbar:" -ForegroundColor Cyan
        Write-Host "  1. Right-click the 'Check Parser' shortcut on your desktop" -ForegroundColor White
        Write-Host "  2. Select 'Pin to taskbar'" -ForegroundColor White
        Write-Host ""
    }

} catch {
    Write-Host "Error creating shortcut: $_" -ForegroundColor Red
    Write-Host ""
    Write-Host "Manual shortcut creation instructions:" -ForegroundColor Yellow
    Write-Host "  1. Right-click on your desktop" -ForegroundColor White
    Write-Host "  2. Select New > Shortcut" -ForegroundColor White
    Write-Host "  3. Enter this location:" -ForegroundColor White
    Write-Host "     wscript.exe `"$VbsPath`"" -ForegroundColor Cyan
    Write-Host "  4. Click Next and name it 'Check Parser'" -ForegroundColor White
    Write-Host ""
}

Read-Host "Press Enter to exit"
