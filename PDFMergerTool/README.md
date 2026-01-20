# PDF Merger - Standalone Windows Executable

A portable, single-file Windows executable that merges multiple PDF files with intelligent numeric sorting. No installation, no admin rights, no external dependencies required.

---

## Features

✓ **Single File Executable** - Just one `.exe` file, no DLLs or external dependencies
✓ **No Admin Rights** - Runs with standard user permissions
✓ **Offline Ready** - Works completely offline after compilation
✓ **File Explorer Integration** - Native Windows file selection dialog
✓ **Smart Numeric Sorting** - Automatically sorts files by numeric values in filenames
✓ **Error Handling** - Graceful error messages for common issues
✓ **Progress Feedback** - Shows file list preview before merging
✓ **Success Actions** - Option to open output folder after completion

---

## Quick Start

### For End Users (Using Pre-built EXE)

1. Copy `PDFMerger.exe` to any location (Desktop, USB drive, etc.)
2. Double-click `PDFMerger.exe`
3. Select PDF files to merge using the File Explorer dialog
4. Click "Open" - files will be automatically sorted and merged
5. Find `Merged.pdf` in the same folder as your first selected file

### For Developers (Building from Source)

**Requirements:**
- Windows 10/11
- [.NET 6.0 SDK](https://dotnet.microsoft.com/download/dotnet/6.0) or later

**Build Steps:**

1. **Option A: Double-click to build**
   ```
   Double-click BUILD.bat
   ```

2. **Option B: Run PowerShell script**
   ```powershell
   .\BUILD.ps1
   ```

3. **Option C: Manual dotnet command**
   ```powershell
   dotnet publish --configuration Release --runtime win-x64 --self-contained true --output .\publish /p:PublishSingleFile=true
   ```

**Output:**
- Executable location: `publish\PDFMerger.exe`
- Size: ~8-15 MB (includes .NET runtime + PdfSharp library)

---

## How It Works

### 1. File Selection
- Opens a standard Windows File Explorer dialog
- Allows multiple PDF file selection (Ctrl+Click or Shift+Click)
- Filters for `.pdf` files by default

### 2. Numeric Sorting
The application intelligently sorts files by numeric values:

**Example:**
```
User selects (in any order):
- report_10.pdf
- report_2.pdf
- report_100.pdf
- summary_1.pdf

Sorted result:
1. summary_1.pdf      (numeric value: 1)
2. report_2.pdf       (numeric value: 2)
3. report_10.pdf      (numeric value: 10)
4. report_100.pdf     (numeric value: 100)
```

**Sorting Logic:**
1. Extracts first numeric value from filename using regex `(\d+)`
2. Sorts by this numeric value (not alphabetically)
3. Falls back to alphabetical sorting for files without numbers

### 3. PDF Merging
- Uses [PdfSharp](https://github.com/empira/PDFsharp) library (MIT License)
- Copies all pages from each input PDF in order
- Preserves original PDF formatting and content
- Outputs to `Merged.pdf` in the same folder as the first selected file

### 4. User Feedback
- **Progress Dialog:** Shows list of files to be merged (in order)
- **Success Dialog:** Displays output location and file size
- **Error Handling:** Clear error messages for common issues

---

## Error Handling

The application gracefully handles:

| Scenario | Behavior |
|----------|----------|
| No files selected | Shows info message, exits gracefully |
| Invalid PDF file | Shows error with filename, stops merge |
| Output file exists | Prompts user to overwrite or cancel |
| Permission denied | Shows access denied error with path |
| File in use | Alerts that file may be open in another program |
| Empty PDFs | Validates at least one page exists |
| Non-numeric filenames | Sorts alphabetically as fallback |

---

## Technical Details

### Architecture
- **Language:** C# (.NET 6.0)
- **UI Framework:** Windows Forms (native Windows dialogs)
- **PDF Library:** PdfSharp 6.1.1 (MIT License)
- **Deployment:** Single-file publish with embedded runtime

### Project Structure
```
PDFMergerTool/
├── PDFMerger.csproj    # Project configuration file
├── Program.cs          # Main application logic
├── app.manifest        # Windows manifest (no admin rights)
├── BUILD.ps1           # PowerShell build script
├── BUILD.bat           # Batch file wrapper for build
└── README.md           # This file
```

### Build Configuration
The `.csproj` file is configured for optimal single-file publishing:

```xml
<PublishSingleFile>true</PublishSingleFile>
<SelfContained>true</SelfContained>
<RuntimeIdentifier>win-x64</RuntimeIdentifier>
<IncludeNativeLibrariesForSelfExtract>true</IncludeNativeLibrariesForSelfExtract>
<EnableCompressionInSingleFile>true</EnableCompressionInSingleFile>
```

**What this means:**
- `PublishSingleFile` - All assemblies bundled into one .exe
- `SelfContained` - Includes .NET runtime (no .NET installation required)
- `RuntimeIdentifier` - Targets 64-bit Windows
- `IncludeNativeLibrariesForSelfExtract` - Embeds native DLLs
- `EnableCompressionInSingleFile` - Compresses embedded files

### Permissions
The `app.manifest` sets execution level to `asInvoker`:
```xml
<requestedExecutionLevel level="asInvoker" uiAccess="false" />
```
This ensures the app runs with standard user permissions (no admin prompt).

---

## Advanced Usage

### Command-Line Integration
While designed for GUI use, you can integrate the executable:

```batch
REM Launch the merger (will show file dialog)
PDFMerger.exe
```

### Portable Deployment
The executable is fully portable:
1. Copy `PDFMerger.exe` to a USB drive
2. Use on any Windows 10+ PC without installation
3. No registry entries or system modifications

### File Size Optimization
To reduce executable size, you can:

1. **Enable trimming** (advanced):
   ```xml
   <PublishTrimmed>true</PublishTrimmed>
   ```
   *Warning: May break reflection-based code*

2. **Use compression** (already enabled):
   ```xml
   <EnableCompressionInSingleFile>true</EnableCompressionInSingleFile>
   ```

3. **Target .NET 8** for smaller runtime:
   ```xml
   <TargetFramework>net8.0-windows</TargetFramework>
   ```

---

## Troubleshooting

### Build Issues

**Problem:** "dotnet command not found"
**Solution:** Install [.NET SDK](https://dotnet.microsoft.com/download)

**Problem:** Build fails with package restore errors
**Solution:** Check internet connection, clear NuGet cache:
```powershell
dotnet nuget locals all --clear
dotnet restore
```

**Problem:** Published .exe is missing
**Solution:** Check `publish` folder, ensure no antivirus blocked it

### Runtime Issues

**Problem:** "This app can't run on your PC"
**Solution:** Ensure you're running on 64-bit Windows 10+

**Problem:** Merge fails with "Access Denied"
**Solution:** Check folder permissions, try saving to Desktop

**Problem:** Merged.pdf is corrupted
**Solution:** Verify input PDFs are valid, not password-protected

---

## Comparison with PowerShell Approach

| Feature | C# Single-File EXE | PowerShell + PS2EXE |
|---------|-------------------|---------------------|
| **Single file** | ✅ Yes | ❌ No (requires DLL files) |
| **No dependencies** | ✅ Fully embedded | ❌ Requires .NET assemblies |
| **File size** | 8-15 MB | 5-10 MB + DLLs |
| **Build complexity** | Simple (`dotnet publish`) | Complex (PS2EXE + DLL management) |
| **PDF library** | PdfSharp (embedded) | Requires manual DLL bundling |
| **Portability** | ⭐⭐⭐⭐⭐ Perfect | ⭐⭐⭐ Requires DLL copying |
| **Performance** | Fast (native .NET) | Slower (PowerShell wrapper) |

**Verdict:** C# with single-file publish is the superior solution for this use case.

---

## Alternative: PowerShell Script (Reference Only)

For reference, here's a PowerShell-based approach (requires manual dependency management):

```powershell
# Note: This approach requires PdfSharp.dll to be present
# and cannot create a true single-file executable

Add-Type -Path "PdfSharp.dll"

# Open file dialog
$dialog = New-Object System.Windows.Forms.OpenFileDialog
$dialog.Multiselect = $true
$dialog.Filter = "PDF files (*.pdf)|*.pdf"

if ($dialog.ShowDialog() -eq "OK") {
    $files = $dialog.FileNames | Sort-Object {
        [regex]::Match($_, '\d+').Value -as [int]
    }

    # Merge logic here (requires PdfSharp.dll)
}
```

**Limitations:**
- ❌ Requires `PdfSharp.dll` file alongside script
- ❌ PS2EXE cannot embed DLL files effectively
- ❌ Not truly portable
- ❌ More complex error handling

**Why C# is better:**
The C# approach with `dotnet publish` creates a TRUE single-file executable with all dependencies embedded. This is not achievable with PowerShell + PS2EXE.

---

## License

**Application:** Open source - feel free to modify and distribute

**Dependencies:**
- [PdfSharp](https://github.com/empira/PDFsharp) - MIT License
- [.NET Runtime](https://github.com/dotnet/runtime) - MIT License

---

## Credits

Built for the Tbe-checks project
PDF merging powered by PdfSharp library
Single-file deployment powered by .NET SDK

---

## Support

For issues or questions:
1. Check the Troubleshooting section
2. Verify you have .NET 6.0 SDK installed
3. Ensure input PDFs are valid and not corrupted
4. Try running on a different folder (e.g., Desktop)

---

## Version History

**v1.0.0** (2026-01-20)
- Initial release
- Single-file executable with embedded dependencies
- Numeric filename sorting
- File Explorer integration
- Comprehensive error handling
- No admin rights required
