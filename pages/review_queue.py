import streamlit as st

from database.db import SessionLocal
from models.review_queue import ReviewQueue

st.title("📝 Review Queue")

session = SessionLocal()

records = session.query(
    ReviewQueue
).filter(
    ReviewQueue.status == "Pending"
).all()

st.write(
    f"Pending Records : {len(records)}"
)

if len(records) == 0:

    st.success(
        "No Pending Records"
    )

else:

    for row in records:

        st.subheader(
            f"📖 {row.book_name}"
        )

        book_name = st.text_input(
            "Book Name",
            value=row.book_name,
            key=f"book_{row.id}"
        )

        author = st.text_input(
            "Author",
            value=row.author,
            key=f"author_{row.id}"
        )

        borrower_name = st.text_input(
            "Borrower Name",
            value=row.borrower_name,
            key=f"borrower_{row.id}"
        )

        borrow_date = st.text_input(
            "Borrow Date",
            value=row.borrow_date,
            key=f"borrow_{row.id}"
        )

        return_date = st.text_input(
            "Return Date",
            value=row.return_date,
            key=f"return_{row.id}"
        )

        st.info(
            f"Confidence Score : {row.confidence_score}%"
        )

        col1, col2, col3 = st.columns(3)

        with col1:

            if st.button(
                "✅ Approve",
                key=f"approve_{row.id}"
            ):

                row.status = "Approved"

                session.commit()

                st.success(
                    "Record Approved"
                )

                st.rerun()

        with col2:

            if st.button(
                "✏️ Edit & Approve",
                key=f"edit_{row.id}"
            ):

                row.book_name = book_name

                row.author = author

                row.borrower_name = borrower_name

                row.borrow_date = borrow_date

                row.return_date = return_date

                row.status = "Approved"

                session.commit()

                st.success(
                    "Record Updated & Approved"
                )

                st.rerun()

        with col3:

            if st.button(
                "❌ Reject",
                key=f"reject_{row.id}"
            ):

                row.status = "Rejected"

                session.commit()

                st.error(
                    "Record Rejected"
                )

                st.rerun()

        st.divider()

session.close()