#!/usr/bin/env python3
"""
Check Parsing System - Main Application
Processes multi-page documents containing checks and exports data to Excel
"""

import os
import sys
import argparse
import logging
from datetime import datetime
from typing import List, Dict, Any
import shutil

from src.document_processor import DocumentProcessor
from src.barcode_detector import BarcodeDetector
from src.check_grouper import CheckGrouper
from src.ocr_engine import OCREngine
from src.data_parser import DataParser
from src.excel_exporter import ExcelExporter
from src.gui_reviewer import CheckReviewGUI


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('check_parsing.log'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)


class CheckParsingSystem:
    """Main check parsing system orchestrator"""

    def __init__(self, dpi: int = 300, enable_gui: bool = True):
        """
        Initialize the check parsing system

        Args:
            dpi: Resolution for PDF to image conversion
            enable_gui: Whether to enable GUI for manual review
        """
        self.dpi = dpi
        self.enable_gui = enable_gui

        # Initialize components
        self.doc_processor = DocumentProcessor(dpi=dpi)
        self.barcode_detector = BarcodeDetector()
        self.check_grouper = CheckGrouper(self.barcode_detector)
        self.ocr_engine = OCREngine()
        self.data_parser = DataParser()
        self.excel_exporter = ExcelExporter()

        logger.info("Check Parsing System initialized")

    def process_document(self, input_path: str, output_excel: str,
                        temp_dir: str = None, auto_review: bool = False) -> Dict[str, Any]:
        """
        Process a document containing checks

        Args:
            input_path: Path to input document (PDF or image)
            output_excel: Path for output Excel file
            temp_dir: Directory for temporary files (auto-created if None)
            auto_review: If True, skip manual review even if errors found

        Returns:
            Dictionary with processing results and statistics
        """
        logger.info(f"Processing document: {input_path}")

        # Create temp directory
        if temp_dir is None:
            temp_dir = f"temp_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

        os.makedirs(temp_dir, exist_ok=True)
        logger.info(f"Using temporary directory: {temp_dir}")

        try:
            # Step 1: Split document into pages
            logger.info("Step 1: Splitting document into pages...")
            page_paths = self.doc_processor.process_document(input_path, temp_dir)
            logger.info(f"Extracted {len(page_paths)} pages")

            # Step 2: Group pages by check with backup pages
            logger.info("Step 2: Grouping checks with backup pages...")
            check_groups = self.check_grouper.group_pages(page_paths)
            logger.info(f"Found {len(check_groups)} checks")

            # Print grouping summary
            summary = self.check_grouper.get_check_summary(check_groups)
            logger.info("\n" + summary)

            # Validate grouping
            is_valid, warnings = self.check_grouper.validate_groups(check_groups)
            if warnings:
                logger.warning("Grouping warnings:")
                for warning in warnings:
                    logger.warning(f"  - {warning}")

            # Step 3: OCR and parse each check
            logger.info("Step 3: Extracting and parsing check data...")
            parsed_checks = []

            for i, group in enumerate(check_groups, 1):
                logger.info(f"Processing check {i}/{len(check_groups)}...")

                # Extract text via OCR
                check_page = group['check_page']
                ocr_text = self.ocr_engine.extract_text(check_page)

                # Parse check data
                parsed_data = self.data_parser.parse_check(ocr_text, check_page)

                # Validate parsed data
                validation = self.data_parser.validate_parsed_data(parsed_data)

                # Combine all information
                check_info = {
                    **group,
                    'parsed_data': parsed_data,
                    'validation': validation,
                    'ocr_text': ocr_text
                }

                parsed_checks.append(check_info)

                # Log results
                logger.info(
                    f"  Check #{parsed_data.get('check_number', 'N/A')} - "
                    f"Amount: {parsed_data.get('amount', 'N/A')} - "
                    f"Payor: {parsed_data.get('payor', 'N/A')}"
                )

                if validation['warnings']:
                    for warning in validation['warnings']:
                        logger.warning(f"    - {warning}")

            # Step 4: Human review if needed
            needs_review = any(c['validation']['needs_review'] for c in parsed_checks)

            if needs_review and self.enable_gui and not auto_review:
                logger.info("Step 4: Launching GUI for human review...")
                parsed_checks = self._launch_review_gui(parsed_checks)
            else:
                logger.info("Step 4: Skipping human review")

            # Step 5: Export to Excel
            logger.info("Step 5: Exporting to Excel...")
            self.excel_exporter.export_to_excel(
                [c['parsed_data'] for c in parsed_checks],
                output_excel,
                include_metadata=True
            )
            logger.info(f"Excel file created: {output_excel}")

            # Compile statistics
            stats = self._compile_statistics(parsed_checks)

            logger.info("Processing complete!")
            logger.info(f"\nStatistics:")
            logger.info(f"  Total checks: {stats['total_checks']}")
            logger.info(f"  Successfully parsed: {stats['fully_parsed']}")
            logger.info(f"  Manually reviewed: {stats['manually_reviewed']}")
            logger.info(f"  Checks with backup: {stats['checks_with_backup']}")

            return {
                'success': True,
                'output_file': output_excel,
                'statistics': stats,
                'temp_directory': temp_dir
            }

        except Exception as e:
            logger.error(f"Error processing document: {str(e)}", exc_info=True)
            return {
                'success': False,
                'error': str(e),
                'temp_directory': temp_dir
            }

    def _launch_review_gui(self, checks_data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Launch GUI for manual review

        Args:
            checks_data: List of check dictionaries

        Returns:
            Updated list of check dictionaries after review
        """
        gui = CheckReviewGUI()
        gui.load_checks(checks_data)
        gui.run()
        return gui.get_reviewed_data()

    def _compile_statistics(self, checks_data: List[Dict[str, Any]]) -> Dict[str, int]:
        """
        Compile processing statistics

        Args:
            checks_data: List of check dictionaries

        Returns:
            Dictionary with statistics
        """
        total = len(checks_data)
        fully_parsed = sum(
            1 for c in checks_data
            if c['validation']['is_valid']
        )
        manually_reviewed = sum(
            1 for c in checks_data
            if c['parsed_data'].get('manually_reviewed', False)
        )
        with_backup = sum(
            1 for c in checks_data
            if c.get('has_backup', False)
        )

        return {
            'total_checks': total,
            'fully_parsed': fully_parsed,
            'manually_reviewed': manually_reviewed,
            'checks_with_backup': with_backup,
            'partial_parsed': total - fully_parsed
        }

    def batch_process(self, input_files: List[str], output_dir: str) -> List[Dict[str, Any]]:
        """
        Process multiple documents

        Args:
            input_files: List of paths to input documents
            output_dir: Directory for output Excel files

        Returns:
            List of processing results for each file
        """
        os.makedirs(output_dir, exist_ok=True)
        results = []

        for i, input_file in enumerate(input_files, 1):
            logger.info(f"\n{'='*60}")
            logger.info(f"Processing file {i}/{len(input_files)}: {input_file}")
            logger.info(f"{'='*60}\n")

            # Generate output filename
            base_name = os.path.splitext(os.path.basename(input_file))[0]
            output_excel = os.path.join(output_dir, f"{base_name}_parsed.xlsx")

            # Process document
            result = self.process_document(input_file, output_excel)
            result['input_file'] = input_file
            results.append(result)

        return results


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description='Check Parsing System - Parse checks from multi-page documents',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Process a single PDF
  python main.py input.pdf -o output.xlsx

  # Process with custom DPI
  python main.py input.pdf -o output.xlsx --dpi 400

  # Skip manual review
  python main.py input.pdf -o output.xlsx --no-gui

  # Batch process multiple files
  python main.py file1.pdf file2.pdf file3.tiff -o output_dir/ --batch
        """
    )

    parser.add_argument('input', nargs='+', help='Input document(s) (PDF, TIFF, or images)')
    parser.add_argument('-o', '--output', required=True,
                       help='Output Excel file or directory (for batch mode)')
    parser.add_argument('--dpi', type=int, default=300,
                       help='DPI for PDF conversion (default: 300)')
    parser.add_argument('--no-gui', action='store_true',
                       help='Disable GUI review (auto-accept all parsed data)')
    parser.add_argument('--batch', action='store_true',
                       help='Batch mode: process multiple files')
    parser.add_argument('--temp-dir', help='Custom temporary directory')
    parser.add_argument('--keep-temp', action='store_true',
                       help='Keep temporary files after processing')

    args = parser.parse_args()

    # Initialize system
    system = CheckParsingSystem(dpi=args.dpi, enable_gui=not args.no_gui)

    # Process documents
    if args.batch or len(args.input) > 1:
        # Batch processing
        logger.info(f"Batch processing {len(args.input)} files...")
        results = system.batch_process(args.input, args.output)

        # Print summary
        print("\n" + "="*60)
        print("BATCH PROCESSING SUMMARY")
        print("="*60)

        successful = sum(1 for r in results if r['success'])
        print(f"\nTotal files: {len(results)}")
        print(f"Successful: {successful}")
        print(f"Failed: {len(results) - successful}")

        for result in results:
            status = "✓" if result['success'] else "✗"
            print(f"\n{status} {result['input_file']}")
            if result['success']:
                print(f"  Output: {result['output_file']}")
                stats = result['statistics']
                print(f"  Checks: {stats['total_checks']}")
            else:
                print(f"  Error: {result['error']}")

    else:
        # Single file processing
        input_file = args.input[0]
        result = system.process_document(
            input_file,
            args.output,
            temp_dir=args.temp_dir,
            auto_review=args.no_gui
        )

        if result['success']:
            print("\n" + "="*60)
            print("PROCESSING COMPLETE")
            print("="*60)
            print(f"\nOutput file: {result['output_file']}")
            print(f"\nStatistics:")
            for key, value in result['statistics'].items():
                print(f"  {key.replace('_', ' ').title()}: {value}")

            # Clean up temp directory if requested
            if not args.keep_temp and result.get('temp_directory'):
                try:
                    shutil.rmtree(result['temp_directory'])
                    logger.info(f"Cleaned up temporary directory: {result['temp_directory']}")
                except Exception as e:
                    logger.warning(f"Could not clean up temp directory: {e}")
        else:
            print("\n" + "="*60)
            print("PROCESSING FAILED")
            print("="*60)
            print(f"\nError: {result['error']}")
            sys.exit(1)


if __name__ == '__main__':
    main()
