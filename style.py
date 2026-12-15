"""Visual styling for the ReturnLens dashboard (looks only, no logic).

This is the only place with CSS. Used from app.py with two lines, right after st.set_page_config(...):
    import style
    style.apply()
Delete those two lines to go back to the plain Streamlit look.
"""

import plotly.graph_objects as go
import plotly.io as pio
import streamlit as st

# Dashboard palette. The Plotly series retain their existing colours.
NAVY = "#0b2545"
BLUE = "#2a78d6"
ACCENT = "#1659b8"
BLUE_SOFT = "#edf3fb"
SURFACE = "#f7f9fc"
BORDER = "#d9e3f0"
PLOT_BORDER = "#d9e6f5"
MUTED = "#5b6b82"
SERIES = [BLUE, "#eb6834", "#1baf7a", "#eda100", "#e87ba4"]  # chart colour order

CSS = f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

/* ---------- base ---------- */
html, body, [class*="css"], .stMarkdown, .stText, button, input, textarea, select {{
    font-family: 'Inter', system-ui, -apple-system, 'Segoe UI', sans-serif !important;
}}
[data-testid="stAppViewContainer"] {{
    background: {SURFACE};
}}
[data-testid="stHeader"] {{ background: transparent; }}
.block-container {{
    container-type: inline-size;
    padding: 2.75rem clamp(1rem, 3vw, 3rem) 3.5rem;
    max-width: 1400px;
}}

/* ---------- app header block (top of the main page) ---------- */
.rl-header {{
    display: flex; justify-content: space-between; align-items: end; flex-wrap: wrap; gap: 1rem;
    position: relative; overflow: hidden;
    padding: clamp(1rem, 3vw, 1.75rem);
    border: 1px solid #cadbf2; border-radius: 18px;
    background: radial-gradient(ellipse at 95% 0%, #d6e7fd, transparent 65%), #edf4fd;
}}
.rl-header .rl-title {{
    padding: 0; margin: 0; color: {NAVY}; font-weight: 700;
    font-size: clamp(2rem, 4.5vw, 3.25rem); letter-spacing: -.06em; line-height: 1.05;
}}
.rl-tagline {{ color: {MUTED}; font-size: 1rem; margin: .5rem 0 .75rem; }}
.rl-pill {{
    display: inline-block; background: #ffffff; color: {NAVY}; border: 1px solid {BORDER};
    border-radius: 999px; padding: .25rem .7rem; font-size: .8rem; font-weight: 600;
}}
.rl-meta {{
    display: grid; gap: .22rem; color: {MUTED}; font-size: .78rem; line-height: 1.4;
    border-left: 2px solid #a8c4ea; padding-left: .75rem;
}}
.rl-meta strong {{ color: {NAVY}; font-size: .88rem; font-weight: 600; }}

/* ---------- headings ---------- */
h2 {{
    color: {NAVY}; font-weight: 700 !important; font-size: 1.5rem !important;
    letter-spacing: -.035em; margin-top: 1.15rem !important;
    padding-bottom: .35rem;
}}
h3 {{ color: {NAVY}; font-weight: 600 !important; font-size: 1.05rem !important; }}
[data-testid="stHeaderActionElements"], h1 a, h2 a, h3 a {{ display: none !important; }}  /* hide anchor-link icons */
.rl-section-caption {{ color: {MUTED}; font-size: .9rem; margin: -.45rem 0 .4rem; }}

/* ---------- metric cards ---------- */
[data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] [data-testid="stMetric"]) {{
    display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: .75rem;
}}
[data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"]:nth-child(5) [data-testid="stMetric"]) {{
    grid-template-columns: repeat(6, minmax(0, 1fr));
}}
[data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] [data-testid="stMetric"]) > [data-testid="stColumn"] {{
    width: auto; min-width: 0;
}}
@container (max-width: 51rem) {{
    [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"]:nth-child(5) [data-testid="stMetric"]) {{
        grid-template-columns: repeat(3, minmax(0, 1fr));
    }}
}}
@container (max-width: 34rem) {{
    [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] [data-testid="stMetric"]),
    [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"]:nth-child(5) [data-testid="stMetric"]) {{
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }}
}}
[data-testid="stMetric"] {{
    background: #ffffff; border: 1px solid {BORDER}; border-radius: 12px;
    padding: .8rem .9rem;
}}
[data-testid="stMetricLabel"] {{ min-block-size: 2.5rem; align-items: start; }}
[data-testid="stMetricLabel"] p {{
    color: {MUTED} !important; font-size: .78rem !important; font-weight: 600 !important;
    white-space: normal !important; overflow-wrap: anywhere; line-height: 1.25;
}}
[data-testid="stMetricValue"] {{
    color: {NAVY}; font-weight: 700; font-size: clamp(1.2rem, 3vw, 1.85rem) !important;
    line-height: 1.15; letter-spacing: -.04em; font-variant-numeric: tabular-nums;
}}

/* ---------- buttons ---------- */
.stButton > button, .stDownloadButton > button, [data-testid="stFormSubmitButton"] > button {{
    border-radius: 8px; font-weight: 600; padding: .45rem .85rem;
    border: 1px solid {BORDER}; transition: background-color .15s ease, border-color .15s ease;
}}
.stButton > button:hover, .stDownloadButton > button:hover, [data-testid="stFormSubmitButton"] > button:hover {{
    border-color: {ACCENT}; color: {ACCENT};
}}
button[kind="primary"], [data-testid="stBaseButton-primary"] {{
    background: {ACCENT} !important; color: #fff !important;
    border-color: {ACCENT} !important;
}}
button[kind="primary"]:not(:disabled):hover, [data-testid="stBaseButton-primary"]:not(:disabled):hover {{
    background: {NAVY} !important; border-color: {NAVY} !important;
}}
button:disabled {{ cursor: not-allowed; }}
[data-testid="stBaseButton-primary"]:disabled {{ opacity: .55; }}
button:focus-visible, summary:focus-visible {{ outline: 2px solid {ACCENT}; outline-offset: 2px; }}

