"""
╔══════════════════════════════════════════════════════════════════════╗
║   OLIST E-COMMERCE ANALYTICS PLATFORM  v2.0                         ║
║   Professional Dashboard · Dark Theme · 10 Modules · Advanced UX    ║
╚══════════════════════════════════════════════════════════════════════╝

Run:  streamlit run app.py
Deps: pip install streamlit plotly pandas numpy scipy
"""

from __future__ import annotations

import os
from datetime import date, timedelta
from typing import Optional
import warnings

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import plotly.io as pio
import streamlit as st
from plotly.subplots import make_subplots

warnings.filterwarnings("ignore")

# ─────────────────────────────────────────────────────────────
# CONFIGURATION
# ─────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Olist Analytics",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded",
)

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")

# ─────────────────────────────────────────────────────────────
# DESIGN TOKENS
# ─────────────────────────────────────────────────────────────
C = {
    # Base
    "bg":           "#080C14",
    "surface":      "#0D1321",
    "card":         "#111827",
    "card_hover":   "#161F30",
    "border":       "#1E2A3B",
    "border_light": "#243044",
    # Accent
    "cyan":         "#00D4FF",
    "cyan_dim":     "rgba(0, 212, 255, 0.12)",
    "cyan_mid":     "rgba(0, 212, 255, 0.25)",
    "violet":       "#7C3AED",
    "violet_dim":   "rgba(124, 58, 237, 0.12)",
    # Semantic
    "success":      "#10B981",
    "success_dim":  "rgba(16, 185, 129, 0.15)",
    "warning":      "#F59E0B",
    "warning_dim":  "rgba(245, 158, 11, 0.15)",
    "danger":       "#EF4444",
    "danger_dim":   "rgba(239, 68, 68, 0.15)",
    "info":         "#3B82F6",
    "info_dim":     "rgba(59, 130, 246, 0.15)",
    # Text
    "text":         "#F1F5F9",
    "text_muted":   "#64748B",
    "text_dim":     "#334155",
}

PALETTE = [
    "#00D4FF", "#7C3AED", "#F472B6", "#F59E0B",
    "#10B981", "#EF4444", "#60A5FA", "#A78BFA",
    "#34D399", "#FBBF24",
]

# ─────────────────────────────────────────────────────────────
# PLOTLY TEMPLATE
# ─────────────────────────────────────────────────────────────
_tpl = go.layout.Template()
_tpl.layout = dict(
    paper_bgcolor=C["card"],
    plot_bgcolor=C["card"],
    font=dict(family="'DM Sans', 'Inter', sans-serif", color=C["text"], size=12),
    colorway=PALETTE,
    title=dict(font=dict(size=15, color=C["text"]), x=0.02, xanchor="left"),
    xaxis=dict(
        gridcolor=C["border"],
        zerolinecolor=C["border"],
        linecolor=C["border"],
        tickfont=dict(color=C["text_muted"], size=11),
    ),
    yaxis=dict(
        gridcolor=C["border"],
        zerolinecolor=C["border"],
        linecolor=C["border"],
        tickfont=dict(color=C["text_muted"], size=11),
    ),
    legend=dict(
        bgcolor="rgba(0,0,0,0)",
        bordercolor=C["border"],
        borderwidth=1,
        font=dict(color=C["text_muted"]),
    ),
    margin=dict(l=52, r=24, t=52, b=40),
    hoverlabel=dict(
        bgcolor=C["surface"],
        bordercolor=C["cyan"],
        font=dict(color=C["text"], size=12),
    ),
    modebar=dict(bgcolor="rgba(0,0,0,0)", color=C["text_muted"],
                 activecolor=C["cyan"]),
)
pio.templates["olist"] = _tpl
pio.templates.default = "olist"


# ─────────────────────────────────────────────────────────────
# GLOBAL CSS
# ─────────────────────────────────────────────────────────────
def inject_css():
    st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,300;0,9..40,400;0,9..40,500;0,9..40,600;0,9..40,700;1,9..40,400&family=DM+Mono:wght@400;500&display=swap');

/* ── Reset & Base ── */
*, *::before, *::after {{ box-sizing: border-box; }}
html, body, [class*="css"] {{
    font-family: 'DM Sans', sans-serif;
    color: {C["text"]};
}}
.stApp {{
    background: {C["bg"]};
    background-image:
        radial-gradient(ellipse 80% 50% at 50% -20%, rgba(0,212,255,0.06) 0%, transparent 60%),
        radial-gradient(ellipse 60% 40% at 80% 80%, rgba(124,58,237,0.05) 0%, transparent 60%);
    min-height: 100vh;
}}

/* ── Hide Streamlit chrome ── */
#MainMenu, footer, header {{ visibility: visible; }}
.block-container {{ padding: 1.0rem 1rem 2rem; max-width: 1440px; }}
.element-container {{ margin-bottom: 0; }}

/* ── Sidebar ── */
section[data-testid="stSidebar"] {{
    background: {C["surface"]};
    border-right: 1px solid {C["border"]};
    width: 260px !important;
}}
section[data-testid="stSidebar"] > div {{
    padding: 1.5rem 1rem;
}}
section[data-testid="stSidebar"] .stRadio > label {{
    color: {C["text_muted"]} !important;
    font-size: 0.75rem;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    font-weight: 600;
    margin-bottom: 0.5rem;
    display: block;
}}
section[data-testid="stSidebar"] .stRadio [data-baseweb="radio"] {{
    background: transparent;
    border-radius: 8px;
    margin-bottom: 2px;
    transition: all 0.15s ease;
}}
section[data-testid="stSidebar"] .stRadio [data-baseweb="radio"]:has(input:checked) {{
    background: {C["cyan_dim"]};
}}
section[data-testid="stSidebar"] .stRadio [data-baseweb="radio"]:hover {{
    background: rgba(255,255,255,0.04);
}}
section[data-testid="stSidebar"] .stRadio [data-baseweb="radio"] p {{
    color: {C["text_muted"]} !important;
    font-size: 0.88rem;
    font-weight: 500;
    padding: 4px 0;
}}
section[data-testid="stSidebar"] .stRadio [data-baseweb="radio"]:has(input:checked) p {{
    color: {C["cyan"]} !important;
}}

/* ── Section header ── */
.section-title {{
    font-size: 1.5rem;
    font-weight: 700;
    color: {C["text"]};
    letter-spacing: -0.3px;
    margin: 0 0 0.25rem;
}}
.section-desc {{
    font-size: 0.88rem;
    color: {C["text_muted"]};
    margin: 0 0 1.5rem;
    font-weight: 400;
}}
.section-line {{
    height: 2px;
    background: linear-gradient(90deg, {C["cyan"]} 0%, {C["violet"]} 50%, transparent 100%);
    border: none;
    margin: 0.5rem 0 1.5rem;
    opacity: 0.5;
}}

/* ── KPI Card ── */
.kpi-grid {{
    display: grid;
    gap: 12px;
    margin-bottom: 1.5rem;
}}
.kpi-card {{
    background: {C["card"]};
    border: 1px solid {C["border"]};
    border-radius: 14px;
    padding: 18px 20px;
    position: relative;
    overflow: hidden;
    transition: all 0.2s ease;
    cursor: default;
}}
.kpi-card::after {{
    content: '';
    position: absolute;
    inset: 0;
    border-radius: 14px;
    background: linear-gradient(135deg, rgba(0,212,255,0.03) 0%, transparent 60%);
    pointer-events: none;
}}
.kpi-card:hover {{
    border-color: {C["border_light"]};
    transform: translateY(-2px);
    box-shadow: 0 8px 32px rgba(0,0,0,0.3);
}}
.kpi-card .accent-bar {{
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
    border-radius: 14px 14px 0 0;
}}
.kpi-label {{
    font-size: 0.72rem;
    font-weight: 600;
    color: {C["text_muted"]};
    text-transform: uppercase;
    letter-spacing: 1.2px;
    margin-bottom: 8px;
}}
.kpi-value {{
    font-size: 1.75rem;
    font-weight: 700;
    color: {C["text"]};
    line-height: 1;
    letter-spacing: -0.5px;
    margin-bottom: 6px;
    font-variant-numeric: tabular-nums;
}}
.kpi-delta {{
    display: inline-flex;
    align-items: center;
    gap: 4px;
    font-size: 0.75rem;
    font-weight: 600;
    padding: 3px 8px;
    border-radius: 20px;
}}
.kpi-delta.up   {{ background: {C["success_dim"]}; color: {C["success"]}; }}
.kpi-delta.down {{ background: {C["danger_dim"]};  color: {C["danger"]}; }}
.kpi-delta.flat {{ background: {C["info_dim"]};    color: {C["info"]}; }}
.kpi-icon {{
    position: absolute;
    top: 16px; right: 16px;
    font-size: 1.4rem;
    opacity: 0.15;
    pointer-events: none;
}}

/* ── Insight Card ── */
.insight-box {{
    background: linear-gradient(135deg, rgba(124,58,237,0.08), rgba(0,212,255,0.04));
    border: 1px solid rgba(124,58,237,0.2);
    border-left: 3px solid {C["violet"]};
    border-radius: 10px;
    padding: 14px 18px;
    margin: 12px 0;
    font-size: 0.9rem;
    line-height: 1.65;
    color: {C["text"]};
}}
.insight-box strong {{ color: {C["cyan"]}; font-weight: 600; }}

/* ── Alert / Badge ── */
.filter-pill {{
    display: inline-flex; align-items: center; gap: 6px;
    background: {C["cyan_dim"]};
    border: 1px solid {C["cyan_mid"]};
    border-radius: 20px;
    padding: 6px 14px;
    color: {C["cyan"]};
    font-size: 0.82rem;
    font-weight: 600;
    margin-bottom: 1rem;
}}
.warning-pill {{
    display: inline-flex; align-items: center; gap: 6px;
    background: {C["warning_dim"]};
    border: 1px solid rgba(245,158,11,0.3);
    border-radius: 20px;
    padding: 6px 14px;
    color: {C["warning"]};
    font-size: 0.82rem;
    font-weight: 600;
    margin-bottom: 1rem;
}}

/* ── Tabs ── */
.stTabs [data-baseweb="tab-list"] {{
    gap: 4px;
    background: transparent;
    border-bottom: 1px solid {C["border"]};
    padding-bottom: 0;
}}
.stTabs [data-baseweb="tab"] {{
    background: transparent;
    color: {C["text_muted"]};
    border-radius: 8px 8px 0 0;
    padding: 10px 20px;
    font-weight: 600;
    font-size: 0.88rem;
    border-bottom: 2px solid transparent;
    margin-bottom: -1px;
    transition: all 0.15s;
}}
.stTabs [data-baseweb="tab"]:hover {{
    color: {C["text"]};
    background: rgba(255,255,255,0.03);
}}
.stTabs [aria-selected="true"] {{
    color: {C["cyan"]} !important;
    background: {C["cyan_dim"]} !important;
    border-bottom: 2px solid {C["cyan"]};
}}
.stTabs [data-baseweb="tab-panel"] {{
    padding-top: 1.25rem;
}}

/* ── Charts container ── */
div[data-testid="stPlotlyChart"] {{
    background: {C["card"]};
    border: 1px solid {C["border"]};
    border-radius: 14px;
    padding: 4px;
    transition: border-color 0.2s;
}}
div[data-testid="stPlotlyChart"]:hover {{
    border-color: {C["border_light"]};
}}

/* ── DataFrames ── */
div[data-testid="stDataFrame"] {{
    background: {C["card"]};
    border: 1px solid {C["border"]};
    border-radius: 12px;
    overflow: hidden;
}}

