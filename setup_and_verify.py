# setup_and_verify.py
"""
Setup and verification script for the Library Management System
Ensures all dependencies and databases are ready
"""

import sys
from pathlib import Path
import subprocess
import os

# Set encoding to handle Unicode
os.environ['PYTHONIOENCODING'] = 'utf-8'

sys.path.insert(0, str(Path(__file__).parent))

def check_python_version():
    """Check Python version"""
    print("[*] Checking Python version...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"    [OK] Python {version.major}.{version.minor} installed")
        return True
    else:
        print(f"    [FAIL] Python 3.8+ required (found {version.major}.{version.minor})")
        return False

def check_dependencies():
    """Check if all required packages are installed"""
    print("\n[*] Checking dependencies...")
    
    required_packages = {
        'streamlit': 'streamlit',
        'sqlalchemy': 'sqlalchemy',
        'opencv': 'cv2',  # opencv-python imports as cv2
        'pillow': 'PIL',  # pillow imports as PIL
        'pandas': 'pandas',
        'pytesseract': 'pytesseract',
        'numpy': 'numpy'
    }
    
    missing = []
    for package_name, import_name in required_packages.items():
        try:
            __import__(import_name)
            print(f"    [OK] {package_name}")
        except ImportError:
            print(f"    [FAIL] {package_name} NOT FOUND")
            missing.append(package_name)
    
    if missing:
        print(f"\n[!] Missing packages: {', '.join(missing)}")
        print("    Run: pip install -r requirements.txt")
        return False
    
    return True

def check_tesseract():
    """Check if Tesseract OCR is installed"""
    print("\n[*] Checking Tesseract OCR...")
    
    try:
        import pytesseract
        version = pytesseract.get_tesseract_version()
        print(f"    [OK] Tesseract installed: {version}")
        return True
    except Exception as e:
        print(f"    [FAIL] Tesseract error: {str(e)}")
        print("    Install from: https://github.com/UB-Mannheim/tesseract/wiki")
        return False

def check_database():
    """Check if database is initialized"""
    print("\n[*] Checking database...")
    
    try:
        from database.db import SessionLocal, engine
        from models.employee import Employee
        from models.book import Book
        from models.transaction import Transaction
        
        # Create tables
        from database.db import Base
        Base.metadata.create_all(bind=engine)
        print("    [OK] Database tables created")
        
        # Count records
        session = SessionLocal()
        emp_count = session.query(Employee).count()
        book_count = session.query(Book).count()
        txn_count = session.query(Transaction).count()
        session.close()
        
        print(f"    [INFO] Employees: {emp_count}")
        print(f"    [INFO] Books: {book_count}")
        print(f"    [INFO] Transactions: {txn_count}")
        
        return True
    except Exception as e:
        print(f"    [FAIL] Database error: {str(e)}")
        return False

def check_ocr_modules():
    """Check if OCR modules are properly imported"""
    print("\n[*] Checking OCR modules...")
    
    try:
        from ocr.register_processor import RegisterProcessor
        from ocr.database_updater import DatabaseUpdater
        print("    [OK] OCR modules imported successfully")
        return True
    except Exception as e:
        print(f"    [FAIL] OCR import error: {str(e)}")
        return False

def check_streamlit():
    """Check if Streamlit is working"""
    print("\n[*] Checking Streamlit...")
    
    try:
        import streamlit
        print(f"    [OK] Streamlit {streamlit.__version__} installed")
        return True
    except Exception as e:
        print(f"    [FAIL] Streamlit error: {str(e)}")
        return False

def setup_summary(results):
    """Display setup summary"""
    print("\n" + "=" * 60)
    print("SETUP VERIFICATION SUMMARY")
    print("=" * 60)
    
    all_passed = all(results.values())
    
    for check_name, passed in results.items():
        status = "[PASS]" if passed else "[FAIL]"
        print(f"{check_name:<30} {status}")
    
    print("=" * 60)
    
    if all_passed:
        print("\n[SUCCESS] All checks passed! Your system is ready!")
        print("\n[NEXT] To start the application:")
        print("       streamlit run app.py")
        print("\n[TEST] To test OCR processing:")
        print("       python test_register_detection.py register_image.jpg")
    else:
        print("\n[ERROR] Some checks failed. Please fix the issues above.")
    
    print("\n" + "=" * 60)
    return all_passed

def main():
    print("=" * 60)
    print("LIBRARY MANAGEMENT SYSTEM - SETUP VERIFICATION")
    print("=" * 60)
    
    results = {
        "Python Version": check_python_version(),
        "Dependencies": check_dependencies(),
        "Tesseract OCR": check_tesseract(),
        "Database": check_database(),
        "OCR Modules": check_ocr_modules(),
        "Streamlit": check_streamlit(),
    }
    
    success = setup_summary(results)
    
    return 0 if success else 1

if __name__ == "__main__":
    sys.exit(main())
