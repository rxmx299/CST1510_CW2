import streamlit as st

from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login
from app_model.repository_analytics import RepositoryAnalytics


def show_sector_dashboard(sector):
    st.set_page_config(page_title=sector, layout="wide")
    require_login()

    st.title(f"{sector} Dashboard")

    conn = connect_database()
    df = get_all_records(conn)
    conn.close()

    analytics = RepositoryAnalytics(df, sector)

    if analytics.data.empty:
        st.info("No repositories found.")
        st.stop()

    # Interactive filters
    languages = ["All"] + sorted(
        analytics.data["language"].dropna().unique()
    )

    language = st.sidebar.selectbox(
        "Programming language", languages
    )

    minimum_stars = st.sidebar.number_input(
        "Minimum stars", min_value=0, value=0, step=1000
    )

    analytics.filter_repositories(language, minimum_stars)

    if analytics.data.empty:
        st.warning("No repositories match the selected filters.")
        st.stop()
        
    col1, col2, col3 = st.columns(3)
    col1.metric("Repositories", analytics.count_repositories())
    col2.metric("Average stars", analytics.average_stars())
    col3.metric("Total forks", analytics.total_forks())

    st.subheader("Top 10 repositories by stars")

    top = analytics.top_repositories()
    st.bar_chart(top.set_index("repository")["stars"])

    st.subheader("Repository data")
    st.dataframe(analytics.data, hide_index=True)