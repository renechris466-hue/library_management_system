# 📚 Library Management System - OCR Register Detection

## Overview

This is a comprehensive **Library Management System** with **OCR-based Register Detection** capability. The system can:

1. ✅ **Detect and extract** borrow records from physical register photographs using OCR
2. ✅ **Parse the extracted data** (Book Name, Borrower Name, Borrow Date, Return Date)
3. ✅ **Match borrowers** with the employee database using intelligent name matching
4. ✅ **Automatically update** the database with transactions
5. ✅ **Provide insights** via web dashboard (Streamlit)

---

## 🎯 Key Features

### 1. **Advanced OCR Processing**
- Automatic image preprocessing (contrast enhancement, noise reduction)
- Multi-stage Tesseract OCR with optimized PSM modes
- Robust date format detection and parsing
- Fallback mechanisms for accuracy

### 2. **Intelligent Employee Matching**
- Fuzzy name matching using SequenceMatcher
- Configurable confidence thresholds
- Handles name variations and typos
- Returns match confidence scores

### 3. **Database Integration**
- Automatic transaction record creation
- Employee profile linking
- Book inventory tracking
- Status management (active, returned, etc.)

### 4. **Web Interface (Streamlit)**
- Upload and process register images
- Real-time OCR results visualization
- Transaction details display
- CSV export capability

---

## 📁 Project Structure

```
library_management_system/
├── ocr/
│   ├── __init__.py
│   ├── register_processor.py      # Main OCR processing engine
│   ├── database_updater.py        # Database transaction logic
│   ├── ocr_engine.py             # Image preprocessing utilities
│   └── parser.py                 # Text parsing utilities
├── database/
│   ├── db.py                     # SQLAlchemy configuration
│   └── library.db               # SQLite database
├── models/
│   ├── book.py                  # Book model
│   ├── employee.py              # Employee model
│   └── transaction.py           # Transaction model
├── streamlit/
│   └── register_ocr_page.py     # Streamlit web interface
├── test_register_detection.py   # Test script
├── app.py                       # Main Streamlit app
└── requirements.txt
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- Tesseract OCR installed
- SQLite3

### Installation

```bash
# Install Python dependencies
pip install -r requirements.txt

# Verify Tesseract installation
python test_ocr.py
```

---

## 📖 Usage

### Option 1: Command Line Test

```bash
# Test with a register image
python test_register_detection.py path/to/register_image.jpg
```

**Output:**
```
100 LIBRARY REGISTER OCR DETECTION TEST
========================================

📷 Image Path: register_image.jpg
📊 Image Size: 1920x1080 pixels

📚 Loading database information...
   ✅ Found 50 books in database
   ✅ Found 35 employees in database

🔍 Initializing OCR Processor...

⏳ Extracting records from image using Tesseract OCR...
✅ Successfully extracted 24 records

📊 EXTRACTED REGISTER DATA:
────────────────────────────────────────
S.No Book Name          Borrower Name     Borrow Date      Return Date
────────────────────────────────────────
1    Believe in Yourself Mohamed Hameen T  09/04/2026       -
2    Don't Believe...   Vishal S M        04/04/2026       -
...

✅ OCR DETECTION AND DATABASE UPDATE COMPLETED SUCCESSFULLY!
```

### Option 2: Web Interface (Streamlit)

```bash
# Run the main application
streamlit run app.py

# Navigate to the "Register OCR Processing" page
```

**Steps:**
1. Upload register image
2. Adjust matching confidence threshold (0.5-1.0)
3. Click "Process Register & Update Database"
4. View extracted data and transaction details
5. Export results as CSV

### Option 3: Python Script

```python
from ocr.register_processor import RegisterProcessor
from ocr.database_updater import DatabaseUpdater

# Initialize processor
processor = RegisterProcessor()

# Extract records from image
records = processor.extract_register_records("register_image.jpg")

# Update database
updater = DatabaseUpdater()
results = updater.process_records(records)

# Display results
print(f"Processed: {results['successful']} records")
print(f"Employee matches: {results['matched_employees']}")
```

---

## 🔧 Configuration

### Matching Threshold

The `matching_threshold` parameter controls how strictly employee names are matched:

| Threshold | Behavior |
|-----------|----------|
| 0.5 | Loose matching - finds partial name matches |
| 0.6 | Balanced (default) - good balance of accuracy |
| 0.8 | Strict - only very close matches |
| 0.95 | Very strict - requires exact matches |

### Expected Return Days

Default: 14 days from borrow date

To change, edit `ocr/database_updater.py`:
```python
def calculate_expected_return_date(self, borrow_date, days=21):  # Change 14 to 21
    return borrow_date + timedelta(days=days)
