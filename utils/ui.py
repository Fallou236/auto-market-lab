import html

import streamlit as st

# Colours of the app
GREEN = "#077829"
TEAL = "#1E9C86"
INK = "#10302B"
MUTED = "#6B7F7B"
GRID = "#E8EEEC"
BG = "#F5F7F6"
# Categorical slots, always used in this order
SERIES = ["#077829", "#1E9C86", "#3B7DD8", "#D4A72C", "#8E6BD8", "#D94F70", "#5BA35B", "#7D8F8B"]

# Small line icons (24x24, drawn with the text colour)
ICONS = {
    "car": '<path d="M3 13l2-6a2 2 0 0 1 1.9-1.4h10.2A2 2 0 0 1 19 7l2 6v5h-2.5"/><path d="M5.5 18H3v-5h18"/>'
           '<circle cx="7.5" cy="17.5" r="1.8"/><circle cx="16.5" cy="17.5" r="1.8"/><path d="M9.3 17.5h5.4"/>',
    "database": '<ellipse cx="12" cy="5.5" rx="7.5" ry="2.8"/><path d="M4.5 5.5v6c0 1.6 3.4 2.8 7.5 2.8s7.5-1.2 7.5-2.8v-6"/>'
                '<path d="M4.5 11.5v6c0 1.6 3.4 2.8 7.5 2.8s7.5-1.2 7.5-2.8v-6"/>',
    "price": '<rect x="3" y="6" width="18" height="12" rx="2.5"/><circle cx="12" cy="12" r="2.6"/><path d="M6.5 9.5v5M17.5 9.5v5"/>',
    "gauge": '<path d="M3.6 17.5a9 9 0 1 1 16.8 0"/><path d="M12 13.5l4-4"/><circle cx="12" cy="13.5" r="1.2"/>',
    "calendar": '<rect x="4" y="5" width="16" height="15" rx="2.5"/><path d="M8 3v4M16 3v4M4 10h16"/>',
    "clock": '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
    "pages": '<path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5"/><path d="M10 13h6M10 17h4"/>',
    "shield": '<path d="M12 3l8 3v6c0 4.5-3.4 8.3-8 9-4.6-.7-8-4.5-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
}

TONES = {
    "primary": ("#E6F4EA", "#077829"),
    "teal": ("#E6F5F1", "#1E9C86"),
    "blue": ("#EAF1FB", "#3B7DD8"),
    "violet": ("#F1ECFB", "#7B5CC8"),
}

