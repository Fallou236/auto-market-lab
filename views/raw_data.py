from datetime import datetime

import pandas as pd
import streamlit as st

from utils.config import RAW_DIR, SOURCES
from utils.ui import page_header, thousands

page_header(
    "Collect", "Web Scraper raw data",
    "These files were collected with the Web Scraper Chrome extension and are kept exactly as exported, "
    "without any cleaning.",
)

tabs = st.tabs([s["label"] for s in SOURCES.values()])
for tab, (key, s) in zip(tabs, SOURCES.items()):
    with tab:
        path = RAW_DIR / s["raw_file"]
        if not path.exists():
            st.info(
                f"The export for {s['label']} has not been added yet. Run the sitemap in Web Scraper, "
                f"export the result as CSV and save it as `data/raw_webscraper/{s['raw_file']}`.",
                icon=":material/hourglass_empty:",
            )
            continue
        df = pd.read_csv(path, dtype=str)
        updated = datetime.fromtimestamp(path.stat().st_mtime).strftime("%d %b %Y")
        c1, c2, c3, c4 = st.columns([1, 1, 1, 1.4], vertical_alignment="bottom")
        c1.metric("Rows", thousands(len(df)))
        c2.metric("Columns", df.shape[1])
        c3.metric("Empty cells", f"{df.isnull().mean().mean():.0%}")
        with c4:
            st.download_button(
                f"Download {s['raw_file']}",
                path.read_bytes(),
                file_name=s["raw_file"],
                mime="text/csv",
                type="primary",
                icon=":material/download:",
                width="stretch",
            )
        st.caption(f"Pages: 1 to {s['max_pages']}. File updated on {updated}.")
        st.dataframe(df.head(500), hide_index=True, width="stretch", height=460)
        if len(df) > 500:
            st.caption("Preview of the first 500 rows. The download contains every row.")
