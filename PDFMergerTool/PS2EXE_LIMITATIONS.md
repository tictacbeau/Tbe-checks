# PS2EXE Approach - Limitations and Why It Doesn't Work

## Overview

PS2EXE is a popular tool for converting PowerShell scripts to Windows executables. However, **it cannot create a true single-file executable** when external .NET DLLs (like PdfSharp) are required.

This document explains the limitations and why the C# approach is superior for this project.

---

## What is PS2EXE?

**PS2EXE** converts PowerShell scripts (.ps1) to standalone executables (.exe):
- GitHub: https://github.com/MScholtes/PS2EXE
- Install: `Install-Module ps2exe`

**How it works:**
1. Wraps PowerShell script in a C# wrapper
2. Compiles wrapper to .exe
3. Embeds PowerShell script as a resource

**What it can do:**
- ✅ Convert PowerShell logic to .exe
- ✅ Embed PowerShell code inside executable
- ✅ Work with built-in .NET assemblies (System.Windows.Forms, etc.)

**What it CANNOT do:**
- ❌ Embed external .NET DLLs (PdfSharp.dll, iText7.dll, etc.)
- ❌ Bundle third-party libraries into the executable
- ❌ Create a true "single-file" app with zero external dependencies

---

## Why PS2EXE Fails for PDF Merging

### The Problem

PDF manipulation requires external libraries like:
- **PdfSharp** (PdfSharp.dll + dependencies)
- **iText7** (itext.kernel.dll + 10+ dependency DLLs)

These DLLs must be:
1. Present in the same directory as the .exe
2. Loaded at runtime using `Add-Type -Path`

### What Happens with PS2EXE

```powershell
# Your PowerShell script
Add-Type -Path "PdfSharp.dll"  # Tries to load external DLL

# Convert to EXE using PS2EXE
Invoke-ps2exe -InputFile script.ps1 -OutputFile PDFMerger.exe
```

**Result:**
- ✅ Creates `PDFMerger.exe`
- ❌ Still requires `PdfSharp.dll` to be present in the same folder
- ❌ Cannot distribute as a single file

**Error when PdfSharp.dll is missing:**
```
Add-Type : Could not load file or assembly 'PdfSharp.dll'
At line:42 char:5
+ Add-Type -Path "PdfSharp.dll"
+ ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
```

### Workarounds (None Are Ideal)

#### 1. **Bundle DLLs as Base64 (Doesn't Work)**
```powershell
# Encode DLL as Base64 string
$dllBytes = [Convert]::ToBase64String([IO.File]::ReadAllBytes("PdfSharp.dll"))

# Decode and load at runtime
$dllBytesDecoded = [Convert]::FromBase64String($dllBytes)
[System.Reflection.Assembly]::Load($dllBytesDecoded)
```

**Issues:**
- ❌ PdfSharp has native dependencies that cannot be loaded from memory
- ❌ Massive executable size (10+ MB just for embedded Base64)
- ❌ Fails with "BadImageFormatException" for complex libraries

#### 2. **Extract DLLs to Temp Folder (Defeats Purpose)**
```powershell
# Extract embedded DLL to temp folder
$tempDll = Join-Path $env:TEMP "PdfSharp.dll"
[IO.File]::WriteAllBytes($tempDll, $dllBytesDecoded)
Add-Type -Path $tempDll
```

**Issues:**
- ❌ Requires write access to temp folder
- ❌ DLL persists on disk (not truly portable)
- ❌ Antivirus may flag executable extracting DLLs

#### 3. **Distribute DLLs Alongside EXE (Not Single-File)**
```
deployment_folder/
├── PDFMerger.exe
├── PdfSharp.dll
├── PdfSharp.Charting.dll
├── System.Drawing.Common.dll
└── ... (more dependencies)
```

**Issues:**
- ❌ Not a single-file solution
- ❌ User must copy multiple files
- ❌ DLLs can get separated from EXE

---

## Comparison: PS2EXE vs C# Single-File

| Feature | PS2EXE | C# with dotnet publish |
|---------|--------|------------------------|
| **Single .exe file** | ❌ No (requires DLLs) | ✅ Yes (truly standalone) |
| **Embed .NET libraries** | ❌ Cannot embed DLLs | ✅ Fully embedded |
| **Runtime dependencies** | Requires PdfSharp.dll | ✅ None (includes runtime) |
| **Deployment** | EXE + 5-10 DLL files | ✅ Just one .exe |
| **File size** | 2 MB + 8 MB DLLs | 10-15 MB (all-in-one) |
| **Portability** | ⭐⭐ Poor | ⭐⭐⭐⭐⭐ Excellent |
| **Complexity** | Complex (manage DLLs) | ✅ Simple (one command) |
| **Performance** | Slower (PowerShell) | ✅ Fast (native .NET) |
| **Error handling** | Limited | ✅ Full exception handling |

---

## PS2EXE Installation & Usage (For Reference)

If you still want to try PS2EXE (not recommended for this project):

### Installation
```powershell
# Install from PowerShell Gallery
Install-Module ps2exe -Scope CurrentUser

# Verify installation
Get-Command Invoke-ps2exe
```

### Convert Script to EXE
```powershell
# Basic conversion
Invoke-ps2exe `
    -InputFile "Reference_PowerShell_Approach.ps1" `
    -OutputFile "PDFMerger.exe" `
    -NoConsole `
    -Title "PDF Merger" `
    -Description "Merge PDF files" `
    -Version "1.0.0.0"
```

