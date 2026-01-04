# Check Parser - PowerShell Launcher
# This script launches the Check Parser GUI on Windows

# Get the script directory
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $ScriptDir

# Check if virtual environment exists
$VenvPython = Join-Path $ScriptDir "venv\Scripts\python.exe"
$LauncherPath = Join-Path $ScriptDir "launcher.py"

if (Test-Path $VenvPython) {
    # Use virtual environment Python
    & $VenvPython $LauncherPath
} elseif (Test-Path $LauncherPath) {
    # Use system Python
    python $LauncherPath
} else {
    Write-Error "Error: launcher.py not found at $LauncherPath"
    Read-Host "Press Enter to exit"
}
