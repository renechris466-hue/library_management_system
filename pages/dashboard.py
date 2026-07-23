import streamlit as st
import pandas as pd
import plotly.express as px

from database.db import SessionLocal

from models.book import Book
from models.employee import Employee
from models.transaction import Transaction

try:
    from models.review_queue import ReviewQueue
    review_queue_exists = True
except:
    review_queue_exists = False


st.set_page_config(
    page_title="Dashboard",
    page_icon="📊",
    layout="wide"
)

session = SessionLocal()

# =========================
# DATABASE COUNTS
# =========================

total_books = session.query(Book).count()

total_employees = session.query(
    Employee
).count()

total_transactions = session.query(
    Transaction
).count()

circulated_books = session.query(
    Book
).filter(
    Book.status == "Circulated"
).count()

available_books = session.query(
    Book
).filter(
    Book.status == "Placed in Shelf"
).count()

returned_books = session.query(
    Transaction
).filter(
    Transaction.status == "Returned"
).count()

pending_reviews = 0

if review_queue_exists:

    pending_reviews = session.query(
        ReviewQueue
    ).filter(
        ReviewQueue.status == "Pending"
    ).count()

# =========================
# HEADER
# =========================

st.title("📚 Library Dashboard")

st.caption(
    "Real-time Library Analytics"
)

# =========================
# KPI CARDS
# =========================

col1, col2, col3, col4, col5, col6 = st.columns(6)

col1.metric(
    "📚 Books",
    total_books
)

col2.metric(
    "👥 Employees",
    total_employees
)

col3.metric(
    "🔄 Circulated",
    circulated_books
)

col4.metric(
    "✅ Available",
    available_books
)

col5.metric(
    "📖 Transactions",
    total_transactions
)

col6.metric(
    "⚠ Reviews",
    pending_reviews
)

st.divider()

# =========================
# CHARTS
# =========================

left, right = st.columns(2)

with left:

    inventory_df = pd.DataFrame({

        "Status": [
            "Available",
            "Circulated"
        ],

        "Count": [
            available_books,
            circulated_books
        ]
    })

    fig = px.pie(
        inventory_df,
        values="Count",
        names="Status",
        title="Inventory Status",
        hole=.6
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with right:

    transaction_df = pd.DataFrame({

        "Type": [
            "Returned",
            "Active Loans"
        ],

        "Count": [
            returned_books,
            max(
                total_transactions -
                returned_books,
                0
            )
        ]
    })

    fig2 = px.bar(
        transaction_df,
        x="Type",
        y="Count",
        color="Type",
        title="Transaction Summary"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

st.divider()

# =========================
# RECENT TRANSACTIONS
# =========================

st.subheader(
    "📋 Recent Transactions"
)

recent_transactions = session.query(
    Transaction
).order_by(
    Transaction.id.desc()
).limit(10).all()

transaction_data = []

for item in recent_transactions:

    transaction_data.append({

        "Book":
        item.book_name,

        "Borrower":
        item.borrower_name,

        "Borrow Date":
        item.borrow_date,

        "Return Date":
        item.return_date,

        "Status":
        item.status
    })

if transaction_data:

    st.dataframe(
        pd.DataFrame(
            transaction_data
        ),
        use_container_width=True
    )

else:

    st.info(
        "No transactions available."
    )

session.close()