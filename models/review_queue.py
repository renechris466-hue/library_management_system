from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String

from database.db import Base


class ReviewQueue(Base):

    __tablename__ = "review_queue"

    id = Column(
        Integer,
        primary_key=True
    )

    book_name = Column(
        String
    )

    author = Column(
        String
    )

    borrower_name = Column(
        String
    )

    borrow_date = Column(
        String
    )

    return_date = Column(
        String
    )

    confidence_score = Column(
        Integer
    )

    status = Column(
        String
    )