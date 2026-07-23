import streamlit as st

from database.db import SessionLocal

from models.book import Book
from models.employee import Employee
from models.transaction import Transaction

try:
    from models.review_queue import ReviewQueue
    review_queue_available = True
except:
    review_queue_available = False


st.title("⚙️ Admin Control Center")

session = SessionLocal()

st.warning(
    "Administrative actions cannot be undone."
)

st.divider()

col1, col2 = st.columns(2)

# ==========================
# RESET TRANSACTIONS
# ==========================

with col1:

    if st.button(
        "🔄 Reset Transactions",
        use_container_width=True
    ):

        session.query(
            Transaction
        ).delete()

        books = session.query(
            Book
        ).all()

        for book in books:

            if hasattr(
                book,
                "status"
            ):
                book.status = (
                    "Placed in Shelf"
                )

            if (
                hasattr(book, "total_copies")
                and hasattr(book, "available_copies")
            ):
                book.available_copies = (
                    book.total_copies
                )

        session.commit()

        st.success(
            "Transactions cleared and books reset."
        )

# ==========================
# RESET REVIEW QUEUE
# ==========================

with col2:

    if review_queue_available:

        if st.button(
            "🧹 Clear Review Queue",
            use_container_width=True
        ):

            session.query(
                ReviewQueue
            ).delete()

            session.commit()

            st.success(
                "Review Queue cleared."
            )

st.divider()

col3, col4 = st.columns(2)

# ==========================
# RESET EMPLOYEES
# ==========================

with col3:

    if st.button(
        "👥 Reset Employees",
        use_container_width=True
    ):

        session.query(
            Employee
        ).delete()

        session.commit()

        st.success(
            "Employee Master cleared."
        )

# ==========================
# RESET BOOKS
# ==========================

with col4:

    if st.button(
        "📚 Reset Books",
        use_container_width=True
    ):

        session.query(
            Book
        ).delete()

        session.commit()

        st.success(
            "Book Master cleared."
        )

st.divider()

# ==========================
# DATABASE SUMMARY
# ==========================

book_count = session.query(
    Book
).count()

employee_count = session.query(
    Employee
).count()

transaction_count = session.query(
    Transaction
).count()

st.subheader("📊 Database Summary")

c1, c2, c3 = st.columns(3)

c1.metric(
    "Books",
    book_count
)

c2.metric(
    "Employees",
    employee_count
)

c3.metric(
    "Transactions",
    transaction_count
)

session.close()