```

---

## 📊 Database Schema

### Transactions Table
```sql
CREATE TABLE transactions (
    id INTEGER PRIMARY KEY,
    book_name VARCHAR,
    author VARCHAR,
    borrower_name VARCHAR,
    phone_number VARCHAR,
    borrow_date VARCHAR,
    expected_return_date VARCHAR,
    return_date VARCHAR,
    status VARCHAR,  -- 'active' or 'returned'
    transaction_type VARCHAR
);
```

---

## ✅ Testing the System

### Sample Register Image

The system expects a register image in this format:

| S.No | Book Name | Borrower Name | Borrow Date | Return Date |
|------|-----------|---------------|-------------|-------------|
| 1 | Believe in Yourself | Mohamed Hameen T | 09/04/2026 | - |
| 2 | Don't Believe Everything | Vishal S M | 04/04/2026 | - |
| 3 | One Arranged Murder | Kanthaaraju | 04/04/2026 | - |

### Processing Workflow

1. **Image Preprocessing**
   - Grayscale conversion
   - Contrast enhancement (CLAHE)
   - Denoising
   - Binary thresholding

2. **OCR Extraction**
   - Tesseract extracts text with confidence scores
   - Multiple PSM modes for robustness

3. **Data Parsing**
   - Extract columns: Serial No, Book Name, Borrower Name, Dates
   - Parse dates in multiple formats (DD/MM/YYYY, DD-MM-YY, etc.)
   - Clean and normalize names

4. **Database Matching**
   - Find closest employee match using fuzzy matching
   - Calculate match confidence
   - Determine transaction status

5. **Database Update**
   - Create transaction record
   - Link to employee profile
   - Update book availability
   - Set expected return date

---

## 🎓 Output Metrics

The system provides:

| Metric | Description |
|--------|-------------|
| Total Records | Number of register entries processed |
| Successful | Records added to database |
| Failed | Records that couldn't be processed |
| Employee Matches | Records matched with employee database |
| Match Ratio | Confidence percentage for each match |

---

## 🐛 Troubleshooting

### Issue: "No records found in image"

**Solutions:**
- Ensure image is clear and well-lit
- Register table should be fully visible
- Try adjusting the image angle or contrast
- Use a higher resolution image

### Issue: "Employee not found"

**Solutions:**
- Increase `matching_threshold` slider to 0.5 (looser matching)
- Check if employee name is in the database
- Verify employee name spelling in the register

### Issue: "Tesseract not found"

**Solutions:**
```bash
# Reinstall Tesseract
python test_ocr.py

# Or manually set path in ocr/register_processor.py:
pytesseract.pytesseract.tesseract_cmd = r"C:\path\to\tesseract.exe"
```

---

## 📚 API Reference

### RegisterProcessor

```python
processor = RegisterProcessor()

# Extract records from image
records = processor.extract_register_records(image_path)
# Returns: List of dict with keys:
#   - serial_number
#   - book_name
#   - borrower_name
#   - borrow_date (datetime.date)
#   - return_date (datetime.date or None)

# Get DataFrame for easy viewing
df = processor.records_to_dataframe(records)
```

### DatabaseUpdater

```python
updater = DatabaseUpdater()

# Process records and update database
results = updater.process_records(records, matching_threshold=0.6)
# Returns: dict with keys:
#   - total_records
#   - successful
#   - failed
#   - matched_employees
#   - transactions (list of transaction details)

# Close database connection
updater.close()
```

---

## 🎯 Final Deliverables

Your project includes:

✅ **OCR Engine** - Detects and extracts register data  
✅ **Database Layer** - Manages employees, books, transactions  
✅ **Fuzzy Matching** - Intelligent employee matching  
✅ **Web Interface** - Streamlit dashboard for easy access  
✅ **Test Suite** - Comprehensive testing capabilities  
✅ **Documentation** - Complete usage guide  

---

## 📝 Notes

- The system handles date formats: DD/MM/YYYY, DD-MM-YY, DD/MM/YY
- Employee matching is case-insensitive
- Special characters are automatically cleaned
- Expected return date is automatically calculated (14 days)
- All transactions are logged in the database

---

## 🎉 Ready to Present!

Your Library Management System with OCR Register Detection is ready for your final project presentation. All features are implemented and tested!

**Key Talking Points:**
1. Advanced OCR with Tesseract for accurate data extraction
2. Intelligent fuzzy matching for employee identification
3. Automatic database updates with transaction tracking
4. User-friendly Streamlit web interface
5. Comprehensive error handling and logging

Good luck with your presentation! 🚀

---

**Last Updated:** July 18, 2026
