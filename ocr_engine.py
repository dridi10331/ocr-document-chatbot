"""
OCR Engine Module
Handles text extraction from images and PDFs using Tesseract
"""

import pytesseract
from PIL import Image
import cv2
import numpy as np
from pdf2image import convert_from_path
import os
from typing import List, Dict, Optional
import tempfile


class OCREngine:
    """
    OCR engine for extracting text from images and PDFs
    """
    
    # Tesseract path for Windows (adjust if needed)
    TESSERACT_PATH = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
    
    def __init__(self, language: str = "eng"):
        """
        Initialize OCR engine
        
        Args:
            language: Tesseract language code (eng, fra, ara, etc.)
        """
        self.language = language
        
        # Set Tesseract path if on Windows
        if os.path.exists(self.TESSERACT_PATH):
            pytesseract.pytesseract.tesseract_cmd = self.TESSERACT_PATH
    
    def preprocess_image(self, image: Image.Image) -> Image.Image:
        """
        Preprocess image for better OCR results
        
        Args:
            image: PIL Image
            
        Returns:
            Preprocessed PIL Image
        """
        # Convert PIL to OpenCV format
        img_array = np.array(image)
        
        # Convert to grayscale
        if len(img_array.shape) == 3:
            gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
        else:
            gray = img_array
        
        # Apply thresholding
        _, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        
        # Denoise
        denoised = cv2.fastNlMeansDenoising(thresh, None, 10, 7, 21)
        
        # Convert back to PIL
        return Image.fromarray(denoised)
    
    def extract_text_from_image(
        self,
        image: Image.Image,
        preprocess: bool = True
    ) -> Dict:
        """
        Extract text from image
        
        Args:
            image: PIL Image
            preprocess: Whether to preprocess image
            
        Returns:
            Dictionary with extracted text and metadata
        """
        try:
            # Preprocess if requested
            if preprocess:
                processed_image = self.preprocess_image(image)
            else:
                processed_image = image
            
            # Extract text
            text = pytesseract.image_to_string(
                processed_image,
                lang=self.language,
                config='--psm 3'  # Automatic page segmentation
            )
            
            # Get detailed data
            data = pytesseract.image_to_data(
                processed_image,
                lang=self.language,
                output_type=pytesseract.Output.DICT
            )
            
            # Calculate confidence
            confidences = [int(conf) for conf in data['conf'] if int(conf) > 0]
            avg_confidence = sum(confidences) / len(confidences) if confidences else 0
            
            return {
                "text": text.strip(),
                "confidence": avg_confidence,
                "word_count": len(text.split()),
                "language": self.language,
                "success": True
            }
            
        except Exception as e:
            return {
                "text": "",
                "confidence": 0,
                "word_count": 0,
                "language": self.language,
                "success": False,
                "error": str(e)
            }
    
    def extract_text_from_pdf(
        self,
        pdf_path: str,
        max_pages: Optional[int] = None
    ) -> Dict:
        """
        Extract text from PDF file
        
        Args:
            pdf_path: Path to PDF file
            max_pages: Maximum number of pages to process
            
        Returns:
            Dictionary with extracted text and metadata
        """
        try:
            # Convert PDF to images
            images = convert_from_path(pdf_path)
            
            if max_pages:
                images = images[:max_pages]
            
            all_text = []
            total_confidence = 0
            total_words = 0
            
            for i, image in enumerate(images):
                result = self.extract_text_from_image(image)
                
                if result["success"]:
                    all_text.append(f"--- Page {i+1} ---\n{result['text']}")
                    total_confidence += result["confidence"]
                    total_words += result["word_count"]
            
            avg_confidence = total_confidence / len(images) if images else 0
            
            return {
                "text": "\n\n".join(all_text),
                "confidence": avg_confidence,
                "word_count": total_words,
                "page_count": len(images),
                "language": self.language,
                "success": True
            }
            
        except Exception as e:
            return {
                "text": "",
                "confidence": 0,
                "word_count": 0,
                "page_count": 0,
                "language": self.language,
                "success": False,
                "error": str(e)
            }
    
    def extract_from_file(self, file_path: str) -> Dict:
        """
        Extract text from file (auto-detect type)
        
        Args:
            file_path: Path to file
            
        Returns:
            Dictionary with extracted text and metadata
        """
        ext = os.path.splitext(file_path)[1].lower()
        
        if ext == '.pdf':
            return self.extract_text_from_pdf(file_path)
        elif ext in ['.png', '.jpg', '.jpeg', '.tiff', '.bmp']:
            image = Image.open(file_path)
            return self.extract_text_from_image(image)
        else:
            return {
                "text": "",
                "success": False,
                "error": f"Unsupported file type: {ext}"
            }
    
    def get_available_languages(self) -> List[str]:
        """Get list of available Tesseract languages"""
        try:
            langs = pytesseract.get_languages()
            return langs
        except:
            return ["eng", "fra", "ara", "spa", "deu"]  # Default fallback
