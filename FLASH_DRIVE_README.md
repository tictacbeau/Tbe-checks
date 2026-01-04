# Check Parser - 100% Portable Flash Drive Edition

## What You Get

A **completely portable** check parsing application that:
- ✅ Runs directly from USB flash drive
- ✅ Works on ANY Windows PC (7/8/10/11)
- ✅ No installation required
- ✅ No admin rights needed
- ✅ All dependencies included
- ✅ Plug in, double-click, go!

---

## Quick Start (Already Built)

If someone gave you a flash drive with this already set up:

1. **Insert flash drive**
2. **Open the folder**
3. **Double-click `RUN.bat`**
4. **Use the app!**

That's it!

---

## Building the Portable App (First Time - 10 Minutes)

### Requirements
- Windows PC with internet connection (this build computer only)
- Admin rights (on build computer only)
- 8+ GB flash drive

### Build Steps

**1. Run the Builder**

Right-click `BUILD_PORTABLE_APP.ps1` → **Run with PowerShell**

The script will automatically:
- Download Python embedded (25 MB)
- Download Tesseract OCR (80 MB)
- Download Poppler PDF tools (20 MB)
- Install all Python packages (100 MB)
- Bundle everything into a portable folder
- Create launcher scripts

**Total time: 5-10 minutes**
**Total download: ~225 MB**

**2. Copy to Flash Drive**

After the build completes, you'll have a folder called `CheckParser_Portable`

Copy this ENTIRE folder to your flash drive.

**3. Done!**

Your flash drive is now ready. Take it to any Windows PC and run it!

---

## Using on Target Computers

### On ANY Windows PC:

1. Insert flash drive
2. Navigate to `CheckParser_Portable` folder
3. Double-click `RUN.bat`
4. GUI opens - add your check files
5. Choose output location
6. Process checks
7. Excel file created!

### No Need For:
- ❌ Internet connection
- ❌ Software installation
- ❌ Admin rights
- ❌ Python, Tesseract, or any other software
- ❌ System changes of any kind

---

## What It Does

Processes check images and extracts:
- **Check Number**
- **Check Amount**
- **Payor** (payee name)

**Input formats:** PDF, multi-page TIFF, JPG, PNG, BMP
**Output:** Formatted Excel file with 3 columns

**Features:**
- Barcode detection to identify check pages
- Groups checks with backup documentation
- OCR text extraction
- Manual review GUI for corrections
- Batch processing support

---

## Folder Structure

```
CheckParser_Portable/          ← Copy this to flash drive
├── RUN.bat                    ← Double-click this to run!
├── README_FLASHDRIVE.txt      ← Quick reference
│
├── launcher.py                ← GUI application
├── main.py                    ← Command-line interface
├── requirements.txt
│
├── portable_python/           ← Bundled Python (25 MB)
│   ├── python.exe
│   └── Lib/
│
├── portable_tesseract/        ← Bundled Tesseract OCR (80 MB)
│   ├── tesseract.exe
│   └── tessdata/
│
├── portable_poppler/          ← Bundled Poppler (20 MB)
│   └── Library/
│       └── bin/
│
└── src/                       ← Application code
    ├── document_processor.py
    ├── barcode_detector.py
    ├── ocr_engine.py
    ├── data_parser.py
    ├── excel_exporter.py
    └── gui_reviewer.py
```

**Total size: ~500-800 MB**

---

## Troubleshooting

### Build Issues