/* ── Inputs & Selects ── */
.stSelectbox > div > div,
.stMultiSelect > div > div,
.stSlider,
.stDateInput > div {{
    background: {C["card"]} !important;
    border-color: {C["border"]} !important;
    color: {C["text"]} !important;
    border-radius: 10px !important;
}}
.stSelectbox > div > div:focus-within,
.stMultiSelect > div > div:focus-within {{
    border-color: {C["cyan"]} !important;
    box-shadow: 0 0 0 2px {C["cyan_dim"]} !important;
}}
.stSlider [data-baseweb="slider"] [data-testid="stThumbValue"] {{
    background: {C["cyan"]} !important;
    color: {C["bg"]} !important;
    font-weight: 700;
}}

/* ── Divider ── */
.divider {{
    height: 1px;
    background: {C["border"]};
    margin: 1.5rem 0;
    border: none;
}}

/* ── Expander ── */
.streamlit-expanderHeader {{
    background: {C["card"]} !important;
    border: 1px solid {C["border"]} !important;
    border-radius: 10px !important;
    color: {C["text"]} !important;
    font-weight: 600;
}}
.streamlit-expanderContent {{
    background: {C["card"]} !important;
    border: 1px solid {C["border"]} !important;
    border-top: none !important;
    border-radius: 0 0 10px 10px !important;
}}

/* ── Metric override ── */
[data-testid="metric-container"] {{
    background: {C["card"]};
    border: 1px solid {C["border"]};
    border-radius: 12px;
    padding: 14px 18px;
}}

/* ── Scrollbar ── */
::-webkit-scrollbar {{ width: 6px; height: 6px; }}
::-webkit-scrollbar-track {{ background: {C["surface"]}; }}
::-webkit-scrollbar-thumb {{ background: {C["border_light"]}; border-radius: 3px; }}
::-webkit-scrollbar-thumb:hover {{ background: {C["text_muted"]}; }}

/* ── Sidebar logo zone ── */
.sidebar-logo {{
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 4px 8px 20px;
    border-bottom: 1px solid {C["border"]};
    margin-bottom: 20px;
}}
.sidebar-logo-icon {{
    width: 36px; height: 36px;
    background: linear-gradient(135deg, {C["cyan"]}, {C["violet"]});
    border-radius: 10px;
    display: flex; align-items: center; justify-content: center;
    font-size: 1rem;
}}
.sidebar-logo-text {{
    font-size: 1rem; font-weight: 700;
    background: linear-gradient(90deg, {C["cyan"]}, {C["violet"]});
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    line-height: 1.1;
}}
.sidebar-logo-sub {{
    font-size: 0.7rem; color: {C["text_muted"]}; font-weight: 400;
    -webkit-text-fill-color: {C["text_muted"]};
}}

/* ── Page hero ── */
.page-hero {{
    padding: 0 0 1.5rem;
    border-bottom: 1px solid {C["border"]};
    margin-bottom: 1.75rem;
}}
.hero-eyebrow {{
    display: flex; gap: 8px; flex-wrap: wrap;
    margin-bottom: 10px;
}}
.hero-badge {{
    font-size: 0.7rem; font-weight: 700;
    text-transform: uppercase; letter-spacing: 1.5px;
    padding: 4px 10px; border-radius: 20px;
}}
.hero-badge.cyan {{
    background: {C["cyan_dim"]}; color: {C["cyan"]};
    border: 1px solid rgba(0,212,255,0.2);
}}
.hero-badge.violet {{
    background: {C["violet_dim"]}; color: #A78BFA;
    border: 1px solid rgba(124,58,237,0.2);
}}
.hero-badge.success {{
    background: {C["success_dim"]}; color: {C["success"]};
    border: 1px solid rgba(16,185,129,0.2);
}}
.hero-title {{
    font-size: 2rem; font-weight: 800;
    color: {C["text"]}; letter-spacing: -0.5px; line-height: 1.1;
    margin-bottom: 6px;
}}
.hero-title span {{
    background: linear-gradient(90deg, {C["cyan"]}, {C["violet"]});
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
}}
.hero-subtitle {{
    font-size: 0.95rem; color: {C["text_muted"]}; font-weight: 400;
    max-width: 640px; line-height: 1.5;
}}

/* ── Data table enhanced ── */
.data-table {{
    width: 100%;
    border-collapse: collapse;
    font-size: 0.85rem;
}}
.data-table th {{
    background: {C["surface"]};
    color: {C["text_muted"]};
    font-size: 0.7rem;
    text-transform: uppercase;
    letter-spacing: 1px;
    font-weight: 700;
    padding: 10px 14px;
    border-bottom: 1px solid {C["border"]};
    text-align: left;
}}
.data-table td {{
    padding: 10px 14px;
    border-bottom: 1px solid {C["border"]};
    color: {C["text"]};
    vertical-align: middle;
}}
.data-table tr:last-child td {{ border-bottom: none; }}
.data-table tr:hover td {{ background: rgba(255,255,255,0.02); }}

/* ── Comparison tool ── */
.compare-vs {{
    display: flex; align-items: center; justify-content: center;
    padding-top: 44px;
}}
.compare-badge {{
    background: {C["border"]};
    color: {C["text_muted"]};
    font-size: 0.7rem; font-weight: 700;
    letter-spacing: 2px;
    padding: 8px 12px;
    border-radius: 8px;
    text-transform: uppercase;
}}

/* ── Radio button label override ── */
.stRadio [data-baseweb="radio"] > div:first-child > div {{
    border-color: {C["border_light"]} !important;
}}
.stRadio [data-baseweb="radio"]:has(input:checked) > div:first-child > div {{
    border-color: {C["cyan"]} !important;
    background: {C["cyan"]} !important;
}}

</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────
# UI COMPONENTS
# ─────────────────────────────────────────────────────────────
def kpi(label: str, value: str, icon: str = "📊",
        delta: str | None = None, delta_dir: str = "flat",
        accent: str = "cyan") -> None:
    """Render a single KPI card."""
    bar_colors = {
        "cyan":    f"background: linear-gradient(90deg, {C['cyan']}, {C['violet']});",
        "violet":  f"background: linear-gradient(90deg, {C['violet']}, #F472B6);",
        "success": f"background: linear-gradient(90deg, {C['success']}, {C['cyan']});",
        "warning": f"background: linear-gradient(90deg, {C['warning']}, #F472B6);",
        "danger":  f"background: linear-gradient(90deg, {C['danger']}, {C['warning']});",
    }
    bar = bar_colors.get(accent, bar_colors["cyan"])
    delta_html = ""
    if delta:
        arrows = {"up": "↑", "down": "↓", "flat": "→"}
        delta_html = (f'<div class="kpi-delta {delta_dir}">'
                      f'{arrows.get(delta_dir, "→")} {delta}</div>')
    st.markdown(f"""
<div class="kpi-card">
    <div class="accent-bar" style="{bar}"></div>
    <div class="kpi-icon">{icon}</div>
    <div class="kpi-label">{label}</div>
    <div class="kpi-value">{value}</div>
    {delta_html}
</div>""", unsafe_allow_html=True)


def section(title: str, desc: str = "") -> None:
    st.markdown(f'<div class="section-title">{title}</div>', unsafe_allow_html=True)
    if desc:
        st.markdown(f'<div class="section-desc">{desc}</div>', unsafe_allow_html=True)
    st.markdown('<hr class="section-line">', unsafe_allow_html=True)


def insight(text: str) -> None:
    st.markdown(f'<div class="insight-box">💡 {text}</div>', unsafe_allow_html=True)


def divider() -> None:
    st.markdown('<hr class="divider">', unsafe_allow_html=True)


