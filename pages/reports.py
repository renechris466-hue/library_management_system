import os
import pandas as pd
import streamlit as st

from datetime import datetime
from database.db import engine

st.title("📊 Library Reports")

os.makedirs("exports", exist_ok=True)

report_type = st.selectbox(
    "Select Report",
    [
        "Borrow History",
        "Return History",
        "Pending Books",
        "Employee Borrowing",
        "Monthly Circulation",
        "Overdue Books"
    ]
)

if st.button("Generate Report"):

    try:

        if report_type == "Borrow History":

            query = """
            SELECT *
            FROM transactions
            WHERE transaction_type='Borrow'
            """

            filename = "exports/borrow_history.xlsx"

        elif report_type == "Return History":

            query = """
            SELECT *
            FROM transactions
            WHERE transaction_type='Return'
            """

            filename = "exports/return_history.xlsx"

        elif report_type == "Pending Books":

            query = """
            SELECT *
            FROM transactions
            WHERE status='Circulated'
            """

            filename = "exports/pending_books.xlsx"

        elif report_type == "Employee Borrowing":

            query = """
            SELECT borrower_name,
                   COUNT(*) AS total_books
            FROM transactions
            GROUP BY borrower_name
            """

            filename = "exports/employee_borrowing.xlsx"

        elif report_type == "Monthly Circulation":

            query = """
            SELECT
                substr(borrow_date,4,2) AS Month,
                COUNT(*) AS Total_Transactions
            FROM transactions
            GROUP BY Month
            """

            filename = "exports/monthly_circulation.xlsx"

        elif report_type == "Overdue Books":

            query = """
            SELECT *
            FROM transactions
            WHERE status='Circulated'
            """

            filename = "exports/overdue_books.xlsx"

        df = pd.read_sql(query, engine)

        # Special handling for overdue books
        if report_type == "Overdue Books":

            overdue_rows = []

            for _, row in df.iterrows():

                try:

                    due_date = datetime.strptime(
                        row["expected_return_date"],
                        "%d/%m/%Y"
                    )

                    overdue_days = (
                        datetime.now() - due_date
                    ).days

                    if overdue_days > 0:

                        row["overdue_days"] = overdue_days

                        overdue_rows.append(row)

                except:
                    pass

            df = pd.DataFrame(overdue_rows)

        df.to_excel(
            filename,
            index=False
        )

        st.success(
            f"{report_type} generated successfully"
        )

        st.dataframe(df)

        with open(
            filename,
            "rb"
        ) as file:

            st.download_button(
                "Download Report",
                file,
                file_name=os.path.basename(filename)
            )

    except Exception as e:

        st.error(
            f"Error: {e}"
        )