import streamlit as st

from utils.ui import inject_css, sidebar_brand

st.set_page_config(page_title="Auto Market Lab", page_icon="🚗", layout="wide")
inject_css()
sidebar_brand()

pages = {
    "": [st.Page("views/home.py", title="Overview", icon=":material/home:", default=True)],
    "Collect": [
        st.Page("views/scraper.py", title="Scrape listings", icon=":material/travel_explore:"),
        st.Page("views/raw_data.py", title="Web Scraper raw data", icon=":material/download:"),
    ],
    "Analyse": [
        st.Page("views/dashboard.py", title="Dashboard", icon=":material/monitoring:"),
        st.Page("views/database.py", title="Database", icon=":material/database:"),
    ],
    "Feedback": [st.Page("views/evaluate.py", title="Evaluate the app", icon=":material/rate_review:")],
}
st.navigation(pages, position="sidebar").run()
