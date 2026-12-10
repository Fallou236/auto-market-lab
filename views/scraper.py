import time

import streamlit as st

from utils.config import SOURCES
from utils.db import save_scraped
from utils.scrapers import scrape_pages
from utils.ui import kpi_card, page_header, section, thousands

page_header("Collect", "Scrape listings", "Choose a website and the pages to collect. Each page holds about 20 ads.")

with st.container(border=True, key="card_scrape"):
    c1, c2, c3 = st.columns([1.4, 1, 1], vertical_alignment="bottom")
    with c1:
        source = st.segmented_control(
            "Website",
            options=list(SOURCES),
            format_func=lambda k: SOURCES[k]["label"],
            default="dakar_auto",
            required=True,
        )
    max_pages = SOURCES[source]["max_pages"]
    with c2:
        first = st.number_input("From page", min_value=1, max_value=max_pages, value=1, step=1)
    with c3:
        last = st.number_input("To page", min_value=1, max_value=max_pages, value=min(3, max_pages), step=1)

    n_pages = int(last) - int(first) + 1
    if n_pages < 1:
        st.warning("The last page must be greater than or equal to the first page.")
    elif n_pages > 50:
        st.info(f"{n_pages} pages selected. This takes about {round(n_pages * 1.2 / 60) or 1} min or more.")
    save = st.toggle("Save the result in the database", value=True,
                     help=f"Rows are added to the table {SOURCES[source]['scraped_table']}.")
    start = st.button("Start scraping", type="primary", disabled=n_pages < 1, icon=":material/play_arrow:")

if start:
    progress = st.progress(0.0, text="Starting")
    failed = []
    t0 = time.time()

    def on_page(page, n_rows, error):
        done = page - int(first) + 1
        if error:
            failed.append(page)
        progress.progress(done / n_pages, text=f"Page {page} of {int(last)}: {n_rows} ads")

    df = scrape_pages(source, int(first), int(last), on_page)
    progress.empty()
    st.session_state["scrape_result"] = (source, int(first), int(last), df, failed, time.time() - t0)
    if save and not df.empty:
        save_scraped(df, SOURCES[source]["scraped_table"])
        st.toast(f"{len(df)} rows saved in {SOURCES[source]['scraped_table']}", icon=":material/check:")

if "scrape_result" in st.session_state:
    src, a, b, df, failed, seconds = st.session_state["scrape_result"]
    section("Result", f"{SOURCES[src]['label']}, pages {a} to {b}")
    m1, m2, m3 = st.columns(3)
    with m1:
        kpi_card("database", "Ads collected", thousands(len(df)), tone="primary")
    with m2:
        kpi_card("pages", "Pages", b - a + 1, tone="teal")
    with m3:
        kpi_card("clock", "Time", f"{seconds:.0f} s", tone="blue")
    st.write("")
    if failed:
        st.warning(f"These pages could not be loaded: {', '.join(map(str, failed))}. Try them again.")
    if df.empty:
        st.info("No ads were found on these pages. The site may have fewer pages than selected.")
    else:
        st.dataframe(
            df,
            hide_index=True,
            width="stretch",
            height=420,
            column_config={
                "price": st.column_config.NumberColumn("price (FCFA)", format="localized"),
                "mileage": st.column_config.NumberColumn("mileage (km)", format="localized"),
                "year": st.column_config.NumberColumn(format="%d"),
                "image_url": st.column_config.ImageColumn("image"),
            },
        )
        st.download_button(
            "Download as CSV",
            df.to_csv(index=False).encode("utf-8"),
            file_name=f"{src}_pages_{a}_{b}.csv",
            mime="text/csv",
            icon=":material/download:",
        )
