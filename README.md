# Check Parsing System

A comprehensive Python-based system for parsing check information from multi-page documents. This system uses OCR, barcode detection, and a human-in-the-loop GUI to accurately extract check numbers, amounts, and payor information from batches of checks with backup documentation.

## Features

- **Multi-format Support**: Process PDFs, multi-page TIFFs, and standard image formats (JPG, PNG, BMP)
- **Barcode Detection**: Automatically identifies check pages using barcode detection
- **Backup Documentation Handling**: Groups backup/supporting documents with their corresponding checks
- **OCR Text Extraction**: Uses Tesseract OCR to extract text from check images
- **Intelligent Data Parsing**: Extracts check number, amount, and payor information
- **Human Review GUI**: Interactive interface for verifying and correcting parsed data
- **Excel Export**: Generates formatted Excel files with 3 columns (Check Number, Amount, Payor)
- **Batch Processing**: Process multiple documents in a single run
- **Confidence Scoring**: Provides confidence metrics for parsed data

## System Requirements

### Software Requirements

- **Python**: 3.8 or higher
- **Tesseract OCR**: 4.0 or higher
- **Poppler**: For PDF processing (pdf2image dependency)

### Operating System Support

- Linux (Ubuntu, Debian, CentOS, etc.)
- macOS
- Windows

## Installation

### 1. Install System Dependencies

#### Ubuntu/Debian Linux

```bash
sudo apt-get update
sudo apt-get install -y tesseract-ocr poppler-utils python3-tk
sudo apt-get install -y libtesseract-dev libleptonica-dev
sudo apt-get install -y zbar-tools libzbar0  # For barcode detection
```

#### macOS

```bash
brew install tesseract poppler zbar
```

#### Windows

