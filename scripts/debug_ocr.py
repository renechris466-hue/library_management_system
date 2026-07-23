import sys
from pathlib import Path

# Ensure project root is on sys.path when running this script directly
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from ocr.ocr_engine import extract_text
from ocr.parser import parse_register, parse_register_loose
import cv2
import pytesseract
import traceback


def main():

    if len(sys.argv) < 2:
        print("Usage: debug_ocr.py <image_path>")
        return

    image_path = sys.argv[1]

    if not Path(image_path).exists():
        print(f"File not found: {image_path}")
        return

    text = extract_text(image_path)

    print("----- RAW OCR OUTPUT -----")
    print(text)
    print("----- END RAW OCR -----\n")

    records = parse_register(text)

    print("----- PARSED RECORDS -----")
    for r in records:
        print(r)
    print("----- END PARSED -----")

    loose_records = parse_register_loose(image_path)

    print("----- LOOSE PARSED RECORDS -----")
    for r in loose_records:
        print(r)
    print("----- END LOOSE PARSED -----")

    # Try alternate Tesseract PSM
    try:
        img = cv2.imread(image_path)
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        alt_text = pytesseract.image_to_string(gray, config='--oem 3 --psm 11')
        print('\n----- TESSERACT PSM 11 -----')
        print(alt_text)
        print('----- END PSM 11 -----')
    except Exception:
        print('Tesseract psm 11 attempt failed')
        traceback.print_exc()

    # Heuristic: find date-like tokens and print surrounding context
    try:
        import re

        combined = text

        print('\n----- DATE NEARBY CONTEXTS -----')

        pattern = r"\d{1,2}/\d{1,2}/\d{2,4}|\d{1,2}/\d{4}|\d{4}"

        for m in re.finditer(pattern, combined):

            start = max(0, m.start() - 60)
            end = min(len(combined), m.end() + 60)
            context = combined[start:end].replace('\n', ' ')
            print(f"...{context}...")

        print('----- END DATE CONTEXTS -----')
    except Exception:
        print('Date heuristic failed')
        traceback.print_exc()
    try:
        import re

        combined = text

        print('\n----- DATE NEARBY CONTEXTS -----')

        pattern = r"\d{1,2}/\d{1,2}/\d{2,4}|\d{1,2}/\d{4}|\d{4}"

        for m in re.finditer(pattern, combined):

            start = max(0, m.start() - 60)
            end = min(len(combined), m.end() + 60)
            context = combined[start:end].replace('\n', ' ')
            print(f"...{context}...")

        print('----- END DATE CONTEXTS -----')
    except Exception:
        print('Date heuristic failed')
        traceback.print_exc()


if __name__ == '__main__':
    main()
