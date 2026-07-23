import streamlit as st
from datetime import datetime

from database.db import SessionLocal
from models.transaction import Transaction

st.title("⏳ Pending Books")

session = SessionLocal()

records = session.query(
    Transaction
).filter(
    Transaction.status == "Circulated"
).all()

if len(records) == 0:

    st.warning(
        "No Pending Books"
    )

else:

    for row in records:

        st.subheader(
            row.book_name
        )

        st.write(
            f"👤 Borrower : {row.borrower_name}"
        )

        st.write(
            f"📅 Borrow Date : {row.borrow_date}"
        )

        st.write(
            f"📌 Due Date : {row.expected_return_date}"
        )

        try:

            due_date = datetime.strptime(
                row.expected_return_date,
                "%d/%m/%Y"
            )

            overdue_days = (
                datetime.now() - due_date
            ).days

            if overdue_days > 0:

                st.error(
                    f"Overdue Days : {overdue_days}"
                )

            else:

                st.success(
                    "Within Due Date"
                )

        except Exception:

            st.warning(
                "Expected Return Date Missing"
            )

        st.divider()

session.close()