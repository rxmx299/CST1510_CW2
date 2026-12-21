"""
main.py - Week 11: the home page. Register and log in here.

Run it:  streamlit run main.py
"""

import streamlit as st

from app_model.db import connect_database
from app_model.schema import create_user_table
from app_model.session import init_session, log_in, log_out
from app_model.users import get_user, login_user, register_user
from pathlib import Path
from app_model.records import ensure_records_table, get_all_records

st.set_page_config(page_title="Technology Repository Explorer", layout="wide")
init_session()

conn = connect_database()
create_user_table(conn)

csv_path = Path(__file__).parent / "DATA" / "tech_repositories.csv"

try:
    ensure_records_table(conn, csv_path)
except FileNotFoundError:
    conn.close()
    st.error("Technology dataset not found.")
    st.stop()

st.title("Technology Repository Explorer")
st.write("Explore and compare GitHub repositories across Cybersecurity, AI and IT.")

if st.session_state["logged_in"]:
    st.success(f"You are logged in as {st.session_state['username']}.")
    st.subheader("Explore technology sectors")

    df = get_all_records(conn)
    counts = df["sector"].value_counts()

    col1, col2, col3 = st.columns(3)

    col1.metric("Cybersecurity records", int(counts.get("Cybersecurity", 0)))
    col2.metric("AI records", int(counts.get("AI", 0)))
    col3.metric("IT records", int(counts.get("IT", 0)))

    col1.page_link("pages/5_Cybersecurity.py", label="View Cybersecurity")
    col2.page_link("pages/6_AI.py", label="View AI")
    col3.page_link("pages/7_IT.py", label="View IT")

    st.caption("Explore GitHub repository patterns, popularity and programming languages.")
    if st.button("Log out"):
        log_out()
        st.rerun()
else:
    login_tab, register_tab = st.tabs(["Log in", "Register"])

    with login_tab:
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Log in")
        if submitted:
            ok, message = login_user(conn, username, password)
            if ok:
                user = get_user(conn, username.strip())
                log_in(user[1], user[3])          # the username and role stored in the database
                st.rerun()
            else:
                st.error(message)

    with register_tab:
        with st.form("register_form"):
            new_name = st.text_input("Choose a username")
            new_password = st.text_input("Choose a password (8+ characters)", type="password")
            confirm = st.text_input("Confirm password", type="password")
            registered = st.form_submit_button("Register")
        if registered:
            if new_password != confirm:
                st.error("The two passwords do not match.")
            else:
                ok, message = register_user(conn, new_name, new_password)
                if ok:
                    st.success(message)
                else:
                    st.error(message)

conn.close()