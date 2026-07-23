from database.db import SessionLocal
from models.book import Book

session = SessionLocal()

books = session.query(Book).all()

print("Books Found:", len(books))

for book in books:
    print(
        book.title,
        book.author,
        book.total_copies,
        book.available_copies,
        book.status
    )

session.close()