def empty_state(msg: str = "No data for the current selection.") -> None:
    st.markdown(f"""
<div style="text-align:center; padding:3rem 1rem; color:{C['text_muted']}; font-size:0.9rem;">
    <div style="font-size:2rem; margin-bottom:0.5rem; opacity:0.4;">◌</div>
    {msg}
</div>""", unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────
# DATA LOADING
# ─────────────────────────────────────────────────────────────
@st.cache_data(show_spinner="Loading datasets…")
def load_raw() -> dict[str, pd.DataFrame]:
    def p(name: str, **kwargs) -> pd.DataFrame:
        return pd.read_csv(os.path.join(DATA_DIR, name), **kwargs)

    orders = p("olist_orders_dataset.csv")
    items  = p("olist_order_items_dataset.csv")
    products = p(
        "olist_products_dataset.csv",
        usecols=["product_id", "product_category_name",
                 "product_weight_g", "product_length_cm",
                 "product_height_cm", "product_width_cm"],
    )
    translations = p("product_category_name_translation.csv")
    customers = p("olist_customers_dataset.csv")
    payments  = p("olist_order_payments_dataset.csv")
    reviews   = p(
        "olist_order_reviews_dataset.csv",
        usecols=["review_id", "order_id", "review_score",
                 "review_creation_date", "review_answer_timestamp"],
    )
    sellers = p("olist_sellers_dataset.csv")

    # Parse timestamps
    ts_cols = ["order_purchase_timestamp", "order_delivered_customer_date",
               "order_estimated_delivery_date", "order_approved_at"]
    for col in ts_cols:
        if col in orders.columns:
            orders[col] = pd.to_datetime(orders[col], errors="coerce")

    products = products.merge(translations, on="product_category_name", how="left")
    items["total_value"] = items["price"] + items["freight_value"]

    return dict(orders=orders, items=items, products=products,
                customers=customers, payments=payments,
                reviews=reviews, sellers=sellers)


@st.cache_data(show_spinner="Building analytics layer…")
def build_master() -> tuple[pd.DataFrame, dict]:
    raw = load_raw()
    orders, items, products = raw["orders"], raw["items"], raw["products"]
    customers, reviews = raw["customers"], raw["reviews"]

    first_review = (reviews.drop_duplicates("order_id")
                    [["order_id", "review_score"]])

    items_agg = (items.groupby("order_id")
                 .agg(total_value=("total_value", "sum"),
                      total_price=("price", "sum"),
                      total_freight=("freight_value", "sum"),
                      item_count=("order_item_id", "count"))
                 .reset_index())

    items_cat = items.merge(
        products[["product_id", "product_category_name_english"]],
        on="product_id", how="left")
    cat_per_order = (items_cat
                     .sort_values(["order_id", "order_item_id"])
                     .drop_duplicates("order_id", keep="first")
                     [["order_id", "product_category_name_english"]])

    df = (orders
          .merge(customers, on="customer_id", how="left")
          .merge(items_agg, on="order_id", how="left")
          .merge(first_review, on="order_id", how="left")
          .merge(cat_per_order, on="order_id", how="left"))

    df["month_year"]    = df["order_purchase_timestamp"].dt.to_period("M").astype(str)
    df["week"]          = df["order_purchase_timestamp"].dt.isocalendar().week.astype(int)
    df["hour"]          = df["order_purchase_timestamp"].dt.hour
    df["day_of_week"]   = df["order_purchase_timestamp"].dt.day_name()
    df["delivery_days"] = (df["order_delivered_customer_date"]
                           - df["order_purchase_timestamp"]).dt.days
    df["is_late"]       = (df["order_delivered_customer_date"]
                           > df["order_estimated_delivery_date"])
    df["freight_ratio"] = df["total_freight"] / df["total_price"].replace(0, np.nan)

    df = (df.dropna(subset=["order_id", "customer_unique_id"])
            .query("total_value >= 0 or total_value.isnull()"))

    return df, raw


@st.cache_data
def compute_rfm(df: pd.DataFrame) -> pd.DataFrame:
    snap = df["order_purchase_timestamp"].max() + pd.Timedelta(days=1)
    rfm = (df.dropna(subset=["total_value"])
           .groupby("customer_unique_id")
           .agg(Recency=("order_purchase_timestamp",
                         lambda x: (snap - x.max()).days),
                Frequency=("order_id", "nunique"),
                Monetary=("total_value", "sum")))

    def safe_qcut(s, n, labels):
        try:
            return pd.qcut(s, n, labels=labels, duplicates="drop").astype(int)
        except Exception:
            return pd.Series(n // 2, index=s.index)

    rfm["R"] = safe_qcut(rfm["Recency"],  5, [5, 4, 3, 2, 1])
    rfm["F"] = pd.cut(rfm["Frequency"],
                      bins=[0, 1, 2, 5, 9999],
                      labels=[1, 2, 3, 4],
                      include_lowest=True).astype(int)
    rfm["M"] = safe_qcut(rfm["Monetary"], 5, [1, 2, 3, 4, 5])

    rfm["Score"] = rfm["R"] + rfm["F"] + rfm["M"]
    rfm["Segment"] = rfm["Score"].map(
        lambda s: "Champions"   if s >= 11
        else "Loyal"            if s >= 9
        else "Potential"        if s >= 6
        else "At Risk"          if s >= 4
        else "Lost")
    return rfm.reset_index()


@st.cache_data
def seller_metrics(items: pd.DataFrame,
                   reviews: pd.DataFrame) -> pd.DataFrame:
    first_rev = (reviews.drop_duplicates("order_id")
                 [["order_id", "review_score"]])
    perf = (items.groupby("seller_id")
            .agg(revenue=("total_value", "sum"),
                 orders=("order_id", "nunique"),
                 avg_price=("price", "mean"),
                 items_sold=("order_item_id", "count"))
            .reset_index())
    avg_rev = (items[["order_id", "seller_id"]]
               .merge(first_rev, on="order_id", how="left")
               .groupby("seller_id")["review_score"].mean()
               .reset_index()
               .rename(columns={"review_score": "avg_rating"}))
    return perf.merge(avg_rev, on="seller_id", how="left")


@st.cache_data
def apply_filters(df: pd.DataFrame,
                  date_range: tuple,
                  states: list,
                  categories: list,
                  statuses: list) -> pd.DataFrame:
    out = df.copy()
    if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
        s, e = date_range
        mask = ((out["order_purchase_timestamp"].dt.date >= s) &
                (out["order_purchase_timestamp"].dt.date <= e))
        out = out[mask]
    if states:
        out = out[out["customer_state"].isin(states)]
    if categories:
        out = out[out["product_category_name_english"].isin(categories)]
    if statuses:
        out = out[out["order_status"].isin(statuses)]
    return out


# ─────────────────────────────────────────────────────────────
# HELPER — simple linear forecast
# ─────────────────────────────────────────────────────────────
def _forecast(monthly: pd.DataFrame, n: int = 3) -> pd.DataFrame:
    """Append n months of naive linear forecast."""
    from scipy.stats import linregress
    x = np.arange(len(monthly))
    slope, intercept, *_ = linregress(x, monthly["revenue"])
    future_x = np.arange(len(monthly), len(monthly) + n)
    future_vals = slope * future_x + intercept

    # extend month_year
    last_period = pd.Period(monthly["month_year"].iloc[-1], "M")
    future_months = [(last_period + i).strftime("%Y-%m") for i in range(1, n + 1)]

    fcast = pd.DataFrame({
        "month_year": future_months,
        "revenue": future_vals,
        "forecast": True,
    })
    monthly["forecast"] = False
    return pd.concat([monthly, fcast], ignore_index=True)


# ─────────────────────────────────────────────────────────────
# SECTION 1 — OVERVIEW
# ─────────────────────────────────────────────────────────────
def page_overview(df: pd.DataFrame, raw: dict) -> None:
    section("Overview", "Platform-wide KPIs and performance at a glance")

    total_rev   = df["total_value"].sum()
    n_orders    = df["order_id"].nunique()
    aov         = total_rev / n_orders if n_orders else 0
    late_pct    = df["is_late"].mean() * 100 if len(df) else 0
    n_customers = df["customer_unique_id"].nunique()
    avg_review  = df["review_score"].dropna().mean()

    c1, c2, c3, c4, c5, c6 = st.columns(6)
    with c1: kpi("Revenue",        f"R${total_rev/1e6:.2f}M",  "💰", accent="cyan")
    with c2: kpi("Orders",         f"{n_orders:,}",             "📦", accent="violet")
    with c3: kpi("Avg Order Value",f"R${aov:.0f}",              "🛒", accent="success")
    with c4: kpi("Customers",      f"{n_customers:,}",          "👥", accent="warning")
    with c5: kpi("Late Rate",      f"{late_pct:.1f}%",          "⏰",
                 delta=f"{late_pct:.1f}%",
                 delta_dir="down" if late_pct > 10 else "up",
                 accent="danger")
    with c6: kpi("Avg Review",     f"{avg_review:.2f}⭐",       "⭐", accent="success")

    st.markdown("<div style='margin-top:1.5rem;'></div>", unsafe_allow_html=True)

    # ── Row 1: Revenue area + Order status donut ──────────────
    col1, col2 = st.columns([2.3, 1])
    with col1:
        monthly = (df.dropna(subset=["order_purchase_timestamp"])
                   .groupby("month_year")["total_value"].sum()
                   .reset_index(name="revenue"))
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=monthly["month_year"], y=monthly["revenue"],
            mode="lines", name="Revenue",
            line=dict(color=C["cyan"], width=2.5),
            fill="tozeroy",
            fillgradient=dict(colorscale=[
                [0, "rgba(0,212,255,0.0)"],
                [1, "rgba(0,212,255,0.18)"],
            ]),
            hovertemplate="<b>%{x}</b><br>R$ %{y:,.0f}<extra></extra>",
        ))
        fig.update_layout(
            title="Monthly Revenue",
            height=310,
            xaxis_title="", yaxis_title="BRL",
            hovermode="x unified",
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        status = df["order_status"].value_counts().reset_index()
        status.columns = ["status", "count"]
        fig = px.pie(
            status, values="count", names="status", hole=0.6,
            title="Order Status",
            color_discrete_sequence=PALETTE,
        )
        fig.update_traces(textposition="inside", textinfo="percent",
                          insidetextfont=dict(size=10))
        fig.update_layout(
            height=310,
            showlegend=True,
            legend=dict(orientation="v", y=0.5, x=1.0),
            margin=dict(l=10, r=10, t=52, b=10),
        )
        st.plotly_chart(fig, use_container_width=True)

    # ── Row 2: Heatmap (orders by day & hour) + Category treemap ──
    col3, col4 = st.columns(2)
    with col3:
        dow_order = ["Monday", "Tuesday", "Wednesday",
                     "Thursday", "Friday", "Saturday", "Sunday"]
        heat = (df.dropna(subset=["day_of_week", "hour"])
                .groupby(["day_of_week", "hour"])
                .size().reset_index(name="orders"))
        heat["day_of_week"] = pd.Categorical(
            heat["day_of_week"], categories=dow_order, ordered=True)
        pivot = (heat.pivot(index="day_of_week", columns="hour", values="orders")
                 .fillna(0))
        fig = px.imshow(
            pivot, aspect="auto",
            color_continuous_scale=[[0, C["card"]], [0.3, "#1E3A4A"],
                                     [0.7, C["cyan"]], [1, "#00FAFF"]],
            title="Order Activity — Day × Hour",
            labels=dict(x="Hour of Day", y="", color="Orders"),
        )
        fig.update_layout(height=310, coloraxis_showscale=False,
                          xaxis_title="Hour of Day")
        st.plotly_chart(fig, use_container_width=True)

    with col4:
        cat_rev = (df.dropna(subset=["product_category_name_english"])
                   .groupby("product_category_name_english")["total_value"]
                   .sum().reset_index(name="revenue")
                   .sort_values("revenue", ascending=False).head(20))
        cat_rev["label"] = cat_rev["product_category_name_english"].str.replace("_", " ").str.title()
        fig = px.treemap(
            cat_rev, path=["label"], values="revenue",
            title="Revenue by Category (Top 20)",
            color="revenue",
            color_continuous_scale=[[0, C["violet_dim"]], [1, C["cyan"]]],
        )
        fig.update_traces(
            textfont=dict(size=11),
            marker=dict(line=dict(color=C["bg"], width=2)),
        )
        fig.update_layout(height=310, coloraxis_showscale=False,
                          margin=dict(l=10, r=10, t=52, b=10))
        st.plotly_chart(fig, use_container_width=True)

    # ── Row 3: Funnel ─────────────────────────────────────────
    divider()
    st.markdown("##### Order Conversion Funnel")
    total = len(df)
    approved = (df["order_approved_at"].notna().sum()
                if "order_approved_at" in df.columns else total)
    delivered = df[df["order_status"] == "delivered"].shape[0]
    reviewed  = df["review_score"].notna().sum()

    funnel_df = pd.DataFrame(dict(
        stage=["Orders Placed", "Approved", "Delivered", "Reviewed"],
        count=[total, approved, delivered, reviewed],
    ))
    fig = go.Figure(go.Funnel(
        y=funnel_df["stage"], x=funnel_df["count"],
        textinfo="value+percent initial",
        marker=dict(color=[C["cyan"], "#4DB6C8",
                           C["violet"], "#A78BFA"]),
        connector=dict(line=dict(color=C["border"], width=1)),
    ))
    fig.update_layout(height=280, margin=dict(l=10, r=10, t=10, b=10))
    st.plotly_chart(fig, use_container_width=True)


# ─────────────────────────────────────────────────────────────
# SECTION 2 — CUSTOMERS
# ─────────────────────────────────────────────────────────────
def page_customers(df: pd.DataFrame, raw: dict) -> None:
    section("Customer Analytics",
            "RFM segmentation, cohort behaviour and retention signals")

    rfm = compute_rfm(df)
    one_time = (rfm["Frequency"] == 1).mean() * 100
    repeat   = 100 - one_time
    champ    = (rfm["Segment"] == "Champions").sum()
    at_risk  = (rfm["Segment"] == "At Risk").sum() + (rfm["Segment"] == "Lost").sum()

    c1, c2, c3, c4, c5 = st.columns(5)
    with c1: kpi("Total Customers", f"{len(rfm):,}", "👥")
    with c2: kpi("Champions",       f"{champ:,}",    "🏆", accent="success")
    with c3: kpi("Potential",
                 f"{(rfm['Segment']=='Potential').sum():,}", "🟡", accent="warning")
    with c4: kpi("At Risk / Lost",  f"{at_risk:,}",  "🔴", accent="danger")
    with c5: kpi("Repeat Rate",     f"{repeat:.1f}%","🔄", accent="cyan")

    st.markdown("<div style='margin-top:1.5rem;'></div>", unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs(["📊 Segments", "🎯 RFM Space", "📅 Cohort Retention"])

    with tab1:
        col1, col2 = st.columns(2)
        with col1:
            seg = (rfm.groupby("Segment")
                   .agg(Count=("customer_unique_id", "count"),
                        Avg_Revenue=("Monetary", "mean"))
                   .reset_index()
                   .sort_values("Count", ascending=False))
            seg["Pct"] = seg["Count"] / seg["Count"].sum() * 100
            seg["color"] = [C["cyan"], C["violet"], "#10B981", "#F59E0B", "#EF4444"][:len(seg)]

            fig = go.Figure(go.Bar(
                x=seg["Segment"], y=seg["Count"],
                marker_color=seg["color"],
                text=seg["Pct"].apply(lambda v: f"{v:.1f}%"),
                textposition="outside",
                hovertemplate=(
                    "<b>%{x}</b><br>Customers: %{y:,}"
                    "<extra></extra>"),
            ))
            fig.update_layout(title="Customers by RFM Segment",
                              height=360, xaxis_title="",
                              yaxis_title="Customers", showlegend=False)
            st.plotly_chart(fig, use_container_width=True)

        with col2:
            fig = px.pie(
                seg, values="Count", names="Segment", hole=0.58,
                title="Segment Share",
                color_discrete_sequence=PALETTE,
            )
            fig.update_traces(textposition="inside", textinfo="percent+label",
                              insidetextfont=dict(size=10))
            fig.update_layout(height=360, showlegend=False)
            st.plotly_chart(fig, use_container_width=True)

        col3, col4 = st.columns(2)
        with col3:
            freq = (rfm["Frequency"].value_counts()
                    .sort_index().head(8).reset_index())
            freq.columns = ["Orders", "Customers"]
            fig = px.bar(freq, x="Orders", y="Customers",
                         title="Purchase Frequency Distribution",
                         color="Customers",
                         color_continuous_scale=[[0, C["violet"]], [1, C["cyan"]]])
            fig.update_layout(height=300, coloraxis_showscale=False)
            st.plotly_chart(fig, use_container_width=True)

        with col4:
            seg_rev = (rfm.groupby("Segment")["Monetary"]
                       .agg(["mean", "median", "sum"])
                       .reset_index()
                       .rename(columns={"mean": "Avg", "median": "Median", "sum": "Total"}))
            fig = go.Figure()
            for col_name, color in [("Avg", C["cyan"]), ("Median", C["violet"])]:
                fig.add_trace(go.Bar(name=col_name,
                                     x=seg_rev["Segment"],
                                     y=seg_rev[col_name],
                                     marker_color=color))
            fig.update_layout(barmode="group",
                              title="Revenue per Segment (Avg vs Median)",
                              height=300, xaxis_title="", yaxis_title="BRL")
            st.plotly_chart(fig, use_container_width=True)

        insight(f"<strong>{one_time:.0f}%</strong> of customers ordered only once. "
                f"The <strong>At Risk / Lost</strong> pool of {at_risk:,} customers "
                "represents recoverable revenue through targeted win-back campaigns.")

    with tab2:
        sample = rfm.sample(min(4000, len(rfm)), random_state=42)
        seg_colors = {
            "Champions": C["cyan"], "Loyal": C["violet"],
            "Potential": C["warning"], "At Risk": C["danger"], "Lost": "#64748B",
        }
        fig = px.scatter_3d(
            sample, x="Recency", y="Frequency", z="Monetary",
            color="Segment", opacity=0.65,
            title="3D RFM Scatter (sample of 4 000)",
            color_discrete_map=seg_colors,
        )
        fig.update_traces(marker=dict(size=3))
        fig.update_layout(height=540,
                          scene=dict(
                              xaxis=dict(backgroundcolor=C["card"],
                                         gridcolor=C["border"]),
                              yaxis=dict(backgroundcolor=C["card"],
                                         gridcolor=C["border"]),
                              zaxis=dict(backgroundcolor=C["card"],
                                         gridcolor=C["border"]),
                          ))
        st.plotly_chart(fig, use_container_width=True)

    with tab3:
        # Monthly cohort: first purchase month → retention count
        cohort_df = df.dropna(subset=["order_purchase_timestamp",
                                      "customer_unique_id"]).copy()
        cohort_df["cohort"] = (cohort_df.groupby("customer_unique_id")
                               ["order_purchase_timestamp"]
                               .transform("min")
                               .dt.to_period("Q").astype(str))
        cohort_df["period"] = (cohort_df["order_purchase_timestamp"]
                               .dt.to_period("Q").astype(str))

        cohort_counts = (cohort_df.groupby(["cohort", "period"])
                         ["customer_unique_id"].nunique()
                         .reset_index(name="customers"))
        cohort_size   = (cohort_counts[cohort_counts["cohort"] == cohort_counts["period"]]
                         .rename(columns={"customers": "cohort_size"})
                         [["cohort", "cohort_size"]])
        cohort_counts = cohort_counts.merge(cohort_size, on="cohort")
        cohort_counts["retention"] = (cohort_counts["customers"]
                                      / cohort_counts["cohort_size"] * 100)

        pivot = (cohort_counts.pivot(index="cohort", columns="period",
                                     values="retention")
                 .sort_index())

        # Keep only periods >= cohort
        for col_p in pivot.columns:
            for idx in pivot.index:
                if col_p < idx:
                    pivot.loc[idx, col_p] = np.nan

        fig = px.imshow(
            pivot, aspect="auto",
            color_continuous_scale=[[0, C["card"]],
                                     [0.2, C["violet_dim"]],
                                     [0.6, C["violet"]],
                                     [1.0, C["cyan"]]],
            title="Quarterly Cohort Retention (%)",
            labels=dict(x="Quarter", y="Cohort", color="Retention %"),
            zmin=0, zmax=100,
        )
        fig.update_layout(height=480)
        st.plotly_chart(fig, use_container_width=True)

        insight("Darker cells indicate higher cohort retention in later quarters. "
                "Most cohorts show a steep drop after Q0 — the marketplace primarily "
                "serves one-time buyers, typical of Brazil's e-commerce landscape.")


# ─────────────────────────────────────────────────────────────
# SECTION 3 — LOGISTICS
# ─────────────────────────────────────────────────────────────
def page_logistics(df: pd.DataFrame, raw: dict) -> None:
    section("Logistics & Delivery",
            "End-to-end delivery performance, late orders and state-level diagnostics")

    deliv = df.dropna(subset=["delivery_days"]).copy()
    if deliv.empty:
        empty_state()
        return

    avg_d   = deliv["delivery_days"].mean()
    med_d   = deliv["delivery_days"].median()
    late    = deliv["is_late"].mean() * 100
    fastest = deliv.groupby("customer_state")["delivery_days"].mean().idxmin()
    slowest = deliv.groupby("customer_state")["delivery_days"].mean().idxmax()

    c1, c2, c3, c4, c5 = st.columns(5)
    with c1: kpi("Avg Delivery",    f"{avg_d:.1f} days",  "📅")
    with c2: kpi("Median Delivery", f"{med_d:.0f} days",  "📆")
    with c3: kpi("Late Rate",       f"{late:.1f}%",       "⏰",
                 delta=f"{late:.1f}%",
                 delta_dir="down" if late > 8 else "up",
                 accent="danger" if late > 8 else "success")
    with c4: kpi("Fastest State",   fastest, "🚀", accent="success")
    with c5: kpi("Slowest State",   slowest, "🐢", accent="danger")

    st.markdown("<div style='margin-top:1.5rem;'></div>", unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs(["📍 By State", "📊 Distributions", "⭐ vs Satisfaction"])

    with tab1:
        state_stats = (deliv.groupby("customer_state")
                       .agg(avg_days=("delivery_days", "mean"),
                            late_pct=("is_late", lambda x: x.mean() * 100),
                            orders=("order_id", "nunique"))
                       .reset_index())

        col1, col2 = st.columns(2)
        with col1:
            ss = state_stats.sort_values("avg_days", ascending=False)
            fig = go.Figure(go.Bar(
                x=ss["customer_state"], y=ss["avg_days"],
                marker=dict(
                    color=ss["avg_days"],
                    colorscale=[[0, C["success"]], [0.5, C["warning"]], [1, C["danger"]]],
                    showscale=False,
                ),
                hovertemplate="<b>%{x}</b><br>%{y:.1f} days<extra></extra>",
            ))
            fig.update_layout(title="Avg Delivery Days by State",
                              height=360, xaxis_title="", yaxis_title="Days")
            st.plotly_chart(fig, use_container_width=True)

        with col2:
            ss2 = state_stats.sort_values("late_pct", ascending=False)
            fig = go.Figure(go.Bar(
                x=ss2["customer_state"], y=ss2["late_pct"],
                marker=dict(
                    color=ss2["late_pct"],
                    colorscale=[[0, C["success_dim"]], [1, C["danger"]]],
                    showscale=False,
                ),
                hovertemplate="<b>%{x}</b><br>%{y:.1f}% late<extra></extra>",
            ))
            fig.update_layout(title="Late Delivery Rate by State (%)",
                              height=360, xaxis_title="", yaxis_title="Late %")
            st.plotly_chart(fig, use_container_width=True)

        # Scatter: orders vs late rate
        fig = px.scatter(
            state_stats, x="orders", y="late_pct",
            size="avg_days", text="customer_state",
            color="avg_days",
            title="State Volume vs Late Rate  (bubble = avg delivery days)",
            color_continuous_scale=[[0, C["success"]], [0.5, C["warning"]], [1, C["danger"]]],
            size_max=35,
        )
        fig.update_traces(textposition="top center",
                          textfont=dict(size=9, color=C["text_muted"]))
        fig.update_layout(height=420, coloraxis_showscale=False,
                          xaxis_title="Number of Orders",
                          yaxis_title="Late Rate (%)")
        st.plotly_chart(fig, use_container_width=True)

    with tab2:
        col1, col2 = st.columns(2)
        with col1:
            clipped = deliv[deliv["delivery_days"].between(0, 60)]
            fig = px.histogram(
                clipped, x="delivery_days", nbins=60,
                title="Delivery Time Distribution (0–60 days)",
                color_discrete_sequence=[C["cyan"]],
            )
            fig.add_vline(x=avg_d, line_dash="dash",
                          line_color=C["warning"],
                          annotation_text=f"Avg {avg_d:.1f}d",
                          annotation_position="top right",
                          annotation_font_color=C["warning"])
            fig.add_vline(x=med_d, line_dash="dot",
                          line_color=C["violet"],
                          annotation_text=f"Median {med_d:.0f}d",
                          annotation_position="top left",
                          annotation_font_color=C["violet"])
            fig.update_layout(height=340, bargap=0.04,
                              xaxis_title="Days", yaxis_title="Orders")
            st.plotly_chart(fig, use_container_width=True)

        with col2:
            top_states = state_stats.nlargest(8, "orders")["customer_state"]
            box_data = deliv[deliv["customer_state"].isin(top_states)]
            fig = px.box(
                box_data, x="customer_state", y="delivery_days",
                title="Delivery Distribution — Top 8 States",
                points=False,
                color="customer_state",
                color_discrete_sequence=PALETTE,
            )
            fig.update_layout(height=340, showlegend=False,
                              xaxis_title="", yaxis_title="Days",
                              yaxis_range=[0, 40])
            st.plotly_chart(fig, use_container_width=True)

    with tab3:
        rev_df = deliv.dropna(subset=["review_score"]).copy()
        rev_df["review_score"] = rev_df["review_score"].astype(int)

        col1, col2 = st.columns(2)
        with col1:
            fig = px.box(
                rev_df[rev_df["delivery_days"].between(0, 35)],
                x="review_score", y="delivery_days", points=False,
                title="Delivery Days vs Review Score",
                color="review_score",
                color_discrete_sequence=PALETTE,
            )
            fig.update_layout(height=360, showlegend=False,
                              xaxis_title="Review Score",
                              yaxis_title="Delivery Days")
            st.plotly_chart(fig, use_container_width=True)

        with col2:
            avg_by_score = (rev_df.groupby("review_score")
                            ["delivery_days"].mean().reset_index())
            fig = go.Figure(go.Bar(
                x=avg_by_score["review_score"],
                y=avg_by_score["delivery_days"],
                marker=dict(
                    color=avg_by_score["delivery_days"],
                    colorscale=[[0, C["success"]], [1, C["danger"]]],
                    showscale=False,
                ),
                text=avg_by_score["delivery_days"].apply(lambda v: f"{v:.1f}d"),
                textposition="outside",
            ))
            fig.update_layout(title="Avg Delivery Days per Review Score",
                              height=360, xaxis_title="Review Score",
                              yaxis_title="Avg Days")
            st.plotly_chart(fig, use_container_width=True)

        corr = rev_df["delivery_days"].corr(rev_df["review_score"])
        insight(f"Delivery time ↔ review score correlation: <strong>r = {corr:.2f}</strong>. "
                "Every extra day of delivery measurably reduces customer satisfaction. "
                "Prioritise logistics improvements in the slowest states for the highest "
                "impact on ratings.")


# ─────────────────────────────────────────────────────────────
# SECTION 4 — REVENUE & GROWTH
# ─────────────────────────────────────────────────────────────
def page_revenue(df: pd.DataFrame, raw: dict) -> None:
    section("Revenue & Growth",
            "Monthly trajectory, growth rates, AOV evolution and forecasting")

    monthly = (df.dropna(subset=["order_purchase_timestamp"])
               .groupby("month_year")
               .agg(revenue=("total_value", "sum"),
                    orders=("order_id", "nunique"))
               .reset_index())
    monthly["aov"]    = monthly["revenue"] / monthly["orders"]
    monthly["growth"] = monthly["revenue"].pct_change() * 100

    peak_m  = monthly.loc[monthly["revenue"].idxmax(), "month_year"]
    avg_aov = monthly["aov"].mean()
    total   = monthly["revenue"].sum()
    avg_mo  = monthly["revenue"].mean()

    c1, c2, c3, c4 = st.columns(4)
    with c1: kpi("Total Revenue",   f"R${total/1e6:.2f}M",  "💰")
    with c2: kpi("Peak Month",      peak_m,                 "🔥", accent="warning")
    with c3: kpi("Avg Monthly Rev", f"R${avg_mo/1e3:.0f}K", "📊", accent="violet")
    with c4: kpi("Avg AOV",         f"R${avg_aov:.0f}",     "🛒", accent="success")

    st.markdown("<div style='margin-top:1.5rem;'></div>", unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs(["📈 Trend", "📉 Growth Analysis", "🔮 Forecast"])

    with tab1:
        fig = make_subplots(specs=[[{"secondary_y": True}]])
        fig.add_trace(go.Scatter(
            x=monthly["month_year"], y=monthly["revenue"],
            name="Revenue", mode="lines",
            line=dict(color=C["cyan"], width=2.5),
            fill="tozeroy",
            fillgradient=dict(colorscale=[
                [0, "rgba(0,212,255,0)"], [1, "rgba(0,212,255,0.18)"]]),
            hovertemplate="R$ %{y:,.0f}<extra>Revenue</extra>",
        ), secondary_y=False)
        fig.add_trace(go.Scatter(
            x=monthly["month_year"], y=monthly["orders"],
            name="Orders", mode="lines",
            line=dict(color=C["violet"], width=2, dash="dot"),
            hovertemplate="%{y:,}<extra>Orders</extra>",
        ), secondary_y=True)
        fig.update_layout(
            title="Monthly Revenue & Order Volume",
            height=400, hovermode="x unified",
        )
        fig.update_yaxes(title_text="Revenue (BRL)", secondary_y=False)
        fig.update_yaxes(title_text="Orders",        secondary_y=True)
        st.plotly_chart(fig, use_container_width=True)

        col1, col2 = st.columns(2)
        with col1:
            fig = px.line(monthly, x="month_year", y="aov",
                          markers=True, title="Average Order Value Trend",
                          color_discrete_sequence=[C["warning"]])
            fig.update_traces(line=dict(width=2.5), marker=dict(size=6))
            fig.update_layout(height=300, xaxis_title="", yaxis_title="AOV (BRL)")
            st.plotly_chart(fig, use_container_width=True)

        with col2:
            # Cumulative revenue
            monthly["cumrev"] = monthly["revenue"].cumsum()
            fig = go.Figure(go.Scatter(
                x=monthly["month_year"], y=monthly["cumrev"],
                mode="lines", fill="tozeroy",
                line=dict(color=C["violet"], width=2.5),
                fillgradient=dict(colorscale=[
                    [0, "rgba(124,58,237,0)"], [1, "rgba(124,58,237,0.2)"]]),
                hovertemplate="R$ %{y:,.0f}<extra>Cumulative</extra>",
            ))
            fig.update_layout(title="Cumulative Revenue", height=300,
                              xaxis_title="", yaxis_title="BRL")
            st.plotly_chart(fig, use_container_width=True)

    with tab2:
        col1, col2 = st.columns(2)
        with col1:
            colors = [C["success"] if v >= 0 else C["danger"]
                      for v in monthly["growth"].fillna(0)]
            fig = go.Figure(go.Bar(
                x=monthly["month_year"], y=monthly["growth"].fillna(0),
                marker_color=colors,
                text=monthly["growth"].apply(
                    lambda v: f"{v:+.0f}%" if pd.notna(v) else ""),
                textposition="outside",
                hovertemplate="%{y:+.1f}%<extra>Growth</extra>",
            ))
            fig.update_layout(title="Month-over-Month Growth (%)",
                              height=360, xaxis_title="", yaxis_title="Growth %")
            st.plotly_chart(fig, use_container_width=True)

        with col2:
            # Rolling 3-month avg
            monthly["roll3"] = monthly["revenue"].rolling(3, min_periods=1).mean()
            fig = go.Figure()
            fig.add_trace(go.Bar(
                x=monthly["month_year"], y=monthly["revenue"],
                name="Monthly", marker_color=C["cyan_dim"],
                marker_line_color=C["cyan"], marker_line_width=1,
            ))
            fig.add_trace(go.Scatter(
                x=monthly["month_year"], y=monthly["roll3"],
                name="3M Rolling Avg", mode="lines",
                line=dict(color=C["warning"], width=2.5),
            ))
            fig.update_layout(title="Revenue vs 3-Month Rolling Average",
                              height=360, xaxis_title="", yaxis_title="BRL")
            st.plotly_chart(fig, use_container_width=True)

        # Pareto curve
        cust_rev = (df.groupby("customer_unique_id")["total_value"].sum()
                    .sort_values(ascending=False).reset_index())
        cust_rev["cum_pct"]  = (cust_rev["total_value"].cumsum()
                                / cust_rev["total_value"].sum() * 100)
        cust_rev["rank_pct"] = np.arange(1, len(cust_rev) + 1) / len(cust_rev) * 100
        pct80 = cust_rev.loc[cust_rev["cum_pct"] <= 80, "rank_pct"].max()

        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=cust_rev["rank_pct"], y=cust_rev["cum_pct"],
            name="Actual", mode="lines",
            line=dict(color=C["violet"], width=3),
            fill="tozeroy",
            fillgradient=dict(colorscale=[
                [0, "rgba(124,58,237,0)"], [1, "rgba(124,58,237,0.2)"]]),
            hovertemplate="Top %{x:.1f}% → %{y:.1f}% of revenue<extra></extra>",
        ))
        fig.add_trace(go.Scatter(
            x=[0, 100], y=[0, 100],
            line=dict(color=C["text_dim"], dash="dash"),
            name="Perfect equality"))
        fig.add_hline(y=80, line_dash="dot", line_color=C["danger"],
                      annotation_text="80%",
                      annotation_font_color=C["danger"])
        fig.add_vline(x=pct80, line_dash="dot", line_color=C["danger"],
                      annotation_text=f"Top {pct80:.1f}%",
                      annotation_position="top right",
                      annotation_font_color=C["danger"])
        fig.update_layout(title="Revenue Concentration — Pareto Curve",
                          height=400,
                          xaxis_title="% of Customers",
                          yaxis_title="% of Revenue")
        st.plotly_chart(fig, use_container_width=True)

        insight(f"Top <strong>{pct80:.1f}%</strong> of customers contribute "
                "<strong>80%</strong> of all revenue. A VIP loyalty programme "
                "targeting this cohort offers the highest ROI on retention spend.")

    with tab3:
        st.info("📌 3-month linear forecast based on historical trend.", icon="ℹ️")
        n_months = st.slider("Forecast horizon (months)", 1, 6, 3)
        fcast = _forecast(monthly[["month_year", "revenue"]].copy(), n_months)

        hist = fcast[~fcast["forecast"]]
        fore = fcast[fcast["forecast"]]

        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=hist["month_year"], y=hist["revenue"],
            name="Historical", mode="lines",
            line=dict(color=C["cyan"], width=2.5),
            fill="tozeroy",
            fillgradient=dict(colorscale=[
                [0, "rgba(0,212,255,0)"], [1, "rgba(0,212,255,0.15)"]]),
        ))
        fig.add_trace(go.Scatter(
            x=fore["month_year"], y=fore["revenue"],
            name="Forecast", mode="lines+markers",
            line=dict(color=C["warning"], width=2.5, dash="dot"),
            marker=dict(size=8, color=C["warning"],
                        line=dict(color=C["bg"], width=2)),
        ))
        fig.add_vrect(
            x0=fore["month_year"].iloc[0],
            x1=fore["month_year"].iloc[-1],
            fillcolor="rgba(245,158,11,0.05)",
            layer="below", line_width=0,
        )
        fig.update_layout(title=f"Revenue Forecast (+{n_months} months, linear)",
                          height=420, hovermode="x unified",
                          xaxis_title="", yaxis_title="Revenue (BRL)")
        st.plotly_chart(fig, use_container_width=True)

        insight("This is a naive linear extrapolation for directional guidance only. "
                "For production forecasting, integrate seasonal decomposition and "
                "external demand signals.")