CSS = """
<style>
/* ---------- page ---------- */
[data-testid="stMainBlockContainer"] { padding-top: 2.4rem; max-width: 1320px; }
h1, h2, h3, h4 { letter-spacing: -0.02em; color: #10302B; }
p, li { color: #3D524F; }

/* ---------- sidebar ---------- */
[data-testid="stSidebar"] { border-right: 1px solid #EDF1F0; }
[data-testid="stSidebarContent"] { display:flex !important; flex-direction:column !important; }
[data-testid="stSidebarHeader"] { order:-2 !important; }
[data-testid="stSidebarUserContent"] { order:-1 !important; padding-top:0 !important; padding-bottom:.4rem !important; flex:0 0 auto !important; }
[data-testid="stSidebarNavSeparator"] { display:none; }
[data-testid="stSidebarNav"] { padding-top:.2rem; }
[data-testid="stNavSectionHeader"], [data-testid="stNavSectionHeader"] * {
  text-transform: uppercase; letter-spacing: .16em; font-size: .7rem !important;
  font-weight: 700 !important; color: #8A9A97 !important;
}
[data-testid="stSidebarNav"] a {
  border-radius: 12px; padding: .55rem .8rem; margin: .12rem 0; transition: background .15s;
}
[data-testid="stSidebarNav"] a:hover { background: #F5F7F6; }
[data-testid="stSidebarNav"] a span { color: #3D524F; font-weight: 500; font-size: .95rem; }
[data-testid="stSidebarNav"] a[aria-current="page"] { background: #E6F4EA; }
[data-testid="stSidebarNav"] a[aria-current="page"] span { color: #077829 !important; font-weight: 650; }

.brand { display:flex; align-items:center; gap:.85rem; padding:.3rem 0 1.1rem; }
.brand .logo {
  flex: 0 0 48px; height: 48px; border-radius: 14px; display:flex; align-items:center; justify-content:center;
  background: linear-gradient(145deg, #13963F, #05641F); box-shadow: 0 10px 20px -10px rgba(7,120,41,.75);
}
.brand .logo .ico { width: 26px; height: 26px; }
.brand .word { font-weight: 800; font-size: 1.3rem; color: #10302B; letter-spacing: -.03em; line-height: 1.1; }
.brand .word span { color: #077829; }
.brand .tag { display:block; margin-top:.25rem; font-size:.62rem; font-weight:700; letter-spacing:.17em;
              color:#8A9A97; text-transform:uppercase; }

/* ---------- page header ---------- */
.page-head { margin: .2rem 0 1.6rem; }
.page-head .eyebrow { display:flex; align-items:center; gap:.55rem; color:#077829; font-weight:700;
  font-size:.78rem; letter-spacing:.16em; text-transform:uppercase; }
.page-head .eyebrow i { width:7px; height:7px; border-radius:50%; background:#077829; display:inline-block; }
.page-head h1 { font-size: clamp(2rem, 3.6vw, 2.9rem); font-weight: 800; letter-spacing: -.04em;
  line-height: 1.1; margin: .55rem 0 .55rem; padding: 0; color:#10302B; }
.page-head h1 .soft { color: #7D8F8B; }
.page-head p { color:#5E716D; font-size:1.05rem; line-height:1.55; margin:0; max-width: 54rem; }

/* ---------- cards ---------- */
[data-testid="stVerticalBlockBorderWrapper"]:has(> div > [data-testid="stVerticalBlock"]) ,
div[data-testid="stLayoutWrapper"] > [data-testid="stVerticalBlock"][class*="border"] {
  background: #FFFFFF;
}
.st-key-card, [class*="st-key-card"] {
  background:#FFFFFF; border:1px solid #E3EAE8 !important; border-radius:18px !important;
  padding: 1.1rem 1.2rem 1rem !important; box-shadow: 0 1px 2px rgba(16,48,43,.04);
}

.kpi { background:#FFFFFF; border:1px solid #E3EAE8; border-radius:18px; padding:1.15rem 1.25rem 1.05rem;
       box-shadow: 0 1px 2px rgba(16,48,43,.04); height:100%; }
.kpi .tile, .status .tile { width:44px; height:44px; border-radius:12px; display:flex; align-items:center; justify-content:center; }
.kpi .tile .ico, .status .tile .ico { width:22px; height:22px; }
.kpi .label { margin-top:1rem; color:#5E716D; font-size:.86rem; font-weight:600; }
.kpi .row { display:flex; align-items:center; justify-content:space-between; gap:.6rem; margin-top:.35rem; }
.kpi .value { font-size:1.85rem; font-weight:800; letter-spacing:-.03em; color:#10302B;
              font-variant-numeric: tabular-nums; line-height:1.15; }
.kpi .badge { font-size:.72rem; font-weight:700; padding:.28rem .55rem; border-radius:8px; white-space:nowrap; }
.kpi .note { margin-top:.45rem; color:#8A9A97; font-size:.8rem; }

.status { display:flex; align-items:center; gap:1rem; background:#EEF8F5; border:1px solid #D3EDE6;
          border-radius:18px; padding:1rem 1.25rem; margin: 0 0 1.6rem; }
.status b { display:block; color:#10302B; font-size:1rem; }
.status span { color:#4F6A65; font-size:.88rem; }

/* ---------- section titles ---------- */
.lane { margin: .2rem 0 .7rem; }
.lane .over { color:#8A9A97; font-size:.7rem; font-weight:700; letter-spacing:.16em; text-transform:uppercase; }
.lane h3 { margin:.15rem 0 0; padding:0; font-size:1.18rem; font-weight:750; color:#10302B; }
.lane p { margin:.15rem 0 0; color:#7D8F8B; font-size:.86rem; }

/* ---------- widgets ---------- */
[data-testid="stBaseButton-primary"] { box-shadow: 0 10px 20px -12px rgba(7,120,41,.9); font-weight:650; }
/* green buttons: white text and icon */
[data-testid="stBaseButton-primary"], [data-testid="stBaseButton-primary"] *,
[data-testid="stBaseLinkButton-primary"], [data-testid="stBaseLinkButton-primary"] *,
[data-testid="stDownloadButton"] button[kind="primary"], [data-testid="stDownloadButton"] button[kind="primary"] * {
  color: #FFFFFF !important;
}
[data-testid="stBaseButton-primary"]:hover, [data-testid="stBaseLinkButton-primary"]:hover { background:#05641F !important; border-color:#05641F !important; }
[data-testid="stBaseButton-secondary"] { background:#FFFFFF; font-weight:600; }
[data-testid="stMetricValue"] { font-variant-numeric: tabular-nums; letter-spacing:-.02em; }
[data-testid="stMetricLabel"] p { color:#5E716D; font-weight:600; }
[data-testid="stDataFrame"] { border-radius: 14px; overflow: hidden; }
.note { color:#7D8F8B; font-size:.85rem; }
.pill { display:inline-block; padding:.12rem .6rem; border-radius:999px; font-size:.78rem;
        background:#E6F4EA; color:#05621F; margin-right:.3rem; }
@media (prefers-reduced-motion: reduce) { * { transition:none !important; animation:none !important; } }
</style>
"""