**Problem:** PowerShell script won't run
**Solution:** Right-click → "Run with PowerShell" (don't double-click)

**Problem:** "Execution policy" error
**Solution:** Run PowerShell as admin, then:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

**Problem:** Download fails
**Solution:** Check internet connection, try again

### Usage Issues

**Problem:** Double-clicking RUN.bat does nothing
**Solution:** Check that portable_python\python.exe exists

**Problem:** "Python not found" error
**Solution:** Re-run BUILD_PORTABLE_APP.ps1

**Problem:** Low OCR accuracy
**Solution:**
- Increase DPI to 400-600 in launcher settings
- Use high-quality check scans
- Enable manual review mode

**Problem:** PDF files won't process
**Solution:** Check that portable_poppler\Library\bin\pdfinfo.exe exists

---

## System Requirements

### Build Computer (One-Time Setup)
- Windows 7/8/10/11 (64-bit)
- Internet connection
- Admin rights (to run PowerShell)
- 1 GB free disk space

### Target Computers (Where You Use It)
- Windows 7/8/10/11 (64-bit)
- 2 GB RAM minimum (4 GB recommended)
- **No internet needed**
- **No admin rights needed**
- **Nothing needs to be installed**

---

## Frequently Asked Questions

### Q: Do I need to rebuild for each flash drive?
**A:** No! Build once, then copy the `CheckParser_Portable` folder to as many flash drives as you want.

### Q: Can I run it from a network drive?
**A:** Yes, but it will be slower. Better to copy to local PC first, then run.

### Q: Does it work on 32-bit Windows?
**A:** No, this build is for 64-bit only. You'd need to download 32-bit versions of Python, Tesseract, and Poppler.

### Q: Can multiple people use copies simultaneously?
**A:** Yes! Each flash drive works independently.

### Q: Does it leave any traces on the host computer?
**A:** No system changes. It may create temporary files during processing, but removes them after.

### Q: What if I don't have admin rights to run the builder?
**A:** You need admin rights ONLY on the build computer to run PowerShell. Target computers don't need admin rights.

### Q: Can I use this commercially?
**A:** Check the license in README.md. The application is yours to use. The bundled components (Python, Tesseract, Poppler) have their own licenses.

### Q: How do I update the app?
**A:** Rebuild with the new version using BUILD_PORTABLE_APP.ps1

---

## Advanced Usage

### Command-Line Mode

For power users, you can use the command-line interface:

```cmd
portable_python\python.exe main.py input.pdf -o output.xlsx
```

Options:
- `--dpi 400` - Higher resolution for better OCR
- `--no-gui` - Skip manual review
- `--batch` - Process multiple files
- `--help` - Show all options

### Customization

You can edit the Python source files to customize behavior:
- `src/data_parser.py` - Modify parsing patterns
- `src/ocr_engine.py` - Adjust OCR settings
- `launcher.py` - Customize GUI

---

## Security & Privacy

### Data Security
- ✅ All processing happens locally on the PC
- ✅ No internet connection required
- ✅ No data sent to external servers
- ✅ Files stay on flash drive or local PC only

### System Safety
- ✅ No registry modifications
- ✅ No system file changes
- ✅ No drivers installed
- ✅ Runs in user space only
- ✅ Can be deleted completely by removing folder

### Antivirus
Some antivirus software may flag portable apps. This is normal for unsigned executables.

To whitelist:
1. Add `CheckParser_Portable` folder to antivirus exclusions
2. Or click "Allow" when prompted

The application is open source and safe.

---

## Distribution

### Sharing with Others

You can distribute the portable app by:

1. **Copy to flash drives** - Just copy the folder
2. **Network share** - Share the folder on your network
3. **ZIP file** - Compress and share via email/cloud
4. **Cloud drive** - Upload to Dropbox/Google Drive/OneDrive

**Size:** ~500-800 MB compressed

### Legal

Make sure you comply with licenses:
- Python: PSF License (permissive)
- Tesseract: Apache 2.0 (permissive)
- Poppler: GPL (open source)
- Check Parser: [Your license]

Generally all are freely redistributable.

---

## Performance Tips

1. **Use USB 3.0** flash drives (faster than USB 2.0)
2. **SSD flash drives** give best performance
3. **Copy to local drive** for fastest processing
4. **Close other apps** to free RAM
5. **Higher DPI = slower** processing

---

## Support

### Documentation
- `README_FLASHDRIVE.txt` - Quick reference on flash drive
- `PORTABLE_README.md` - Full portable documentation
- `README.md` - Complete application documentation
- `QUICKSTART.md` - Usage guide

### Logs
Check `check_parsing.log` for error details

### Help
For issues, check the documentation files above or examine the log file.

---

## Summary

### To Build (One Time)
1. Run `BUILD_PORTABLE_APP.ps1`
2. Wait 10 minutes for downloads
3. Copy `CheckParser_Portable` to flash drive
4. Done!

### To Use (Every Time)
1. Insert flash drive
2. Double-click `RUN.bat`
3. Process checks
4. Get Excel output
5. Done!

**No installation, no hassle, works everywhere!**

---

*Version: 1.0.0 Portable Edition*
*Last Updated: 2024-01-04*
