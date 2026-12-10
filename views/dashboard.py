import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from utils.config import SOURCES
from utils.db import load_table
from utils.ui import PLOTLY_CONFIG, SERIES, compact_fcfa, kpi_card, page_header, section, style_fig, thousands

page_header("Analyse", "Dashboard",
            "Cleaned data collected with Selenium. Use the filters to narrow the listings; every chart follows them.")

source = st.segmented_control(
    "Source", options=list(SOURCES), format_func=lambda k: SOURCES[k]["label"],
    default="dakar_auto", required=True, label_visibility="collapsed",
)
cfg = SOURCES[source]
df = load_table(cfg["clean_table"])
gear_col = "transmission" if source == "dakar_auto" else "gearbox"

# ---------- filters, one row ----------
with st.container(border=True, key="card_filters"):
    f1, f2, f3, f4 = st.columns([1.5, 1.1, 1.1, 1.3], gap="medium")
    brands = df["brand"].value_counts().index.tolist()
    with f1:
        pick_brands = st.multiselect("Brand", brands, placeholder="All brands")
    y_min, y_max = int(df["year"].min()), int(df["year"].max())
    with f2:
        years = st.slider("Year", y_min, y_max, (y_min, y_max))
    p_max = float(np.ceil(df["price"].max() / 1e6))
    with f3:
        prices = st.slider("Price (million FCFA)", 0.0, p_max, (0.0, p_max), step=0.5)
    with f4:
        gears = sorted(df[gear_col].dropna().unique())
        pick_gears = st.pills("Gearbox", gears, selection_mode="multi", default=gears)

mask = df["year"].between(*years) & df["price"].between(prices[0] * 1e6, prices[1] * 1e6)
if pick_brands:
    mask &= df["brand"].isin(pick_brands)
mask &= df[gear_col].isin(pick_gears or gears)
data = df[mask]

if data.empty:
    st.info("No listing matches these filters. Widen the year or price range, or clear the brand filter.")
    st.stop()

# ---------- headline numbers ----------
k1, k2, k3, k4 = st.columns(4)
with k1:
    kpi_card("database", "Listings", thousands(len(data)), badge=f"{len(data) / len(df):.0%} of the source", tone="primary")
with k2:
    kpi_card("price", "Median price", compact_fcfa(data["price"].median()), tone="teal")
with k3:
    kpi_card("gauge", "Median mileage", f"{thousands(data['mileage'].median())} km", tone="blue")
with k4:
    kpi_card("calendar", "Median year", int(data["year"].median()), tone="violet")
st.write("")

GEAR_COLORS = {"Automatique": SERIES[0], "Manuelle": SERIES[1]}


def bar_counts(series, top=10, label="Listings"):
    counts = series.value_counts().head(top).sort_values()
    share = counts / len(series)
    fig = go.Figure(go.Bar(
        x=counts.values, y=counts.index, orientation="h",
        marker=dict(color=SERIES[0], cornerradius=4),
        text=[thousands(v) for v in counts.values], textposition="outside", cliponaxis=False,
        customdata=share.values,
        hovertemplate="<b>%{y}</b><br>" + label + ": %{x:,}<br>Share: %{customdata:.1%}<extra></extra>",
    ))
    fig.update_xaxes(showgrid=False, showticklabels=False, range=[0, counts.max() * 1.18])
    return style_fig(fig, height=max(130, 36 * len(counts) + 30))


# ---------- row 1 ----------
c1, c2 = st.columns(2, gap="large")
with c1, st.container(border=True, key="card_brands"):
    section("Most listed brands", "Top 10 by number of ads")
    st.plotly_chart(bar_counts(data["brand"]), config=PLOTLY_CONFIG, width="stretch")
with c2, st.container(border=True, key="card_prices"):
    section("How prices are spread", "Number of ads per price band")
    cap = data["price"].quantile(0.99)
    fig = px.histogram(data[data["price"] <= cap], x="price", nbins=40, color_discrete_sequence=[SERIES[0]])
    fig.update_traces(marker_line_color="#FFFFFF", marker_line_width=2,
                      hovertemplate="Price %{x}<br>Ads: %{y:,}<extra></extra>")
    fig.update_xaxes(title="Price (FCFA)", tickformat="~s")
    fig.update_yaxes(title="Ads")
    st.plotly_chart(style_fig(fig), config=PLOTLY_CONFIG, width="stretch")
    st.caption("The most expensive 1% of ads is left out so the shape stays readable.")

