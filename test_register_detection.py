# test_register_detection.py
"""
Test script for Register OCR Detection
Processes the register image and updates database
"""

import sys
from pathlib import Path
import cv2
import pytesseract
from PIL import Image
import json
from datetime import datetime

# Setup path
sys.path.insert(0, str(Path(__file__).parent))

from ocr.register_processor import RegisterProcessor
from ocr.database_updater import DatabaseUpdater
from database.db import SessionLocal
from models.book import Book
from models.employee import Employee

pytesseract.pytesseract.tesseract_cmd = r"C:\Users\rene.a\OneDrive - Wolters Kluwer\Desktop\library_management_system\tesseract.exe"

def get_database_info():
    """Get books and employees from database"""
    session = SessionLocal()
    
    books = session.query(Book).all()
    employees = session.query(Employee).all()
    
    book_titles = [b.title for b in books]
    employee_names = [e.name for e in employees]
    
    session.close()
    
    return book_titles, employee_names, books, employees

def test_ocr_detection(image_path="register_image.jpg"):
    """Test OCR detection on register image"""
    
    print("=" * 100)
    print("🎯 LIBRARY REGISTER OCR DETECTION TEST")
    print("=" * 100)
    
    # Check if image exists
    if not Path(image_path).exists():
        print(f"\n❌ Image not found at: {image_path}")
        print("📝 Please provide a valid path to the register image")
        return False
    
    try:
        # Step 1: Display image info
        print(f"\n📷 Image Path: {image_path}")
        image = Image.open(image_path)
        print(f"📊 Image Size: {image.size[0]}x{image.size[1]} pixels")
        
        # Step 2: Get database info
        print("\n📚 Loading database information...")
        book_titles, employee_names, books, employees = get_database_info()
        print(f"   ✅ Found {len(books)} books in database")
        print(f"   ✅ Found {len(employees)} employees in database")
        
        # Step 3: Initialize OCR Processor
        print("\n🔍 Initializing OCR Processor...")
        processor = RegisterProcessor()
        
        # Step 4: Extract records using OCR
        print("\n⏳ Extracting records from image using Tesseract OCR...")
        records = processor.extract_register_records(image_path)
        
        if not records:
            print("❌ No records extracted from image")
            print("💡 Tips:")
            print("   - Ensure the image is clear and well-lit")
            print("   - Ensure the register table is visible")
            print("   - Try different image angles or qualities")
            return False
        
        print(f"✅ Successfully extracted {len(records)} records\n")
        
        # Step 5: Display extracted data
        print("📊 EXTRACTED REGISTER DATA:")
        print("-" * 100)
        print(f"{'S.No':<5} {'Book Name':<30} {'Borrower Name':<25} {'Borrow Date':<15} {'Return Date':<15}")
        print("-" * 100)
        
        for i, record in enumerate(records, 1):
            book_name = record['book_name'][:27] + "..." if len(record['book_name']) > 30 else record['book_name']
            borrower = record['borrower_name'][:22] + "..." if len(record['borrower_name']) > 25 else record['borrower_name']
            borrow_date = str(record['borrow_date']) if record['borrow_date'] else '-'
            return_date = str(record['return_date']) if record['return_date'] else '-'
            
            print(f"{i:<5} {book_name:<30} {borrower:<25} {borrow_date:<15} {return_date:<15}")
        
        print("-" * 100)
        
        # Step 6: Match with database and update
        print("\n🔄 Processing records and matching with employee database...")
        updater = DatabaseUpdater()
        results = updater.process_records(records, matching_threshold=0.6)
        
        # Step 7: Display results
        print("\n📈 PROCESSING RESULTS:")
        print("-" * 100)
        print(f"Total Records Processed: {results['total_records']}")
        print(f"✅ Successfully Added:   {results['successful']}")
        print(f"❌ Failed to Add:        {results['failed']}")
        print(f"👤 Employee Matches:     {results['matched_employees']}")
        print("-" * 100)
        
        # Step 8: Display transaction details
        if results['transactions']:
            print("\n📝 TRANSACTION DETAILS:")
            print("-" * 100)
            
            for i, txn in enumerate(results['transactions'], 1):
                print(f"\nTransaction #{i}:")
                print(f"  📚 Book:              {txn['book']}")
                print(f"  👤 Borrower Name:     {txn['borrower']}")
                print(f"  ✓ Employee Matched:   {'Yes ✅' if txn['employee_matched'] else 'No ❌'}")
                print(f"  📊 Match Confidence:  {txn['match_ratio']:.1%}")
                print(f"  📅 Borrow Date:       {txn['borrow_date']}")
                print(f"  ↩️  Return Date:       {txn['return_date'] if txn['return_date'] else 'Not Returned Yet'}")
            
            print("\n" + "-" * 100)
        
        updater.close()
        
        print("\n" + "=" * 100)
        print("✅ OCR DETECTION AND DATABASE UPDATE COMPLETED SUCCESSFULLY!")
        print("=" * 100)
        
        return True
    
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    # Check command line arguments
    if len(sys.argv) > 1:
        image_path = sys.argv[1]
    else:
        image_path = "register_image.jpg"
    
    success = test_ocr_detection(image_path)
    sys.exit(0 if success else 1)
