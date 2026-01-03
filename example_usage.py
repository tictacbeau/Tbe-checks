#!/usr/bin/env python3
"""
Example Usage Script
Demonstrates how to use the Check Parsing System programmatically
"""

import os
import sys
from src import (
    DocumentProcessor,
    BarcodeDetector,
    CheckGrouper,
    OCREngine,
    DataParser,
    ExcelExporter,
    CheckReviewGUI
)
from main import CheckParsingSystem


def example_1_basic_usage():
    """Example 1: Basic usage with the high-level API"""
    print("="*60)
    print("Example 1: Basic Usage")
    print("="*60)

    # Initialize the system
    system = CheckParsingSystem(dpi=300, enable_gui=True)

    # Process a document
    result = system.process_document(
        input_path='sample_checks.pdf',  # Your input file
        output_excel='output_results.xlsx'
    )

    # Check results
    if result['success']:
        print(f"\n✓ Processing successful!")
        print(f"Output file: {result['output_file']}")
        print(f"\nStatistics:")
        for key, value in result['statistics'].items():
            print(f"  {key}: {value}")
    else:
        print(f"\n✗ Processing failed: {result['error']}")


def example_2_batch_processing():
    """Example 2: Batch processing multiple files"""
    print("\n" + "="*60)
    print("Example 2: Batch Processing")
    print("="*60)

    system = CheckParsingSystem(dpi=300, enable_gui=False)  # Disable GUI for batch

    # List of files to process
    input_files = [
        'batch_1.pdf',
        'batch_2.pdf',
        'batch_3.tiff'
    ]

    # Process all files
    results = system.batch_process(input_files, 'output_directory/')

    # Print summary
    print(f"\nProcessed {len(results)} files")
    for result in results:
        if result['success']:
            print(f"✓ {result['input_file']} -> {result['output_file']}")
        else:
            print(f"✗ {result['input_file']} - Error: {result['error']}")


def example_3_custom_workflow():
    """Example 3: Custom workflow using individual components"""
    print("\n" + "="*60)
    print("Example 3: Custom Workflow")
    print("="*60)

    # Initialize individual components
    doc_processor = DocumentProcessor(dpi=300)
    barcode_detector = BarcodeDetector()
    check_grouper = CheckGrouper(barcode_detector)
    ocr_engine = OCREngine()
    data_parser = DataParser()
    excel_exporter = ExcelExporter()

    input_file = 'sample_checks.pdf'
    temp_dir = 'temp_custom'

    print(f"\n1. Processing document: {input_file}")

    # Step 1: Split document into pages
    page_paths = doc_processor.process_document(input_file, temp_dir)
    print(f"   Extracted {len(page_paths)} pages")

    # Step 2: Group pages by check
    check_groups = check_grouper.group_pages(page_paths)
    print(f"   Found {len(check_groups)} check groups")

    # Step 3: Process each check
    parsed_checks = []
    for i, group in enumerate(check_groups, 1):
        print(f"\n2. Processing check {i}/{len(check_groups)}")

        # Extract text
        ocr_text = ocr_engine.extract_text(group['check_page'])

        # Parse data
        parsed_data = data_parser.parse_check(ocr_text)

        print(f"   Check #: {parsed_data.get('check_number', 'N/A')}")
        print(f"   Amount: {parsed_data.get('amount', 'N/A')}")
        print(f"   Payor: {parsed_data.get('payor', 'N/A')}")

        # Add to results
        group['parsed_data'] = parsed_data
        parsed_checks.append(group)

    # Step 4: Export to Excel
    output_file = 'custom_output.xlsx'
    excel_exporter.export_to_excel(
        [c['parsed_data'] for c in parsed_checks],
        output_file
    )

    print(f"\n3. Exported results to: {output_file}")


def example_4_ocr_only():
    """Example 4: OCR only (no parsing)"""
    print("\n" + "="*60)
    print("Example 4: OCR Text Extraction Only")
    print("="*60)

    ocr_engine = OCREngine()

    # Extract text from an image
    image_path = 'check_image.png'

    if os.path.exists(image_path):
        # Get raw OCR text
        text = ocr_engine.extract_text(image_path)
        print(f"\nExtracted text from {image_path}:")
        print("-" * 40)
        print(text)
        print("-" * 40)

        # Get confidence scores
        confidence_info = ocr_engine.get_confidence_scores(image_path)
        print(f"\nOCR Confidence: {confidence_info['average_confidence']:.2f}%")
    else:
        print(f"Image not found: {image_path}")


