import streamlit as st
from datetime import datetime

from database.db import SessionLocal
from models.transaction import Transaction

st.title("⚠️ Overdue Books")

session = SessionLocal()

records = session.query(
    Transaction
).filter(
    Transaction.status == "Circulated"
).all()

found = False

for row in records:

    try:

        due_date = datetime.strptime(
            row.expected_return_date,
            "%d/%m/%Y"
        )

        overdue_days = (
            datetime.now() - due_date
        ).days

        if overdue_days > 0:

            found = True

            st.error(
                f"""
📚 Book Name : {row.book_name}

👤 Borrower : {row.borrower_name}

📅 Borrow Date : {row.borrow_date}

📌 Due Date : {row.expected_return_date}

⚠️ Overdue Days : {overdue_days}
"""
            )

            st.divider()

    except Exception:
        pass

if found is False:

    st.success(
        "No Overdue Books Found"
    )

session.close()