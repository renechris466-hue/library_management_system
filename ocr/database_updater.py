# ocr/database_updater.py

from database.db import SessionLocal
from models.transaction import Transaction
from models.employee import Employee
from models.book import Book
from datetime import datetime, timedelta
from difflib import SequenceMatcher

class DatabaseUpdater:
    """Update database with OCR extracted register data"""
    
    def __init__(self):
        self.session = SessionLocal()
    
    def find_matching_employee(self, borrower_name, threshold=0.6):
        """Find matching employee by name similarity"""
        employees = self.session.query(Employee).all()
        
        best_match = None
        best_ratio = 0
        
        for employee in employees:
            # Compare names using sequence matching
            ratio = SequenceMatcher(None, borrower_name.lower(), employee.name.lower()).ratio()
            
            if ratio > best_ratio and ratio >= threshold:
                best_ratio = ratio
                best_match = employee
        
        return best_match, best_ratio
    
    def find_book_by_name(self, book_name):
        """Find book by name"""
        books = self.session.query(Book).filter(
            Book.title.ilike(f'%{book_name}%')
        ).all()
        
        if books:
            return books[0]  # Return first match
        return None
    
    def calculate_expected_return_date(self, borrow_date, days=14):
        """Calculate expected return date (14 days from borrow date)"""
        return borrow_date + timedelta(days=days)
    
    def add_transaction(self, record, employee=None):
        """Add transaction to database"""
        try:
            book = self.find_book_by_name(record['book_name'])
            
            # Determine status
            if record['return_date']:
                status = 'returned'
            else:
                status = 'active'
            
            # Get employee phone number if matched
            phone_number = employee.phone_number if employee else ''
            borrower_name = employee.name if employee else record['borrower_name']
            
            transaction = Transaction(
                book_name=record['book_name'],
                author=book.author if book else 'Unknown',
                borrower_name=borrower_name,
                phone_number=phone_number,
                borrow_date=record['borrow_date'].strftime('%d/%m/%Y') if record['borrow_date'] else None,
                expected_return_date=self.calculate_expected_return_date(record['borrow_date']).strftime('%d/%m/%Y') if record['borrow_date'] else None,
                return_date=record['return_date'].strftime('%d/%m/%Y') if record['return_date'] else None,
                status=status,
                transaction_type='borrow'
            )
            
            self.session.add(transaction)
            return True
        
        except Exception as e:
            print(f"Error adding transaction: {str(e)}")
            return False
    
    def process_records(self, records, matching_threshold=0.6):
        """Process OCR records and update database"""
        results = {
            'total_records': len(records),
            'successful': 0,
            'failed': 0,
            'matched_employees': 0,
            'transactions': []
        }
        
        for record in records:
            # Try to match employee
            employee, match_ratio = self.find_matching_employee(
                record['borrower_name'], 
                threshold=matching_threshold
            )
            
            # Add transaction
            if self.add_transaction(record, employee):
                results['successful'] += 1
                if employee:
                    results['matched_employees'] += 1
                
                results['transactions'].append({
                    'book': record['book_name'],
                    'borrower': employee.name if employee else record['borrower_name'],
                    'employee_matched': employee is not None,
                    'match_ratio': match_ratio,
                    'borrow_date': str(record['borrow_date']),
                    'return_date': str(record['return_date']) if record['return_date'] else None
                })
            else:
                results['failed'] += 1
        
        # Commit all changes
        try:
            self.session.commit()
            print(f"✅ Successfully added {results['successful']} transactions to database")
        except Exception as e:
            self.session.rollback()
            print(f"❌ Error committing transactions: {str(e)}")
            results['failed'] = len(records)
            results['successful'] = 0
        
        return results
    
    def close(self):
        """Close database session"""
        self.session.close()
