"""
Check Grouper Module
Groups check pages with their backup documentation
"""
import cv2
import numpy as np
import pytesseract
from typing import List, Dict, Any, Tuple
from .barcode_detector import BarcodeDetector


class CheckGrouper:
    """Group checks with their backup pages"""

    def __init__(self, barcode_detector: BarcodeDetector = None):
        """
        Initialize check grouper

        Args:
            barcode_detector: BarcodeDetector instance (creates new if None)
        """
        self.barcode_detector = barcode_detector or BarcodeDetector()

    def detect_backup_stamp(self, image_path: str) -> bool:
        """
        Detect if a check has a 'backup attached' stamp

        Args:
            image_path: Path to the check image

        Returns:
            True if backup stamp is detected, False otherwise
        """
        img = cv2.imread(image_path)
        if img is None:
            return False

        # Convert to grayscale
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        # OCR to find text
        text = pytesseract.image_to_string(gray).lower()

        # Look for backup-related keywords
        backup_keywords = [
            'backup attached',
            'backup',
            'supporting documents',
            'attachments',
            'documentation attached'
        ]

        for keyword in backup_keywords:
            if keyword in text:
                return True

        return False

    def group_pages(self, page_paths: List[str]) -> List[Dict[str, Any]]:
        """
        Group pages into checks with their backup documentation

        Args:
            page_paths: List of paths to page images in order

        Returns:
            List of check groups, each containing:
            {
                'check_page': path to check image,
                'check_index': index in original list,
                'has_backup': True/False,
                'backup_pages': list of backup page paths,
                'barcode_data': barcode information
            }
        """
        groups = []
        current_group = None

        for idx, page_path in enumerate(page_paths):
            barcode_info = self.barcode_detector.detect_barcode(page_path)

            if barcode_info and barcode_info.get('has_barcode', False):
                # This is a check page (has barcode)

                # Save previous group if exists
                if current_group is not None:
                    groups.append(current_group)

                # Start new group
                has_backup = self.detect_backup_stamp(page_path)

                current_group = {
                    'check_page': page_path,
                    'check_index': idx,
                    'has_backup': has_backup,
                    'backup_pages': [],
                    'barcode_data': barcode_info
                }
            else:
                # This is a backup page (no barcode)
                if current_group is not None:
                    current_group['backup_pages'].append(page_path)
                else:
                    # Page without barcode before any check found
                    # Treat as standalone page or first page without barcode
                    groups.append({
                        'check_page': page_path,
                        'check_index': idx,
                        'has_backup': False,
                        'backup_pages': [],
                        'barcode_data': None
                    })

        # Add the last group
        if current_group is not None:
            groups.append(current_group)

        return groups

    def get_check_summary(self, groups: List[Dict[str, Any]]) -> str:
        """
        Get a summary of check grouping results

        Args:
            groups: List of check groups from group_pages()

        Returns:
            Human-readable summary string
        """
        total_checks = len(groups)
        checks_with_backup = sum(1 for g in groups if g['has_backup'])
        total_backup_pages = sum(len(g['backup_pages']) for g in groups)

        summary = f"""
Check Grouping Summary:
-----------------------
Total checks found: {total_checks}
Checks with backup: {checks_with_backup}
Checks without backup: {total_checks - checks_with_backup}
Total backup pages: {total_backup_pages}

Details:
"""
        for i, group in enumerate(groups, 1):
            backup_count = len(group['backup_pages'])
            barcode = group['barcode_data']['data'] if group['barcode_data'] else 'No barcode'
            summary += f"  Check {i}: {backup_count} backup page(s) - Barcode: {barcode}\n"

        return summary

    def validate_groups(self, groups: List[Dict[str, Any]]) -> Tuple[bool, List[str]]:
        """
        Validate check grouping results

        Args:
            groups: List of check groups

        Returns:
            Tuple of (is_valid, list_of_warnings)
        """
        warnings = []

        for i, group in enumerate(groups, 1):
            # Check if stamp says backup but no backup pages found
            if group['has_backup'] and len(group['backup_pages']) == 0:
                warnings.append(
                    f"Check {i}: Has 'backup attached' stamp but no backup pages found"
                )

            # Check if no barcode on check page
            if not group['barcode_data']:
                warnings.append(
                    f"Check {i}: No barcode detected on check page"
                )

        is_valid = len(warnings) == 0
        return is_valid, warnings
