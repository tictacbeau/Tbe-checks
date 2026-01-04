# Check Parser - Portable Flash Drive Edition

**No installation required! Run directly from a USB flash drive on any Windows PC!**

---

## 📦 What is This?

This is a **completely portable** version of the Check Parser application. Once set up:

- ✅ **No installation needed** - runs directly from flash drive
- ✅ **No admin rights required** - works on locked-down PCs
- ✅ **No system changes** - doesn't modify the host computer
- ✅ **Plug and play** - insert flash drive, double-click, start working
- ✅ **All dependencies included** - Python, Tesseract, Poppler bundled
- ✅ **Take anywhere** - works on any Windows 7/8/10/11 PC

---

## 🚀 Quick Start (Already Set Up)

If someone already set this up for you:

1. **Insert** your flash drive
2. **Navigate** to the Check Parser folder
3. **Double-click** `RUN_PORTABLE.bat`
4. **Use the application!**

That's it! The GUI will open and you can start processing checks.

---

## 📋 First-Time Setup (30 Minutes)

### What You'll Need

- **Windows PC** with internet connection
- **USB Flash Drive** (8 GB minimum, 16 GB recommended)
- **Downloads** (~500-800 MB total):
  - Portable Python (~25-300 MB)
  - Portable Tesseract OCR (~80 MB)
  - Portable Poppler (~20 MB)
  - Application files (included)

---

## 🛠️ Setup Instructions

### Step 1: Copy Application to Flash Drive

1. Copy the entire `Tbe-checks` folder to your flash drive
2. Example path: `E:\Tbe-checks\` (where E: is your flash drive)

### Step 2: Run the Setup Script

1. Navigate to the folder on your flash drive
2. **Double-click** `SETUP_PORTABLE.bat`
3. Follow the on-screen instructions

The script will guide you through downloading and setting up:
- Portable Python
- Tesseract OCR
- Poppler PDF tools
- Python dependencies

### Step 3: Download Required Components

The setup script will prompt you to download three components.

#### Component 1: Portable Python

**Option A: Python Embedded (Recommended - Smaller)**

1. Go to: https://www.python.org/downloads/windows/
2. Scroll down to find "Windows embeddable package (64-bit)"
3. Download the latest 3.11.x version
   - Example: `python-3.11.8-embed-amd64.zip`
4. Extract to: `[FlashDrive]\Tbe-checks\portable_python\`

**Option B: WinPython (Full-Featured - Larger)**

1. Go to: https://winpython.github.io/
2. Download WinPython 64-bit
3. Run the installer and extract to a temp folder
4. Copy the Python folder to: `[FlashDrive]\Tbe-checks\portable_python\`

#### Component 2: Portable Tesseract OCR

1. Go to: https://github.com/UB-Mannheim/tesseract/wiki
2. Click on the latest installer:
   - Example: `tesseract-ocr-w64-setup-5.3.3.20231005.exe`
3. **Run the installer**
4. When asked for installation location, choose:
   - `[FlashDrive]\Tbe-checks\portable_tesseract\`
5. Make sure to install **English language data**

**Alternative: Manual Copy**
- Install Tesseract normally on any PC
- Copy from `C:\Program Files\Tesseract-OCR\` to `portable_tesseract\`

#### Component 3: Portable Poppler

1. Go to: https://github.com/oschwartz10612/poppler-windows/releases
2. Download the latest release ZIP:
   - Example: `Release-24.02.0-0.zip`
3. Extract the ZIP file
4. Copy the extracted folder contents to:
   - `[FlashDrive]\Tbe-checks\portable_poppler\`
5. Verify the structure:
   ```
   portable_poppler\
   └── Library\
       └── bin\
           └── pdfinfo.exe
   ```

### Step 4: Install Python Dependencies

After setting up Python, the script will automatically install required packages.

If it doesn't work automatically:

```cmd
cd [FlashDrive]\Tbe-checks
portable_python\python.exe -m pip install -r requirements.txt --target portable_python\Lib\site-packages
```

### Step 5: Verify Setup

Run `SETUP_PORTABLE.bat` again to verify everything is installed correctly.

You should see:
```
[OK] Portable Python: Found
[OK] Tesseract OCR: Found
[OK] Poppler: Found
[OK] Python packages: Installed
```

---

## 📁 Portable Folder Structure

After setup, your flash drive should look like this:

```
[FlashDrive]\Tbe-checks\
│
├── RUN_PORTABLE.bat           ← Double-click this to run!
├── SETUP_PORTABLE.bat         ← Setup script
├── PORTABLE_README.md         ← This file
│
├── launcher.py                ← GUI application
├── main.py                    ← Command-line interface
├── requirements.txt           ← Python dependencies list
│
├── portable_python\           ← Bundled Python interpreter
│   ├── python.exe
│   └── Lib\
│       └── site-packages\     ← Installed packages
│
├── portable_tesseract\        ← Bundled Tesseract OCR
│   ├── tesseract.exe
│   └── tessdata\              ← Language data
│
├── portable_poppler\          ← Bundled Poppler PDF tools
│   └── Library\
│       └── bin\
│           └── pdfinfo.exe
│
└── src\                       ← Application modules
    ├── document_processor.py
    ├── barcode_detector.py
    ├── ocr_engine.py
    └── ... (other modules)