# ─────────────────────────────────────────────────────────────
# SECTION 5 — SELLERS
# ─────────────────────────────────────────────────────────────
def page_sellers(df: pd.DataFrame, raw: dict) -> None:
    section("Seller Performance",
            "Revenue distribution, rating quality and seller-level deep dive")

    perf = seller_metrics(raw["items"], raw["reviews"])

    c1, c2, c3, c4 = st.columns(4)
    with c1: kpi("Active Sellers",  f"{len(perf):,}",                   "🏬")
    with c2: kpi("Top Seller Rev",  f"R${perf['revenue'].max()/1e3:.0f}K", "🥇",
                 accent="success")
    with c3: kpi("Median Rev",      f"R${perf['revenue'].median():.0f}", "📊",
                 accent="violet")
    with c4: kpi("Avg Rating",      f"{perf['avg_rating'].mean():.2f}⭐","⭐",
                 accent="warning")

    st.markdown("<div style='margin-top:1.5rem;'></div>", unsafe_allow_html=True)

    top_n = st.slider("Top N sellers to display", 10, 50, 20, step=5)
    top   = perf.nlargest(top_n, "revenue").copy()
    top["seller_label"] = top["seller_id"].str[:8] + "…"

    tab1, tab2, tab3 = st.tabs(["🏆 Top Sellers", "📊 Distribution", "🔍 Deep Dive"])

    with tab1:
        col1, col2 = st.columns(2)
        with col1:
            fig = go.Figure(go.Bar(
                x=top["revenue"], y=top["seller_label"],
                orientation="h",
                marker=dict(
                    color=top["revenue"],
                    colorscale=[[0, C["violet"]], [1, C["cyan"]]],
                    showscale=False,
                ),
                hovertemplate="<b>%{y}</b><br>R$ %{x:,.0f}<extra></extra>",
            ))
            fig.update_layout(
                title=f"Top {top_n} Sellers — Revenue",
                height=max(380, top_n * 22),
                yaxis=dict(categoryorder="total ascending"),
                xaxis_title="Revenue (BRL)", yaxis_title="",
            )
            st.plotly_chart(fig, use_container_width=True)

        with col2:
            scat = perf.dropna(subset=["avg_rating"]).copy()
            scat = scat[scat["orders"] <= scat["orders"].quantile(0.99)]
            fig = px.scatter(
                scat, x="orders", y="avg_rating",
                size="revenue", color="avg_rating",
                hover_data={"seller_id": True, "revenue": ":.0f"},
                title="Volume vs Rating  (bubble = revenue)",
                color_continuous_scale=[[0, C["danger"]],
                                        [0.5, C["warning"]],
                                        [1, C["success"]]],
                size_max=30, opacity=0.65,
            )
            fig.update_layout(
                height=max(380, top_n * 22),
                xaxis_title="Total Orders",
                yaxis_title="Avg Review Score",
            )
            st.plotly_chart(fig, use_container_width=True)

    with tab2:
        col1, col2 = st.columns(2)
        with col1:
            fig = px.histogram(
                perf, x="revenue", nbins=60,
                title="Revenue Distribution Across Sellers",
                color_discrete_sequence=[C["violet"]],
            )
            fig.update_layout(height=320, xaxis_title="Revenue (BRL)",
                              yaxis_title="Sellers")
            st.plotly_chart(fig, use_container_width=True)

        with col2:
            fig = px.histogram(
                perf.dropna(subset=["avg_rating"]),
                x="avg_rating", nbins=25,
                title="Rating Distribution Across Sellers",
                color_discrete_sequence=[C["cyan"]],
            )
            fig.update_layout(height=320, xaxis_title="Avg Rating",
                              yaxis_title="Sellers")
            st.plotly_chart(fig, use_container_width=True)

        # Pareto for sellers
        perf_sorted = perf.sort_values("revenue", ascending=False).reset_index(drop=True)
        perf_sorted["cum_pct"] = (perf_sorted["revenue"].cumsum()
                                  / perf_sorted["revenue"].sum() * 100)
        perf_sorted["rank_pct"] = (np.arange(1, len(perf_sorted) + 1)
                                   / len(perf_sorted) * 100)
        top20_pct = perf_sorted.loc[perf_sorted["cum_pct"] <= 80, "rank_pct"].max()

        fig = go.Figure(go.Scatter(
            x=perf_sorted["rank_pct"],
            y=perf_sorted["cum_pct"],
            mode="lines",
            line=dict(color=C["cyan"], width=3),
            fill="tozeroy",
            fillgradient=dict(colorscale=[
                [0, "rgba(0,212,255,0)"], [1, "rgba(0,212,255,0.15)"]]),
        ))
        fig.add_hline(y=80, line_dash="dot", line_color=C["danger"])
        fig.add_vline(x=top20_pct, line_dash="dot", line_color=C["danger"],
                      annotation_text=f"Top {top20_pct:.1f}%",
                      annotation_font_color=C["danger"],
                      annotation_position="top right")
        fig.update_layout(
            title="Seller Revenue Concentration (Pareto)",
            height=340, xaxis_title="% of Sellers",
            yaxis_title="% of Total Revenue",
        )
        st.plotly_chart(fig, use_container_width=True)

        insight(f"The top <strong>{top20_pct:.1f}%</strong> of sellers generate "
                "80% of marketplace revenue — typical of platform economies. "
                "Long-tail sellers may benefit from onboarding and visibility support.")

    with tab3:
        pool = pd.concat([
            top["seller_id"],
            perf.nlargest(50, "orders")["seller_id"],
        ]).drop_duplicates().tolist()

        seller_id = st.selectbox(
            "Select a seller to inspect",
            pool,
            format_func=lambda x: (
                f"{x[:12]}…  ·  "
                f"R${perf.loc[perf.seller_id==x,'revenue'].iloc[0]:,.0f}  ·  "
                f"{perf.loc[perf.seller_id==x,'orders'].iloc[0]:.0f} orders"
            ),
        )
        if seller_id:
            r = perf[perf["seller_id"] == seller_id].iloc[0]
            d1, d2, d3, d4 = st.columns(4)
            with d1: kpi("Revenue",    f"R${r['revenue']:,.0f}",   "💰", accent="cyan")
            with d2: kpi("Orders",     f"{int(r['orders']):,}",    "📦", accent="violet")
            with d3: kpi("Items Sold", f"{int(r['items_sold']):,}","🛒", accent="success")
            with d4:
                ar = r["avg_rating"]
                kpi("Avg Rating",
                    f"{ar:.2f}⭐" if pd.notna(ar) else "N/A",
                    "⭐", accent="warning")

            # Seller's monthly revenue
            seller_orders = (raw["items"][raw["items"]["seller_id"] == seller_id]
                             .merge(raw["orders"][["order_id",
                                                    "order_purchase_timestamp"]],
                                    on="order_id"))
            if not seller_orders.empty:
                seller_orders["month_year"] = (
                    seller_orders["order_purchase_timestamp"]
                    .dt.to_period("M").astype(str))
                mo_rev = (seller_orders.groupby("month_year")["total_value"]
                          .sum().reset_index())
                fig = px.bar(mo_rev, x="month_year", y="total_value",
                             title="Monthly Revenue",
                             color_discrete_sequence=[C["cyan"]])
                fig.update_layout(height=260, xaxis_title="",
                                  yaxis_title="Revenue (BRL)")
                st.plotly_chart(fig, use_container_width=True)


