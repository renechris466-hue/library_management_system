from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String

from database.db import Base


class Employee(Base):

    __tablename__ = "employees"

    id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    employee_id = Column(
        String,
        unique=True,
        nullable=False
    )

    name = Column(
        String,
        nullable=False
    )

    phone_number = Column(
        String,
        default=""
    )

    department = Column(
        String,
        default=""
    )

    email = Column(
        String,
        default=""
    )

    def __repr__(self):

        return (
            f"<Employee("
            f"{self.employee_id}, "
            f"{self.name})>"
        )