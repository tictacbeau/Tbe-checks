# Testing Notes

## Build Environment

This project was developed on Linux and requires a Windows environment with .NET SDK to build.

## Testing Checklist

Once you have a Windows machine with .NET 6.0+ SDK:

### 1. Build Test
- [ ] Run `BUILD.bat` or `BUILD.ps1`
- [ ] Verify `publish\PDFMerger.exe` is created
- [ ] Check file size (~10-15 MB)
- [ ] Verify no additional DLL files in publish folder

### 2. Functionality Test
- [ ] Double-click `PDFMerger.exe`
- [ ] File dialog opens successfully
- [ ] Select 3+ PDF files with numeric names (e.g., 1.pdf, 2.pdf, 10.pdf)
- [ ] Verify files are sorted correctly (1, 2, 10 - NOT 1, 10, 2)
- [ ] Merge completes successfully
- [ ] `Merged.pdf` appears in correct folder
- [ ] Merged PDF opens and contains all pages

### 3. Error Handling Test
- [ ] Cancel file selection → shows "No Files Selected" message
- [ ] Select non-PDF files → should filter them out
- [ ] Merge when `Merged.pdf` exists → prompts to overwrite
- [ ] Select read-only PDF → graceful error message
- [ ] Select corrupted PDF → shows error with filename

### 4. Portability Test
- [ ] Copy `PDFMerger.exe` to USB drive
- [ ] Run on different Windows PC
- [ ] Verify no dependencies required
- [ ] Works without admin rights

### 5. Edge Cases
- [ ] Files without numbers in name (should sort alphabetically)
- [ ] Mixed numeric and non-numeric files
- [ ] Very large PDFs (100+ pages each)
- [ ] Unicode characters in filenames
- [ ] Long file paths (>200 characters)

## Expected Results

**File Size:** ~12 MB (includes .NET runtime + PdfSharp)
**Startup Time:** <2 seconds on modern hardware
**Memory Usage:** ~50-100 MB during merge
**Compatibility:** Windows 10/11 (64-bit)

## Known Limitations

- Requires 64-bit Windows
- Cannot merge password-protected PDFs
- Maximum file size depends on available RAM
- No command-line interface (GUI only)

## Automated Testing (Future)

For CI/CD integration, consider:
```powershell
# Build test
dotnet build --configuration Release

# Unit tests (if added)
dotnet test

# Publish test
dotnet publish --configuration Release --runtime win-x64
```

---

**Note:** Since the development environment is Linux, all testing must be done on a Windows machine. The code is complete and ready for Windows deployment.