# ─────────────────────────────────────────────────────────────
# SECTION 6 — PRODUCTS
# ─────────────────────────────────────────────────────────────
def page_products(df: pd.DataFrame, raw: dict) -> None:
    section("Product Intelligence",
            "Category performance, regional demand heatmap and shipping economics")

    items, products, orders, customers = (
        raw["items"], raw["products"],
        raw["orders"], raw["customers"],
    )

    regional = (
        items[["order_id", "product_id", "price", "freight_value"]]
        .merge(products[["product_id", "product_category_name_english",
                          "product_weight_g"]],
               on="product_id", how="left")
        .merge(orders[["order_id", "customer_id"]], on="order_id", how="left")
        .merge(customers[["customer_id", "customer_state"]],
               on="customer_id", how="left")
        .dropna(subset=["product_category_name_english"])
    )

    cat_rev = (regional.groupby("product_category_name_english")
               .agg(revenue=("price", "sum"),
                    orders=("order_id", "nunique"),
                    avg_price=("price", "mean"),
                    avg_freight=("freight_value", "mean"))
               .reset_index()
               .sort_values("revenue", ascending=False))

    c1, c2, c3, c4 = st.columns(4)
    with c1: kpi("Categories",   f"{cat_rev.shape[0]}",                     "🗂️")
    with c2: kpi("Top Category",
                 cat_rev.iloc[0]["product_category_name_english"][:14] + "…", "🏆",
                 accent="success")
    with c3: kpi("Products",     f"{products['product_id'].nunique():,}",   "📦",
                 accent="violet")
    with c4: kpi("Median Weight",
                 f"{products['product_weight_g'].median():.0f}g",           "⚖️",
                 accent="warning")

    st.markdown("<div style='margin-top:1.5rem;'></div>", unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs(["📊 Category Rankings", "🗺️ Regional Demand", "📦 Shipping"])

    with tab1:
        col1, col2 = st.columns([1.2, 1])
        with col1:
            top15 = cat_rev.head(15).copy()
            top15["label"] = (top15["product_category_name_english"]
                              .str.replace("_", " ").str.title())
            fig = go.Figure(go.Bar(
                x=top15["revenue"], y=top15["label"],
                orientation="h",
                marker=dict(
                    color=top15["revenue"],
                    colorscale=[[0, C["violet"]], [1, C["cyan"]]],
                    showscale=False,
                ),
                hovertemplate="<b>%{y}</b><br>R$ %{x:,.0f}<extra></extra>",
            ))
            fig.update_layout(
                title="Top 15 Categories by Revenue",
                height=500,
                yaxis=dict(categoryorder="total ascending"),
                xaxis_title="Revenue (BRL)", yaxis_title="",
            )
            st.plotly_chart(fig, use_container_width=True)

        with col2:
            top20 = cat_rev.head(20).copy()
            top20["label"] = (top20["product_category_name_english"]
                              .str.replace("_", " ").str.title())
            fig = px.scatter(
                top20, x="avg_price", y="orders",
                size="revenue", text="label",
                title="Avg Price vs Orders Volume (Top 20)",
                color="revenue",
                color_continuous_scale=[[0, C["violet"]], [1, C["cyan"]]],
                size_max=35, opacity=0.8,
            )
            fig.update_traces(textposition="top center",
                              textfont=dict(size=8, color=C["text_muted"]))
            fig.update_layout(height=500, coloraxis_showscale=False,
                              xaxis_title="Avg Price (BRL)",
                              yaxis_title="Orders")
            st.plotly_chart(fig, use_container_width=True)

    with tab2:
        top_cats   = cat_rev.head(12)["product_category_name_english"].tolist()
        top_states = (df["customer_state"].value_counts().head(12).index.tolist())

        heat = (regional[
            regional["product_category_name_english"].isin(top_cats) &
            regional["customer_state"].isin(top_states)
        ].groupby(["product_category_name_english", "customer_state"])
         .size().reset_index(name="orders")
         .pivot(index="product_category_name_english",
                columns="customer_state", values="orders")
         .fillna(0))
        heat.index = (heat.index.str.replace("_", " ").str.title())

        fig = px.imshow(
            heat, aspect="auto",
            color_continuous_scale=[[0, C["card"]],
                                     [0.3, C["violet_dim"]],
                                     [0.7, C["violet"]],
                                     [1.0, C["cyan"]]],
            title="Orders Heatmap — Top 12 Categories × States",
            labels=dict(x="State", y="Category", color="Orders"),
        )
        fig.update_layout(height=520)
        st.plotly_chart(fig, use_container_width=True)

    with tab3:
        col1, col2 = st.columns(2)
        with col1:
            sample = (regional.dropna(subset=["product_weight_g"])
                      .sample(min(5000, len(regional)), random_state=42))
            fig = px.scatter(
                sample, x="product_weight_g", y="freight_value",
                color="product_category_name_english",
                opacity=0.4,
                title="Weight vs Freight Cost (5k sample)",
                color_discrete_sequence=PALETTE,
            )
            fig.update_layout(height=380, showlegend=False,
                              xaxis_title="Weight (g)",
                              yaxis_title="Freight (BRL)")
            corr = regional["product_weight_g"].corr(regional["freight_value"])
            fig.add_annotation(
                text=f"r = {corr:.2f}",
                xref="paper", yref="paper", x=0.98, y=0.05,
                showarrow=False,
                font=dict(color=C["cyan"], size=13, family="DM Mono"),
                align="right",
            )
            st.plotly_chart(fig, use_container_width=True)

        with col2:
            top10 = cat_rev.head(10).copy()
            top10["label"] = (top10["product_category_name_english"]
                              .str.replace("_", " ").str.title())
            fig = go.Figure()
            fig.add_trace(go.Bar(name="Avg Price",
                                  x=top10["label"], y=top10["avg_price"],
                                  marker_color=C["cyan"]))
            fig.add_trace(go.Bar(name="Avg Freight",
                                  x=top10["label"], y=top10["avg_freight"],
                                  marker_color=C["violet"]))
            fig.update_layout(
                barmode="group", height=380,
                title="Avg Price vs Avg Freight — Top 10 Categories",
                xaxis_title="", yaxis_title="BRL",
                xaxis_tickangle=-30,
            )
            st.plotly_chart(fig, use_container_width=True)

        insight(f"Weight–freight correlation: <strong>r = {corr:.2f}</strong>. "
                "Heavier products drive freight costs almost linearly — lighter, "
                "high-margin categories offer the best unit economics.")


# ─────────────────────────────────────────────────────────────
# SECTION 7 — PAYMENTS
# ─────────────────────────────────────────────────────────────
def page_payments(df: pd.DataFrame, raw: dict) -> None:
    section("Payment Analytics",
            "Methods, installment behaviour and transaction value distributions")

    pay = raw["payments"]

    c1, c2, c3, c4 = st.columns(4)
    with c1: kpi("Transactions",  f"{len(pay):,}",                           "💳")
    with c2: kpi("Avg Payment",   f"R${pay['payment_value'].mean():.0f}",    "💵",
                 accent="success")
    with c3: kpi("Max Instalment",
                 f"{int(pay['payment_installments'].max())}×",               "📅",
                 accent="violet")
    with c4: kpi("Top Method",
                 pay["payment_type"].value_counts().index[0]
                 .replace("_", " ").title(),                                  "🏆",
                 accent="warning")

    st.markdown("<div style='margin-top:1.5rem;'></div>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        pt = pay["payment_type"].value_counts().reset_index()
        pt.columns = ["method", "count"]
        pt["method_label"] = pt["method"].str.replace("_", " ").str.title()
        fig = go.Figure(go.Pie(
            labels=pt["method_label"], values=pt["count"],
            hole=0.58,
            marker=dict(
                colors=PALETTE[:len(pt)],
                line=dict(color=C["bg"], width=2),
            ),
            textinfo="percent+label",
            insidetextfont=dict(size=11),
        ))
        fig.update_layout(title="Payment Method Mix", height=380,
                          showlegend=False)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        avg_val = (pay.groupby("payment_type")["payment_value"]
                   .agg(["mean", "median"])
                   .reset_index()
                   .rename(columns={"mean": "Avg", "median": "Median"}))
        avg_val["method"] = avg_val["payment_type"].str.replace("_", " ").str.title()
        fig = go.Figure()
        fig.add_trace(go.Bar(name="Avg Value",
                              x=avg_val["method"], y=avg_val["Avg"],
                              marker_color=C["cyan"],
                              text=avg_val["Avg"].apply(lambda v: f"R${v:.0f}"),
                              textposition="outside"))
        fig.add_trace(go.Bar(name="Median",
                              x=avg_val["method"], y=avg_val["Median"],
                              marker_color=C["violet"],
                              text=avg_val["Median"].apply(lambda v: f"R${v:.0f}"),
                              textposition="outside"))
        fig.update_layout(
            barmode="group",
            title="Avg vs Median Payment Value by Method",
            height=380, xaxis_title="", yaxis_title="BRL",
        )
        st.plotly_chart(fig, use_container_width=True)

    # Installments
    inst = (pay[pay["payment_installments"] > 0]
            ["payment_installments"].value_counts()
            .sort_index().reset_index())
    inst.columns = ["installments", "count"]

    col3, col4 = st.columns(2)
    with col3:
        fig = px.bar(inst.head(24), x="installments", y="count",
                     title="Instalment Frequency Distribution",
                     color="count",
                     color_continuous_scale=[[0, C["violet"]], [1, C["cyan"]]])
        fig.update_layout(height=320, coloraxis_showscale=False,
                          xaxis_title="Instalments", yaxis_title="Transactions")
        st.plotly_chart(fig, use_container_width=True)

    with col4:
        avg_by_inst = (pay[pay["payment_installments"] > 0]
                       .groupby("payment_installments")["payment_value"]
                       .mean().reset_index().head(18))
        fig = px.line(avg_by_inst, x="payment_installments", y="payment_value",
                      markers=True,
                      title="Avg Transaction Value by Instalment Count",
                      color_discrete_sequence=[C["warning"]])
        fig.update_traces(line=dict(width=2.5), marker=dict(size=6))
        fig.update_layout(height=320,
                          xaxis_title="Instalments",
                          yaxis_title="Avg Value (BRL)")
        st.plotly_chart(fig, use_container_width=True)

    insight("Credit card instalments dominate — customers splitting purchases across "
            "more months tend to place higher-value orders, offering an upsell "
            "opportunity through instalment promotions.")


# ─────────────────────────────────────────────────────────────
# SECTION 8 — COMPARE
# ─────────────────────────────────────────────────────────────
def page_compare(df: pd.DataFrame, raw: dict) -> None:
    section("Comparison Tool",
            "Side-by-side analysis of states, categories or time periods")

    mode = st.radio("Compare by", ["States", "Product Categories", "Time Periods"],
                    horizontal=True)

    def _vs_kpis(da, db, name_a, name_b):
        rows = [
            ("Revenue",          da["total_value"].sum(),         db["total_value"].sum(),         "R${:,.0f}"),
            ("Orders",           da["order_id"].nunique(),        db["order_id"].nunique(),        "{:,.0f}"),
            ("Avg Order Value",  da["total_value"].mean(),        db["total_value"].mean(),        "R${:.2f}"),
            ("Avg Delivery (d)", da["delivery_days"].mean(),      db["delivery_days"].mean(),      "{:.1f}"),
            ("Late Rate",        da["is_late"].mean()*100,        db["is_late"].mean()*100,        "{:.1f}%"),
            ("Avg Review",       da["review_score"].mean(),       db["review_score"].mean(),       "{:.2f}"),
        ]
        st.markdown("<div style='margin-top:1rem;'></div>", unsafe_allow_html=True)
        for label, va, vb, fmt in rows:
            c1, c2, c3 = st.columns([1, 0.25, 1])
            with c1:
                try:
                    kpi(f"{name_a} · {label}", fmt.format(va), "")
                except Exception:
                    kpi(f"{name_a} · {label}", "N/A", "")
            with c2:
                if pd.notna(va) and pd.notna(vb) and va != 0:
                    d = (vb - va) / abs(va) * 100
                    arrow = "↑" if d > 0 else "↓"
                    color = (C["success"] if d > 0 else C["danger"])
                    st.markdown(
                        f"<div class='compare-vs'>"
                        f"<span style='color:{color}; font-size:0.85rem; "
                        f"font-weight:700;'>{arrow}{abs(d):.0f}%</span></div>",
                        unsafe_allow_html=True)
            with c3:
                try:
                    kpi(f"{name_b} · {label}", fmt.format(vb), "")
                except Exception:
                    kpi(f"{name_b} · {label}", "N/A", "")
            st.markdown("<div style='margin-bottom:10px;'></div>",
                        unsafe_allow_html=True)

    if mode == "States":
        states = sorted(df["customer_state"].dropna().unique())
        ca, cb = st.columns(2)
        with ca:
            s1 = st.selectbox("State A", states,
                              index=states.index("SP") if "SP" in states else 0)
        with cb:
            s2 = st.selectbox("State B", states,
                              index=states.index("RJ") if "RJ" in states else 1)

        da, db = df[df["customer_state"] == s1], df[df["customer_state"] == s2]
        _vs_kpis(da, db, s1, s2)

        divider()
        ma = (da.dropna(subset=["order_purchase_timestamp"])
              .groupby("month_year")["total_value"].sum())
        mb = (db.dropna(subset=["order_purchase_timestamp"])
              .groupby("month_year")["total_value"].sum())
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=ma.index, y=ma.values, name=s1,
                                  line=dict(color=C["cyan"], width=2.5),
                                  fill="tozeroy",
                                  fillgradient=dict(colorscale=[
                                      [0, "rgba(0,212,255,0)"],
                                      [1, "rgba(0,212,255,0.12)"]]),
                                  ))
        fig.add_trace(go.Scatter(x=mb.index, y=mb.values, name=s2,
                                  line=dict(color=C["violet"], width=2.5),
                                  fill="tozeroy",
                                  fillgradient=dict(colorscale=[
                                      [0, "rgba(124,58,237,0)"],
                                      [1, "rgba(124,58,237,0.12)"]]),
                                  ))
        fig.update_layout(title=f"Revenue Trend: {s1} vs {s2}",
                          height=380, hovermode="x unified",
                          xaxis_title="", yaxis_title="Revenue (BRL)")
        st.plotly_chart(fig, use_container_width=True)

    elif mode == "Product Categories":
        cats = sorted(df["product_category_name_english"].dropna().unique())
        ca, cb = st.columns(2)
        with ca:
            c1 = st.selectbox("Category A", cats,
                              index=cats.index("bed_bath_table")
                              if "bed_bath_table" in cats else 0)
        with cb:
            c2 = st.selectbox("Category B", cats,
                              index=cats.index("health_beauty")
                              if "health_beauty" in cats else 1)

        da = df[df["product_category_name_english"] == c1]
        db = df[df["product_category_name_english"] == c2]
        _vs_kpis(da, db, c1.replace("_", " "), c2.replace("_", " "))

        divider()
        fig = go.Figure()
        fig.add_trace(go.Histogram(
            x=da["review_score"].dropna(), name=c1.replace("_", " "),
            marker_color=C["cyan"], opacity=0.7, nbinsx=5))
        fig.add_trace(go.Histogram(
            x=db["review_score"].dropna(), name=c2.replace("_", " "),
            marker_color=C["violet"], opacity=0.7, nbinsx=5))
        fig.update_layout(barmode="group", title="Review Score Distribution",
                          height=340, xaxis_title="Score", yaxis_title="Count")
        st.plotly_chart(fig, use_container_width=True)

    else:  # Time Periods
        df_dates = df.dropna(subset=["order_purchase_timestamp"])
        min_d = df_dates["order_purchase_timestamp"].min().date()
        max_d = df_dates["order_purchase_timestamp"].max().date()
        mid_d = min_d + (max_d - min_d) // 2

        ca, cb = st.columns(2)
        with ca:
            st.markdown("**Period A**")
            p1 = st.date_input("Range A", value=(min_d, mid_d),
                               min_value=min_d, max_value=max_d, key="pa")
        with cb:
            st.markdown("**Period B**")
            p2 = st.date_input("Range B", value=(mid_d, max_d),
                               min_value=min_d, max_value=max_d, key="pb")

        if len(p1) == 2 and len(p2) == 2:
            d1 = df[(df["order_purchase_timestamp"].dt.date >= p1[0]) &
                    (df["order_purchase_timestamp"].dt.date <= p1[1])]
            d2 = df[(df["order_purchase_timestamp"].dt.date >= p2[0]) &
                    (df["order_purchase_timestamp"].dt.date <= p2[1])]
            _vs_kpis(d1, d2, f"{p1[0]}→{p1[1]}", f"{p2[0]}→{p2[1]}")


