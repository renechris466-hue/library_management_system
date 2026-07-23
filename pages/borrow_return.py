import streamlit as st

from database.db import SessionLocal

from models.book import Book
from models.transaction import Transaction

st.title("📖 Borrow / Return Management")

session = SessionLocal()

transactions = session.query(
    Transaction
).all()

if not transactions:

    st.info(
        "No transactions available."
    )

for transaction in transactions:

    st.markdown("---")

    st.subheader(
        transaction.book_name
    )

    st.write(
        f"👤 Borrower : {transaction.borrower_name}"
    )

    st.write(
        f"📅 Borrow Date : {transaction.borrow_date}"
    )

    st.write(
        f"📌 Status : {transaction.status}"
    )

    if transaction.status == "Circulated":

        if st.button(
            f"✅ Return Book {transaction.id}"
        ):

            transaction.status = "Returned"

            transaction.return_date = "Today"

            book = session.query(
                Book
            ).filter(
                Book.title ==
                transaction.book_name
            ).first()

            if book:

                if (
                    book.available_copies <
                    book.total_copies
                ):

                    book.available_copies += 1

                book.status = (
                    "Placed in Shelf"
                )

                session.add(book)

            session.add(transaction)

            session.commit()

            st.success(
                "Book Returned Successfully"
            )

            st.rerun()

    if st.button(
        f"🗑 Delete Transaction {transaction.id}"
    ):

        session.delete(
            transaction
        )

        session.commit()

        st.success(
            "Transaction Deleted"
        )

        st.rerun()

session.close()