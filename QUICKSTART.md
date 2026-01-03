# Quick Start Guide

Get up and running with the Check Parsing System in 5 minutes!

## Installation (5 minutes)

### Linux/Mac

```bash
# 1. Run the setup script
chmod +x setup.sh
./setup.sh

# 2. Activate the virtual environment
source venv/bin/activate
```

### Windows

```cmd
# 1. Install dependencies manually (see README.md)
# 2. Create virtual environment
python -m venv venv

# 3. Activate virtual environment
venv\Scripts\activate

# 4. Install Python packages
pip install -r requirements.txt
```

## First Run

### Process a Single PDF

```bash
python main.py your_checks.pdf -o results.xlsx
```

The system will:
1. Extract pages from your PDF
2. Detect barcodes on check pages
3. Group checks with backup documentation
4. Extract text using OCR
5. Parse check number, amount, and payor
6. Show a GUI for you to review and correct any data
7. Generate an Excel file with 3 columns

### What You'll See

1. **Console Output**: Progress messages showing each step
2. **Review GUI** (if needed): Interactive window showing:
   - Check image on the left
   - Parsed data on the right (editable)
   - Confidence scores (color-coded)
   - Navigation buttons (Previous, Skip, Save & Next)
3. **Excel Output**: Professional formatted file with your data

## Common Use Cases

### High-Quality Scans (Skip Review)

```bash
python main.py checks.pdf -o results.xlsx --no-gui
```

### Poor Quality Scans (Higher DPI)

```bash
python main.py checks.pdf -o results.xlsx --dpi 600
```

### Multiple Files

```bash
python main.py file1.pdf file2.pdf file3.tiff -o output_folder/ --batch
```

## Understanding the Output

Your Excel file will have:

**Main Sheet**: Check Data
| Check Number | Amount    | Payor           |
|--------------|-----------|-----------------|
| 1001         | $1,234.56 | ABC Company LLC |

**Metadata Sheet**: Processing statistics and confidence scores

## Troubleshooting

### "Tesseract not found"
Install Tesseract OCR:
- **Ubuntu/Debian**: `sudo apt-get install tesseract-ocr`
- **Mac**: `brew install tesseract`
- **Windows**: Download from [here](https://github.com/UB-Mannheim/tesseract/wiki)

### "Poppler not found"
Install Poppler:
- **Ubuntu/Debian**: `sudo apt-get install poppler-utils`
- **Mac**: `brew install poppler`
- **Windows**: Download from [here](https://github.com/oschwartz10612/poppler-windows/releases)

### "No barcodes detected"
- Verify your checks have barcodes
- Try processing a single page to test
- Check the temp directory images to verify quality

### "Low accuracy"
- Increase DPI: `--dpi 400` or `--dpi 600`
- Ensure scans are clear and properly aligned
- Use the GUI to manually correct data

## Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Check [example_usage.py](example_usage.py) for API examples
- Review the log file `check_parsing.log` for troubleshooting

## Getting Help

- Check the [README.md](README.md) troubleshooting section
- Review logs in `check_parsing.log`
- Inspect temporary images in `temp_*/` directory

## Tips for Best Results

1. **Scan Quality**: Use 300 DPI minimum (600 DPI for best results)
2. **Alignment**: Ensure checks are straight and not rotated
3. **Lighting**: Even lighting, no shadows
4. **Barcode Quality**: Ensure barcodes are clear and unobstructed
5. **File Format**: PDF or multi-page TIFF work best

---

**Ready to process your first batch? Just run:**

```bash
python main.py your_checks.pdf -o results.xlsx
```

That's it! The system will guide you through the rest.