# ─────────────────────────────────────────────────────────────
# SECTION 9 — INSIGHTS
# ─────────────────────────────────────────────────────────────
def page_insights(df: pd.DataFrame, raw: dict) -> None:
    section("Key Insights", "Automated data-driven observations across the platform")

    rfm      = compute_rfm(df)
    one_time = (rfm["Frequency"] == 1).mean() * 100
    late_pct = df["is_late"].mean() * 100
    avg_days = df["delivery_days"].mean()
    top_st   = df.groupby("customer_state")["total_value"].sum().idxmax()
    top_cat  = (df.dropna(subset=["product_category_name_english"])
                .groupby("product_category_name_english")["total_value"]
                .sum().idxmax())
    monthly  = df.groupby("month_year")["total_value"].sum()
    growth   = monthly.pct_change().dropna()
    best_mo  = growth.idxmax()
    best_pct = growth.max() * 100
    corr_dr  = df[["delivery_days", "review_score"]].dropna().corr().iloc[0, 1]

    pay = raw["payments"]
    cc_pct = (pay["payment_type"] == "credit_card").mean() * 100

    items_per_order = df["item_count"].mean()

    # Segment it visually
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### 🛒 Sales & Revenue")
        insight(f"<strong>Peak growth:</strong> The strongest MoM growth was "
                f"<strong>{best_mo}</strong> at <strong>+{best_pct:.0f}%</strong>. "
                "Analyse what drove that spike to replicate it.")
        insight(f"<strong>Basket size:</strong> Customers buy "
                f"<strong>{items_per_order:.1f}</strong> items on average per order. "
                "Bundling campaigns could push this above 2.")
        insight(f"<strong>Payment preference:</strong> "
                f"<strong>{cc_pct:.0f}%</strong> of transactions use credit card. "
                "Instalment promotions could reduce cart abandonment for high-AOV items.")

        st.markdown("#### 🗺️ Geography")
        insight(f"<strong>Market leader:</strong> <strong>{top_st}</strong> dominates "
                "by revenue — but smaller states like RO, AC and AP show disproportionately "
                "high late-delivery rates.")

    with col2:
        st.markdown("#### 👥 Customers")
        insight(f"<strong>Retention gap:</strong> <strong>{one_time:.0f}%</strong> of "
                "customers order only once. Email re-engagement 30/60/90 days post-purchase "
                "can convert one-time buyers into repeat customers.")
        insight("<strong>Pareto effect:</strong> A minority of customers generate ~80% of "
                "revenue. A VIP tier with free shipping, early access and dedicated support "
                "protects this high-value cohort.")

        st.markdown("#### 🚚 Logistics")
        insight(f"<strong>Satisfaction driver:</strong> Delivery ↔ review correlation = "
                f"<strong>{corr_dr:.2f}</strong>. Each day of delay costs ~0.{abs(int(corr_dr*10))} "
                "review stars on average.")
        insight(f"<strong>Late deliveries:</strong> <strong>{late_pct:.1f}%</strong> of "
                f"orders arrive late (avg <strong>{avg_days:.1f}</strong> days). "
                "Focus on the Northern and Northeastern states for maximum SLA impact.")

    divider()
    st.markdown("#### 📦 Top Product Category")
    insight(f"<strong>{top_cat.replace('_', ' ').title()}</strong> is the leading category "
            "by revenue. Cross-selling complementary categories to its buyers offers "
            "an incremental revenue path without new customer acquisition cost.")


