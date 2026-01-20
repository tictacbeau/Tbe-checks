# Quick Start Guide - PDF Merger

## For Users (Just Want to Use It)

### Requirements
- Windows 10/11 (64-bit)
- Nothing else! No installation needed.

### Steps
1. Get `PDFMerger.exe` (ask your admin or build it yourself)
2. Double-click `PDFMerger.exe`
3. Select PDF files to merge
4. Done! Find `Merged.pdf` in the same folder

---

## For Developers (Build from Source)

### Requirements
- Windows 10/11
- [.NET 6.0 SDK](https://dotnet.microsoft.com/download/dotnet/6.0) or later

### Build Steps

**Option 1: Double-click (Easiest)**
```
1. Double-click BUILD.bat
2. Wait for build to complete
3. Find PDFMerger.exe in publish\ folder
```

**Option 2: PowerShell**
```powershell
.\BUILD.ps1
```

**Option 3: Manual**
```powershell
dotnet publish --configuration Release --runtime win-x64 --self-contained true --output .\publish /p:PublishSingleFile=true
```

### Output
- **Location:** `publish\PDFMerger.exe`
- **Size:** ~10-15 MB (includes everything)
- **Dependencies:** None (fully standalone)

---

## Features

✅ Opens Windows File Explorer to select PDFs
✅ Sorts files by number in filename (123.pdf → 124.pdf → 1000.pdf)
✅ Merges into `Merged.pdf` in the same folder
✅ Shows progress and success messages
✅ No admin rights required
✅ Works completely offline
✅ True single-file executable

---

## Troubleshooting

**Q: "dotnet command not found"**
A: Install .NET SDK from https://dotnet.microsoft.com/download

**Q: "Build failed"**
A: Ensure you have internet connection for NuGet packages

**Q: "Can't save Merged.pdf"**
A: Close any PDF viewers that might have the file open

**Q: "Access denied"**
A: Try saving to Desktop instead of protected folders

---

## Project Structure

```
PDFMergerTool/
├── PDFMerger.csproj    ← .NET project file
├── Program.cs          ← Main application code
├── app.manifest        ← Windows manifest (no admin)
├── BUILD.ps1           ← Build script (PowerShell)
├── BUILD.bat           ← Build script (batch file)
├── README.md           ← Full documentation
└── QUICKSTART.md       ← This file
```

---

## Next Steps

1. **Build the executable:** Run `BUILD.bat`
2. **Test it:** Try merging some PDFs
3. **Deploy:** Copy `PDFMerger.exe` to wherever you need it

For more details, see [README.md](README.md)
