#!/bin/bash

# Check Parsing System - Setup Script
# This script installs system dependencies and Python packages

echo "=================================="
echo "Check Parsing System - Setup"
echo "=================================="
echo ""

# Detect OS
if [[ "$OSTYPE" == "linux-gnu"* ]]; then
    echo "Detected Linux system"

    # Check for apt (Debian/Ubuntu)
    if command -v apt-get &> /dev/null; then
        echo "Installing system dependencies via apt-get..."
        sudo apt-get update
        sudo apt-get install -y tesseract-ocr poppler-utils python3-tk
        sudo apt-get install -y libtesseract-dev libleptonica-dev
        sudo apt-get install -y zbar-tools libzbar0
        sudo apt-get install -y python3-pip python3-venv
    # Check for yum (CentOS/RHEL)
    elif command -v yum &> /dev/null; then
        echo "Installing system dependencies via yum..."
        sudo yum install -y tesseract poppler-utils python3-tkinter
        sudo yum install -y tesseract-devel
        sudo yum install -y zbar
        sudo yum install -y python3-pip
    else
        echo "Warning: Could not detect package manager. Please install dependencies manually."
    fi

elif [[ "$OSTYPE" == "darwin"* ]]; then
    echo "Detected macOS system"

    # Check for Homebrew
    if command -v brew &> /dev/null; then
        echo "Installing system dependencies via Homebrew..."
        brew install tesseract poppler zbar python3
    else
        echo "Error: Homebrew not found. Please install Homebrew first:"
        echo "  /bin/bash -c \"\$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)\""
        exit 1
    fi

else
    echo "Unsupported OS: $OSTYPE"
    echo "Please install dependencies manually (see README.md)"
    exit 1
fi

echo ""
echo "Verifying installations..."
echo ""

# Verify Tesseract
if command -v tesseract &> /dev/null; then
    echo "✓ Tesseract OCR installed: $(tesseract --version | head -n 1)"
else
    echo "✗ Tesseract OCR not found"
fi

# Verify Poppler (pdfinfo)
if command -v pdfinfo &> /dev/null; then
    echo "✓ Poppler installed: $(pdfinfo -v 2>&1 | head -n 1)"
else
    echo "✗ Poppler not found"
fi

# Verify Python
if command -v python3 &> /dev/null; then
    echo "✓ Python installed: $(python3 --version)"
else
    echo "✗ Python3 not found"
fi

echo ""
echo "Setting up Python virtual environment..."

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Upgrade pip
pip install --upgrade pip

echo ""
echo "Installing Python dependencies..."

# Install requirements
pip install -r requirements.txt

echo ""
echo "=================================="
echo "Setup Complete!"
echo "=================================="
echo ""
echo "To activate the virtual environment:"
echo "  source venv/bin/activate"
echo ""
echo "To run the application:"
echo "  python main.py input.pdf -o output.xlsx"
echo ""
echo "For more information, see README.md"