### Parameters
- `-InputFile` - Path to .ps1 script
- `-OutputFile` - Desired .exe name
- `-NoConsole` - Hide console window (GUI app)
- `-Title` - Application title
- `-Description` - File description
- `-Version` - Version number
- `-RequireAdmin` - Require admin rights (avoid this)

### Result
```
Output:
├── PDFMerger.exe       (2 MB - just the wrapper)
└── PdfSharp.dll        (8 MB - STILL REQUIRED!)
```

**Conclusion:** PS2EXE creates the EXE, but you MUST distribute PdfSharp.dll with it. This is not a single-file solution.

---

## Why C# Is the Correct Approach

The C# application with `dotnet publish` solves all these problems:

### Single Command to Build
```powershell
dotnet publish --configuration Release --runtime win-x64 --self-contained true --output .\publish /p:PublishSingleFile=true
```

### What This Does
1. **Compiles C# code** to native executable
2. **Embeds .NET runtime** (no .NET installation required)
3. **Bundles PdfSharp library** into the executable
4. **Includes all dependencies** (System.Drawing, etc.)
5. **Compresses everything** into one file

### Result
```
publish/
└── PDFMerger.exe       (12 MB - EVERYTHING included)
```

**No additional files required!**

---

## Technical Explanation: How Single-File Publishing Works

.NET 6+ includes a feature called **Single-File Publishing**:

### Traditional .NET Deployment
```
app_folder/
├── MyApp.exe           (entry point)
├── MyApp.dll           (your code)
├── PdfSharp.dll        (library)
├── System.*.dll        (framework)
└── ... (50+ DLL files)
```

### Single-File Deployment
```
publish/
└── MyApp.exe           (EVERYTHING bundled inside)
```

### How It Works
1. **Bundler** creates a single PE (Portable Executable) file
2. **Embedded files** are stored in a special section
3. **At startup**, runtime extracts necessary DLLs to memory or temp folder
4. **Process executes** with all dependencies available

### Extraction Modes

**Mode 1: In-Memory (Best)**
```xml
<IncludeNativeLibrariesForSelfExtract>true</IncludeNativeLibrariesForSelfExtract>
```
- Loads assemblies directly from memory
- No disk writes
- Truly portable

**Mode 2: Temp Folder (Fallback)**
- Extracts to `%TEMP%` on first run
- Required for native libraries (.dll with C++ code)
- Still appears as single-file to user

---

## Alternative Libraries (If You Must Use PowerShell)

If you're committed to PowerShell, these alternatives avoid external DLLs:

### 1. **PdfSharp via NuGet (Still Requires DLL)**
Same problem - still need to distribute PdfSharp.dll

### 2. **iText7 (Even More DLLs)**
iText7 has 10+ dependency DLLs - worse than PdfSharp

### 3. **Adobe Acrobat COM Automation (Requires Adobe)**
```powershell
$acrobat = New-Object -ComObject AcroExch.App
```
**Issues:**
- ❌ Requires Adobe Acrobat Pro installed ($$$)
- ❌ Not portable
- ❌ Licensing restrictions

### 4. **pdftk-java (Requires Java)**
```powershell
java -jar pdftk.jar input1.pdf input2.pdf cat output merged.pdf
```
**Issues:**
- ❌ Requires Java runtime
- ❌ Not a single-file solution
- ❌ Large dependency

### 5. **Ghostscript (Requires External Tool)**
```powershell
gswin64c.exe -dBATCH -dNOPAUSE -q -sDEVICE=pdfwrite -sOutputFile=merged.pdf input1.pdf input2.pdf
```
**Issues:**
- ❌ Requires Ghostscript installed
- ❌ Not portable

**Conclusion:** All PowerShell approaches require external dependencies. C# is the only viable solution.

---

## Final Recommendation

### ✅ **USE THIS:** C# with dotnet publish
- **File:** `Program.cs` + `PDFMerger.csproj`
- **Build:** `.\BUILD.ps1` or `dotnet publish`
- **Result:** One portable .exe file
- **Size:** ~12 MB (everything included)

### ❌ **AVOID THIS:** PowerShell + PS2EXE
- **File:** `Reference_PowerShell_Approach.ps1`
- **Build:** `Invoke-ps2exe`
- **Result:** .exe + PdfSharp.dll (not single-file)
- **Size:** 2 MB + 8 MB DLL

---

## Quick Start (Recommended Approach)

1. **Install .NET SDK**
   ```
   https://dotnet.microsoft.com/download/dotnet/6.0
   ```

2. **Build the executable**
   ```powershell
   cd PDFMergerTool
   .\BUILD.ps1
   ```

3. **Deploy**
   ```
   Copy publish\PDFMerger.exe anywhere
   ```

**That's it!** One file, no dependencies, works offline.

---

## Summary

**Why PS2EXE doesn't work:**
- Cannot embed .NET DLL files (PdfSharp)
- Requires distributing multiple files
- Not a true "single-file" solution

**Why C# works:**
- .NET's PublishSingleFile embeds everything
- True single-file executable
- No external dependencies

**Recommendation:**
Use the C# application (`Program.cs`) with `dotnet publish`. This is the industry-standard approach for creating portable Windows applications with embedded dependencies.

The PowerShell approach (`Reference_PowerShell_Approach.ps1`) is provided for educational reference only, but **cannot** achieve the single-file requirement.
