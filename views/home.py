import pandas as pd
import streamlit as st

from utils.config import RAW_DIR, SOURCES
from utils.db import list_tables
from utils.ui import page_header, section, status_card, thousands

tables = list_tables().set_index("table")["rows"].to_dict()
total = sum(tables.get(s["clean_table"], 0) for s in SOURCES.values())

page_header(
    "Overview",
    "Car listings from Dakar,",
    "This app collects used and new car ads from <b>Dakar-Auto</b> and <b>Gaaraas</b>, "
    "cleans them, stores them in a SQL database and turns them into a dashboard.",
    soft="ready to explore.",
)
status_card(
    f"{thousands(total)} cleaned listings in the database",
    "Dakar-Auto and Gaaraas, scraped with Selenium, cleaned and stored in cars.db",
)

with st.container(border=True, key="card_actions"):
    section("What you can do here")
    left, right = st.columns(2, gap="large")
    with left:
        st.page_link("views/scraper.py", label="Scrape listings", icon=":material/travel_explore:")
        st.caption("Pick a site and a range of pages, run the scraper and download the result.")
        st.page_link("views/raw_data.py", label="Download the Web Scraper raw data", icon=":material/download:")
        st.caption("The uncleaned exports made with the Web Scraper Chrome extension.")
    with right:
        st.page_link("views/dashboard.py", label="Open the dashboard", icon=":material/monitoring:")
        st.caption("Prices, mileage, brands and years from the data cleaned with Selenium.")
        st.page_link("views/evaluate.py", label="Evaluate the app", icon=":material/rate_review:")
        st.caption("Give your feedback on Kobo or Google Forms.")

rows = []
for key, s in SOURCES.items():
    rows.append({
        "Source": s["label"],
        "Website": s["url"].format(page=1),
        "Pages": s["max_pages"],
        "Clean listings": tables.get(s["clean_table"], 0),
        "Scraped in the app": tables.get(s["scraped_table"], 0),
        "Web Scraper export": "Available" if (RAW_DIR / s["raw_file"]).exists() else "Not added yet",
        "Variables": s["variables"],
    })

with st.container(border=True, key="card_sources"):
    section("The two sources")
    st.dataframe(
        pd.DataFrame(rows),
        hide_index=True,
        width="stretch",
        column_config={
            "Website": st.column_config.LinkColumn("Website", display_text=r"https?://(?:www\.)?([^/]+)"),
            "Clean listings": st.column_config.NumberColumn(format="localized"),
        },
    )

with st.container(border=True, key="card_method"):
    section("How the data was collected")
    st.markdown(
        """
1. **Scraping with Selenium.** Every listing page of both sites was opened with Selenium and each ad card was read field by field.
2. **Cleaning.** Extra characters removed, numbers converted, impossible values (price "NC", year 0, fake mileage) set to missing, then missing values imputed: mean or median for numbers depending on the skewness, mode for categories.
3. **Storage.** The clean tables are saved in a SQLite database, one table per source.
4. **Exploration.** The dashboard reads those tables directly.
"""
    )