```

---

## 💻 Using the Portable Application

### Launch the Application

1. Insert flash drive into any Windows PC
2. Navigate to the `Tbe-checks` folder
3. **Double-click** `RUN_PORTABLE.bat`
4. The GUI launcher opens automatically

### Process Checks

1. Click **"Add File(s)"** to select check documents
2. Click **"Browse..."** to choose output location
3. Adjust settings:
   - **DPI**: 300 (normal) to 600 (high quality)
   - **Enable Review GUI**: Check to manually verify data
   - **Batch Mode**: Check for multiple files
4. Click **"Process Checks"**
5. Review data in the GUI (if enabled)
6. Done! Excel file created with check information

### Output

The application creates an Excel file with 3 columns:
- **Check Number**
- **Amount**
- **Payor**

Plus a metadata sheet with processing statistics.

---

## 🔧 Advanced Usage

### Command-Line Mode

For advanced users, you can use the command-line interface:

```cmd
cd [FlashDrive]\Tbe-checks
portable_python\python.exe main.py input.pdf -o output.xlsx
```

Options:
- `--dpi 400` - Use higher resolution
- `--no-gui` - Skip manual review
- `--batch` - Process multiple files
- `--help` - Show all options

### Customize Tesseract Languages

To add additional OCR languages:

1. Download language data from: https://github.com/tesseract-ocr/tessdata
2. Copy `.traineddata` files to: `portable_tesseract\tessdata\`

---

## 📊 System Requirements

### Minimum Requirements
- **OS**: Windows 7 or later (64-bit)
- **RAM**: 2 GB
- **Flash Drive**: 8 GB (16 GB recommended)
- **Free Space**: ~1 GB for temporary files during processing

### Recommended Requirements
- **OS**: Windows 10/11 (64-bit)
- **RAM**: 4 GB or more
- **Flash Drive**: USB 3.0 or faster for better performance
- **Free Space**: 2-3 GB for processing large batches

---

## ⚡ Performance Tips

1. **Use USB 3.0** flash drives for faster processing
2. **Process on local drive**: Copy files to PC temporarily for speed
3. **Increase DPI** only when needed (slows processing)
4. **Close other applications** for more RAM
5. **Use SSD-based flash drives** for best performance

---

## 🐛 Troubleshooting

### Application Won't Start

**Problem**: Double-clicking `RUN_PORTABLE.bat` shows errors

**Solutions**:
- Run `SETUP_PORTABLE.bat` to verify all components installed
- Check flash drive letter didn't change
- Ensure portable_python\python.exe exists
- Try running as administrator (right-click → "Run as administrator")

### "Python not found"

**Problem**: Error message about missing Python

**Solutions**:
- Verify `portable_python\python.exe` exists
- Re-run setup: `SETUP_PORTABLE.bat`
- Re-extract Python embedded package

### "Tesseract not found"

**Problem**: OCR doesn't work

**Solutions**:
- Verify `portable_tesseract\tesseract.exe` exists
- Check `portable_tesseract\tessdata\eng.traineddata` exists
- Re-install Tesseract to portable_tesseract folder

### "Cannot process PDF files"

**Problem**: PDF processing fails

**Solutions**:
- Verify `portable_poppler\Library\bin\pdfinfo.exe` exists
- Re-download and extract Poppler
- Try converting PDF to images first using another tool

### Low OCR Accuracy

**Solutions**:
- Increase DPI to 400 or 600 in launcher options
- Ensure check scans are high quality
- Use the Review GUI to manually correct errors
- Check that Tesseract English data is installed

### Slow Performance

**Solutions**:
- Use a faster USB 3.0 flash drive
- Copy files to PC's local drive before processing
- Close other applications to free RAM
- Lower DPI if quality permits

### Flash Drive Disconnects During Processing

**Solutions**:
- Use a high-quality flash drive
- Check USB port connection
- Copy application to PC's hard drive for critical work
- Enable "Quick removal" in Windows (right-click drive → Properties)

---

## 🔒 Security & Privacy

### Data Privacy

- ✅ All processing happens **locally on the PC**
- ✅ **No internet connection** required for processing
- ✅ **No data sent** to external servers
- ✅ All files stay on your flash drive or local PC

### Safe to Use

- ✅ Doesn't modify Windows registry
- ✅ Doesn't install system-wide components
- ✅ Doesn't require administrator privileges
- ✅ Leaves no traces on the host computer

### Antivirus Warnings

Some antivirus software may flag portable applications. This is normal.

**If Windows Defender blocks:**
1. Click "More info"
2. Click "Run anyway"
3. Or add `Tbe-checks` folder to exclusions

The application is safe - it's open source and contains no malware.

---

## 📤 Sharing the Portable App

### Method 1: Copy Entire Folder

After setup, you can:
1. Copy the entire `Tbe-checks` folder to another flash drive
2. Share with colleagues
3. They can use immediately - no setup needed!

### Method 2: Create Multiple Copies

1. Set up once on your PC
2. Copy to multiple flash drives
3. Distribute to your team

### Method 3: Network Share

1. Copy folder to network drive
2. Users can run directly from network (slower)
3. Or users copy to local drive first (faster)

---

## 🔄 Updating the Application

To update the application code (not dependencies):

1. Download new version of application files
2. **Don't overwrite** `portable_*` folders
3. Replace only:
   - `launcher.py`
   - `main.py`
   - `src\` folder
   - `requirements.txt`
4. If new Python packages needed:
   ```cmd
   portable_python\python.exe -m pip install -r requirements.txt --target portable_python\Lib\site-packages --upgrade
   ```

---

## 💾 Backup Recommendations

### What to Backup

- ✅ Application files (`launcher.py`, `main.py`, `src\`)
- ✅ Configuration files
- ⚠️ Portable dependencies (optional - can re-download)

### Backup Strategy

1. **Flash drive backup**: Keep a second flash drive with complete setup
2. **Cloud backup**: Back up application files (not portable_* folders)
3. **Network backup**: Copy to shared drive

### Disaster Recovery

If flash drive fails:
1. Download application files from repository
2. Run `SETUP_PORTABLE.bat` on new flash drive
3. Restore any custom configurations

---

## 📝 Files Reference

| File | Purpose | Need for Portable |
|------|---------|------------------|
| `RUN_PORTABLE.bat` | **Main launcher** - Click to run | ✅ Required |
| `SETUP_PORTABLE.bat` | Setup script | ✅ For first-time setup |
| `PORTABLE_README.md` | This documentation | ℹ️ Helpful |
| `launcher.py` | GUI application | ✅ Required |
| `main.py` | CLI application | ✅ Required |
| `portable_python\` | Bundled Python | ✅ Required |
| `portable_tesseract\` | Bundled Tesseract | ✅ Required |
| `portable_poppler\` | Bundled Poppler | ✅ Required |
| `src\` | Application modules | ✅ Required |

---

## ❓ FAQ

### Q: How much space does it use?
**A:** ~500-800 MB total:
- Python: 25-300 MB (depends on version)
- Tesseract: ~80 MB
- Poppler: ~20 MB
- Application: ~5 MB
- Python packages: ~100 MB

### Q: Does it work on Windows 7?
**A:** Yes! Works on Windows 7, 8, 10, and 11 (64-bit).

### Q: Can I use it on a network drive?
**A:** Yes, but performance will be slower. Better to copy to local drive first.

### Q: Do I need admin rights?
**A:** No! Works without administrator privileges.

### Q: Can I run multiple copies simultaneously?
**A:** Yes, each flash drive can run independently.

### Q: Does it work on 32-bit Windows?
**A:** You'll need to download 32-bit versions of Python, Tesseract, and Poppler.

### Q: Can I customize the application?
**A:** Yes! Edit the Python files. See main README.md for development info.

### Q: How do I add more OCR languages?
**A:** Download `.traineddata` files and add to `portable_tesseract\tessdata\`.

### Q: What if the flash drive letter changes?
**A:** No problem! The launcher uses relative paths - works on any drive letter.

### Q: Can I use an external hard drive instead?
**A:** Yes! Works on any removable or external drive.

---

## 🆘 Getting More Help

- **Full documentation**: See `README.md`
- **Quick start**: See `QUICKSTART.md`
- **Windows setup**: See `WINDOWS_SETUP.md`
- **Log file**: Check `check_parsing.log` for errors
- **Example usage**: See `example_usage.py`

---

## 📜 License & Credits

See main `README.md` for license information.

---

## 🎉 You're Ready!

Your Check Parser is now completely portable!

**To use:**
1. Insert flash drive
2. Double-click `RUN_PORTABLE.bat`
3. Start processing checks!

**No installation, no hassle, works anywhere!**

---

*Last updated: 2024-01-04*
*Version: 1.0.0 Portable Edition*
