# Windows 10 Setup Guide

Complete guide for setting up the Check Parser on Windows 10 with desktop shortcut.

## Prerequisites Installation

### 1. Install Python 3.8 or Higher

1. Download Python from: https://www.python.org/downloads/
2. Run the installer
3. **IMPORTANT**: Check "Add Python to PATH" during installation
4. Click "Install Now"

Verify installation:
```cmd
python --version
```

### 2. Install Tesseract OCR

1. Download Tesseract installer from:
   https://github.com/UB-Mannheim/tesseract/wiki

2. Download the latest version (e.g., `tesseract-ocr-w64-setup-5.3.3.exe`)

3. Run the installer and note the installation path (default: `C:\Program Files\Tesseract-OCR`)

4. Add Tesseract to PATH:
   - Right-click "This PC" → Properties → Advanced system settings
   - Click "Environment Variables"
   - Under "System variables", find "Path" and click "Edit"
   - Click "New" and add: `C:\Program Files\Tesseract-OCR`
   - Click OK to save

Verify installation:
```cmd
tesseract --version
```

### 3. Install Poppler for Windows

1. Download Poppler from:
   https://github.com/oschwartz10612/poppler-windows/releases

2. Download the latest release (e.g., `Release-XX.XX.X-X.zip`)

3. Extract to `C:\Program Files\poppler`

4. Add Poppler to PATH:
   - Follow same steps as Tesseract
   - Add: `C:\Program Files\poppler\Library\bin`

Verify installation:
```cmd
pdfinfo -v
```

## Project Setup

### 1. Clone or Download the Repository

```cmd
cd C:\Users\YourUsername\Documents
git clone <repository-url>
cd Tbe-checks
```

Or download and extract the ZIP file to a folder like `C:\Users\YourUsername\Documents\Tbe-checks`

### 2. Create Virtual Environment

Open Command Prompt in the project folder:

```cmd
python -m venv venv
```

### 3. Activate Virtual Environment

```cmd
venv\Scripts\activate
```

You should see `(venv)` in your command prompt.

### 4. Install Python Dependencies

```cmd
pip install --upgrade pip
pip install -r requirements.txt
```

## Creating Desktop Shortcut

### Method 1: Using the VBS File (Recommended)

This method runs the application without showing a console window.

1. **Right-click** on `Check_Parser.vbs` in File Explorer
2. Select **"Create shortcut"**
3. **Right-click** the shortcut → **"Cut"**
4. Navigate to your Desktop
5. **Right-click** → **"Paste"**
6. **Right-click** the shortcut → **"Properties"**
7. Click **"Change Icon"**
8. For a nice icon, you can use:
   - Browse to: `C:\Windows\System32\shell32.dll`
   - Select an appropriate icon (document/folder icon)
9. Click **OK** → **OK**

**Double-click the shortcut to launch!**

### Method 2: Using the Batch File

This method shows a console window (useful for seeing errors).

1. **Right-click** on `Check_Parser.bat`
2. Select **"Create shortcut"**
3. Move the shortcut to your Desktop
4. Optionally change the icon (same as Method 1)

### Method 3: Manual Shortcut Creation

1. **Right-click** on Desktop → **New** → **Shortcut**

2. For the location, enter ONE of these:

   **Option A (No console window):**
   ```
   "C:\Windows\System32\wscript.exe" "C:\Users\YourUsername\Documents\Tbe-checks\Check_Parser.vbs"
   ```

   **Option B (With console window):**
   ```
   "C:\Users\YourUsername\Documents\Tbe-checks\Check_Parser.bat"
   ```

   **Replace** `C:\Users\YourUsername\Documents\Tbe-checks` with your actual path!

3. Click **Next**

4. Name it: `Check Parser`

5. Click **Finish**

6. **Right-click** the shortcut → **Properties**
   - Change "Start in" to: `C:\Users\YourUsername\Documents\Tbe-checks`
   - Optionally change the icon

## Quick Launch (Alternative Methods)

### Taskbar Pin

1. Create the desktop shortcut (Method 1 or 2)
2. **Right-click** the shortcut → **Pin to taskbar**

### Start Menu

1. Press **Windows Key**
2. Navigate to the Tbe-checks folder
3. **Right-click** `Check_Parser.vbs` → **Pin to Start**

## Testing Your Installation

### 1. Test the Launcher

Double-click your desktop shortcut. You should see the **Check Parser** GUI window.

### 2. Test with Sample Data

If you don't have real checks yet:

1. Create a test PDF with some text and numbers
2. In the launcher GUI:
   - Click "Add File(s)" and select your test PDF
   - Click "Browse..." to select output location
   - Click "Process Checks"

## Using the Application

### GUI Launcher (Recommended for Beginners)

Double-click your desktop shortcut to open the GUI:

1. Click **"Add File(s)"** to select your check documents (PDF, TIFF, or images)
2. Click **"Browse..."** to choose where to save the Excel output
3. Adjust options if needed:
   - **DPI**: Use 300 for normal quality, 400-600 for poor scans
   - **Enable Review GUI**: Check this to manually verify/correct data
   - **Batch Mode**: Check this when processing multiple files
4. Click **"Process Checks"**
5. Review the results in the GUI (if enabled)
6. Find your Excel file at the output location!

### Command Line (Advanced)

Open Command Prompt in the project folder:

```cmd
venv\Scripts\activate
python main.py input_checks.pdf -o output.xlsx
```

See README.md for more command-line options.

## Troubleshooting

### "Python not found"

- Ensure Python is installed and added to PATH
- Try restarting your computer
- In Command Prompt, run: `python --version`

### "Tesseract not found"

- Verify Tesseract is installed: `tesseract --version`
- Check that Tesseract is in your PATH
- Manually set path in your script if needed

### "Poppler not found" or "pdfinfo not found"

- Verify Poppler is installed: `pdfinfo -v`
- Check that Poppler's bin folder is in your PATH
- Make sure you added `\Library\bin` to the path, not just `\Library`

### "No module named 'cv2'" or similar

- Activate the virtual environment: `venv\Scripts\activate`
- Reinstall dependencies: `pip install -r requirements.txt`

### GUI doesn't open

- Try running `Check_Parser.bat` instead of `.vbs` to see error messages
- Check the log file: `check_parsing.log`
- Ensure tkinter is installed (comes with Python)

### Low accuracy / Can't read checks

- Increase DPI to 400 or 600
- Ensure check images are clear and properly scanned
- Use the Review GUI to manually correct data

## Uninstalling

To remove the application:

1. Delete the desktop shortcut
2. Delete the project folder (e.g., `C:\Users\YourUsername\Documents\Tbe-checks`)
3. Optionally uninstall Tesseract and Poppler if not needed for other applications

## Getting Help

- Check the main [README.md](README.md) for detailed documentation
- Review [QUICKSTART.md](QUICKSTART.md) for usage examples
- Check `check_parsing.log` for error details
- Run `Check_Parser.bat` (instead of `.vbs`) to see console errors

## Tips for Windows 10

1. **Run as Administrator**: If you encounter permission issues, right-click the shortcut → "Run as administrator"

2. **Windows Defender**: If Windows Defender blocks the VBS file, add an exception:
   - Windows Security → Virus & threat protection → Manage settings → Add exclusion
   - Add the Tbe-checks folder

3. **File Associations**: You can set `.vbs` files to always run with `wscript.exe`

4. **Startup Launch**: To launch on Windows startup:
   - Press `Win+R`
   - Type: `shell:startup`
   - Copy your shortcut to this folder

---

**You're all set! Double-click your desktop shortcut to start processing checks!**
