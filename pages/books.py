import streamlit as st

from database.db import SessionLocal
from models.book import Book
from models.transaction import Transaction

st.title("📚 Library Workflow Board")

session = SessionLocal()

available_books = session.query(Book).filter(
    Book.status == "Placed in Shelf"
).all()

circulated_books = session.query(Book).filter(
    Book.status == "Circulated"
).all()

returned_books = session.query(
    Transaction
).filter(
    Transaction.status == "Returned"
).all()

# KPI

k1, k2, k3 = st.columns(3)

k1.metric(
    "✅ Available",
    len(available_books)
)

k2.metric(
    "🔄 Borrowed",
    len(circulated_books)
)

k3.metric(
    "📦 Returned",
    len(returned_books)
)

st.markdown("""
<style>

.kanban-card{
    background:linear-gradient(
        135deg,
        #1e293b,
        #0f172a
    );
    color:white;
    padding:18px;
    border-radius:18px;
    margin-bottom:15px;
    box-shadow:
    0 8px 25px rgba(
        0,0,0,.25
    );
    border:1px solid rgba(
        255,255,255,.08
    );
}

.book-title{
    font-size:20px;
    font-weight:bold;
    color:white;
}

.book-author{
    color:#cbd5e1;
}

.available{
    color:#22c55e;
    font-weight:bold;
}

.borrowed{
    color:#ef4444;
    font-weight:bold;
}

.returned{
    color:#38bdf8;
    font-weight:bold;
}

</style>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

# AVAILABLE BOOKS

with col1:

    st.subheader("✅ Placed in Shelf")

    for book in available_books:

        st.markdown(f"""
        <div class="kanban-card">

        <div class="book-title">
        📗 {book.title}
        </div>

        <div class="book-author">
        ✍️ {book.author}
        </div>

        <br>

        <div class="available">
        Available
        </div>

        <br>

        📚 {book.available_copies}/{book.total_copies}

        </div>
        """, unsafe_allow_html=True)

        c1, c2 = st.columns(2)

        with c1:

            if st.button(
                "✏ Edit",
                key=f"edit_{book.id}"
            ):
                st.session_state[
                    "edit_book"
                ] = book.id

        with c2:

            if st.button(
                "🗑 Delete",
                key=f"delete_{book.id}"
            ):

                session.delete(book)

                session.commit()

                st.rerun()

# BORROWED BOOKS

with col2:

    st.subheader("🔄 Circulated")

    for book in circulated_books:

        st.markdown(f"""
        <div class="kanban-card">

        <div class="book-title">
        📕 {book.title}
        </div>

        <div class="book-author">
        ✍️ {book.author}
        </div>

        <br>

        <div class="borrowed">
        Currently Borrowed
        </div>

        </div>
        """, unsafe_allow_html=True)

        c1, c2 = st.columns(2)

        with c1:

            if st.button(
                "✏ Edit",
                key=f"edit_borrow_{book.id}"
            ):
                st.session_state[
                    "edit_book"
                ] = book.id

        with c2:

            if st.button(
                "🗑 Delete",
                key=f"delete_borrow_{book.id}"
            ):

                session.delete(book)

                session.commit()

                st.rerun()

# RETURNED HISTORY

with col3:

    st.subheader("📦 Returned")

    for txn in returned_books:

        st.markdown(f"""
        <div class="kanban-card">

        <div class="book-title">
        ✅ {txn.book_name}
        </div>

        <div class="book-author">
        👤 {txn.borrower_name}
        </div>

        <br>

        <div class="returned">
        Returned
        </div>

        <br>

        📅 {txn.return_date}

        </div>
        """, unsafe_allow_html=True)

# EDIT BOOK

if "edit_book" in st.session_state:

    book = session.query(Book).filter(
        Book.id ==
        st.session_state["edit_book"]
    ).first()

    if book:

        st.divider()

        st.subheader("✏ Edit Book")

        title = st.text_input(
            "Title",
            value=book.title
        )

        author = st.text_input(
            "Author",
            value=book.author
        )

        category = st.text_input(
            "Category",
            value=book.category
        )

        publisher = st.text_input(
            "Publisher",
            value=book.publisher
        )

        total_copies = st.number_input(
            "Total Copies",
            value=book.total_copies,
            min_value=1
        )

        if st.button(
            "💾 Save Changes"
        ):

            book.title = title
            book.author = author
            book.category = category
            book.publisher = publisher
            book.total_copies = total_copies

            session.commit()

            del st.session_state[
                "edit_book"
            ]

            st.success(
                "Book updated successfully"
            )

            st.rerun()

session.close()