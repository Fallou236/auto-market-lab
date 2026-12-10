import sqlite3

import pandas as pd
import streamlit as st

from utils.config import DB_PATH


def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(DB_PATH)


@st.cache_data(show_spinner=False)
def load_table(table, _version=0):
    with get_connection() as conn:
        return pd.read_sql_query(f'SELECT * FROM "{table}"', conn)


def list_tables():
    with get_connection() as conn:
        names = pd.read_sql_query(
            "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name", conn
        )["name"].tolist()
        rows = []
        for name in names:
            count = conn.execute(f'SELECT COUNT(*) FROM "{name}"').fetchone()[0]
            cols = len(conn.execute(f'PRAGMA table_info("{name}")').fetchall())
            rows.append({"table": name, "rows": count, "columns": cols})
    return pd.DataFrame(rows, columns=["table", "rows", "columns"])


def save_scraped(df, table):
    with get_connection() as conn:
        df.to_sql(table, conn, if_exists="append", index=False)
    load_table.clear()


def run_select(query):
    q = query.strip().rstrip(";")
    if not q.lower().startswith("select") or ";" in q:
        raise ValueError("Only a single SELECT statement can be run here.")
    with get_connection() as conn:
        return pd.read_sql_query(q, conn)
