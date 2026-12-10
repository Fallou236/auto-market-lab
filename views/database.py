import streamlit as st

from utils.config import DB_PATH
from utils.db import list_tables, load_table, run_select
from utils.ui import page_header, section

page_header(
    "Analyse", "Database",
    "All the data lives in one SQLite file, <code>database/cars.db</code>. The tables <code>dakar_auto</code> and "
    "<code>gaaraas</code> hold the cleaned Selenium data, one per source. Scrapes started from the app are added "
    "to the <code>_scraped</code> tables.",
)

tables = list_tables()
size_mb = DB_PATH.stat().st_size / 1e6 if DB_PATH.exists() else 0
left, right = st.columns([1, 2.2], gap="large")
with left, st.container(border=True, key="card_tables"):
    st.dataframe(tables, hide_index=True, width="stretch",
                 column_config={"rows": st.column_config.NumberColumn(format="localized")})
    st.caption(f"Database size: {size_mb:.1f} MB")
with right, st.container(border=True, key="card_preview"):
    if tables.empty:
        st.info("The database is empty. Scrape some pages to create the first table.")
    else:
        name = st.selectbox("Table", tables["table"])
        df = load_table(name, _version=int(tables.set_index("table").loc[name, "rows"]))
        st.dataframe(df.head(300), hide_index=True, width="stretch", height=360)
        st.download_button(f"Download {name}.csv", df.to_csv(index=False).encode("utf-8"),
                           file_name=f"{name}.csv", mime="text/csv", icon=":material/download:")

st.write("")
query_card = st.container(border=True, key="card_query")
query_card.html('<div class="lane"><h3>Run a query</h3></div>')
default = "SELECT brand, COUNT(*) AS ads, ROUND(AVG(price)) AS avg_price\nFROM dakar_auto\nGROUP BY brand\nORDER BY ads DESC\nLIMIT 10"
query = query_card.text_area("SQL (SELECT only)", value=default, height=150)
if query_card.button("Run query", icon=":material/play_arrow:", type="primary"):
    try:
        query_card.dataframe(run_select(query), hide_index=True, width="stretch")
    except Exception as exc:  # show SQL errors to the user
        query_card.error(f"The query failed: {exc}")
