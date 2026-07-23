import streamlit as st

from database.db import SessionLocal
from models.transaction import Transaction

st.title("🔍 Search Library Records")

session = SessionLocal()

book_name = st.text_input(
    "Book Name"
)

employee_name = st.text_input(
    "Employee Name"
)

borrow_date = st.text_input(
    "Borrow Date (DD/MM/YYYY)"
)

return_date = st.text_input(
    "Return Date (DD/MM/YYYY)"
)

status = st.selectbox(
    "Status",
    [
        "All",
        "Borrowed",
        "Returned"
    ]
)

query = session.query(Transaction)

if book_name:

    query = query.filter(
        Transaction.book_name.contains(
            book_name
        )
    )

if employee_name:

    query = query.filter(
        Transaction.borrower_name.contains(
            employee_name
        )
    )

if borrow_date:

    query = query.filter(
        Transaction.borrow_date == borrow_date
    )

if return_date:

    query = query.filter(
        Transaction.return_date == return_date
    )

if status != "All":

    query = query.filter(
        Transaction.status == status
    )

records = query.all()

st.divider()

st.subheader("Search Results")

if len(records) == 0:

    st.warning(
        "No Records Found"
    )

else:

    for row in records:

        st.write(
            f"""
Book Name : {row.book_name}

Borrower : {row.borrower_name}

Borrow Date : {row.borrow_date}

Expected Return Date : {row.expected_return_date}

Return Date : {row.return_date}

Status : {row.status}
"""
        )

        st.divider()

session.close()