# ---------- row 2 ----------
c3, c4 = st.columns(2, gap="large")
with c3, st.container(border=True, key="card_year"):
    section("Median price by model year", "Years with at least 5 ads")
    by_year = data.groupby("year")["price"].agg(["median", "count"]).reset_index()
    by_year = by_year[by_year["count"] >= 5]
    fig = go.Figure(go.Scatter(
        x=by_year["year"], y=by_year["median"], mode="lines+markers",
        line=dict(color=SERIES[0], width=2), marker=dict(size=8, color=SERIES[0], line=dict(color="#fff", width=2)),
        customdata=by_year["count"],
        hovertemplate="<b>%{x}</b><br>Median price: %{y:,.0f} FCFA<br>Ads: %{customdata:,}<extra></extra>",
    ))
    fig.update_xaxes(title="Model year")
    fig.update_yaxes(title="Median price (FCFA)", tickformat="~s", rangemode="tozero")
    fig.update_layout(hovermode="x")
    st.plotly_chart(style_fig(fig), config=PLOTLY_CONFIG, width="stretch")
with c4, st.container(border=True, key="card_scatter"):
    section("Price against mileage", "Each dot is one ad, coloured by gearbox")
    sample = data[(data["price"] <= cap) & (data["mileage"] <= data["mileage"].quantile(0.99))]
    sample = sample.sample(min(len(sample), 3000), random_state=1)
    fig = go.Figure()
    for i, gear in enumerate(sorted(sample[gear_col].unique())):
        part = sample[sample[gear_col] == gear]
        fig.add_trace(go.Scattergl(
            x=part["mileage"], y=part["price"], mode="markers", name=gear,
            marker=dict(size=7, opacity=0.55, color=GEAR_COLORS.get(gear, SERIES[2 + i % 6]),
                        line=dict(color="#fff", width=1)),
            customdata=part[["brand", "model", "year"]].values,
            hovertemplate="<b>%{customdata[0]} %{customdata[1]}</b> (%{customdata[2]})<br>"
                          "%{x:,} km<br>%{y:,.0f} FCFA<extra></extra>",
        ))
    fig.update_xaxes(title="Mileage (km)", tickformat="~s")
    fig.update_yaxes(title="Price (FCFA)", tickformat="~s")
    st.plotly_chart(style_fig(fig, legend=True), config=PLOTLY_CONFIG, width="stretch")

# ---------- row 3 ----------
c5, c6 = st.columns(2, gap="large")
if source == "dakar_auto":
    with c5, st.container(border=True, key="card_category"):
        section("Vehicle categories")
        st.plotly_chart(bar_counts(data["category"]), config=PLOTLY_CONFIG, width="stretch")
    with c6, st.container(border=True, key="card_fuel"):
        section("Fuel type")
        st.plotly_chart(bar_counts(data["fuel"]), config=PLOTLY_CONFIG, width="stretch")
        section("Condition")
        st.plotly_chart(bar_counts(data["condition"]), config=PLOTLY_CONFIG, width="stretch")
else:
    with c5, st.container(border=True, key="card_region"):
        section("Region of sale")
        st.plotly_chart(bar_counts(data["region"]), config=PLOTLY_CONFIG, width="stretch")
    with c6, st.container(border=True, key="card_brandprice"):
        section("Median price by brand", "Brands with at least 5 ads")
        by_brand = data.groupby("brand")["price"].agg(["median", "count"])
        by_brand = by_brand[by_brand["count"] >= 5].sort_values("median").tail(10)
        fig = go.Figure(go.Bar(
            x=by_brand["median"], y=by_brand.index, orientation="h",
            marker=dict(color=SERIES[0], cornerradius=4),
            text=[compact_fcfa(v) for v in by_brand["median"]], textposition="outside", cliponaxis=False,
            customdata=by_brand["count"],
            hovertemplate="<b>%{y}</b><br>Median: %{x:,.0f} FCFA<br>Ads: %{customdata}<extra></extra>",
        ))
        fig.update_xaxes(showgrid=False, showticklabels=False, range=[0, by_brand["median"].max() * 1.25])
        st.plotly_chart(style_fig(fig, height=max(130, 36 * len(by_brand) + 30)), config=PLOTLY_CONFIG,
                        width="stretch")

# ---------- table ----------
with st.container(border=True, key="card_table"):
    section("Listings", f"{thousands(len(data))} ads match the filters")
    column_config = {
        "price": st.column_config.NumberColumn("price (FCFA)", format="localized"),
        "mileage": st.column_config.NumberColumn("mileage (km)", format="localized"),
        "year": st.column_config.NumberColumn(format="%d"),
        "reference": st.column_config.NumberColumn(format="%d"),
        "image_url": st.column_config.ImageColumn("image", width="small"),
        "url": st.column_config.LinkColumn("ad", display_text="Open"),
    }
    show = data.copy()
    if "image_url" in show:
        show = show[["image_url"] + [c for c in show.columns if c != "image_url"]]
    st.dataframe(show, hide_index=True, width="stretch", height=440, column_config=column_config)
    st.download_button(
        "Download the filtered data", data.to_csv(index=False).encode("utf-8"),
        file_name=f"{cfg['clean_table']}_filtered.csv", mime="text/csv", icon=":material/download:",
    )
