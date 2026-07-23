import streamlit as st
import pandas as pd

from database.db import SessionLocal
from models.employee import Employee

st.title("👥 Employee Management")

session = SessionLocal()

employees = session.query(
    Employee
).all()

if employees:

    data = []

    for employee in employees:

        data.append({

            "Employee ID":
            employee.employee_id,

            "Name":
            employee.name,

            "Phone Number":
            employee.phone_number,

            "Department":
            employee.department,

            "Email":
            employee.email
        })

    df = pd.DataFrame(data)

    st.dataframe(
        df,
        use_container_width=True
    )

else:

    st.warning(
        "No employees found."
    )

session.close()