def example_5_barcode_detection():
    """Example 5: Barcode detection only"""
    print("\n" + "="*60)
    print("Example 5: Barcode Detection Only")
    print("="*60)

    detector = BarcodeDetector()

    image_path = 'check_with_barcode.png'

    if os.path.exists(image_path):
        # Detect barcodes
        barcode_info = detector.detect_barcode(image_path)

        if barcode_info and barcode_info.get('has_barcode'):
            print(f"\n✓ Barcode detected!")
            print(f"  Type: {barcode_info['type']}")
            print(f"  Data: {barcode_info['data']}")
            print(f"  Position: {barcode_info['rect']}")

            # Visualize (optional)
            output_path = 'barcode_visualization.png'
            detector.visualize_barcodes(image_path, output_path)
            print(f"  Visualization saved to: {output_path}")
        else:
            print("\n✗ No barcode detected")
    else:
        print(f"Image not found: {image_path}")


def example_6_gui_only():
    """Example 6: Manual review GUI only"""
    print("\n" + "="*60)
    print("Example 6: GUI Review Only")
    print("="*60)

    # Prepare some sample data
    sample_checks = [
        {
            'check_page': 'check1.png',
            'parsed_data': {
                'check_number': '1001',
                'amount': '$1,234.56',
                'payor': 'ABC Company',
                'confidence': {
                    'check_number': 0.9,
                    'amount': 0.85,
                    'payor': 0.6
                }
            },
            'has_backup': False,
            'backup_pages': []
        }
    ]

    # Launch GUI
    print("\nLaunching review GUI...")
    gui = CheckReviewGUI()
    gui.load_checks(sample_checks)
    gui.run()

    # Get reviewed data
    reviewed = gui.get_reviewed_data()
    print(f"\nReview complete! Reviewed {len(reviewed)} checks")


def example_7_data_validation():
    """Example 7: Data parsing and validation"""
    print("\n" + "="*60)
    print("Example 7: Data Parsing and Validation")
    print("="*60)

    parser = DataParser()

    # Sample OCR text from a check
    sample_text = """
    ABC Bank
    123 Main Street

    Check #: 1234                                    Date: 01/15/2024

    Pay to the order of: John Smith Industries LLC      $ 5,678.90

    Five Thousand Six Hundred Seventy-Eight and 90/100 Dollars

    Memo: Invoice #12345                    Signature: ___________

    :123456789: :987654321: 1234
    """

    # Parse the text
    parsed = parser.parse_check(sample_text)

    print("\nParsed Data:")
    print(f"  Check Number: {parsed['check_number']}")
    print(f"  Amount: {parsed['amount']}")
    print(f"  Payor: {parsed['payor']}")

    print("\nConfidence Scores:")
    for field, confidence in parsed['confidence'].items():
        print(f"  {field}: {confidence:.0%}")

    # Validate the parsed data
    validation = parser.validate_parsed_data(parsed)

    print(f"\nValidation:")
    print(f"  Valid: {validation['is_valid']}")
    print(f"  Needs Review: {validation['needs_review']}")

    if validation['warnings']:
        print("  Warnings:")
        for warning in validation['warnings']:
            print(f"    - {warning}")


def main():
    """Run all examples"""
    print("\n")
    print("*" * 60)
    print("Check Parsing System - Example Usage")
    print("*" * 60)

    # Note: Most examples require actual input files
    # Uncomment the examples you want to run

    # example_1_basic_usage()
    # example_2_batch_processing()
    # example_3_custom_workflow()
    # example_4_ocr_only()
    # example_5_barcode_detection()
    # example_6_gui_only()
    example_7_data_validation()  # This one works without files

    print("\n" + "="*60)
    print("Examples Complete!")
    print("="*60)
    print("\nNote: Most examples require actual input files.")
    print("See the README.md for more information.\n")


if __name__ == '__main__':
    main()