# ─────────────────────────────────────────────────────────────
# SECTION 10 — ANOMALIES
# ─────────────────────────────────────────────────────────────
def page_anomalies(df: pd.DataFrame, raw: dict) -> None:
    section("Anomaly Detection",
            "High-value orders, extreme delays and statistical outliers")

    p99_val  = df["total_value"].quantile(0.99)
    p99_days = df["delivery_days"].quantile(0.99)
    p01_days = df["delivery_days"].quantile(0.01)

    high_val = df[df["total_value"] > p99_val].sort_values("total_value", ascending=False)
    slow_del = df[df["delivery_days"] > p99_days].sort_values("delivery_days", ascending=False)
    fast_del = df[(df["delivery_days"] < p01_days) &
                  (df["delivery_days"] >= 0)].sort_values("delivery_days")

    c1, c2, c3, c4 = st.columns(4)
    with c1: kpi("High-Value Cutoff", f"R${p99_val:,.0f}",  "💎", accent="cyan")
    with c2: kpi("High-Value Orders", f"{len(high_val):,}", "🔝", accent="violet")
    with c3: kpi("Extreme Delays",    f"{len(slow_del):,}", "⚠️", accent="danger")
    with c4: kpi("Same-Day Orders",   f"{len(fast_del):,}", "⚡", accent="success")

    st.markdown("<div style='margin-top:1.5rem;'></div>", unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs([
        "💎 High-Value Orders (top 1%)",
        "⏰ Extreme Delivery Delays",
        "📊 Outlier Visualisations",
    ])

    with tab1:
        show_cols = ["order_id", "customer_state", "total_value",
                     "item_count", "product_category_name_english",
                     "order_status", "review_score"]
        show_cols = [c for c in show_cols if c in high_val.columns]
        st.dataframe(high_val[show_cols].head(50).reset_index(drop=True),
                     use_container_width=True, height=380)

        col1, col2 = st.columns(2)
        with col1:
            fig = px.histogram(high_val, x="total_value", nbins=40,
                               title="High-Value Order Distribution",
                               color_discrete_sequence=[C["violet"]])
            fig.update_layout(height=300, xaxis_title="Order Value (BRL)",
                              yaxis_title="Orders")
            st.plotly_chart(fig, use_container_width=True)
        with col2:
            state_hv = high_val["customer_state"].value_counts().reset_index()
            state_hv.columns = ["state", "count"]
            fig = px.bar(state_hv.head(15), x="state", y="count",
                         title="High-Value Orders by State",
                         color="count",
                         color_continuous_scale=[[0, C["violet_dim"]], [1, C["violet"]]])
            fig.update_layout(height=300, coloraxis_showscale=False)
            st.plotly_chart(fig, use_container_width=True)

    with tab2:
        show_cols2 = ["order_id", "customer_state", "delivery_days",
                      "is_late", "total_value", "review_score"]
        show_cols2 = [c for c in show_cols2 if c in slow_del.columns]
        st.dataframe(slow_del[show_cols2].head(50).reset_index(drop=True),
                     use_container_width=True, height=380)

        state_slow = slow_del["customer_state"].value_counts().reset_index()
        state_slow.columns = ["state", "count"]
        fig = px.bar(state_slow.head(15), x="state", y="count",
                     title="Extreme Delays by State",
                     color="count",
                     color_continuous_scale=[[0, C["warning_dim"]], [1, C["danger"]]])
        fig.update_layout(height=300, coloraxis_showscale=False)
        st.plotly_chart(fig, use_container_width=True)

    with tab3:
        col1, col2 = st.columns(2)
        with col1:
            # Order value boxplot
            fig = px.box(df.dropna(subset=["total_value"]),
                         y="total_value", points="outliers",
                         title="Order Value Distribution with Outliers",
                         color_discrete_sequence=[C["cyan"]])
            fig.update_traces(marker=dict(color=C["danger"], size=3, opacity=0.4))
            fig.update_layout(height=380, yaxis_title="Order Value (BRL)")
            st.plotly_chart(fig, use_container_width=True)

        with col2:
            fig = px.box(df.dropna(subset=["delivery_days"]).query("delivery_days >= 0"),
                         y="delivery_days", points="outliers",
                         title="Delivery Days Distribution with Outliers",
                         color_discrete_sequence=[C["violet"]])
            fig.update_traces(marker=dict(color=C["danger"], size=3, opacity=0.4))
            fig.update_layout(height=380, yaxis_title="Delivery Days")
            st.plotly_chart(fig, use_container_width=True)

    insight(f"Orders above <strong>R${p99_val:,.0f}</strong> warrant manual VIP review. "
            f"Deliveries exceeding <strong>{p99_days:.0f} days</strong> should trigger "
            "automated customer compensation workflows.")


# ─────────────────────────────────────────────────────────────
# SIDEBAR & ROUTING
# ─────────────────────────────────────────────────────────────
PAGES = {
    "Overview":           ("🏠", page_overview),
    "Customers":          ("👥", page_customers),
    "Logistics":          ("🚚", page_logistics),
    "Revenue & Growth":   ("📈", page_revenue),
    "Sellers":            ("🏬", page_sellers),
    "Products":           ("📦", page_products),
    "Payments":           ("💳", page_payments),
    "Compare":            ("⚖️", page_compare),
    "Insights":           ("💡", page_insights),
    "Anomalies":          ("🚨", page_anomalies),
}


def render_sidebar(df_master: pd.DataFrame) -> tuple:
    with st.sidebar:
        # Logo
        st.markdown("""
<div class="sidebar-logo">
    <div class="sidebar-logo-icon">🛒</div>
    <div>
        <div class="sidebar-logo-text">Olist Analytics</div>
        <div class="sidebar-logo-sub">E-Commerce Intelligence</div>
    </div>
</div>""", unsafe_allow_html=True)

        # Navigation
        page_labels = [f"{icon}  {name}" for name, (icon, _) in PAGES.items()]
        page = st.radio("Navigation", page_labels, label_visibility="collapsed")
        selected = page.split("  ", 1)[-1].strip()

        st.markdown(
            f"<hr style='border:none; border-top:1px solid {C['border']}; "
            f"margin:16px 0;'>",
            unsafe_allow_html=True)

        # Filters
        st.markdown(
            f"<div style='font-size:0.7rem; font-weight:700; "
            f"text-transform:uppercase; letter-spacing:1.5px; "
            f"color:{C['text_muted']}; margin-bottom:10px;'>Filters</div>",
            unsafe_allow_html=True)

        df_dates = df_master.dropna(subset=["order_purchase_timestamp"])
        min_d = df_dates["order_purchase_timestamp"].min().date()
        max_d = df_dates["order_purchase_timestamp"].max().date()
        date_range = st.date_input("Date Range", value=(min_d, max_d),
                                   min_value=min_d, max_value=max_d)

        states_all = sorted(df_master["customer_state"].dropna().unique())
        states_sel = st.multiselect("States", states_all)

        cats_all = sorted(df_master["product_category_name_english"].dropna().unique())
        cats_sel = st.multiselect("Categories", cats_all)

        status_all = df_master["order_status"].dropna().unique().tolist()
        default_status = ["delivered"] if "delivered" in status_all else status_all
        status_sel = st.multiselect("Order Status", status_all, default=default_status)

        st.markdown(
            f"<hr style='border:none; border-top:1px solid {C['border']}; "
            f"margin:16px 0;'>",
            unsafe_allow_html=True)

        # Meta
        n_orders = len(df_master)
        st.markdown(f"""
<div style='font-size:0.75rem; color:{C["text_muted"]}; line-height:1.8;'>
    <span style='color:{C["text_dim"]};'>DATASET</span><br>
    Olist Brazilian E-Commerce<br>
    <span style='color:{C["text_dim"]};'>PERIOD</span><br>
    {min_d} → {max_d}<br>
    <span style='color:{C["text_dim"]};'>ORDERS</span><br>
    {n_orders:,}
</div>""", unsafe_allow_html=True)

    return selected, date_range, states_sel, cats_sel, status_sel


# ─────────────────────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────────────────────
def main() -> None:
    inject_css()

    # Load data
    df_master, raw = build_master()

    # Sidebar & filters
    page, date_range, states_sel, cats_sel, status_sel = render_sidebar(df_master)

    # Apply filters
    df = apply_filters(df_master, date_range, states_sel, cats_sel, status_sel)

    # Active filter banner
    if len(df) != len(df_master):
        pct = len(df) / len(df_master) * 100
        st.markdown(
            f'<div class="filter-pill">🔍 Filters active — '
            f'showing <strong style="margin-left:4px;">{len(df):,}</strong> '
            f'&nbsp;/&nbsp; {len(df_master):,} orders ({pct:.1f}%)'
            f'</div>',
            unsafe_allow_html=True)

    if df.empty:
        st.markdown('<div class="warning-pill">⚠️ No data matches the current filters.</div>',
                    unsafe_allow_html=True)
        st.stop()

    # Route to page
    _, render_fn = PAGES[page]
    render_fn(df, raw)

    # Footer
    st.markdown(f"""
<div style='
    margin-top: 4rem;
    padding: 20px 0;
    border-top: 1px solid {C["border"]};
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 8px;
    font-size: 0.78rem;
    color: {C["text_muted"]};
'>
    <span>Olist E-Commerce Analytics Platform · v2.0</span>
    <span>Built with Streamlit · Plotly · Pandas · SciPy</span>
    <span>Dataset: Olist Brazilian E-Commerce Public Dataset</span>
</div>
""", unsafe_allow_html=True)


if __name__ == "__main__":
    main()