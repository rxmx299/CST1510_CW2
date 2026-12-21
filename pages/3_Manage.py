"""
pages/3_Manage.py - Week 11: add, edit and delete rows.
"""

import pandas as pd
import streamlit as st

from app_model.db import connect_database
from app_model.records import add_record, delete_record, get_all_records, get_columns, update_record
from app_model.session import require_login
from app_model.repository_record import RepositoryRecord

st.set_page_config(page_title="Manage", layout="wide")
require_login()

st.title("Manage the data")
conn = connect_database()

df = get_all_records(conn)
if df.empty:
    st.info("The database is empty. Run `python load_data.py` in the terminal first.")
    st.stop()

columns = get_columns(conn)
is_number = {c: pd.api.types.is_numeric_dtype(df[c]) for c in columns}

add_tab, edit_tab, delete_tab = st.tabs(["Add a row", "Edit a value", "Delete a row"])

with add_tab:
    with st.form("add_form"):
        values = {}
        for column in columns:
            if column == "sector":
                values[column] = st.selectbox(
                    column, ["Cybersecurity", "AI", "IT"]
                )
            elif is_number[column]:
                values[column] = st.number_input(
                    column, min_value=0, value=0, step=1
                )
            else:
                values[column] = st.text_input(column)
        if st.form_submit_button("Add row"):
            record = RepositoryRecord(values)
            valid, message = record.validate()
            
            if valid:
                add_record(conn, values)
                st.success("Row added.")
            else:
                st.error(message)

with edit_tab:
    row_id = st.number_input("row_id (shown on the Data page)", min_value=1, step=1, key="edit_id")
    column = st.selectbox("Column to change", columns, key="edit_col")
    if column == "sector":
        new_value = st.selectbox(
            "New value", ["Cybersecurity", "AI", "IT"], key="edit_sector"
        )
    elif is_number[column]:
        new_value = st.number_input(
            "New value", min_value=0, value=0, step=1, key="edit_number"
      )
    else:
        new_value = st.text_input("New value", key="edit_text")
    if st.button("Save change"):
        existing = df[df["row_id"] == int(row_id)]

        if existing.empty:
            st.error("No row has that id.")
        else:
            values = existing.iloc[0].to_dict()
            values[column] = new_value

            record = RepositoryRecord(values)
            valid, message = record.validate()

            if valid:
                if update_record(conn, int(row_id), column, new_value):
                    st.success("Updated.")
                else:
                    st.error("No row has that id.")
            else:
                st.error(message)

with delete_tab:
    delete_id = st.number_input("row_id of the row to delete", min_value=1, step=1, key="delete_id")
    sure = st.checkbox("Yes, delete it for good")
    if st.button("Delete row", disabled=not sure):
        if delete_record(conn, int(delete_id)):
            st.success("Deleted.")
        else:
            st.error("No row has that id.")

conn.close()