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

CSS = """
<style>
:root {
    --rl-canvas: #f7f4ee;
    --rl-paper: #fffdf8;
    --rl-sidebar: #efebe3;
    --rl-ink: #1d2833;
    --rl-muted: #55616a;
    --rl-blue: #23466b;
    --rl-blue-hover: #18344e;
    --rl-blue-tint: #edf2f7;
    --rl-rule: #d8d0c3;
    --rl-control-rule: #a59886;
    --rl-grid: #eae4da;
    --rl-amber: #a36319;
    --rl-green: #50705a;
    --rl-red: #9e4542;
    --rl-radius: .45rem;
    --rl-sans: "Segoe UI", system-ui, sans-serif;
    --rl-serif: Georgia, Cambria, "Times New Roman", serif;
    --rl-reason-weight: 600;
    --rl-transition: 140ms ease-out;
}

html, body, [data-testid="stApp"], button, input, textarea, select {
    font-family: var(--rl-sans);
}
[data-testid="stAppViewContainer"] { background: var(--rl-canvas); }
[data-testid="stHeader"] { background: transparent; }
.block-container {
    container-type: inline-size;
    padding: 2.75rem clamp(1rem, 3vw, 3rem) 3.5rem;
    max-width: 1400px;
}

/* Header and section hierarchy */
.rl-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: .75rem 1.5rem;
    padding: .85rem 0;
    margin-bottom: .7rem;
    border-bottom: 1px solid var(--rl-rule);
}
.rl-identity {
    display: flex;
    align-items: center;
    flex-wrap: wrap;
    gap: .65rem 1.2rem;
    min-width: 0;
}
.rl-header .rl-title {
    padding: 0;
    margin: 0;
    color: var(--rl-ink);
    font-family: var(--rl-serif);
    font-size: clamp(2rem, 4vw, 2.7rem);
    font-weight: 400;
    letter-spacing: -.055em;
    line-height: 1;
}
.rl-product {
    display: grid;
    gap: .08rem;
    padding-left: .8rem;
    border-left: 1px solid var(--rl-control-rule);
    color: var(--rl-muted);
    font-size: .82rem;
    line-height: 1.3;
}
.rl-product strong { color: var(--rl-blue); }
.rl-meta {
    display: grid;
    gap: .12rem;
    padding: .42rem .72rem;
    border-radius: var(--rl-radius);
    background: var(--rl-blue-tint);
    color: var(--rl-muted);
    font-size: .76rem;
    line-height: 1.35;
}
.rl-meta strong { color: var(--rl-blue); font-size: .85rem; font-variant-numeric: tabular-nums; }
[data-testid="stMain"] h2 {
    color: var(--rl-ink);
    font-family: var(--rl-serif);
    font-size: clamp(1.55rem, 2.4vw, 2rem);
    font-weight: 400;
    letter-spacing: -.035em;
    margin-top: 1rem;
    padding-bottom: .3rem;
}
[data-testid="stMain"] h3 {
    color: var(--rl-ink);
    font-family: var(--rl-serif);
    font-size: 1.28rem;
    font-weight: 400;
    letter-spacing: -.02em;
}
.rl-section-caption { color: var(--rl-muted); font-size: .92rem; margin: -.45rem 0 .4rem; }
[data-testid="stCaptionContainer"] { opacity: 1; }
[data-testid="stCaptionContainer"] p { color: var(--rl-muted); }

/* Review overview uses the space available beside the sidebar. */
.rl-overview {
    padding: clamp(.75rem, 1.9cqw, 1.2rem);
    margin-bottom: .85rem;
    border-radius: .7rem;
    background: var(--rl-blue-hover);
    color: white;
}
.rl-overview-head {
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: .5rem 1rem;
    margin-bottom: .7rem;
}
[data-testid="stMain"] .rl-overview h2 { color: inherit; margin: 0; padding: 0; }
.rl-overview-head a {
    padding: .38rem .65rem;
    border: 1px solid #91a7bb;
    border-radius: var(--rl-radius);
    color: white;
    font-size: .82rem;
    font-weight: 600;
    text-decoration: none;
}
.rl-overview-head > a { white-space: nowrap; }
.rl-overview-head a:hover { background: #315575; color: white; }
[data-testid="stApp"] :is(.rl-overview-head, .rl-kpi-platform) a:focus-visible {
    outline-color: white;
    color: white;
}
.rl-kpi-groups { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 2fr); gap: .65rem; }
.rl-kpi-group {
    display: grid;
    grid-template-rows: auto 1fr;
    gap: .42rem;
    min-width: 0;
    padding: .55rem;
    border-radius: var(--rl-radius);
}
.rl-kpi-platform { background: #234563; border: 1px solid #57738c; }
.rl-kpi-filtered { background: var(--rl-blue-tint); border: 1px solid var(--rl-blue-tint); color: var(--rl-ink); }
.rl-kpi-context {
    display: flex;
    align-items: baseline;
    flex-wrap: wrap;
    gap: .13rem .6rem;
    padding-inline: .1rem;
}
[data-testid="stMain"] .rl-kpi-group h3 {
    margin: 0;
    padding: 0;
    color: inherit;
    font-family: var(--rl-sans);
    font-size: .78rem;
    font-weight: 700;
    letter-spacing: 0;
}
.rl-kpi-context p { margin: 0; color: #d6e4f0; font-size: .73rem; line-height: 1.35; }
.rl-kpi-filtered .rl-kpi-context p { color: var(--rl-muted); }
.rl-kpi-group dl {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    grid-auto-rows: 1fr;
    gap: .38rem;
    margin: 0;
}
.rl-kpi-filtered dl { grid-template-columns: repeat(4, minmax(0, 1fr)); }
.rl-kpi {
    display: grid;
    grid-template-rows: 1fr auto;
    gap: .17rem;
    min-width: 0;
    padding: .45rem .58rem;
    border: 1px solid #57738c;
    border-radius: .3rem;
    background: var(--rl-blue-hover);
    transition: background-color var(--rl-transition), border-color var(--rl-transition);
}
.rl-kpi-platform .rl-kpi:hover { background: #234563; border-color: #91a7bb; }
.rl-kpi-filtered .rl-kpi { background: #f7f9fc; border-color: #d5dfe9; }
.rl-kpi-filtered .rl-kpi-primary {
    background: var(--rl-paper);
    border-color: #9bb2c8;
    box-shadow: inset 0 2px 0 var(--rl-blue);
}
.rl-kpi-filtered .rl-kpi:hover { background: #e3edf7; border-color: #748da6; }
.rl-kpi dt {
    color: #d6e4f0;
    font-size: .75rem;
    font-weight: 500;
    line-height: 1.25;
    overflow-wrap: anywhere;
}
.rl-kpi-filtered dt { color: var(--rl-muted); }
.rl-kpi-primary dt { color: var(--rl-blue-hover); font-weight: 600; }
.rl-kpi dd {
    margin: 0;
    font-size: clamp(1.38rem, 2.6cqw, 1.9rem);
    font-weight: 600;
    font-variant-numeric: lining-nums tabular-nums;
    line-height: 1.15;
    letter-spacing: -.035em;
    overflow-wrap: anywhere;
}
.rl-kpi-primary dd { color: var(--rl-blue-hover); font-weight: 800; }
@container (max-width: 49rem) { .rl-kpi-groups { grid-template-columns: minmax(0, 1fr); } }
@container (max-width: 34rem) {
    .rl-overview-head { gap: .45rem .6rem; margin-bottom: .55rem; }
    [data-testid="stMain"] .rl-overview h2 { font-size: 1.4rem; }
    .rl-kpi-groups { gap: .5rem; }
    .rl-kpi-filtered dl { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}

/* Native comparison metrics further down the dashboard. */
[data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] [data-testid="stMetric"]) {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: .65rem;
}
[data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] [data-testid="stMetric"]) > [data-testid="stColumn"] {
    width: auto;
    min-width: 0;
}
@container (max-width: 34rem) {
    [data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] [data-testid="stMetric"]) {
        grid-template-columns: repeat(2, minmax(0, 1fr));
    }
}
[data-testid="stMetric"] {
    background: var(--rl-paper);
    border: 1px solid var(--rl-rule);
    border-radius: var(--rl-radius);
    padding: .8rem .9rem;
}
[data-testid="stMetricLabel"] { min-block-size: 2.5rem; align-items: start; }
[data-testid="stMetricLabel"] p {
    color: var(--rl-muted);
    font-size: .8rem;
    font-weight: 600;
    white-space: normal;
    overflow-wrap: anywhere;
    line-height: 1.25;
}
[data-testid="stMetricValue"] {
    color: var(--rl-ink);
    font-family: var(--rl-sans);
    font-size: clamp(1.45rem, 3vw, 2.1rem);
    font-weight: 700;
    font-variant-numeric: lining-nums tabular-nums;
    letter-spacing: -.045em;
    line-height: 1.12;
}

/* Buttons, filters, inputs and upload controls */
:is(.stButton, .stDownloadButton, [data-testid="stFormSubmitButton"], [data-testid="stFileUploader"]) button {
    border-radius: var(--rl-radius);
    font-weight: 600;
    transition: background-color var(--rl-transition), border-color var(--rl-transition), color var(--rl-transition);
}
:is([data-testid="stBaseButton-secondary"], [data-testid="stBaseButton-secondaryFormSubmit"]) {
    background: var(--rl-paper);
    border-color: var(--rl-control-rule);
    color: var(--rl-ink);
}
:is([data-testid="stBaseButton-secondary"], [data-testid="stBaseButton-secondaryFormSubmit"]):not(:disabled):hover {
    background: var(--rl-blue-tint);
    border-color: var(--rl-blue);
    color: var(--rl-blue);
}
:is([data-testid="stBaseButton-primary"], [data-testid="stBaseButton-primaryFormSubmit"]) {
    background: var(--rl-blue);
    border-color: var(--rl-blue);
    color: #fff;
}
:is([data-testid="stBaseButton-primary"], [data-testid="stBaseButton-primaryFormSubmit"]):not(:disabled):hover {
    background: var(--rl-blue-hover);
    border-color: var(--rl-blue-hover);
    color: #fff;
}
button:disabled { cursor: not-allowed; }
[data-testid="stWidgetLabel"] p { font-weight: 600; }
:is([data-testid="stTextInputRootElement"], [data-baseweb="base-input"], [data-baseweb="select"] > div) {
    background: var(--rl-paper);
    border-radius: var(--rl-radius);
    transition: border-color var(--rl-transition), box-shadow var(--rl-transition);
}
[data-baseweb="tag"] { font-variant-numeric: tabular-nums; }
[data-testid="stFileUploaderDropzone"] {
    background: var(--rl-paper);
    border: 1px dashed var(--rl-control-rule);
    border-radius: var(--rl-radius);
    padding: 1rem;
    transition: background-color var(--rl-transition), border-color var(--rl-transition);
}
[data-testid="stFileUploaderDropzone"]:is(:hover, :focus-within) {
    background: var(--rl-blue-tint);
    border-color: var(--rl-blue);
}

/* CSV workspace */
.st-key-review_import {
    padding: clamp(.9rem, 2.6cqw, 1.5rem);
    border: 1px solid var(--rl-rule);
    border-radius: .7rem;
    background: var(--rl-paper);
}
[data-testid="stMain"] .st-key-import_header h2 {
    margin: 0;
    padding: 0 0 .75rem;
    scroll-margin-top: 4rem;
}
.st-key-import_header [data-testid="stVerticalBlock"] { gap: .2rem; }
.st-key-import_header p { color: var(--rl-muted); font-size: .9rem; }
.st-key-import_header .stDownloadButton { display: flex; justify-content: flex-end; }
.st-key-import_header .stDownloadButton p { color: inherit; font-size: .85rem; }
.st-key-review_import [data-testid="stFileUploaderDropzone"] {
    min-height: 5rem;
    flex-wrap: wrap;
    gap: .55rem .9rem;
    background: var(--rl-blue-tint);
    border-color: #748da6;
}
.st-key-review_import [data-testid="stFileUploaderDropzone"]:is(:hover, :focus-within) {
    background: #e3edf7;
    border-color: var(--rl-blue);
}
.st-key-review_import [data-testid="stFileUploaderDropzoneInstructions"] { margin-right: auto; }
.st-key-review_import [data-testid="stFileUploaderDropzoneInstructions"] span { color: var(--rl-blue); }
.st-key-review_import [data-testid="stFileUploaderDropzone"] button { white-space: normal; }
.st-key-review_import [class*="st-key-import_file_"] {
    gap: .6rem;
    padding: clamp(.7rem, 1.5cqw, 1rem);
    border: 1px solid var(--rl-rule);
    border-radius: var(--rl-radius);
    background: var(--rl-canvas);
}
[data-testid="stMain"] .rl-import-file-name {
    padding: 0;
    font-family: var(--rl-sans);
    font-size: 1rem;
    font-weight: 700;
    overflow-wrap: anywhere;
}
.st-key-review_import [class*="st-key-import_conflict_"] {
    padding: .65rem .75rem;
    border: 1px solid #dfc8a2;
    border-left: 3px solid var(--rl-amber);
    border-radius: var(--rl-radius);
    background: #f9efd9;
}
.st-key-review_import [data-testid="stSelectbox"] { max-width: 26rem; }
.st-key-review_import [data-testid="stDataFrame"] { max-width: 100%; border-color: #c7d6e4; }
.st-key-import_actions {
    gap: .55rem 1rem;
    padding-top: .75rem;
    border-top: 1px solid var(--rl-rule);
}
.st-key-import_actions button { min-height: 2.7rem; }
.st-key-import_actions button:disabled { background: #e0e7ee; border-color: #c2cdd8; color: #4f6071; }
:is(.st-key-upload_progress, .st-key-rerun_progress, .st-key-link_progress) [data-testid="stExpander"] {
    border: 1px solid #b9cbd9;
    border-radius: .65rem;
    background: var(--rl-paper);
    box-shadow: 0 2px 8px rgb(29 40 51 / 5%);
}
:is(.st-key-upload_progress, .st-key-rerun_progress, .st-key-link_progress) [data-testid="stExpander"] details {
    border: 0;
    background: transparent;
}
:is(.st-key-upload_progress, .st-key-rerun_progress, .st-key-link_progress) summary {
    min-height: 3.2rem;
    padding: .7rem .9rem;
    color: var(--rl-ink);
    font-weight: 700;
    transition: background-color var(--rl-transition), color var(--rl-transition);
}
:is(.st-key-upload_progress, .st-key-rerun_progress, .st-key-link_progress) summary:hover {
    background: var(--rl-blue-tint);
    color: var(--rl-blue);
}
:is(.st-key-upload_progress, .st-key-rerun_progress, .st-key-link_progress) summary [data-testid="stExpanderIconSpinner"] {
    border-top-color: var(--rl-blue);
}
:is(.st-key-upload_progress, .st-key-rerun_progress, .st-key-link_progress)
[data-testid="stExpanderDetails"] {
    padding: .15rem .9rem .85rem;
    border-top: 1px solid var(--rl-rule);
}
:is(.st-key-upload_progress, .st-key-rerun_progress, .st-key-link_progress)
[data-testid="stExpanderDetails"] [data-testid="stVerticalBlock"] {
    gap: .12rem;
}
:is(.st-key-upload_progress, .st-key-rerun_progress, .st-key-link_progress)
[data-testid="stExpanderDetails"] [data-testid="stMarkdownContainer"] ol {
    margin: 0;
    padding: 0;
    color: var(--rl-muted);
    font-size: .9rem;
    line-height: 1.5;
    list-style: none;
}
:is(.st-key-upload_progress, .st-key-rerun_progress, .st-key-link_progress)
[data-testid="stExpanderDetails"] [data-testid="stMarkdownContainer"] li {
    position: relative;
    padding: .3rem .25rem .3rem 1.85rem;
    overflow-wrap: anywhere;
    transition: color var(--rl-transition), background-color var(--rl-transition);
}
:is(.st-key-upload_progress, .st-key-rerun_progress, .st-key-link_progress)
[data-testid="stExpanderDetails"] [data-testid="stMarkdownContainer"] li::before {
    content: "✓";
    position: absolute;
    left: .12rem;
    top: .28rem;
    display: grid;
    width: 1.15rem;
    height: 1.15rem;
    place-items: center;
    border: 1px solid #91ad9b;
    border-radius: 50%;
    background: #edf3ee;
    color: var(--rl-green);
    font-size: .7rem;
    font-weight: 700;
}
:is(.st-key-upload_progress, .st-key-rerun_progress, .st-key-link_progress)
[data-testid="stExpander"]:has([data-testid="stExpanderIconSpinner"])
[data-testid="stExpanderDetails"] > [data-testid="stVerticalBlock"] > [data-testid="stElementContainer"]:last-child
[data-testid="stMarkdownContainer"] li {
    color: var(--rl-ink);
    font-weight: 650;
}
:is(.st-key-upload_progress, .st-key-rerun_progress, .st-key-link_progress)
[data-testid="stExpander"]:has([data-testid="stExpanderIconSpinner"])
[data-testid="stExpanderDetails"] > [data-testid="stVerticalBlock"] > [data-testid="stElementContainer"]:last-child
[data-testid="stMarkdownContainer"] li::before {
    content: "•";
    border-color: var(--rl-blue);
    background: var(--rl-blue-tint);
    color: var(--rl-blue);
    font-size: 1rem;
}
:is(.st-key-upload_progress, .st-key-rerun_progress, .st-key-link_progress)
[data-testid="stExpander"]:has([data-testid="stExpanderIconCheck"]) {
    border-color: #9bb3a2;
}
:is(.st-key-upload_progress, .st-key-rerun_progress, .st-key-link_progress)
[data-testid="stExpander"]:has([data-testid="stExpanderIconError"]) {
    border-color: #c99d98;
}
:is(.st-key-upload_progress, .st-key-rerun_progress, .st-key-link_progress)
[data-testid="stAlertContainer"] { box-shadow: none; }
.st-key-import_link { padding-top: .75rem; border-top: 1px solid var(--rl-rule); }
@container (max-width: 39rem) {
    .st-key-import_header [data-testid="stHorizontalBlock"] { flex-direction: column; align-items: stretch; gap: .65rem; }
    .st-key-import_header [data-testid="stColumn"] { width: 100%; }
    .st-key-import_header .stDownloadButton { justify-content: flex-start; }
}

/* Follow the visible control when the component uses a hidden input. */
[data-testid="stApp"] :is(a, button, summary, input, select, textarea, [tabindex]):focus-visible {
    outline: 2px solid var(--rl-blue);
    outline-offset: 3px;
}
[data-testid="stApp"] [data-testid="stHeaderActionElements"] a:focus-visible {
    opacity: 1;
    transition: none;
}
:is([data-testid="stRadioOption"], [data-testid="stCheckbox"])[data-focus-visible],
:is([data-testid="stTextInputRootElement"], [data-baseweb="base-input"], [data-baseweb="select"] > div):has(:focus-visible) {
    box-shadow: 0 0 0 2px var(--rl-paper), 0 0 0 4px var(--rl-blue);
}
[data-testid="stSlider"] [role="slider"]:focus-visible { outline-offset: 4px; }

/* Disclosure and feedback surfaces */
[data-testid="stExpander"] details {
    border: 1px solid var(--rl-rule);
    border-radius: var(--rl-radius);
    background: var(--rl-paper);
}
[data-testid="stExpander"] summary {
    color: var(--rl-ink);
    transition: background-color var(--rl-transition), color var(--rl-transition);
}
[data-testid="stExpander"] summary p { font-weight: 600; }
[data-testid="stExpander"] summary:hover { background: var(--rl-blue-tint); color: var(--rl-blue); }
[data-testid="stAlertContainer"] {
    border: 1px solid var(--rl-rule);
    border-left: 3px solid var(--rl-blue);
    border-radius: var(--rl-radius);
    padding: .8rem 1rem;
}
[data-testid="stAlertContainer"]:has([data-testid="stAlertContentWarning"]) { border-left-color: var(--rl-amber); }
[data-testid="stAlertContainer"]:has([data-testid="stAlertContentSuccess"]) { border-left-color: var(--rl-green); }
[data-testid="stAlertContainer"]:has([data-testid="stAlertContentError"]) { border-left-color: var(--rl-red); }

/* Keep Plotly data and element IDs stable by styling the rendered chart. */
:is([data-testid="stDataFrame"], [data-testid="stTable"], [data-testid="stPlotlyChart"]) {
    background: var(--rl-paper);
    border: 1px solid var(--rl-rule);
    border-radius: var(--rl-radius);
}
[data-testid="stPlotlyChart"] { padding: .45rem; }
[data-testid="stPlotlyChart"] .svg-container > .main-svg:first-child { background: transparent !important; }
[data-testid="stPlotlyChart"] .bglayer .bg { fill: var(--rl-paper) !important; }
[data-testid="stPlotlyChart"] .gridlayer :is(.xgrid, .ygrid) { stroke: var(--rl-grid) !important; }
[data-testid="stPlotlyChart"] :is(.xtick, .ytick, .g-xtitle, .g-ytitle) text,
[data-testid="stPlotlyChart"] :is(.legendtext, .bartext) {
    fill: var(--rl-ink) !important;
    font-family: var(--rl-sans) !important;
    font-variant-numeric: tabular-nums;
}
[data-testid="stPlotlyChart"] .hoverlayer text { font-family: var(--rl-sans) !important; }

/* Saved summary, evidence, and action panels */
:is(.st-key-executive_summary, .st-key-complaint_chart, .st-key-severity_chart, .st-key-trend_chart,
    .st-key-owner_chart, .st-key-comparison, .st-key-customer_evidence, .st-key-saved_actions, .st-key-filtered_actions) {
    padding: clamp(.95rem, 2.5cqw, 1.55rem);
    border: 1px solid var(--rl-rule);
    border-radius: .7rem;
    background: var(--rl-paper);
    gap: .75rem;
}
[data-testid="stMain"] :is(.st-key-executive_summary, .st-key-complaint_chart, .st-key-severity_chart,
    .st-key-trend_chart, .st-key-owner_chart, .st-key-comparison, .st-key-customer_evidence,
    .st-key-saved_actions, .st-key-filtered_actions) h2 {
    margin: 0;
    padding: 0 0 .65rem;
}
.st-key-executive_summary { background: var(--rl-blue-tint); border-color: #c7d6e4; }
.rl-summary-meta {
    display: flex;
    flex-wrap: wrap;
    gap: .5rem;
    margin: 0;
}
.rl-summary-meta > div {
    flex: 1 1 13rem;
    min-width: 0;
    padding: .5rem .7rem;
    border: 1px solid #c7d6e4;
    border-radius: var(--rl-radius);
    background: var(--rl-paper);
    overflow-wrap: anywhere;
}
.rl-summary-meta dt, .rl-action-details dt, .rl-action-fix strong {
    margin: 0;
    color: var(--rl-muted);
    font-size: .76rem;
    font-weight: 700;
}
.rl-summary-meta dd { margin: .1rem 0 0; color: var(--rl-blue-hover); font-size: .86rem; }
.st-key-summary_text p {
    max-width: 66ch;
    margin: 0;
    color: var(--rl-blue-hover);
    font-size: clamp(1.05rem, 2.15cqw, 1.36rem);
    line-height: 1.6;
}

/* Shared heading and control styles for the path from complaint to action. */
:is(.st-key-complaint_chart, .st-key-customer_evidence, .st-key-owner_chart,
    .st-key-saved_actions, .st-key-filtered_actions) {
    border-color: #b5c8da;
    border-top: 4px solid var(--rl-blue);
    gap: .8rem;
}
[data-testid="stMain"] .st-key-complaint_heading h2 { font-size: clamp(1.85rem, 3.5cqw, 2.6rem); }
.rl-complaint-count {
    display: inline-block;
    padding: .22rem .52rem;
    border: 1px solid #c7d6e4;
    border-radius: var(--rl-radius);
    background: var(--rl-blue-tint);
    color: var(--rl-blue);
    font-size: .8rem;
    font-weight: 600;
    font-variant-numeric: tabular-nums;
}
.st-key-complaint_chart .rl-section-caption { color: var(--rl-blue); font-weight: 600; }
:is(.st-key-complaint_chart, .st-key-severity_chart, .st-key-trend_chart, .st-key-owner_chart,
    .st-key-customer_evidence, .st-key-saved_actions, .st-key-filtered_actions) .rl-section-caption {
    margin: 0;
}
:is(.st-key-complaint_chart, .st-key-severity_chart, .st-key-trend_chart, .st-key-owner_chart) [data-testid="stPlotlyChart"] {
    min-width: 0;
    padding: .25rem 0 0;
    border: 0;
    border-top: 1px solid var(--rl-grid);
    border-radius: 0;
}
:is(.st-key-complaint_chart, .st-key-owner_chart) .gridlayer .xgrid { stroke: #e2dbcf !important; }
:is(.st-key-complaint_chart, .st-key-owner_chart) .ytick text { font-weight: var(--rl-reason-weight); }
:is(.st-key-complaint_chart, .st-key-owner_chart) .modebar-btn {
    border-radius: .25rem;
    transition: background-color var(--rl-transition);
}
:is(.st-key-complaint_chart, .st-key-owner_chart) .modebar-btn:is(:hover, :focus-visible) {
    background: var(--rl-blue-tint);
}
.st-key-complaint_chart .annotation-text { font-variant-numeric: tabular-nums; }
.st-key-trend_chart .gridlayer .xgrid { stroke: #eee9e0 !important; }
.st-key-trend_chart .gridlayer .ygrid { stroke: #e0d8cb !important; }
.st-key-trend_chart .hoverlayer text { font-variant-numeric: lining-nums tabular-nums; }
.st-key-trend_chart .hoverlayer .legendtitletext { font-weight: 700; }
.st-key-trend_chart .hoverlayer .legendtext { fill: white !important; }
.st-key-trend_chart [data-testid="stExpander"] summary {
    border: 1px solid #c7d6e4;
    border-radius: var(--rl-radius);
    background: var(--rl-blue-tint);
    color: var(--rl-blue-hover);
    transition: background-color var(--rl-transition), border-color var(--rl-transition);
}
.st-key-trend_chart [data-testid="stExpander"] summary:hover {
    border-color: var(--rl-blue);
    background: #e3edf7;
}
.st-key-customer_evidence [data-testid="stSelectbox"] {
    max-width: 32rem;
    padding: .65rem .75rem;
    border: 1px solid #c7d6e4;
    border-inline-start: 3px solid var(--rl-blue);
    border-radius: var(--rl-radius);
    background: var(--rl-blue-tint);
}
.st-key-customer_evidence :is(.react-aria-ComboBox > [role="group"], [data-baseweb="select"] > div) {
    min-height: 2.75rem;
    color: var(--rl-blue-hover);
    font-family: var(--rl-sans);
    font-weight: var(--rl-reason-weight);
    transition: background-color var(--rl-transition), border-color var(--rl-transition), box-shadow var(--rl-transition);
}
.st-key-customer_evidence [role="combobox"] { color: inherit; font-weight: inherit; }
.st-key-customer_evidence :is(.react-aria-ComboBox > [role="group"], [data-baseweb="select"] > div):hover {
    border-color: var(--rl-blue);
    background: white;
}
.st-key-customer_evidence :is(.react-aria-ComboBox > [role="group"], [data-baseweb="select"] > div):has(:focus-visible) {
    border-color: var(--rl-blue);
    box-shadow: 0 0 0 2px var(--rl-paper), 0 0 0 4px var(--rl-blue);
}
[data-testid="stApp"] .st-key-customer_evidence :is(.react-aria-ComboBox, [data-baseweb="select"]) input:focus-visible {
    outline: none;
}
.rl-quote-grid {
    display: grid;
    gap: .65rem;
    max-width: 76ch;
}
.rl-action-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(min(100%, 24rem), 1fr));
    gap: .75rem;
}
.rl-quote, .rl-action-card {
    min-width: 0;
    margin: 0;
    padding: clamp(.75rem, 1.8cqw, 1.1rem);
    border: 1px solid var(--rl-rule);
    border-radius: var(--rl-radius);
    background: var(--rl-canvas);
    overflow-wrap: anywhere;
}
.rl-quote { background: var(--rl-paper); }
.rl-quote-meta {
    display: flex;
    align-items: baseline;
    flex-wrap: wrap;
    gap: .2rem .8rem;
    color: var(--rl-muted);
    font-size: .8rem;
}
.rl-quote-meta strong { color: inherit; font-weight: 600; }
.rl-quote-meta .rl-rating {
    color: #784811;
    font-variant-numeric: tabular-nums;
}
.rl-rating span { white-space: nowrap; }
.rl-quote .rl-quote-tags {
    display: flex;
    flex-wrap: wrap;
    gap: .3rem;
    margin: .5rem 0 0;
    padding: 0;
    list-style: none;
}
.rl-quote-tags li {
    margin: 0;
    padding: .12rem .4rem;
    border-radius: .25rem;
    background: var(--rl-sidebar);
    color: var(--rl-muted);
    font-size: .75rem;
}
.rl-quote blockquote {
    margin: 0;
    padding: 0;
    border: 0;
    max-width: 68ch;
    color: var(--rl-ink);
    font-size: 1rem;
    line-height: 1.65;
    white-space: pre-wrap;
}
.rl-quote figcaption {
    margin-top: .65rem;
    padding-top: .55rem;
    border-top: 1px solid var(--rl-rule);
}

.st-key-quick_wins {
    padding: .65rem .85rem;
    border-radius: var(--rl-radius);
    background: #edf2e9;
    gap: .2rem;
}
[data-testid="stMain"] .st-key-quick_wins h3 { padding: 0; }
.st-key-quick_wins ul { margin-bottom: 0; }
.st-key-saved_actions .rl-action-card { border-color: #c7d6e4; background: var(--rl-blue-tint); }
[data-testid="stMain"] .rl-action-card .rl-reason-name {
    padding: 0 0 0 .5rem;
    margin: 0 0 .35rem;
    border-inline-start: 2px solid var(--rl-blue);
    color: var(--rl-blue-hover);
    font-family: var(--rl-sans);
    font-size: 1rem;
    font-weight: var(--rl-reason-weight);
    letter-spacing: 0;
    line-height: 1.3;
}
.rl-action-card .rl-action-problem {
    margin: 0 0 .7rem;
    color: var(--rl-muted);
    font-size: .87rem;
    line-height: 1.45;
}
.rl-action-card .rl-action-fix { display: grid; gap: .13rem; margin: 0; line-height: 1.45; }
.rl-action-fix span { color: var(--rl-ink); font-weight: 600; }
.rl-action-details {
    display: grid;
    grid-template-columns: minmax(0, 1fr) minmax(0, 1fr);
    gap: .55rem .8rem;
    margin: .75rem 0 0;
    padding-top: .65rem;
    border-top: 1px solid var(--rl-rule);
}
.rl-action-details > div:nth-child(n+3) { grid-column: 1 / -1; }
.rl-action-details dd { margin: .12rem 0 0; font-size: .87rem; line-height: 1.45; }
.rl-action-details > [data-field="Success metric"] {
    padding: .48rem .58rem;
    border-inline-start: 3px solid var(--rl-green);
    border-radius: .25rem;
    background: #edf2e9;
}
.rl-action-details > [data-field="Success metric"] :is(dt, dd) { color: #36573e; }
.rl-empty {
    background: var(--rl-paper);
    border: 1px dashed var(--rl-control-rule);
    border-radius: var(--rl-radius);
    text-align: center;
    padding: 1.6rem 1.25rem;
    color: var(--rl-muted);
}
.rl-empty-icon { font-size: 1.65rem; }
.rl-empty-title { color: var(--rl-ink); font-weight: 600; margin: .35rem 0; }

/* Sidebar and shared rules */
[data-testid="stSidebar"] { background: var(--rl-sidebar); border-right: 1px solid var(--rl-rule); }
[data-testid="stSidebar"] h2 {
    color: var(--rl-ink);
    font-family: var(--rl-sans);
    font-size: 1rem;
    font-weight: 700;
}
.rl-side-brand {
    color: var(--rl-ink);
    font-family: var(--rl-serif);
    font-size: 1.45rem;
    letter-spacing: -.04em;
    padding-bottom: .7rem;
    border-bottom: 1px solid var(--rl-rule);
}
.rl-side-brand span {
    display: block;
    color: var(--rl-muted);
    font-family: var(--rl-sans);
    font-size: .78rem;
    letter-spacing: 0;
}
[data-testid="stApp"] hr { border-color: var(--rl-rule); }
footer { visibility: hidden; }

@media (prefers-reduced-motion: reduce) {
    :root { --rl-transition: 0s; }
    [data-testid="stApp"] *, [data-testid="stApp"] *::before, [data-testid="stApp"] *::after {
        scroll-behavior: auto !important;
        animation-duration: .01ms !important;
        animation-iteration-count: 1 !important;
        transition-duration: .01ms !important;
        transition-delay: 0s !important;
    }
}
</style>
"""


def _plotly_theme():
    """A clean chart style for every Plotly chart; charts that set their own colours keep them."""
    template = go.layout.Template(pio.templates["plotly_white"])
    template.layout.update(
        font=dict(family="Segoe UI, system-ui, sans-serif", size=13, color=NAVY),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="#fffdf8",
        colorway=SERIES,
        margin=dict(l=4, r=12, t=18, b=18),
        hoverlabel=dict(bgcolor="#ffffff", bordercolor=PLOT_BORDER, font=dict(color=NAVY)),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0, title_text="",
                    font=dict(size=12)),
        xaxis=dict(automargin=True, gridcolor="#eae4da", zerolinecolor=PLOT_BORDER, linecolor=PLOT_BORDER),
        yaxis=dict(automargin=True, gridcolor="#eae4da", zerolinecolor=PLOT_BORDER, linecolor=PLOT_BORDER),
    )
    pio.templates["returnlens"] = template
    pio.templates.default = "returnlens"


def apply():
    """Inject the CSS and set the chart theme. Call once, after st.set_page_config."""
    st.markdown(CSS, unsafe_allow_html=True)
    _plotly_theme()
