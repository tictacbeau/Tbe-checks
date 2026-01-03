"""
OCR Engine Module
Extracts text from check images using OCR
"""
import cv2
import pytesseract
import re
from typing import Dict, Any, Optional
import numpy as np


class OCREngine:
    """Extract text from check images using OCR"""

    def __init__(self, tesseract_config: str = '--psm 6'):
        """
        Initialize OCR engine

        Args:
            tesseract_config: Tesseract configuration string
                PSM modes:
                6 = Assume a single uniform block of text
                11 = Sparse text. Find as much text as possible in no particular order
        """
        self.tesseract_config = tesseract_config

    def extract_text(self, image_path: str, preprocess: bool = True) -> str:
        """
        Extract all text from an image

        Args:
            image_path: Path to image file
            preprocess: Whether to preprocess the image

        Returns:
            Extracted text as string
        """
        img = cv2.imread(image_path)
        if img is None:
            return ""

        if preprocess:
            img = self._preprocess_image(img)

        text = pytesseract.image_to_string(img, config=self.tesseract_config)
        return text

    def extract_text_with_boxes(self, image_path: str) -> Dict[str, Any]:
        """
        Extract text with bounding box information

        Args:
            image_path: Path to image file

        Returns:
            Dictionary containing text and position data
        """
        img = cv2.imread(image_path)
        if img is None:
            return {'text': '', 'data': []}

        data = pytesseract.image_to_data(img, config=self.tesseract_config,
                                         output_type=pytesseract.Output.DICT)

        return {
            'text': pytesseract.image_to_string(img, config=self.tesseract_config),
            'data': data
        }

    def _preprocess_image(self, img: np.ndarray) -> np.ndarray:
        """
        Preprocess image for better OCR results

        Args:
            img: Input image as numpy array

        Returns:
            Preprocessed image
        """
        # Convert to grayscale
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

        # Apply denoising
        denoised = cv2.fastNlMeansDenoising(gray)

        # Apply adaptive thresholding
        thresh = cv2.adaptiveThreshold(
            denoised, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
            cv2.THRESH_BINARY, 11, 2
        )

        return thresh

    def extract_from_region(self, image_path: str, x: int, y: int,
                           w: int, h: int) -> str:
        """
        Extract text from a specific region of the image

        Args:
            image_path: Path to image file
            x, y: Top-left corner of region
            w, h: Width and height of region

        Returns:
            Extracted text from the region
        """
        img = cv2.imread(image_path)
        if img is None:
            return ""

        # Extract region
        roi = img[y:y+h, x:x+w]

        # Preprocess
        roi = self._preprocess_image(roi)

        # Extract text
        text = pytesseract.image_to_string(roi, config=self.tesseract_config)
        return text

    def find_text_positions(self, image_path: str, search_text: str) -> list:
        """
        Find positions of specific text in the image

        Args:
            image_path: Path to image file
            search_text: Text to search for

        Returns:
            List of bounding boxes (x, y, w, h) where text was found
        """
        img = cv2.imread(image_path)
        if img is None:
            return []

        data = pytesseract.image_to_data(img, config=self.tesseract_config,
                                         output_type=pytesseract.Output.DICT)

        positions = []
        search_text_lower = search_text.lower()

        for i, text in enumerate(data['text']):
            if text and search_text_lower in text.lower():
                x, y, w, h = (data['left'][i], data['top'][i],
                             data['width'][i], data['height'][i])
                positions.append((x, y, w, h))

        return positions

    def get_confidence_scores(self, image_path: str) -> Dict[str, Any]:
        """
        Get OCR confidence scores for the image

        Args:
            image_path: Path to image file

        Returns:
            Dictionary with confidence information
        """
        img = cv2.imread(image_path)
        if img is None:
            return {'average_confidence': 0, 'details': []}

        data = pytesseract.image_to_data(img, config=self.tesseract_config,
                                         output_type=pytesseract.Output.DICT)

        confidences = []
        details = []

        for i, conf in enumerate(data['conf']):
            if conf != -1 and data['text'][i].strip():
                confidences.append(conf)
                details.append({
                    'text': data['text'][i],
                    'confidence': conf
                })

        avg_confidence = sum(confidences) / len(confidences) if confidences else 0

        return {
            'average_confidence': avg_confidence,
            'min_confidence': min(confidences) if confidences else 0,
            'max_confidence': max(confidences) if confidences else 0,
            'details': details
        }
