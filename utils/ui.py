import html

import streamlit as st

INK = "#1C2633"
MUTED = "#5E6B7A"
GRID = "#E6EAF0"
PLATE_YELLOW = "#F4B400"
# Categorical slots, always used in this order
SERIES = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]

CSS = """
<style>
h1, h2, h3, h4 { font-stretch: 112%; letter-spacing: -0.01em; }
h1 { font-size: 2.1rem !important; }
[data-testid="stMainBlockContainer"] { padding-top: 2.2rem; max-width: 1280px; }

/* sidebar: brand block above the navigation */
[data-testid="stSidebarContent"] { display:flex !important; flex-direction:column !important; }
[data-testid="stSidebarHeader"] { order:-2 !important; }
[data-testid="stSidebarUserContent"] { order:-1 !important; padding-top:0 !important; padding-bottom:.2rem !important; flex:0 0 auto !important; }
[data-testid="stSidebarNavSeparator"] { display:none; }
[data-testid="stSidebarNav"] { border-top:1px solid #34414F; padding-top:.6rem; }
[data-testid="stSidebarNav"] a[aria-current="page"] {
  box-shadow: inset 3px 0 0 #F4B400;
  background: #26323F;
}
[data-testid="stSidebarNav"] a span { font-weight: 500; }
.brandmark { display:flex; align-items:center; gap:.6rem; padding:.2rem 0 .6rem; }
.brandmark .mini-plate {
  font-family: Archivo, sans-serif; font-stretch: 125%; font-weight: 800;
  background:#fff; color:#1C2633; border-radius:4px; padding:.15rem .45rem;
  font-size:.8rem; border-left: 5px solid #F4B400;
}
.brandmark .name { color:#E8ECF1; font-weight:600; font-size:.95rem; line-height:1.15; }
.brandmark .name small { display:block; color:#9AA7B6; font-weight:400; font-size:.75rem; }

/* plate hero */
.plate-wrap { display:flex; flex-wrap:wrap; align-items:center; gap:2.2rem; margin:1rem 0 1.4rem; }
.plate {
  display:inline-flex; align-items:stretch; background:#fff; border:3px solid #1C2633;
  border-radius:10px; overflow:hidden; box-shadow: 0 2px 0 #1C2633;
}
.plate .band {
  display:flex; flex-direction:column; justify-content:flex-end; align-items:center;
  width:46px; padding:.35rem 0; color:#fff; font-weight:700; font-size:.8rem;
  background: linear-gradient(90deg, #00853F 0 33.3%, #FDEF42 33.3% 66.6%, #E31B23 66.6% 100%);
}
.plate .band span { background:#1C2633; border-radius:3px; padding:0 .3rem; }
.plate .chars {
  font-family: Archivo, sans-serif; font-stretch:125%; font-weight:800; color:#1C2633;
  font-size: clamp(2.2rem, 5vw, 3.6rem); padding:.1rem 1.2rem; letter-spacing:.04em;
  font-variant-numeric: tabular-nums; line-height:1.25;
}
.plate-text { max-width: 34rem; }
.plate-text .ptitle { margin:0 0 .5rem; font-family:Archivo, sans-serif; font-stretch:112%; font-weight:750; font-size:1.9rem; line-height:1.2; color:#1C2633; }
.plate-text p { color:#5E6B7A; font-size:1.02rem; line-height:1.55; margin:0; }

/* section headings with a lane marking */
.lane { display:flex; align-items:baseline; gap:.7rem; margin: 1.6rem 0 .5rem; }
.lane::before {
  content:""; flex:0 0 22px; height:5px; border-radius:3px; background:#F4B400;
  transform: translateY(-.25rem);
}
.lane h3 { margin:0; padding:0; font-size:1.2rem; }
.lane p { margin:0; color:#5E6B7A; font-size:.9rem; }

[data-testid="stMetricValue"] { font-variant-numeric: tabular-nums; }
[data-testid="stMetricLabel"] p { color:#5E6B7A; }
.note { color:#5E6B7A; font-size:.85rem; }
.pill { display:inline-block; padding:.1rem .55rem; border-radius:999px; font-size:.78rem;
        background:#E9EEF5; color:#33465C; margin-right:.3rem; }
@media (prefers-reduced-motion: reduce) { * { transition:none !important; animation:none !important; } }
</style>
"""


def inject_css():
    st.html(CSS)


def sidebar_brand():
    with st.sidebar:
        st.html(
            '<div class="brandmark"><div class="mini-plate">SN</div>'
            '<div class="name">Auto Market Lab<small>Dakar car listings, collected and cleaned</small></div></div>'
        )


def plate_hero(chars, title, text):
    st.html(
        f'<div class="plate-wrap"><div class="plate" role="img" aria-label="{html.escape(chars)}">'
        f'<div class="band"><span>SN</span></div><div class="chars">{html.escape(chars)}</div></div>'
        f'<div class="plate-text"><div class="ptitle" role="heading" aria-level="1">{html.escape(title)}</div><p>{text}</p></div></div>'
    )


def section(title, caption=""):
    cap = f"<p>{html.escape(caption)}</p>" if caption else ""
    st.html(f'<div class="lane"><h3>{html.escape(title)}</h3>{cap}</div>')


def fcfa(value):
    if value is None:
        return "-"
    return f"{value:,.0f}".replace(",", " ") + " FCFA"


def compact_fcfa(value):
    if value >= 1_000_000:
        return f"{value / 1_000_000:.1f} M FCFA"
    return fcfa(value)


def thousands(value):
    return f"{value:,.0f}".replace(",", " ")


def style_fig(fig, height=340, legend=False):
    fig.update_layout(
        template="plotly_white",
        height=height,
        margin=dict(l=8, r=16, t=12, b=8),
        font=dict(family="Public Sans, sans-serif", size=13, color=INK),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        hoverlabel=dict(bgcolor="#FFFFFF", bordercolor="#DDE2E8", font=dict(color=INK, size=13)),
        showlegend=legend,
        legend=dict(orientation="h", y=1.08, x=0, title_text=""),
        bargap=0.25,
    )
    fig.update_xaxes(gridcolor=GRID, zeroline=False, linecolor="#C9D1DB", title_font=dict(color=MUTED))
    fig.update_yaxes(gridcolor=GRID, zeroline=False, linecolor="#C9D1DB", title_font=dict(color=MUTED))
    return fig


PLOTLY_CONFIG = {"displaylogo": False, "modeBarButtonsToRemove": ["lasso2d", "select2d"]}
