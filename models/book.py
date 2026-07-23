from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String

from database.db import Base


class Book(Base):

    __tablename__ = "books"

    id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    title = Column(
        String,
        nullable=False
    )

    author = Column(
        String,
        nullable=False
    )

    isbn = Column(
        String,
        default=""
    )

    category = Column(
        String,
        default=""
    )

    publisher = Column(
        String,
        default=""
    )

    total_copies = Column(
        Integer,
        default=1
    )

    available_copies = Column(
        Integer,
        default=1
    )

    status = Column(
        String,
        default="Placed in Shelf"
    )

    def __repr__(self):

        return (
            f"<Book("
            f"{self.title}, "
            f"{self.author})>"
        )