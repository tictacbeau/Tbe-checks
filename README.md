# Check Parser - Portable Flash Drive App

Parse check information from multi-page documents and export to Excel.

## What It Does

Extracts from check images:
- **Check Number**
- **Check Amount**
- **Payor** (payee name)

**Input:** PDF, multi-page TIFF, JPG, PNG, BMP
**Output:** Excel file with 3 columns

**Features:**
- Barcode detection to identify check pages
- Groups checks with backup documentation
- OCR text extraction
- Manual review GUI for corrections
- Batch processing support

---

## Building the Portable App

### Requirements
- Windows PC with internet (build computer only)
- Admin rights (build computer only)
- 8+ GB flash drive

### Build Steps

1. **Run the builder:**
   ```powershell
   Right-click BUILD_PORTABLE_APP.ps1 → "Run with PowerShell"
   ```

2. **Wait ~10 minutes** while it downloads:
   - Python embedded (25 MB)
   - Tesseract OCR (80 MB)
   - Poppler PDF tools (20 MB)
   - Python packages (100 MB)

3. **Copy to flash drive:**
   - Copy the entire `CheckParser_Portable` folder to your flash drive

4. **Done!**

---

## Using on Any Windows PC

1. Insert flash drive
2. Navigate to `CheckParser_Portable` folder
3. Double-click `RUN.bat`
4. GUI opens - add check files
5. Choose output location
6. Click "Process Checks"
7. Excel file created!

### Target PC Requirements:
- ✅ Windows 7/8/10/11 (64-bit)
- ✅ 2 GB RAM
- ❌ No internet needed
- ❌ No installation needed
- ❌ No admin rights needed

---

## Troubleshooting

### Build Issues

**PowerShell script won't run**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

**Download fails**
Check internet connection and retry

### Usage Issues

**RUN.bat does nothing**
Check that `portable_python\python.exe` exists in the folder

**"Python not found" error**
Re-run `BUILD_PORTABLE_APP.ps1`

**Low OCR accuracy**
- Increase DPI to 400-600 in launcher
- Use high-quality scans
- Enable manual review mode

**PDF processing fails**
Verify `portable_poppler\Library\bin\pdfinfo.exe` exists

---

## What's Included

```
CheckParser_Portable/
├── RUN.bat                 ← Double-click to run
├── launcher.py             ← GUI application
├── main.py                 ← CLI application
├── portable_python/        ← Python interpreter (bundled)
├── portable_tesseract/     ← Tesseract OCR (bundled)
├── portable_poppler/       ← Poppler tools (bundled)
└── src/                    ← Application modules
```

**Total size:** ~500-800 MB

---

## How It Works

1. **Document Processing:** Splits PDFs/TIFFs into individual page images
2. **Barcode Detection:** Identifies check pages by detecting barcodes
3. **Check Grouping:** Groups checks with their backup documentation
4. **OCR:** Extracts text using Tesseract
5. **Data Parsing:** Extracts check number, amount, payor using regex patterns
6. **Manual Review:** GUI for verifying/correcting data (optional)
7. **Excel Export:** Generates formatted spreadsheet

---

## Advanced Usage

### Command-Line Mode

```cmd
portable_python\python.exe main.py input.pdf -o output.xlsx
```

**Options:**
- `--dpi 400` - Higher resolution for better OCR
- `--no-gui` - Skip manual review
- `--batch` - Process multiple files
- `--help` - Show all options

### Customization

Edit source files to modify behavior:
- `src/data_parser.py` - Parsing patterns
- `src/ocr_engine.py` - OCR settings
- `launcher.py` - GUI customization

---

## FAQ

**Q: Do I need to rebuild for each flash drive?**
A: No. Build once, copy the folder to unlimited flash drives.

**Q: Can I run from network drive?**
A: Yes, but slower. Better to copy to local PC first.

**Q: Does it work on 32-bit Windows?**
A: No, this is 64-bit only.

**Q: Does it leave traces on host computer?**
A: No system changes. May create temp files during processing but removes them.

**Q: Can multiple people use copies simultaneously?**
A: Yes, each flash drive works independently.

---

## Security & Privacy

- ✅ All processing happens locally
- ✅ No internet connection required
- ✅ No data sent to external servers
- ✅ No registry modifications
- ✅ No system file changes
- ✅ Runs in user space only

---

## Summary

**Build once:** Run `BUILD_PORTABLE_APP.ps1`
**Copy to flash drive:** Copy `CheckParser_Portable` folder
**Use anywhere:** Insert USB, double-click `RUN.bat`, process checks

**100% portable. Zero installation. Works everywhere.**
