"""
Barcode Detector Module
Detects barcodes on check images to identify actual checks vs backup pages
"""
import cv2
from pyzbar import pyzbar
from typing import List, Optional, Dict, Any
import numpy as np


class BarcodeDetector:
    """Detect barcodes on check images"""

    def __init__(self):
        """Initialize barcode detector"""
        pass

    def detect_barcode(self, image_path: str) -> Optional[Dict[str, Any]]:
        """
        Detect if an image contains a barcode

        Args:
            image_path: Path to the image file

        Returns:
            Dictionary with barcode data if found, None otherwise
            {
                'data': decoded barcode data,
                'type': barcode type,
                'rect': bounding rectangle (x, y, w, h),
                'has_barcode': True/False
            }
        """
        img = cv2.imread(image_path)
        if img is None:
            return {'has_barcode': False}

        # Decode barcodes
        barcodes = pyzbar.decode(img)

        if not barcodes:
            return {'has_barcode': False}

        # Return the first barcode found
        barcode = barcodes[0]
        barcode_data = barcode.data.decode('utf-8')
        barcode_type = barcode.type

        return {
            'has_barcode': True,
            'data': barcode_data,
            'type': barcode_type,
            'rect': (barcode.rect.left, barcode.rect.top,
                     barcode.rect.width, barcode.rect.height),
            'polygon': barcode.polygon
        }

    def detect_all_barcodes(self, image_path: str) -> List[Dict[str, Any]]:
        """
        Detect all barcodes in an image

        Args:
            image_path: Path to the image file

        Returns:
            List of dictionaries with barcode data
        """
        img = cv2.imread(image_path)
        if img is None:
            return []

        barcodes = pyzbar.decode(img)
        results = []

        for barcode in barcodes:
            barcode_data = barcode.data.decode('utf-8')
            barcode_type = barcode.type

            results.append({
                'has_barcode': True,
                'data': barcode_data,
                'type': barcode_type,
                'rect': (barcode.rect.left, barcode.rect.top,
                         barcode.rect.width, barcode.rect.height),
                'polygon': barcode.polygon
            })

        return results

    def is_check_page(self, image_path: str) -> bool:
        """
        Determine if a page is an actual check (has barcode)

        Args:
            image_path: Path to the image file

        Returns:
            True if page has a barcode (is a check), False otherwise
        """
        result = self.detect_barcode(image_path)
        return result and result.get('has_barcode', False)

    def visualize_barcodes(self, image_path: str, output_path: str = None) -> np.ndarray:
        """
        Visualize detected barcodes on the image

        Args:
            image_path: Path to the image file
            output_path: Optional path to save the annotated image

        Returns:
            Annotated image as numpy array
        """
        img = cv2.imread(image_path)
        barcodes = self.detect_all_barcodes(image_path)

        for barcode in barcodes:
            # Draw rectangle around barcode
            x, y, w, h = barcode['rect']
            cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)

            # Add barcode data as text
            text = f"{barcode['type']}: {barcode['data']}"
            cv2.putText(img, text, (x, y - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

        if output_path:
            cv2.imwrite(output_path, img)

        return img