1. Download and install [Tesseract OCR](https://github.com/UB-Mannheim/tesseract/wiki)
2. Download and install [Poppler for Windows](https://github.com/oschwartz10612/poppler-windows/releases)
3. Add Tesseract and Poppler to your system PATH

### 2. Clone the Repository

```bash
git clone <repository-url>
cd Tbe-checks
```

### 3. Create Virtual Environment (Recommended)

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 4. Install Python Dependencies

```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

Process a single PDF or image document:

```bash
python main.py input_checks.pdf -o output_results.xlsx
```

### Command Line Options

```
usage: main.py [-h] -o OUTPUT [--dpi DPI] [--no-gui] [--batch]
               [--temp-dir TEMP_DIR] [--keep-temp]
               input [input ...]

positional arguments:
  input                 Input document(s) (PDF, TIFF, or images)

optional arguments:
  -h, --help            Show this help message and exit
  -o OUTPUT, --output OUTPUT
                        Output Excel file or directory (for batch mode)
  --dpi DPI             DPI for PDF conversion (default: 300)
  --no-gui              Disable GUI review (auto-accept all parsed data)
  --batch               Batch mode: process multiple files
  --temp-dir TEMP_DIR   Custom temporary directory
  --keep-temp           Keep temporary files after processing
```

### Examples

#### Example 1: Basic Processing

```bash
python main.py checks_batch_001.pdf -o results.xlsx
```

This will:
1. Extract all pages from the PDF
2. Detect barcodes to identify check pages
3. Group checks with their backup documentation
4. Extract text using OCR
5. Parse check number, amount, and payor
6. Launch GUI for manual review of uncertain data
7. Export results to `results.xlsx`

#### Example 2: High-Resolution Processing

```bash
python main.py checks.pdf -o output.xlsx --dpi 400
```

Use higher DPI (400) for better OCR accuracy on poor quality scans.

#### Example 3: Batch Processing

```bash
python main.py batch1.pdf batch2.pdf batch3.tiff -o output_folder/ --batch
```

Process multiple files and save results to separate Excel files in `output_folder/`.

#### Example 4: Automated Processing (No GUI)

```bash
python main.py checks.pdf -o results.xlsx --no-gui
```

Skip the manual review GUI and automatically accept all parsed data (useful for high-quality scans).

#### Example 5: Keep Temporary Files

```bash
python main.py checks.pdf -o results.xlsx --keep-temp
```

Preserve the extracted page images for debugging or manual inspection.

## How It Works

### 1. Document Processing

The system splits multi-page PDFs or TIFF files into individual page images:

- PDFs are converted to images at specified DPI (default 300)
- Multi-page TIFFs are split into separate pages
- Single images are processed as-is

### 2. Barcode Detection

Each page is scanned for barcodes:

- Pages **with barcodes** are identified as actual checks
- Pages **without barcodes** following a check are considered backup documentation
- Multiple barcode formats are supported

### 3. Check Grouping

The system groups pages intelligently:

- Each check starts with a page containing a barcode
- If a check has a "backup attached" stamp, subsequent pages (until the next barcode) are associated as backup
- Each group contains the check page and its backup pages (if any)

### 4. OCR and Data Extraction

For each check:

- Tesseract OCR extracts text from the check image
- The data parser uses regex patterns to identify:
  - **Check Number**: Patterns like "Check #", "No.", etc.
  - **Amount**: Dollar amounts ($1,234.56)
  - **Payor**: Names following "Pay to the order of"
- Confidence scores are calculated for each field

### 5. Human Review

If parsing confidence is low or data is missing:

- A GUI window displays the check image
- Pre-filled fields show the parsed data
- Color-coded confidence scores indicate reliability
- Users can correct or complete the information
- Navigate between checks with Previous/Next buttons

### 6. Excel Export

Final results are exported to Excel with:

- **3 main columns**: Check Number, Amount, Payor
- **Formatted headers**: Bold, colored background
- **Metadata sheet**: Processing statistics and confidence scores
- **Professional formatting**: Borders, frozen headers, adjusted column widths

## Output Format

### Main Sheet: "Check Data"

| Check Number | Amount      | Payor                    |
|--------------|-------------|--------------------------|
| 1001         | $1,234.56   | ABC Company LLC          |
| 1002         | $500.00     | John Smith               |
| 1003         | $2,750.33   | XYZ Corporation          |

### Metadata Sheet

| Property                      | Value     |
|-------------------------------|-----------|
| Total Checks                  | 25        |
| Export Date                   | 2024-01-15|
| Missing Check Numbers         | 0         |
| Missing Amounts               | 1         |
| Missing Payors                | 2         |
| Avg Check Number Confidence   | 92%       |
| Avg Amount Confidence         | 88%       |
| Avg Payor Confidence          | 75%       |

## Directory Structure

```
Tbe-checks/
├── main.py                 # Main application entry point
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── src/                   # Source code modules
│   ├── __init__.py
│   ├── document_processor.py   # PDF/image splitting
│   ├── barcode_detector.py     # Barcode detection
│   ├── check_grouper.py        # Check/backup grouping
│   ├── ocr_engine.py           # Text extraction
│   ├── data_parser.py          # Data parsing logic
│   ├── excel_exporter.py       # Excel generation
│   └── gui_reviewer.py         # Review GUI
├── check_parsing.log      # Application log file (auto-created)
└── temp_YYYYMMDD_HHMMSS/  # Temporary files (auto-created)
```

## Troubleshooting

### Common Issues

#### 1. Tesseract Not Found

**Error**: `TesseractNotFoundError`

**Solution**:
- Ensure Tesseract is installed (see Installation section)
- Add Tesseract to your system PATH
- On Linux: `which tesseract` should return a path

#### 2. Poppler Not Found

**Error**: `PDFInfoNotInstalledError`

**Solution**:
- Install Poppler (see Installation section)
- On Linux: `which pdfinfo` should return a path

#### 3. Low OCR Accuracy

**Solutions**:
- Increase DPI: `--dpi 400` or `--dpi 600`
- Ensure input documents are high quality scans
- Check that checks are properly aligned (not rotated)

#### 4. Barcodes Not Detected

**Solutions**:
- Verify that checks actually have barcodes
- Ensure barcode area is not obscured or damaged
- Try processing individual pages to isolate the issue

#### 5. GUI Not Launching

**Solutions**:
- Ensure python3-tk is installed (Linux)
- For headless servers, use `--no-gui` flag
- Check X11 forwarding if using SSH

## Advanced Configuration

### Customizing OCR Settings

Edit `src/ocr_engine.py` to modify Tesseract configuration:

```python
# Default: '--psm 6' (single uniform block of text)
# Other options:
# '--psm 11' - Sparse text (for poorly formatted checks)
# '--psm 3' - Fully automatic page segmentation
```

### Customizing Data Parsing Patterns

Edit `src/data_parser.py` to add custom regex patterns:

```python
# Add custom check number patterns
self.check_number_patterns.append(r'your_custom_pattern')

# Add custom amount patterns
self.amount_patterns.append(r'your_amount_pattern')
```

## API Usage

Use the system programmatically in your Python code:

```python
from src import CheckParsingSystem

# Initialize system
system = CheckParsingSystem(dpi=300, enable_gui=True)

# Process a document
result = system.process_document(
    input_path='checks.pdf',
    output_excel='results.xlsx'
)

# Check results
if result['success']:
    print(f"Processed {result['statistics']['total_checks']} checks")
    print(f"Output: {result['output_file']}")
else:
    print(f"Error: {result['error']}")
```

## Performance Considerations

- **Processing Speed**: ~5-10 seconds per check (depends on image quality and DPI)
- **Memory Usage**: ~200-500 MB for typical batches (20-50 checks)
- **Disk Space**: Temporary files are ~5-10 MB per page at 300 DPI

### Optimization Tips

1. **Use appropriate DPI**: 300 DPI is usually sufficient; 400-600 DPI for poor quality
2. **Batch processing**: Process multiple documents in one run
3. **SSD Storage**: Use SSD for temp directory for faster processing
4. **Multi-threading**: Future enhancement (currently single-threaded)

## Logging

The system creates a log file `check_parsing.log` with detailed processing information:

```
2024-01-15 10:30:15 - INFO - Check Parsing System initialized
2024-01-15 10:30:15 - INFO - Processing document: checks.pdf
2024-01-15 10:30:16 - INFO - Extracted 15 pages
2024-01-15 10:30:17 - INFO - Found 5 checks
...
```

## Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

[Specify your license here]

## Support

For issues, questions, or feature requests:

- Create an issue on GitHub
- Check the troubleshooting section
- Review the log file for error details

## Changelog

### Version 1.0.0 (Initial Release)

- Multi-page PDF and TIFF processing
- Barcode detection for check identification
- OCR text extraction
- Intelligent data parsing
- Human review GUI
- Excel export with formatting
- Batch processing support
- Comprehensive logging