/* ---------- file uploader ---------- */
[data-testid="stFileUploaderDropzone"] {{
    background: {BLUE_SOFT}; border: 1px dashed #88acd8; border-radius: 12px; padding: 1rem;
    transition: background-color .15s ease, border-color .15s ease;
}}
[data-testid="stFileUploaderDropzone"]:hover {{ border-color: {ACCENT}; background: #e3effc; }}

/* ---------- expanders, tabs, status, alerts ---------- */
[data-testid="stExpander"] details {{
    border: 1px solid {BORDER} !important; border-radius: 12px !important; background: #ffffff;
}}
[data-testid="stExpander"] summary {{ font-weight: 600; color: {NAVY}; }}
[data-testid="stTabs"] [data-baseweb="tab-list"] {{ gap: 6px; border-bottom: 1px solid {BORDER}; }}
[data-testid="stTabs"] [data-baseweb="tab"] {{
    border-radius: 10px 10px 0 0; padding: 8px 16px; font-weight: 600;
}}
[data-testid="stTabs"] [aria-selected="true"] {{ background: {BLUE_SOFT}; color: {BLUE}; }}
[data-testid="stAlert"] {{ border-radius: 12px; }}
[data-testid="stStatusWidget"], [data-testid="stStatus"] {{ border-radius: 12px; }}

/* ---------- tables & charts ---------- */
[data-testid="stDataFrame"], [data-testid="stTable"] {{
    border: 1px solid {BORDER}; border-radius: 12px; overflow: hidden;
}}
[data-testid="stPlotlyChart"] {{
    background: #ffffff; border: 1px solid {BORDER}; border-radius: 12px; padding: .5rem;
}}

/* ---------- review quotes (drill-down) ---------- */
.rl-quote {{
    background: #ffffff; border: 1px solid {BORDER}; border-left: 4px solid {BLUE};
    border-radius: 0 12px 12px 0; padding: .8rem 1rem; margin: .6rem 0; color: {NAVY};
    box-shadow: 0 1px 2px rgba(11,37,69,.04); line-height: 1.5;
}}
.rl-quote-meta {{ color: {MUTED}; font-size: .8rem; margin-top: .45rem; }}

/* ---------- empty states ---------- */
.rl-empty {{
    background: #ffffff; border: 1px dashed #b9d3f1; border-radius: 14px; padding: 2rem 1.5rem;
    text-align: center; color: {MUTED}; margin: 1rem 0;
}}
.rl-empty-icon {{ font-size: 2rem; }}
.rl-empty-title {{ color: {NAVY}; font-weight: 600; font-size: 1.05rem; margin: .4rem 0 .2rem; }}

/* ---------- inputs ---------- */
[data-baseweb="input"], [data-baseweb="select"] > div, textarea {{ border-radius: 10px !important; }}

/* ---------- sidebar ---------- */
[data-testid="stSidebar"] {{ background: #edf3fb; border-right: 1px solid {BORDER}; }}
[data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 {{
    border-bottom: none; margin-top: .6rem !important; font-size: 1rem !important; padding-bottom: 0;
}}
[data-testid="stSidebar"] [data-testid="stExpander"] details {{ background: #ffffff; }}
.rl-side-brand {{
    font-weight: 700; color: {NAVY}; font-size: 1.2rem; letter-spacing: -.035em;
    padding-bottom: .75rem; border-bottom: 1px solid {BORDER};
}}
.rl-side-brand span {{ display: block; color: {MUTED}; font-weight: 400; font-size: .78rem; letter-spacing: 0; }}

/* ---------- misc ---------- */
hr {{ border-color: {BORDER} !important; }}
#MainMenu {{ visibility: visible; }}
footer {{ visibility: hidden; }}
</style>
"""


def _plotly_theme():
    """A clean chart style for every Plotly chart; charts that set their own colours keep them."""
    template = go.layout.Template(pio.templates["plotly_white"])
    template.layout.update(
        font=dict(family="Inter, system-ui, sans-serif", size=13, color=NAVY),
        paper_bgcolor="rgba(0,0,0,0)",   # transparent: the white chart card shows through
        plot_bgcolor="#ffffff",          # plot area white, so the page's blue tint doesn't show inside the card
        colorway=SERIES,
        margin=dict(l=10, r=10, t=40, b=10),
        hoverlabel=dict(bgcolor="#ffffff", bordercolor=PLOT_BORDER, font=dict(color=NAVY)),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0, title_text=""),
        xaxis=dict(gridcolor="#eef2f7", zerolinecolor="#e3e9f2", linecolor=PLOT_BORDER),
        yaxis=dict(gridcolor="#eef2f7", zerolinecolor="#e3e9f2", linecolor=PLOT_BORDER),
    )
    pio.templates["returnlens"] = template
    pio.templates.default = "returnlens"


def apply():
    """Inject the CSS and set the chart theme. Call once, after st.set_page_config."""
    st.markdown(CSS, unsafe_allow_html=True)
    _plotly_theme()
