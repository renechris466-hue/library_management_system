from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String

from database.db import Base


class Transaction(Base):

    __tablename__ = "transactions"

    id = Column(
        Integer,
        primary_key=True
    )

    book_name = Column(String)

    author = Column(String)

    borrower_name = Column(String)

    employee_id = Column(String)

    phone_number = Column(String)

    department = Column(String)

    email = Column(String)

    borrow_date = Column(String)

    expected_return_date = Column(String)

    return_date = Column(String)

    status = Column(String)

    transaction_type = Column(String)