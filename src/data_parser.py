"""
Data Parser Module
Parses check number, amount, and payor from OCR text
"""
import re
from typing import Dict, Any, Optional, List
from decimal import Decimal


class DataParser:
    """Parse check information from OCR text"""

    def __init__(self):
        """Initialize data parser"""
        # Common check number patterns
        self.check_number_patterns = [
            r'check\s*#?\s*:?\s*(\d+)',
            r'cheque\s*#?\s*:?\s*(\d+)',
            r'no\.?\s*:?\s*(\d+)',
            r'number\s*:?\s*(\d+)',
            r'#\s*(\d+)',
        ]

        # Amount patterns
        self.amount_patterns = [
            r'\$\s*([\d,]+\.?\d*)',  # $1,234.56
            r'amount\s*:?\s*\$?\s*([\d,]+\.?\d*)',
            r'pay\s*:?\s*\$?\s*([\d,]+\.?\d*)',
            r'dollars?\s*:?\s*\$?\s*([\d,]+\.?\d*)',
        ]

        # MICR line pattern (bottom of check with routing/account numbers)
        self.micr_pattern = r'[⑈⑆⑇⑉]\d+[⑈⑆⑇⑉].*[⑈⑆⑇⑉]\d+[⑈⑆⑇⑉]'

    def parse_check(self, ocr_text: str, image_path: str = None) -> Dict[str, Any]:
        """
        Parse check information from OCR text

        Args:
            ocr_text: Text extracted from check via OCR
            image_path: Optional path to check image for additional processing

        Returns:
            Dictionary with parsed information:
            {
                'check_number': str or None,
                'amount': str or None,
                'payor': str or None,
                'confidence': dict with confidence scores,
                'raw_text': original OCR text
            }
        """
        result = {
            'check_number': None,
            'amount': None,
            'payor': None,
            'confidence': {
                'check_number': 0.0,
                'amount': 0.0,
                'payor': 0.0
            },
            'raw_text': ocr_text
        }

        # Parse check number
        check_number, check_conf = self._parse_check_number(ocr_text)
        result['check_number'] = check_number
        result['confidence']['check_number'] = check_conf

        # Parse amount
        amount, amount_conf = self._parse_amount(ocr_text)
        result['amount'] = amount
        result['confidence']['amount'] = amount_conf

        # Parse payor
        payor, payor_conf = self._parse_payor(ocr_text)
        result['payor'] = payor
        result['confidence']['payor'] = payor_conf

        return result

    def _parse_check_number(self, text: str) -> tuple:
        """
        Extract check number from text

        Args:
            text: OCR text

        Returns:
            Tuple of (check_number, confidence)
        """
        text_lower = text.lower()

        # Try each pattern
        for pattern in self.check_number_patterns:
            match = re.search(pattern, text_lower, re.IGNORECASE)
            if match:
                check_number = match.group(1)
                # Higher confidence if found with explicit label
                confidence = 0.9 if 'check' in pattern or 'number' in pattern else 0.7
                return check_number, confidence

        # Try to find isolated numbers in top-right corner area
        # (checks typically have number in top-right)
        numbers = re.findall(r'\b(\d{3,6})\b', text)
        if numbers:
            # Return the first number found (likely in top area)
            return numbers[0], 0.5

        return None, 0.0

    def _parse_amount(self, text: str) -> tuple:
        """
        Extract check amount from text

        Args:
            text: OCR text

        Returns:
            Tuple of (amount, confidence)
        """
        # Try patterns with dollar sign or amount label
        for pattern in self.amount_patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                amount_str = match.group(1).replace(',', '')
                try:
                    # Validate it's a valid number
                    amount_val = float(amount_str)
                    # Format as currency
                    formatted_amount = f"${amount_val:,.2f}"
                    confidence = 0.9 if '$' in match.group(0) else 0.7
                    return formatted_amount, confidence
                except ValueError:
                    continue

        # Try to find any dollar amounts
        dollar_matches = re.findall(r'\$\s*([\d,]+\.?\d*)', text)
        if dollar_matches:
            try:
                amount_str = dollar_matches[0].replace(',', '')
                amount_val = float(amount_str)
                formatted_amount = f"${amount_val:,.2f}"
                return formatted_amount, 0.6
            except ValueError:
                pass

        return None, 0.0

    def _parse_payor(self, text: str) -> tuple:
        """
        Extract payor (payer) name from text

        Args:
            text: OCR text

        Returns:
            Tuple of (payor_name, confidence)
        """
        # Look for "Pay to the order of" or similar phrases
        payor_patterns = [
            r'pay\s+to\s+the\s+order\s+of\s*:?\s*([A-Za-z\s&\.,\-]+?)(?:\n|\s{2,}|\$)',
            r'pay\s+to\s*:?\s*([A-Za-z\s&\.,\-]+?)(?:\n|\s{2,}|\$)',
            r'payee\s*:?\s*([A-Za-z\s&\.,\-]+?)(?:\n|\s{2,})',
        ]

        for pattern in payor_patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                payor = match.group(1).strip()
                # Clean up the name
                payor = self._clean_payor_name(payor)
                if payor:
                    confidence = 0.9 if 'order of' in pattern else 0.7
                    return payor, confidence

        # Fallback: Look for names after common check text
        # Names are typically capitalized words
        lines = text.split('\n')
        for i, line in enumerate(lines):
            line_lower = line.lower()
            if 'pay' in line_lower and i + 1 < len(lines):
                next_line = lines[i + 1].strip()
                # Check if next line looks like a name
                if self._looks_like_name(next_line):
                    return self._clean_payor_name(next_line), 0.5

        return None, 0.0

    def _clean_payor_name(self, name: str) -> str:
        """
        Clean up extracted payor name

        Args:
            name: Raw payor name

        Returns:
            Cleaned payor name
        """
        # Remove extra whitespace
        name = ' '.join(name.split())

        # Remove trailing punctuation except periods (for Inc., LLC., etc.)
        name = re.sub(r'[,\-]+$', '', name)

        # Remove common OCR artifacts
        name = re.sub(r'[_*]+', '', name)

        return name.strip()

    def _looks_like_name(self, text: str) -> bool:
        """
        Check if text looks like a person or company name

        Args:
            text: Text to check

        Returns:
            True if text looks like a name
        """
        # Names should have at least 2 characters
        if len(text) < 2:
            return False

        # Should contain mostly letters and spaces
        letter_count = sum(c.isalpha() or c.isspace() for c in text)
        if letter_count / len(text) < 0.7:
            return False

        # Should have at least one capital letter
        if not any(c.isupper() for c in text):
            return False

        return True

    def parse_written_amount(self, text: str) -> Optional[str]:
        """
        Parse written amount (e.g., "One Thousand Two Hundred Thirty-Four and 56/100")

        Args:
            text: OCR text

        Returns:
            Numeric amount as string or None
        """
        # This is complex and would require a full text-to-number converter
        # For now, return None and rely on numeric amount parsing
        # Could be implemented using libraries like word2number
        return None

    def validate_parsed_data(self, parsed_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Validate parsed check data

        Args:
            parsed_data: Dictionary from parse_check()

        Returns:
            Dictionary with validation results:
            {
                'is_valid': bool,
                'warnings': list of warning messages,
                'missing_fields': list of missing field names
            }
        """
        warnings = []
        missing_fields = []

        # Check for missing fields
        if not parsed_data.get('check_number'):
            missing_fields.append('check_number')
            warnings.append("Check number not found")

        if not parsed_data.get('amount'):
            missing_fields.append('amount')
            warnings.append("Check amount not found")

        if not parsed_data.get('payor'):
            missing_fields.append('payor')
            warnings.append("Payor name not found")

        # Check confidence scores
        confidence = parsed_data.get('confidence', {})
        for field in ['check_number', 'amount', 'payor']:
            conf_score = confidence.get(field, 0)
            if conf_score < 0.5 and parsed_data.get(field):
                warnings.append(f"Low confidence for {field}: {conf_score:.2f}")

        is_valid = len(missing_fields) == 0

        return {
            'is_valid': is_valid,
            'warnings': warnings,
            'missing_fields': missing_fields,
            'needs_review': len(warnings) > 0 or not is_valid
        }
