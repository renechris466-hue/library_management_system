# ocr/demo_register_ocr.py
"""
Demo script to process library borrow register image and update database
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

from ocr.register_processor import RegisterProcessor
from ocr.database_updater import DatabaseUpdater
import pandas as pd

def process_register_image(image_path):
    """
    Main function to process register image and update database
    
    Args:
        image_path: Path to the register image
    
    Returns:
        dict: Processing results
    """
    print("=" * 80)
    print("🎯 LIBRARY BORROW REGISTER OCR PROCESSING")
    print("=" * 80)
    
    try:
        # Step 1: Initialize OCR Processor
        print("\n📷 Step 1: Initializing OCR Processor...")
        processor = RegisterProcessor()
        
        # Step 2: Extract records from image
        print("\n🔍 Step 2: Extracting records from image using OCR...")
        records = processor.extract_register_records(image_path)
        
        if not records:
            print("❌ No records found in image!")
            return {'error': 'No records extracted'}
        
        print(f"✅ Found {len(records)} records")
        
        # Step 3: Display extracted records
        print("\n📊 Step 3: Extracted Records:")
        print("-" * 80)
        df = processor.records_to_dataframe(records)
        print(df.to_string())
        print("-" * 80)
        
        # Step 4: Match with employees and update database
        print("\n🔄 Step 4: Matching with employee database and updating...")
        updater = DatabaseUpdater()
        results = updater.process_records(records, matching_threshold=0.6)
        
        # Step 5: Display results
        print("\n📈 Step 5: Processing Results:")
        print("-" * 80)
        print(f"Total Records Processed: {results['total_records']}")
        print(f"✅ Successfully Added: {results['successful']}")
        print(f"❌ Failed: {results['failed']}")
        print(f"👤 Employee Matches: {results['matched_employees']}")
        print("-" * 80)
        
        # Step 6: Display detailed transaction info
        if results['transactions']:
            print("\n📝 Transaction Details:")
            print("-" * 80)
            for i, txn in enumerate(results['transactions'], 1):
                print(f"\n Transaction {i}:")
                print(f"  📚 Book: {txn['book']}")
                print(f"  👤 Borrower: {txn['borrower']}")
                print(f"  ✓ Employee Matched: {'Yes' if txn['employee_matched'] else 'No'}")
                print(f"  📊 Match Confidence: {txn['match_ratio']:.1%}")
                print(f"  📅 Borrow Date: {txn['borrow_date']}")
                print(f"  ↩️  Return Date: {txn['return_date'] if txn['return_date'] else 'Not Returned'}")
        
        updater.close()
        
        print("\n" + "=" * 80)
        print("✅ Processing completed successfully!")
        print("=" * 80)
        
        return {
            'success': True,
            'results': results,
            'records': records
        }
    
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()
        return {'error': str(e)}

if __name__ == "__main__":
    # Example usage
    image_path = "register_image.jpg"  # Change to your image path
    
    if len(sys.argv) > 1:
        image_path = sys.argv[1]
    
    result = process_register_image(image_path)
    
    if 'error' in result:
        print(f"Processing failed: {result['error']}")
    else:
        print("\n✅ All transactions have been added to the database!")
