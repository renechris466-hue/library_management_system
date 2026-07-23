import os
import random
import pandas as pd
import streamlit as st

from database.db import SessionLocal

from models.book import Book
from models.employee import Employee
from models.transaction import Transaction

from ocr.ocr_engine import extract_text_data
from ocr.parser import parse_register

st.set_page_config(
    page_title="Register Upload",
    page_icon="📚",
    layout="wide"
)

st.title("📚 Full Register Upload")

session = SessionLocal()


def generate_isbn():
    return f"ISBN{random.randint(1000000000,9999999999)}"


def assign_category(book_name):

    title = book_name.lower()

    if "murder" in title:
        return "Crime"

    if "love" in title:
        return "Romance"

    if "ikigai" in title:
        return "Self Help"

    return "General"


uploaded_file = st.file_uploader(
    "Upload Register",
    type=["png", "jpg", "jpeg"]
)

if uploaded_file:

    os.makedirs(
        "uploads",
        exist_ok=True
    )

    file_path = os.path.join(
        "uploads",
        uploaded_file.name
    )

    with open(file_path, "wb") as f:
        f.write(
            uploaded_file.getbuffer()
        )

    with st.spinner(
        "Running OCR..."
    ):

        ocr_results = extract_text_data(
            file_path
        )

        # OCR DEBUG

        debug_rows = []

        for item in ocr_results:

            debug_rows.append({

                "text": item[1],

                "x": int(
                    item[0][0][0]
                ),

                "y": int(
                    item[0][0][1]
                )

            })

        st.subheader(
            "OCR Debug Output"
        )

        st.dataframe(
            pd.DataFrame(debug_rows),
            use_container_width=True
        )

        employees = session.query(
            Employee
        ).all()

        employee_names = [

            emp.name.strip()

            for emp in employees

            if emp.name
        ]

        records = parse_register(
            ocr_results,
            employee_names
        )

    st.success(
        f"{len(records)} records detected"
    )

    st.subheader(
        "Parsed Records"
    )

    df = pd.DataFrame(records)

    edited_df = st.data_editor(
        df,
        use_container_width=True,
        num_rows="dynamic"
    )

    if st.button(
        "✅ Save Transactions"
    ):

        saved_count = 0

        for _, row in edited_df.iterrows():

            book_name = str(
                row.get(
                    "book_name",
                    ""
                )
            ).strip()

            borrower_name = str(
                row.get(
                    "borrower_name",
                    ""
                )
            ).strip()

            borrow_date = str(
                row.get(
                    "borrow_date",
                    ""
                )
            ).strip()

            return_date = str(
                row.get(
                    "return_date",
                    ""
                )
            ).strip()

            if not book_name:
                continue

            # BOOK LOOKUP

            book = session.query(
                Book
            ).filter(
                Book.title == book_name
            ).first()

            if not book:

                book = Book(

                    title=book_name,

                    author="Unknown",

                    isbn=generate_isbn(),

                    category=assign_category(
                        book_name
                    ),

                    publisher="OCR Imported",

                    total_copies=1,

                    available_copies=1,

                    status="Placed in Shelf"
                )

                session.add(book)

                session.commit()

                session.refresh(book)

            # EMPLOYEE LOOKUP

            employee = None

            if borrower_name:

                employee = session.query(
                    Employee
                ).filter(
                    Employee.name ==
                    borrower_name
                ).first()

            if (
                borrower_name
                and not employee
            ):

                count = (
                    session.query(
                        Employee
                    ).count()
                ) + 1

                employee = Employee(

                    employee_id=
                    f"EMP{count:03d}",

                    name=
                    borrower_name,

                    phone_number="",

                    department="",

                    email=""
                )

                session.add(employee)

                session.commit()

                session.refresh(employee)

            # STATUS

            returned = (
                return_date
                and return_date.strip()
                not in [
                    "",
                    "-",
                    "nan",
                    "None"
                ]
            )

            if returned:

                transaction_status = (
                    "Returned"
                )

                book.status = (
                    "Placed in Shelf"
                )

                book.available_copies = (
                    book.total_copies
                )

            else:

                transaction_status = (
                    "Circulated"
                )

                book.status = (
                    "Circulated"
                )

                book.available_copies = max(
                    book.available_copies - 1,
                    0
                )

            transaction = Transaction(

                book_name=
                book.title,

                author=
                book.author,

                borrower_name=
                borrower_name,

                employee_id=
                (
                    employee.employee_id
                    if employee
                    else ""
                ),

                borrow_date=
                borrow_date,

                return_date=
                return_date,

                status=
                transaction_status
            )

            session.add(transaction)

            session.add(book)

            saved_count += 1

        session.commit()

        st.success(
            f"{saved_count} transaction(s) saved successfully."
        )

session.close()
