from models.transaction import Transaction

def is_duplicate(session, data):

    record = session.query(
        Transaction
    ).filter(
        Transaction.book_name == data["book_name"],
        Transaction.borrower_name == data["borrower_name"],
        Transaction.borrow_date == data["borrow_date"]
    ).first()

    return record is not None