def _icon_url(name, color):
    from urllib.parse import quote
    raw = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="{color}" '
           f'stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg>')
    return "data:image/svg+xml," + quote(raw)


# st.html removes inline <svg>, so each icon is a CSS class with the SVG as background image
ICON_COLORS = {"white": "#FFFFFF", **{tone: fg for tone, (_, fg) in TONES.items()}}
ICON_CSS = "<style>" + "".join(
    f'.ico-{name}-{cname}{{background-image:url("{_icon_url(name, color)}");}}'
    for name in ICONS for cname, color in ICON_COLORS.items()
) + ".ico{display:inline-block;background-repeat:no-repeat;background-position:center;background-size:contain;}</style>"


def svg(name, tone):
    """Icon as a span (tone: 'white' or one of TONES)."""
    return f'<span class="ico ico-{name}-{tone}"></span>'


def inject_css():
    st.html(CSS + ICON_CSS)


def sidebar_brand():
    with st.sidebar:
        st.html(
            f'<div class="brand"><div class="logo">{svg("car", "white")}</div>'
            '<div><div class="word">Auto Market <span>Lab</span></div>'
            '<span class="tag">Data collection project</span></div></div>'
        )


def page_header(eyebrow, title, text="", soft=""):
    """Eyebrow in green, big title (with an optional grey end) and a short text."""
    soft_html = f' <span class="soft">{html.escape(soft)}</span>' if soft else ""
    text_html = f"<p>{text}</p>" if text else ""
    st.html(
        f'<div class="page-head"><div class="eyebrow"><i></i>{html.escape(eyebrow)}</div>'
        f'<h1>{html.escape(title)}{soft_html}</h1>{text_html}</div>'
    )


def status_card(title, text, icon="shield", tone="teal"):
    bg, fg = TONES[tone]
    st.html(
        f'<div class="status"><div class="tile" style="background:{bg}">{svg(icon, tone)}</div>'
        f'<div><b>{html.escape(title)}</b><span>{text}</span></div></div>'
    )


def kpi_card(icon, label, value, note="", badge="", tone="primary"):
    bg, fg = TONES[tone]
    badge_html = (f'<span class="badge" style="background:{bg};color:{fg}">{html.escape(badge)}</span>'
                  if badge else "")
    note_html = f'<div class="note">{html.escape(note)}</div>' if note else ""
    st.html(
        f'<div class="kpi"><div class="tile" style="background:{bg}">{svg(icon, tone)}</div>'
        f'<div class="label">{html.escape(label)}</div>'
        f'<div class="row"><div class="value">{html.escape(str(value))}</div>{badge_html}</div>{note_html}</div>'
    )


def section(title, caption="", over=""):
    over_html = f'<div class="over">{html.escape(over)}</div>' if over else ""
    cap = f"<p>{html.escape(caption)}</p>" if caption else ""
    st.html(f'<div class="lane">{over_html}<h3>{html.escape(title)}</h3>{cap}</div>')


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
        font=dict(family="Plus Jakarta Sans, sans-serif", size=13, color=INK),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        hoverlabel=dict(bgcolor="#FFFFFF", bordercolor="#E3EAE8", font=dict(color=INK, size=13)),
        showlegend=legend,
        legend=dict(orientation="h", y=1.08, x=0, title_text=""),
        bargap=0.25,
    )
    fig.update_xaxes(gridcolor=GRID, zeroline=False, linecolor="#D5DEDB", title_font=dict(color=MUTED))
    fig.update_yaxes(gridcolor=GRID, zeroline=False, linecolor="#D5DEDB", title_font=dict(color=MUTED))
    return fig


PLOTLY_CONFIG = {"displaylogo": False, "modeBarButtonsToRemove": ["lasso2d", "select2d"]}
