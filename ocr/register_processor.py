# ocr/register_processor.py

import cv2
import pytesseract
import numpy as np
import pandas as pd
import re
from datetime import datetime
from pathlib import Path

pytesseract.pytesseract.tesseract_cmd = r"C:\Users\rene.a\OneDrive - Wolters Kluwer\Desktop\library_management_system\tesseract.exe"


class RegisterProcessor:
    """Process library borrow register images using OCR"""

    def __init__(self):
        self.tesseract_path = r"C:\Users\rene.a\OneDrive - Wolters Kluwer\Desktop\library_management_system\tesseract.exe"

    def deskew_image(self, gray_image):
        coords = np.column_stack(np.where(gray_image > 0))
        if coords.size == 0:
            return gray_image

        angle = cv2.minAreaRect(coords)[-1]
        if angle < -45:
            angle = -(90 + angle)
        else:
            angle = -angle

        (h, w) = gray_image.shape[:2]
        M = cv2.getRotationMatrix2D((w / 2, h / 2), angle, 1.0)
        rotated = cv2.warpAffine(
            gray_image,
            M,
            (w, h),
            flags=cv2.INTER_CUBIC,
            borderMode=cv2.BORDER_REPLICATE,
        )
        return rotated

    def preprocess_image(self, image_path):
        """Preprocess image for better OCR accuracy"""
        image = cv2.imread(str(image_path))

        if image is None:
            raise ValueError(f"Could not load image: {image_path}")

        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8, 8))
        enhanced = clahe.apply(gray)
        blurred = cv2.GaussianBlur(enhanced, (5, 5), 0)

        thresh = cv2.adaptiveThreshold(
            blurred,
            255,
            cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
            cv2.THRESH_BINARY,
            17,
            9,
        )

        if np.mean(thresh) > 127:
            thresh = cv2.bitwise_not(thresh)

        kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (2, 2))
        processed = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel, iterations=1)
        processed = cv2.morphologyEx(processed, cv2.MORPH_CLOSE, kernel, iterations=1)
        processed = self.deskew_image(processed)

        return processed

    def extract_text_from_image(self, image_path):
        """Extract text from image using Tesseract OCR"""
        try:
            preprocessed = self.preprocess_image(image_path)
            config = r'--oem 1 --psm 6'
            text = pytesseract.image_to_string(preprocessed, config=config, lang='eng')
            return text
        except Exception as e:
            print(f"Error extracting text: {str(e)}")
            raise

    def parse_register_data(self, text):
        """Parse OCR text into structured data"""
        lines = [line.strip() for line in text.splitlines() if line.strip()]
        records = []

        for line in lines:
            if any(keyword in line for keyword in ['S.No', 'Book Name', 'Borrower', 'Borrower Name', 'Register']):
                continue

            parts = [p.strip() for p in re.split(r'\t|\||\s{2,}', line) if p.strip()]
            dates = re.findall(r'\d{1,2}[/-]\d{1,2}[/-]\d{2,4}', line)

            if not dates:
                continue

            borrow_date = dates[0]
            return_date = dates[1] if len(dates) > 1 else None

            if len(parts) >= 4:
                record = {
                    'serial_number': parts[0],
                    'book_name': parts[1],
                    'borrower_name': parts[2],
                    'borrow_date': borrow_date,
                    'return_date': return_date
                }
                records.append(record)
                continue

            if len(parts) == 3:
                record = {
                    'serial_number': '',
                    'book_name': parts[0],
                    'borrower_name': parts[1],
                    'borrow_date': borrow_date,
                    'return_date': return_date
                }
                records.append(record)
                continue

            cleaned = re.sub(r'\s{2,}', ' | ', line)
            line_parts = [p.strip() for p in cleaned.split('|') if p.strip()]
            if len(line_parts) >= 3:
                record = {
                    'serial_number': '',
                    'book_name': line_parts[0],
                    'borrower_name': line_parts[1],
                    'borrow_date': borrow_date,
                    'return_date': return_date
                }
                records.append(record)

        return records

    def parse_date(self, date_str):
        """Parse date string in various formats"""
        if not date_str or date_str == '-':
            return None

        date_formats = [
            '%d/%m/%Y',
            '%d-%m-%Y',
            '%Y-%m-%d',
            '%d/%m/%y',
            '%d-%m-%y'
        ]

        for fmt in date_formats:
            try:
                return datetime.strptime(date_str.strip(), fmt).date()
            except ValueError:
                continue

        return None

    def clean_borrower_name(self, name):
        """Clean and standardize borrower name"""
        name = re.sub(r'\s+', ' ', name).strip()
        name = re.sub(r'[^a-zA-Z0-9\s.-]', '', name)
        return name

    def extract_register_records(self, image_path):
        """Main method to extract register records from image"""
        print(f"Processing image: {image_path}")
        text = self.extract_text_from_image(image_path)
        print(f"Extracted text:\n{text[:500]}...\n")

        records = self.parse_register_data(text)
        cleaned_records = []
        for record in records:
            cleaned_record = {
                'serial_number': record.get('serial_number', ''),
                'book_name': record.get('book_name', '').strip(),
                'borrower_name': self.clean_borrower_name(record.get('borrower_name', '')),
                'borrow_date': self.parse_date(record.get('borrow_date', '')),
                'return_date': self.parse_date(record.get('return_date', '')) if record.get('return_date') else None
            }

            if cleaned_record['borrow_date']:
                cleaned_records.append(cleaned_record)

        return cleaned_records

    def records_to_dataframe(self, records):
        """Convert records to pandas DataFrame"""
        df = pd.DataFrame(records)
        return df
