"""
Document Processor Module
Handles splitting multi-page PDFs and image documents into individual pages
"""
import os
from typing import List, Tuple
from PIL import Image
from pdf2image import convert_from_path
import cv2
import numpy as np


class DocumentProcessor:
    """Process multi-page PDFs and image documents"""

    def __init__(self, dpi: int = 300):
        """
        Initialize document processor

        Args:
            dpi: Resolution for PDF to image conversion
        """
        self.dpi = dpi

    def process_document(self, file_path: str, output_dir: str) -> List[str]:
        """
        Process a document and split into individual page images

        Args:
            file_path: Path to the input document (PDF or image)
            output_dir: Directory to save individual page images

        Returns:
            List of paths to individual page images
        """
        os.makedirs(output_dir, exist_ok=True)

        file_ext = os.path.splitext(file_path)[1].lower()

        if file_ext == '.pdf':
            return self._process_pdf(file_path, output_dir)
        elif file_ext in ['.tiff', '.tif']:
            return self._process_multipage_tiff(file_path, output_dir)
        elif file_ext in ['.jpg', '.jpeg', '.png', '.bmp']:
            return self._process_single_image(file_path, output_dir)
        else:
            raise ValueError(f"Unsupported file format: {file_ext}")

    def _process_pdf(self, pdf_path: str, output_dir: str) -> List[str]:
        """Convert PDF pages to images"""
        pages = convert_from_path(pdf_path, dpi=self.dpi)
        page_paths = []

        for i, page in enumerate(pages):
            page_path = os.path.join(output_dir, f"page_{i+1:04d}.png")
            page.save(page_path, 'PNG')
            page_paths.append(page_path)

        return page_paths

    def _process_multipage_tiff(self, tiff_path: str, output_dir: str) -> List[str]:
        """Split multi-page TIFF into individual images"""
        img = Image.open(tiff_path)
        page_paths = []

        page_num = 0
        try:
            while True:
                img.seek(page_num)
                page_path = os.path.join(output_dir, f"page_{page_num+1:04d}.png")
                img.save(page_path, 'PNG')
                page_paths.append(page_path)
                page_num += 1
        except EOFError:
            pass  # End of TIFF file

        return page_paths

    def _process_single_image(self, image_path: str, output_dir: str) -> List[str]:
        """Copy single image to output directory"""
        img = Image.open(image_path)
        page_path = os.path.join(output_dir, "page_0001.png")
        img.save(page_path, 'PNG')
        return [page_path]

    @staticmethod
    def preprocess_image(image_path: str) -> np.ndarray:
        """
        Preprocess image for better OCR results

        Args:
            image_path: Path to image file

        Returns:
            Preprocessed image as numpy array
        """
        img = cv2.imread(image_path)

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
