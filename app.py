from datetime import date
import html
from pathlib import Path

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# -----------------------------------------------------------------------------
# CONFIGURATION
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="Dashboard de Vendas",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.sidebar.markdown("## Filtros")

BG = "#0F1117"
SURFACE = "#161A23"
SURFACE_2 = "#1E2330"
SIDEBAR_BG = "#131720"
HEADER_BG = "rgba(15, 17, 23, 0.94)"
BORDER = "#2A3142"
GRID_COLOR = "#222836"
TEXT = "#E2E8F0"
MUTED = "#94A3B8"
ACCENT = "#3B82F6"
CHART_PRIMARY = "#3B82F6"
SLATE_BAR = "#64748B"
TEAL = "#14B8A6"
AMBER = "#D97706"
GREEN = "#22C55E"
RED = "#EF4444"
HOVER_BG = "#1E293B"
HOVER_TEXT = "#F8FAFC"
HEAT_MID = "#1E2533"
HEAT_NEG = "#2563EB"
HEAT_POS = "#DC2626"

CHART_PALETTE = [CHART_PRIMARY, TEAL, AMBER, SLATE_BAR, RED]

MONTHS = [
    "janeiro", "fevereiro", "março", "abril", "maio", "junho",
    "julho", "agosto", "setembro", "outubro", "novembro", "dezembro",
]
MONTH_ABBR = [
    "jan", "fev", "mar", "abr", "mai", "jun",
    "jul", "ago", "set", "out", "nov", "dez",
]
MONTH_MAP = {i: month for i, month in enumerate(MONTHS, start=1)}
MONTH_ABBR_MAP = {i: abbr for i, abbr in enumerate(MONTH_ABBR, start=1)}

PAGES = ["Visão Geral", "Análise de Vendas", "Performance Comercial", "Exploração de Dados"]

# -----------------------------------------------------------------------------
# STYLE
# -----------------------------------------------------------------------------
st.markdown(
    f"""
    <style>
      :root {{ color-scheme: dark; }}

      html,
      body,
      .stApp,
      [data-testid="stAppViewContainer"],
      [data-testid="stMain"] {{
        background-color: {BG} !important;
        color: {TEXT} !important;
      }}
      [data-testid="stPlotlyChart"] {{
        background: transparent !important;
      }}

      [data-testid="stHeader"],
      [data-testid="stToolbar"] {{
        background-color: {HEADER_BG} !important;
        color: {TEXT} !important;
      }}
      [data-testid="stHeader"] {{
        border-bottom: 1px solid {BORDER} !important;
      }}
      [data-testid="stHeader"] button,
      [data-testid="stToolbar"] button,
      [data-testid="stSidebarCollapseButton"] button {{
        color: {TEXT} !important;
      }}
      [data-testid="stHeader"] svg,
      [data-testid="stToolbar"] svg,
      [data-testid="stSidebarCollapseButton"] svg {{
        fill: {TEXT} !important;
        color: {TEXT} !important;
      }}
      [data-testid="stMainMenuPopover"],
      [data-testid="stMainMenuList"] {{
        background-color: {SURFACE} !important;
        color: {TEXT} !important;
        border: 1px solid {BORDER} !important;
      }}
      [data-testid="stMainMenuList"] * {{
        color: {TEXT} !important;
      }}

      /* Barra lateral fixa e sem rolagem */
      [data-testid="stSidebar"],
      [data-testid="stSidebarContent"],
      [data-testid="stSidebarHeader"],
      [data-testid="stSidebarUserContent"] {{
        background-color: {SIDEBAR_BG} !important;
        color: {TEXT} !important;
      }}
      [data-testid="stSidebar"] {{
        border-right: 1px solid {BORDER} !important;
        height: 100dvh !important;
        overflow: hidden !important;
      }}
      [data-testid="stSidebarContent"] {{
        overflow: hidden !important;
        scrollbar-gutter: auto !important;
        padding-left: 1rem !important;
        padding-right: 1rem !important;
      }}
      [data-testid="stSidebarHeader"] {{
        height: 2.1rem !important;
        min-height: 2.1rem !important;
        margin-bottom: 0 !important;
        padding: 0.35rem 0.75rem 0 !important;
      }}
      [data-testid="stSidebarUserContent"] {{
        padding-top: 0 !important;
        padding-bottom: 0.65rem !important;
      }}
      [data-testid="stSidebar"] [data-testid="stVerticalBlock"] {{
        gap: 0.35rem !important;
      }}
      [data-testid="stSidebar"] hr {{
        margin: 0.25rem 0 !important;
      }}
      [data-testid="stSidebar"] h2 {{
        font-size: 1.15rem !important;
        margin-bottom: 0 !important;
      }}

      h1, h2, h3, h4 {{ color: {TEXT} !important; letter-spacing: -0.02em; }}
      h1 {{ font-weight: 700 !important; font-size: 1.65rem !important; margin-bottom: 0.15rem !important; }}
      h2, h3 {{ font-weight: 600 !important; font-size: 1.1rem !important; }}
      p, label, .stMarkdown, [data-testid="stWidgetLabel"] p {{ color: {TEXT} !important; }}
      [data-testid="stCaptionContainer"],
      [data-testid="stCaptionContainer"] p {{
        color: {MUTED} !important;
      }}

      .page-header-row {{
        display: flex;
        justify-content: space-between;
        align-items: baseline;
        gap: 12px;
        flex-wrap: wrap;
        margin-bottom: 0.65rem;
      }}
      .page-title {{
        font-size: 1.45rem;
        font-weight: 700;
        color: {TEXT};
        letter-spacing: -0.02em;
        line-height: 1.25;
      }}
      .page-meta {{
        font-size: 0.85rem;
        color: {MUTED};
        margin-top: 2px;
      }}
      .page-source {{
        font-size: 0.82rem;
        color: {MUTED};
      }}

      div[data-testid="stMetric"] {{
        background: {SURFACE} !important;
        border: 1px solid {BORDER} !important;
        padding: 16px 18px;
        border-radius: 10px;
      }}
      div[data-testid="stMetricLabel"],
      div[data-testid="stMetricLabel"] p {{
        color: {MUTED} !important;
        font-size: 0.84rem !important;
      }}
      div[data-testid="stMetricValue"] {{
        color: {TEXT} !important;
        font-weight: 700;
        font-size: clamp(1.28rem, 1.7vw, 1.72rem) !important;
      }}
      div[data-testid="stMetricDelta"] {{ font-size: 0.82rem; }}
      div[data-testid="stMetricDelta"]:has([data-testid="stMetricDeltaIcon-Up"]),
      div[data-testid="stMetricDelta"]:has([data-testid="stMetricDeltaIcon-Up"]) p {{
        color: {GREEN} !important;
      }}
      div[data-testid="stMetricDelta"]:has([data-testid="stMetricDeltaIcon-Down"]),
      div[data-testid="stMetricDelta"]:has([data-testid="stMetricDeltaIcon-Down"]) p {{
        color: {RED} !important;
      }}

      div[data-testid="stVerticalBlockBorderWrapper"] {{
        background: {SURFACE} !important;
        border-color: {BORDER} !important;
        border-radius: 10px !important;
      }}

      .summary-strip {{
        display: grid;
        grid-template-columns: repeat(3, minmax(0, 1fr));
        background: {SURFACE};
        border: 1px solid {BORDER};
        border-radius: 10px;
        overflow: hidden;
        margin-top: 0.25rem;
        margin-bottom: 0.5rem;
      }}
      .summary-cell {{
        padding: 14px 18px;
        border-right: 1px solid {BORDER};
      }}
      .summary-cell:last-child {{ border-right: none; }}
      .summary-kicker {{
        color: {MUTED};
        font-size: 0.72rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.06em;
        margin-bottom: 4px;
      }}
      .summary-value {{
        color: {TEXT};
        font-size: 1.02rem;
        font-weight: 650;
        line-height: 1.3;
      }}
      .summary-sub {{
        color: {MUTED};
        font-size: 0.82rem;
        margin-top: 2px;
      }}

      .card-head {{
        display: flex;
        justify-content: space-between;
        align-items: baseline;
        gap: 8px;
        margin-bottom: 4px;
      }}
      .card-title {{
        color: {TEXT};
        font-size: 0.93rem;
        font-weight: 650;
      }}
      .card-sub {{
        color: {MUTED};
        font-size: 0.80rem;
      }}

      .stButton > button,
      .stDownloadButton > button {{
        border-radius: 8px !important;
        border: 1px solid {BORDER} !important;
        background-color: {SURFACE_2} !important;
        color: {TEXT} !important;
      }}
      .stButton > button:hover,
      .stDownloadButton > button:hover {{
        border-color: {ACCENT} !important;
        color: {HOVER_TEXT} !important;
        background-color: {HOVER_BG} !important;
      }}
      .stButton > button:hover *,
      .stDownloadButton > button:hover * {{
        color: {HOVER_TEXT} !important;
      }}
      .stButton > button:focus-visible,
      .stDownloadButton > button:focus-visible {{
        outline: 2px solid {ACCENT};
        outline-offset: 2px;
        box-shadow: none !important;
      }}

      /* Segmented control (Tema e Navegação) */
      [data-testid="stButtonGroup"] [data-testid="stBaseButton-segmented_control"],
      [data-testid="stButtonGroup"] button[data-variant="segmented_control"] {{
        border-color: {BORDER} !important;
        background-color: {SURFACE_2} !important;
        color: {TEXT} !important;
      }}
      [data-testid="stButtonGroup"] [data-testid="stBaseButton-segmented_control"] *,
      [data-testid="stButtonGroup"] button[data-variant="segmented_control"] * {{
        color: {TEXT} !important;
        fill: {TEXT} !important;
      }}
      [data-testid="stButtonGroup"] [data-testid="stBaseButton-segmented_control"]:hover,
      [data-testid="stButtonGroup"] button[data-variant="segmented_control"]:hover {{
        border-color: {ACCENT} !important;
        background-color: {HOVER_BG} !important;
        color: {HOVER_TEXT} !important;
      }}
      [data-testid="stButtonGroup"] [data-testid="stBaseButton-segmented_control"]:hover *,
      [data-testid="stButtonGroup"] button[data-variant="segmented_control"]:hover * {{
        color: {HOVER_TEXT} !important;
        fill: {HOVER_TEXT} !important;
      }}
      [data-testid="stButtonGroup"] [data-testid="stBaseButton-segmented_controlActive"],
      [data-testid="stButtonGroup"] button[data-variant="segmented_control"][data-selected],
      [data-testid="stButtonGroup"] button[data-variant="segmented_control"][aria-checked="true"],
      [data-testid="stButtonGroup"] button[data-variant="segmented_control"][aria-pressed="true"] {{
        background-color: {ACCENT} !important;
        border-color: {ACCENT} !important;
        color: #FFFFFF !important;
      }}
      [data-testid="stButtonGroup"] [data-testid="stBaseButton-segmented_controlActive"] *,
      [data-testid="stButtonGroup"] button[data-variant="segmented_control"][data-selected] *,
      [data-testid="stButtonGroup"] button[data-variant="segmented_control"][aria-checked="true"] *,
      [data-testid="stButtonGroup"] button[data-variant="segmented_control"][aria-pressed="true"] * {{
        color: #FFFFFF !important;
        fill: #FFFFFF !important;
      }}

      /* Inputs de filtro */
      div[data-baseweb="select"] > div,
      div[data-baseweb="input"],
      div[data-baseweb="base-input"],
      div[data-testid="stDateInput"] > div > div {{
        background-color: {SURFACE} !important;
        border-color: {BORDER} !important;
        color: {TEXT} !important;
        border-radius: 8px !important;
      }}
      div[data-baseweb="select"] > div:hover,
      div[data-baseweb="input"]:hover,
      div[data-testid="stDateInput"] > div > div:hover {{
        border-color: {ACCENT} !important;
      }}
      div[data-baseweb="select"] > div div,
      div[data-baseweb="select"] input,
      div[data-baseweb="input"] input,
      div[data-testid="stDateInput"] input {{
        background-color: transparent !important;
        color: {TEXT} !important;
        -webkit-text-fill-color: {TEXT} !important;
      }}
      div[data-baseweb="select"] svg,
      div[data-testid="stDateInput"] svg {{
        fill: {MUTED} !important;
        color: {MUTED} !important;
      }}
      div[data-baseweb="select"] span[data-baseweb="tag"] {{
        background-color: {HOVER_BG} !important;
        color: {HOVER_TEXT} !important;
        border: 1px solid {BORDER} !important;
      }}
      div[data-baseweb="select"] span[data-baseweb="tag"] span {{ color: {HOVER_TEXT} !important; }}
      div[data-baseweb="select"] span[data-baseweb="tag"] svg {{ fill: {HOVER_TEXT} !important; }}

      /* Popovers de dropdown e calendário */
      div[data-baseweb="popover"],
      div[data-baseweb="popover"] > div,
      div[data-baseweb="menu"],
      ul[data-baseweb="menu"],
      div[data-baseweb="calendar"],
      div[data-baseweb="calendar"] > div,
      div[data-baseweb="calendar"] div {{
        background-color: {SURFACE} !important;
        color: {TEXT} !important;
        border-color: {BORDER} !important;
      }}
      div[data-baseweb="menu"] li,
      [role="option"] {{
        background-color: transparent !important;
        color: {TEXT} !important;
      }}
      div[data-baseweb="menu"] li:hover,
      [role="option"]:hover,
      [role="option"][aria-selected="true"] {{
        background-color: {HOVER_BG} !important;
        color: {HOVER_TEXT} !important;
      }}
      div[data-baseweb="calendar"] button {{
        background-color: transparent !important;
        color: {TEXT} !important;
      }}
      div[data-baseweb="calendar"] [aria-disabled="true"] {{
        color: {MUTED} !important;
        opacity: 0.45;
      }}
      div[data-baseweb="calendar"] [aria-selected="true"] {{
        background-color: {ACCENT} !important;
        color: #FFFFFF !important;
      }}

      [data-testid="stAlert"] {{
        background-color: {SURFACE} !important;
        border: 1px solid {BORDER} !important;
        color: {TEXT} !important;
        border-radius: 10px;
      }}
      [data-testid="stAlert"] p {{ color: {TEXT} !important; }}

      [data-testid="stExpander"],
      [data-testid="stExpander"] details,
      [data-testid="stExpander"] summary,
      [data-testid="stExpanderDetails"] {{
        background-color: {SURFACE} !important;
        color: {TEXT} !important;
        border-color: {BORDER} !important;
        border-radius: 10px;
      }}
      [data-testid="stExpander"] summary:hover {{
        background-color: {SURFACE_2} !important;
      }}
      [data-testid="stExpander"] summary svg {{
        fill: {MUTED} !important;
        color: {MUTED} !important;
      }}
      [data-testid="stExpanderDetails"] li,
      [data-testid="stExpanderDetails"] p {{
        color: {TEXT} !important;
        font-size: 0.90rem;
      }}

      .themed-table-wrap {{
        background: {SURFACE};
        border: 1px solid {BORDER};
        border-radius: 10px;
        overflow-x: auto;
      }}
      .themed-table-wrap.data-table-scroll {{
        max-height: 420px;
        overflow-y: auto;
      }}
      .themed-table {{
        width: 100%;
        border-collapse: collapse;
        font-size: 0.89rem;
      }}
      .themed-table th {{
        background: {SURFACE_2};
        color: {MUTED};
        font-weight: 600;
        text-align: left;
        padding: 10px 14px;
        border-bottom: 1px solid {BORDER};
        white-space: nowrap;
      }}
      .themed-table-wrap.data-table-scroll thead th {{
        position: sticky;
        top: 0;
        z-index: 1;
      }}
      .themed-table td {{
        color: {TEXT};
        padding: 9px 14px;
        border-bottom: 1px solid {BORDER};
        white-space: nowrap;
      }}
      .themed-table tr:last-child td {{ border-bottom: none; }}
      .themed-table tbody tr:hover {{ background: {HOVER_BG}; }}
      .themed-table .num {{ text-align: right; font-variant-numeric: tabular-nums; }}
      .themed-table .pos {{ text-align: center; width: 72px; font-weight: 600; color: {MUTED}; }}

      .notes-grid {{
        display: grid;
        grid-template-columns: repeat(2, minmax(0, 1fr));
        gap: 18px;
      }}
      .notes-col h4 {{
        margin: 0 0 8px 0;
        font-size: 0.92rem;
        font-weight: 650;
        color: {TEXT};
      }}
      .notes-col ul {{
        margin: 0;
        padding-left: 1.1rem;
        color: {MUTED};
        font-size: 0.87rem;
        line-height: 1.55;
      }}
      .notes-col li {{ margin-bottom: 5px; }}
      .notes-col li:last-child {{ margin-bottom: 0; }}
      .notes-col strong {{ color: {TEXT}; font-weight: 600; }}

      @media (max-width: 900px) {{
        .summary-strip {{ grid-template-columns: 1fr; }}
        .summary-cell {{ border-right: none; border-bottom: 1px solid {BORDER}; }}
        .summary-cell:last-child {{ border-bottom: none; }}
        .notes-grid {{ grid-template-columns: 1fr; }}
      }}

      hr {{ border-color: {BORDER} !important; }}
    </style>
    """,
    unsafe_allow_html=True,
)


# -----------------------------------------------------------------------------
# HELPERS
# -----------------------------------------------------------------------------
def money(value, decimals=0):
    try:
        value = float(value)
    except (TypeError, ValueError):
        value = 0
    formatted = f"{value:,.{decimals}f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"R$ {formatted}"


def number(value, decimals=0):
    try:
        value = float(value)
    except (TypeError, ValueError):
        value = 0
    return f"{value:,.{decimals}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def card_header(title, subtitle=""):
    sub_html = f"<span class='card-sub'>{html.escape(subtitle)}</span>" if subtitle else ""
    st.markdown(
        f"<div class='card-head'><span class='card-title'>{html.escape(title)}</span>{sub_html}</div>",
        unsafe_allow_html=True,
    )


def chart_theme(fig, height=340, legend=True, margin=None):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter, Arial, sans-serif", color=TEXT, size=12),
        title_font=dict(color=TEXT, size=14),
        height=height,
        margin=margin or dict(l=12, r=16, t=24, b=12),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="left",
            x=0,
            font=dict(color=TEXT, size=12),
        ) if legend else None,
        hoverlabel=dict(bgcolor=SURFACE, bordercolor=BORDER, font_color=TEXT),
    )
    fig.update_xaxes(
        showgrid=False,
        zeroline=False,
        linecolor=BORDER,
        tickfont=dict(color=MUTED, size=11),
        title_font=dict(color=MUTED, size=12),
        automargin=True,
    )
    fig.update_yaxes(
        gridcolor=GRID_COLOR,
        zeroline=False,
        linecolor=BORDER,
        tickfont=dict(color=MUTED, size=11),
        title_font=dict(color=MUTED, size=12),
        automargin=True,
    )
    return fig


def render_chart(fig):
    st.plotly_chart(fig, width="stretch", theme=None)


def style_horizontal_bar(fig, max_value, text_values):
    fig.update_traces(
        text=text_values,
        textposition="outside",
        textfont=dict(color=TEXT, size=11),
        cliponaxis=False,
    )
    fig.update_yaxes(categoryorder="total ascending", title=None)
    fig.update_xaxes(
        title=None,
        tickprefix="R$ ",
        tickformat=",.0f",
        range=[0, max_value * 1.18 if max_value > 0 else 1],
    )


def add_linear_trend(fig, x, y, color):
    """Reta de mínimos quadrados sem depender de statsmodels."""
    dados = pd.DataFrame({
        "x": pd.to_numeric(x, errors="coerce"),
        "y": pd.to_numeric(y, errors="coerce"),
    }).dropna()
    if len(dados) < 3 or dados["x"].nunique() < 2:
        return
    coef = np.polyfit(dados["x"], dados["y"], 1)
    xs = np.linspace(dados["x"].min(), dados["x"].max(), 60)
    fig.add_trace(go.Scatter(
        x=xs,
        y=np.polyval(coef, xs),
        mode="lines",
        line=dict(color=color, width=2),
        hoverinfo="skip",
        showlegend=False,
    ))


def empty_state(message="Não há dados para exibir com os filtros selecionados."):
    st.info(message)


def render_summary_strip(items):
    cells = []
    for kicker, val, sub in items:
        cells.append(
            f"<div class='summary-cell'>"
            f"<div class='summary-kicker'>{html.escape(kicker)}</div>"
            f"<div class='summary-value'>{html.escape(val)}</div>"
            f"<div class='summary-sub'>{html.escape(sub)}</div>"
            f"</div>"
        )
    st.markdown(f"<div class='summary-strip'>{''.join(cells)}</div>", unsafe_allow_html=True)


def render_ranking_table(ranking_df):
    rows_html = []
    for _, row in ranking_df.iterrows():
        pos = html.escape(str(row["Posição"]))
        seller = html.escape(str(row["Vendedor"]))
        rev = html.escape(str(row["Faturamento"]))
        share = html.escape(str(row["Participação"]))
        rows_html.append(
            f"<tr><td class='pos'>{pos}º</td><td>{seller}</td>"
            f"<td class='num'>{rev}</td><td class='num'>{share}</td></tr>"
        )
    table_html = (
        "<div class='themed-table-wrap'><table class='themed-table'>"
        "<thead><tr><th class='pos'>Posição</th><th>Vendedor</th>"
        "<th class='num'>Faturamento</th><th class='num'>Participação</th></tr></thead>"
        f"<tbody>{''.join(rows_html)}</tbody></table></div>"
    )
    st.markdown(table_html, unsafe_allow_html=True)


def render_data_table(data_df):
    display_df = data_df.copy()
    if "data_venda" in display_df.columns:
        display_df["data_venda"] = display_df["data_venda"].dt.strftime("%d/%m/%Y")
    cols = list(display_df.columns)
    headers = "".join(
        f"<th class='{'num' if col == 'valor_venda' else ''}'>{html.escape(str(col))}</th>"
        for col in cols
    )
    rows_html = []
    for row in display_df.itertuples(index=False, name=None):
        cells = []
        for col, val in zip(cols, row):
            if col == "valor_venda":
                cells.append(f"<td class='num'>{html.escape(money(val, 2))}</td>")
            else:
                text_val = "" if pd.isna(val) else str(val)
                cells.append(f"<td>{html.escape(text_val)}</td>")
        rows_html.append(f"<tr>{''.join(cells)}</tr>")
    table_html = (
        "<div class='themed-table-wrap data-table-scroll'><table class='themed-table'>"
        f"<thead><tr>{headers}</tr></thead>"
        f"<tbody>{''.join(rows_html)}</tbody></table></div>"
    )
    st.markdown(table_html, unsafe_allow_html=True)


def clean_data(raw):
    df = raw.copy()
    required = ["data_venda", "valor_venda"]
    missing = [col for col in required if col not in df.columns]
    if missing:
        raise ValueError("Colunas obrigatórias ausentes: " + ", ".join(missing))

    raw_rows = len(df)
    exact_duplicates = int(df.duplicated().sum())
    df["data_venda"] = pd.to_datetime(df["data_venda"], errors="coerce")
    df["valor_venda"] = pd.to_numeric(df["valor_venda"], errors="coerce")
    invalid_dates = int(df["data_venda"].isna().sum())
    invalid_values = int(df["valor_venda"].isna().sum())

    df = df.dropna(subset=["data_venda", "valor_venda"]).copy()
    non_positive = int((df["valor_venda"] <= 0).sum())
    df["ano"] = df["data_venda"].dt.year
    df["mes"] = df["data_venda"].dt.month
    df["mes_nome"] = df["mes"].map(MONTH_MAP)
    df["mes_abrev"] = df["mes"].map(MONTH_ABBR_MAP)
    df["ano_mes"] = df["data_venda"].dt.to_period("M").astype(str)

    audit = {
        "raw_rows": raw_rows,
        "valid_rows": len(df),
        "dropped_invalid": raw_rows - len(df),
        "invalid_dates": invalid_dates,
        "invalid_values": invalid_values,
        "non_positive_values": non_positive,
        "exact_duplicates": exact_duplicates,
    }
    return df, audit


@st.cache_data(show_spinner=False)
def load_dataset(path_str: str, file_mtime: float):
    raw_df = pd.read_excel(path_str)
    return clean_data(raw_df)


def apply_filters(df, start_date, end_date, states, categories, year, month):
    filtered = df[
        (df["data_venda"].dt.date >= start_date)
        & (df["data_venda"].dt.date <= end_date)
    ]
    if states and "estado_loja" in filtered.columns:
        filtered = filtered[filtered["estado_loja"].isin(states)]
    if categories and "categoria_produto" in filtered.columns:
        filtered = filtered[filtered["categoria_produto"].isin(categories)]
    if year != "Todos":
        filtered = filtered[filtered["ano"] == year]
    if month != "Todos":
        filtered = filtered[filtered["mes_nome"] == month]
    return filtered.copy()


def make_monthly(filtered, fill_gaps=False):
    if filtered.empty:
        return pd.DataFrame(columns=["ano_mes", "Faturamento", "Quantidade", "Ticket"])
    grouped = filtered.groupby("ano_mes").agg(
        Faturamento=("valor_venda", "sum"),
        Quantidade=("valor_venda", "count"),
    ).reset_index().sort_values("ano_mes")
    if fill_gaps and len(grouped) > 1:
        periods = pd.period_range(
            pd.Period(grouped["ano_mes"].min(), freq="M"),
            pd.Period(grouped["ano_mes"].max(), freq="M"),
            freq="M",
        ).astype(str)
        grouped = (
            grouped.set_index("ano_mes")
            .reindex(periods, fill_value=0)
            .rename_axis("ano_mes")
            .reset_index()
        )
    grouped["Ticket"] = grouped["Faturamento"] / grouped["Quantidade"].replace(0, pd.NA)
    return grouped


def make_calendar_monthly(filtered):
    if filtered.empty:
        return pd.DataFrame(columns=["mes", "mes_abrev", "mes_nome", "Faturamento", "Quantidade", "Ocorrencias"])
    grouped = filtered.groupby(["mes", "mes_nome"], as_index=False).agg(
        Faturamento=("valor_venda", "sum"),
        Quantidade=("valor_venda", "count"),
        Ocorrencias=("ano", "nunique"),
    ).sort_values("mes")
    grouped["mes_abrev"] = grouped["mes"].map(MONTH_ABBR_MAP)
    return grouped


def compute_previous_period(df, start_date, end_date, states, categories, year, month):
    """Retorna o recorte equivalente do ano anterior sem sobreposição temporal."""
    empty = df.iloc[0:0].copy()
    if df.empty:
        return empty, "Base de dados vazia."

    base_min_ts = df["data_venda"].min().normalize()
    start_ts = pd.Timestamp(start_date)
    end_ts = pd.Timestamp(end_date)

    if year != "Todos":
        eff_start = max(start_ts, pd.Timestamp(year=year, month=1, day=1))
        eff_end = min(end_ts, pd.Timestamp(year=year, month=12, day=31))
    else:
        eff_start, eff_end = start_ts, end_ts

    if eff_start > eff_end:
        return empty, "Recorte de datas sem interseção com o ano selecionado."

    prev_start = eff_start - pd.DateOffset(years=1)
    prev_end = eff_end - pd.DateOffset(years=1)

    if prev_end >= eff_start:
        return empty, (
            "Comparativo vs. ano anterior indisponível para intervalos acima de 1 ano — "
            "ajuste Data inicial/final para até 1 ano ou selecione um Ano (a partir de 2013)."
        )

    if prev_start < base_min_ts:
        return empty, (
            f"Sem base equivalente completa no ano anterior "
            f"(início da base em {base_min_ts.strftime('%d/%m/%Y')})."
        )

    base = df.copy()
    if states and "estado_loja" in base.columns:
        base = base[base["estado_loja"].isin(states)]
    if categories and "categoria_produto" in base.columns:
        base = base[base["categoria_produto"].isin(categories)]
    if month != "Todos":
        base = base[base["mes_nome"] == month]

    prev_df = base[(base["data_venda"] >= prev_start) & (base["data_venda"] <= prev_end)].copy()
    if prev_df.empty:
        return empty, (
            f"Sem registros no período equivalente anterior "
            f"({prev_start.strftime('%d/%m/%Y')}–{prev_end.strftime('%d/%m/%Y')})."
        )

    return prev_df, (
        f"Comparando {eff_start.strftime('%d/%m/%Y')}–{eff_end.strftime('%d/%m/%Y')} "
        f"com {prev_start.strftime('%d/%m/%Y')}–{prev_end.strftime('%d/%m/%Y')}."
    )


def format_delta(current_val, prev_val):
    if prev_val is None or pd.isna(prev_val) or prev_val == 0:
        return None
    pct = (current_val - prev_val) / prev_val * 100
    formatted = f"{pct:+.1f}%".replace(".", ",")
    return f"{formatted} vs. ano anterior"


def format_ym_label(ym_str):
    try:
        year_part, month_part = str(ym_str).split("-")
        return f"{MONTH_ABBR_MAP[int(month_part)]}/{year_part}"
    except (ValueError, KeyError):
        return str(ym_str)


def pick_leader(df_group, label_col, value_col):
    if df_group.empty:
        return "—", "—"
    sorted_df = df_group.dropna(subset=[label_col, value_col]).sort_values(
        [value_col, label_col], ascending=[False, True]
    )
    if sorted_df.empty:
        return "—", "—"
    top_val = sorted_df.iloc[0][value_col]
    ties = sorted_df[sorted_df[value_col] == top_val]
    if len(ties) > 1:
        names = ", ".join(str(v) for v in ties[label_col].head(2))
        suffix = f" (+{len(ties) - 2})" if len(ties) > 2 else ""
        return f"{names}{suffix} (empate)", money(top_val, 2)
    return str(sorted_df.iloc[0][label_col]), money(top_val, 2)


# -----------------------------------------------------------------------------
# DATA LOAD
# -----------------------------------------------------------------------------
DATA_PATH = Path("dataset_vendas.xlsx")
try:
    if not DATA_PATH.exists():
        st.error("Arquivo dataset_vendas.xlsx não encontrado na pasta do projeto.")
        st.stop()
    df, audit_stats = load_dataset(str(DATA_PATH), DATA_PATH.stat().st_mtime)
except Exception as exc:
    st.error(f"Não foi possível carregar/organizar os dados: {exc}")
    st.stop()


# -----------------------------------------------------------------------------
# SIDEBAR FILTERS
# -----------------------------------------------------------------------------
min_date = df["data_venda"].min().date()
max_date = df["data_venda"].max().date()

if "f_start" not in st.session_state:
    st.session_state["f_start"] = min_date
if "f_end" not in st.session_state:
    st.session_state["f_end"] = max_date
if "f_year" not in st.session_state:
    st.session_state["f_year"] = "Todos"


def _reset_filters():
    st.session_state["f_start"] = min_date
    st.session_state["f_end"] = max_date
    st.session_state["f_states"] = []
    st.session_state["f_categories"] = []
    st.session_state["f_year"] = "Todos"
    st.session_state["f_month"] = "Todos"


def _on_year_change():
    yr = st.session_state.get("f_year", "Todos")
    if yr == "Todos":
        st.session_state["f_start"] = min_date
        st.session_state["f_end"] = max_date
    else:
        st.session_state["f_start"] = max(min_date, date(yr, 1, 1))
        st.session_state["f_end"] = min(max_date, date(yr, 12, 31))


def _on_start_change():
    s = st.session_state.get("f_start") or min_date
    e = st.session_state.get("f_end") or max_date
    if s > e:
        e = min(max_date, date(s.year, 12, 31))
        st.session_state["f_end"] = e
    yr = st.session_state.get("f_year", "Todos")
    if yr != "Todos" and (s.year != yr or e.year != yr):
        st.session_state["f_year"] = "Todos"


def _on_end_change():
    s = st.session_state.get("f_start") or min_date
    e = st.session_state.get("f_end") or max_date
    if e < s:
        s = max(min_date, date(e.year, 1, 1))
        st.session_state["f_start"] = s
    yr = st.session_state.get("f_year", "Todos")
    if yr != "Todos" and (s.year != yr or e.year != yr):
        st.session_state["f_year"] = "Todos"


start_date = st.sidebar.date_input(
    "Data inicial",
    min_value=min_date,
    max_value=max_date,
    format="DD/MM/YYYY",
    key="f_start",
    on_change=_on_start_change,
)
end_date = st.sidebar.date_input(
    "Data final",
    min_value=min_date,
    max_value=max_date,
    format="DD/MM/YYYY",
    key="f_end",
    on_change=_on_end_change,
)

start_date = start_date or min_date
end_date = end_date or max_date
if start_date > end_date:
    start_date, end_date = end_date, start_date

states_options = sorted(df["estado_loja"].dropna().unique().tolist()) if "estado_loja" in df.columns else []
category_options = sorted(df["categoria_produto"].dropna().unique().tolist()) if "categoria_produto" in df.columns else []
selected_states = st.sidebar.multiselect("Estado", states_options, key="f_states", placeholder="Todos")
selected_categories = st.sidebar.multiselect("Categoria", category_options, key="f_categories", placeholder="Todas")
years = sorted(df["ano"].dropna().unique().tolist())

col_ano, col_mes = st.sidebar.columns(2)
with col_ano:
    selected_year = st.selectbox("Ano", ["Todos"] + years, key="f_year", on_change=_on_year_change)
with col_mes:
    selected_month = st.selectbox("Mês", ["Todos"] + MONTHS, key="f_month")

st.sidebar.button("Limpar filtros", width="stretch", on_click=_reset_filters)

filtered_df = apply_filters(
    df, start_date, end_date, selected_states, selected_categories, selected_year, selected_month
)

st.sidebar.caption(f"{len(filtered_df):,} registros no recorte".replace(",", "."))


# -----------------------------------------------------------------------------
# HEADER / NAVIGATION
# -----------------------------------------------------------------------------
if "pagina_ativa" not in st.session_state:
    st.session_state["pagina_ativa"] = PAGES[0]
if "pagina_widget" not in st.session_state:
    st.session_state["pagina_widget"] = st.session_state["pagina_ativa"]


def _sync_page():
    selected = st.session_state.get("pagina_widget")
    if selected in PAGES:
        st.session_state["pagina_ativa"] = selected
    else:
        st.session_state["pagina_widget"] = st.session_state["pagina_ativa"]


states_count = filtered_df["estado_loja"].nunique() if "estado_loja" in filtered_df.columns and not filtered_df.empty else 0
cities_count = filtered_df["cidade_loja"].nunique() if "cidade_loja" in filtered_df.columns and not filtered_df.empty else 0
cats_count = filtered_df["categoria_produto"].nunique() if "categoria_produto" in filtered_df.columns and not filtered_df.empty else 0
st.markdown(
    f"""
    <div class="page-header-row">
      <div>
        <div class="page-title">Dashboard de Vendas</div>
        <div class="page-meta">{start_date.strftime('%d/%m/%Y')} – {end_date.strftime('%d/%m/%Y')} · {number(len(filtered_df))} vendas · {states_count} estados · {cities_count} cidades · {cats_count} categorias</div>
      </div>
      <div class="page-source">Base: {DATA_PATH.name}</div>
    </div>
    """,
    unsafe_allow_html=True,
)
st.segmented_control(
    "Navegação",
    options=PAGES,
    key="pagina_widget",
    on_change=_sync_page,
    label_visibility="collapsed",
)
page = st.session_state["pagina_ativa"]


# -----------------------------------------------------------------------------
# METRICS + COMMON DATA
# -----------------------------------------------------------------------------
revenue = filtered_df["valor_venda"].sum() if not filtered_df.empty else 0
sales_count = len(filtered_df)
average_ticket = filtered_df["valor_venda"].mean() if sales_count else 0
product_count = filtered_df["nome_produto"].nunique() if "nome_produto" in filtered_df.columns and not filtered_df.empty else 0
monthly_series = make_monthly(filtered_df, fill_gaps=True)
monthly = monthly_series[monthly_series["Quantidade"] > 0].copy()
cal_monthly = make_calendar_monthly(filtered_df)

prev_df, comparison_note = compute_previous_period(
    df, start_date, end_date, selected_states, selected_categories, selected_year, selected_month
)
if not filtered_df.empty and not prev_df.empty:
    prev_revenue = prev_df["valor_venda"].sum()
    prev_sales_count = len(prev_df)
    prev_ticket = prev_df["valor_venda"].mean() if prev_sales_count else None
    prev_products = prev_df["nome_produto"].nunique() if "nome_produto" in prev_df.columns else None
    rev_delta = format_delta(revenue, prev_revenue)
    sales_delta = format_delta(sales_count, prev_sales_count)
    ticket_delta = format_delta(average_ticket, prev_ticket)
    prod_delta = format_delta(product_count, prev_products)
else:
    rev_delta = sales_delta = ticket_delta = prod_delta = None

if not filtered_df.empty:
    if "nome_vendedor" in filtered_df.columns:
        seller_sales = (
            filtered_df.groupby("nome_vendedor", as_index=False)
            .agg(valor_venda=("valor_venda", "sum"), quantidade=("valor_venda", "count"))
            .sort_values(["valor_venda", "nome_vendedor"], ascending=[False, True])
        )
    else:
        seller_sales = pd.DataFrame(columns=["nome_vendedor", "valor_venda", "quantidade"])
    if "cod_loja" in filtered_df.columns:
        store_sales = filtered_df.groupby("cod_loja").size().reset_index(name="Quantidade").sort_values(["Quantidade", "cod_loja"], ascending=[False, True])
    else:
        store_sales = pd.DataFrame(columns=["cod_loja", "Quantidade"])
    if "segmento_produto" in filtered_df.columns:
        segment_sales = filtered_df.groupby("segmento_produto", as_index=False)["valor_venda"].sum().sort_values(["valor_venda", "segmento_produto"], ascending=[False, True])
    else:
        segment_sales = pd.DataFrame(columns=["segmento_produto", "valor_venda"])
    if "cidade_loja" in filtered_df.columns:
        city_sales = filtered_df.groupby("cidade_loja", as_index=False)["valor_venda"].sum().sort_values(["valor_venda", "cidade_loja"], ascending=[False, True])
    else:
        city_sales = pd.DataFrame(columns=["cidade_loja", "valor_venda"])
    if "estado_loja" in filtered_df.columns:
        state_sales = filtered_df.groupby("estado_loja", as_index=False)["valor_venda"].sum().sort_values(["valor_venda", "estado_loja"], ascending=[False, True])
    else:
        state_sales = pd.DataFrame(columns=["estado_loja", "valor_venda"])
else:
    seller_sales = pd.DataFrame(columns=["nome_vendedor", "valor_venda", "quantidade"])
    store_sales = pd.DataFrame(columns=["cod_loja", "Quantidade"])
    segment_sales = pd.DataFrame(columns=["segmento_produto", "valor_venda"])
    city_sales = pd.DataFrame(columns=["cidade_loja", "valor_venda"])
    state_sales = pd.DataFrame(columns=["estado_loja", "valor_venda"])


def pct_br(val, decimals=1):
    return f"{val:.{decimals}f}%".replace(".", ",")


def show_kpis():
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Faturamento", money(revenue, 2), delta=rev_delta)
    c2.metric("Vendas", number(sales_count), delta=sales_delta)
    c3.metric("Ticket médio", money(average_ticket, 2), delta=ticket_delta)
    c4.metric("Produtos distintos", number(product_count), delta=prod_delta)
    if not filtered_df.empty:
        st.caption(comparison_note)


# -----------------------------------------------------------------------------
# PAGE: OVERVIEW
# -----------------------------------------------------------------------------
if page == "Visão Geral":
    show_kpis()

    if filtered_df.empty:
        empty_state()
    else:
        top_seller_name, top_seller_val = pick_leader(seller_sales, "nome_vendedor", "valor_venda")
        if not monthly.empty:
            max_m_val = monthly["Faturamento"].max()
            best_months = monthly[monthly["Faturamento"] == max_m_val].sort_values("ano_mes")
            if len(best_months) > 1:
                best_month_name = f"{format_ym_label(best_months.iloc[0]['ano_mes'])} (empate)"
            else:
                best_month_name = format_ym_label(best_months.iloc[0]["ano_mes"])
            best_month_val = money(max_m_val, 2)
        else:
            best_month_name, best_month_val = "—", "—"
        top_city_name, top_city_val = pick_leader(city_sales, "cidade_loja", "valor_venda")

        render_summary_strip([
            ("Top vendedor", top_seller_name, top_seller_val),
            ("Melhor mês (mês/ano)", best_month_name, best_month_val),
            ("Cidade líder", top_city_name, top_city_val),
        ])

        with st.expander("Sobre os indicadores"):
            st.markdown(
                """
- **Faturamento:** soma dos valores de venda (`valor_venda`) no recorte selecionado.
- **Vendas:** total de transações registradas (cada linha da base corresponde a uma venda, sem coluna de unidades).
- **Ticket médio:** razão entre faturamento e quantidade de vendas (`Faturamento ÷ Vendas`).
- **Produtos distintos:** quantidade de nomes de produtos únicos (`nome_produto`) comercializados no recorte.
- **Melhor mês (mês/ano):** mês/ano individual com maior faturamento no recorte; já o gráfico **Por mês do calendário** soma cada mês (jan–dez) ao longo dos anos incluídos no filtro.
- **Comparativo (`vs. ano anterior`):** compara períodos equivalentes e sem sobreposição, deslocando o recorte efetivo em exatamente 1 ano (tratando anos bissextos) e respeitando os filtros de estado, categoria e mês. Quando o intervalo ultrapassa 1 ano ou não há base equivalente anterior, a variação não é exibida.
                """
            )

        # Conclusões calculadas dinamicamente sobre o recorte filtrado e auditoria da base
        findings_items = []
        if not segment_sales.empty and revenue > 0:
            if len(segment_sales) > 1:
                top_seg = segment_sales.iloc[0]
                low_seg = segment_sales.iloc[-1]
                findings_items.append(
                    f"<strong>Segmentos:</strong> {html.escape(str(top_seg['segmento_produto']))} responde por "
                    f"<strong>{pct_br(top_seg['valor_venda'] / revenue * 100)}</strong> do faturamento "
                    f"({html.escape(money(top_seg['valor_venda'], 2))}), enquanto "
                    f"{html.escape(str(low_seg['segmento_produto']))} representa "
                    f"<strong>{pct_br(low_seg['valor_venda'] / revenue * 100)}</strong>."
                )
            else:
                only_seg = segment_sales.iloc[0]
                findings_items.append(
                    f"<strong>Segmentos:</strong> o recorte contempla apenas o segmento "
                    f"{html.escape(str(only_seg['segmento_produto']))} (100,0% do faturamento)."
                )

        if "categoria_produto" in filtered_df.columns and "nome_produto" in filtered_df.columns and revenue > 0:
            cat_grp = filtered_df.groupby("categoria_produto", as_index=False)["valor_venda"].sum().sort_values("valor_venda", ascending=False)
            prod_grp = filtered_df.groupby("nome_produto", as_index=False)["valor_venda"].sum().sort_values("valor_venda", ascending=False)
            top_cat = cat_grp.iloc[0]
            top_prod = prod_grp.iloc[0]
            findings_items.append(
                f"<strong>Portfólio:</strong> categoria líder {html.escape(str(top_cat['categoria_produto']))} "
                f"(<strong>{pct_br(top_cat['valor_venda'] / revenue * 100)}</strong>); "
                f"produto líder {html.escape(str(top_prod['nome_produto']))} "
                f"(<strong>{pct_br(top_prod['valor_venda'] / revenue * 100)}</strong>, {html.escape(money(top_prod['valor_venda'], 2))})."
            )

        if not state_sales.empty and revenue > 0:
            top_st = state_sales.iloc[0]
            findings_items.append(
                f"<strong>Concentração geográfica:</strong> {html.escape(str(top_st['estado_loja']))} concentra "
                f"<strong>{pct_br(top_st['valor_venda'] / revenue * 100)}</strong> do faturamento "
                f"({html.escape(money(top_st['valor_venda'], 2))}) entre {len(state_sales)} estado(s) no recorte."
            )

        vals = filtered_df["valor_venda"]
        median_val = float(vals.median())
        p95_val = float(vals.quantile(0.95))
        max_val = float(vals.max())
        mean_median_ratio = (average_ticket / median_val) if median_val > 0 else None
        ratio_txt = f" (média {f'{mean_median_ratio:.1f}'.replace('.', ',')}× maior que a mediana)" if mean_median_ratio else ""
        n_top10 = max(1, int(len(filtered_df) * 0.10))
        top10_share = (filtered_df.nlargest(n_top10, "valor_venda")["valor_venda"].sum() / revenue * 100) if revenue > 0 else 0
        findings_items.append(
            f"<strong>Dispersão e cauda longa:</strong> mediana de <strong>{html.escape(money(median_val, 2))}</strong> "
            f"frente a ticket médio de <strong>{html.escape(money(average_ticket, 2))}</strong>{ratio_txt}; "
            f"os 10% maiores pedidos ({n_top10} venda(s)) somam <strong>{pct_br(top10_share)}</strong> da receita "
            f"(95% até {html.escape(money(p95_val, 2))}; máx. {html.escape(money(max_val, 2))})."
        )

        if filtered_df["ano"].nunique() > 1:
            yr_grp = filtered_df.groupby("ano", as_index=False).agg(fat=("valor_venda", "sum"), qtd=("valor_venda", "count"))
            top_yr_fat = yr_grp.sort_values("fat", ascending=False).iloc[0]
            top_yr_qtd = yr_grp.sort_values("qtd", ascending=False).iloc[0]
            findings_items.append(
                f"<strong>Dinâmica anual:</strong> maior faturamento em <strong>{int(top_yr_fat['ano'])}</strong> "
                f"({html.escape(money(top_yr_fat['fat'], 2))}) e maior volume de vendas em "
                f"<strong>{int(top_yr_qtd['ano'])}</strong> ({int(top_yr_qtd['qtd'])} vendas)."
            )

        if not seller_sales.empty:
            top_rev_seller = seller_sales.iloc[0]
            top_vol_seller = seller_sales.sort_values(["quantidade", "nome_vendedor"], ascending=[False, True]).iloc[0]
            top_rev_ticket = top_rev_seller["valor_venda"] / top_rev_seller["quantidade"] if top_rev_seller["quantidade"] else 0
            if top_rev_seller["nome_vendedor"] == top_vol_seller["nome_vendedor"]:
                findings_items.append(
                    f"<strong>Vendedores:</strong> {html.escape(str(top_rev_seller['nome_vendedor']))} lidera tanto em faturamento "
                    f"({html.escape(money(top_rev_seller['valor_venda'], 2))}) quanto em volume ({int(top_rev_seller['quantidade'])} vendas; "
                    f"ticket médio de {html.escape(money(top_rev_ticket, 2))})."
                )
            else:
                findings_items.append(
                    f"<strong>Vendedores:</strong> {html.escape(str(top_rev_seller['nome_vendedor']))} lidera em faturamento "
                    f"({html.escape(money(top_rev_seller['valor_venda'], 2))} em {int(top_rev_seller['quantidade'])} vendas; "
                    f"ticket de {html.escape(money(top_rev_ticket, 2))}), enquanto "
                    f"{html.escape(str(top_vol_seller['nome_vendedor']))} lidera em volume ({int(top_vol_seller['quantidade'])} vendas)."
                )

        if "cod_loja" in filtered_df.columns and not store_sales.empty:
            store_rev = filtered_df.groupby("cod_loja", as_index=False).agg(fat=("valor_venda", "sum"), qtd=("valor_venda", "count"))
            top_st_rev = store_rev.sort_values(["fat", "cod_loja"], ascending=[False, True]).iloc[0]
            top_st_vol = store_rev.sort_values(["qtd", "cod_loja"], ascending=[False, True]).iloc[0]
            if top_st_rev["cod_loja"] != top_st_vol["cod_loja"]:
                findings_items.append(
                    f"<strong>Lojas:</strong> {html.escape(str(top_st_rev['cod_loja']))} lidera em faturamento "
                    f"({html.escape(money(top_st_rev['fat'], 2))} em {int(top_st_rev['qtd'])} vendas), enquanto "
                    f"{html.escape(str(top_st_vol['cod_loja']))} lidera em volume ({int(top_st_vol['qtd'])} vendas; "
                    f"{html.escape(money(top_st_vol['fat'], 2))})."
                )

        if len(monthly) >= 3:
            c_df = monthly[["Faturamento", "Quantidade", "Ticket"]].corr()
            r_qf = c_df.loc["Quantidade", "Faturamento"]
            r_tf = c_df.loc["Ticket", "Faturamento"]
            r_qf_txt = "indefinida" if pd.isna(r_qf) else f"{r_qf:.2f}".replace(".", ",")
            r_tf_txt = "indefinida" if pd.isna(r_tf) else f"{r_tf:.2f}".replace(".", ",")
            findings_items.append(
                f"<strong>Correlação mensal (n = {len(monthly)}):</strong> entre quantidade e faturamento é "
                f"<strong>r = {r_qf_txt}</strong> e entre ticket médio e faturamento é <strong>r = {r_tf_txt}</strong>."
            )
        else:
            findings_items.append(
                f"<strong>Correlação mensal:</strong> apenas {len(monthly)} mês(es) com vendas no recorte — insuficiente para cálculo robusto."
            )

        years_span = sorted(df["ano"].unique().tolist())
        cod_prod_uniques = int(df["cod_produto"].nunique()) if "cod_produto" in df.columns else 0
        nome_prod_uniques = int(df["nome_produto"].nunique()) if "nome_produto" in df.columns else 0
        with st.expander("Resultados da análise e limitações"):
            st.markdown(
                f"""
                <div class="notes-grid">
                  <div class="notes-col">
                    <h4>Principais resultados (recorte atual)</h4>
                    <ul>{"".join(f"<li>{item}</li>" for item in findings_items)}</ul>
                  </div>
                  <div class="notes-col">
                    <h4>Limitações e qualidade dos dados</h4>
                    <ul>
                      <li><strong>Assimetria e valores extremos:</strong> transações de alto valor elevam a média acima da mediana; avalie ambos em conjunto.</li>
                      <li><strong>Cobertura temporal da base:</strong> {min_date.strftime('%d/%m/%Y')} a {max_date.strftime('%d/%m/%Y')} ({len(years_span)} anos; {max(years_span)} encerra em {max_date.strftime('%d/%m/%Y')}).</li>
                      <li><strong>Granularidade:</strong> cada linha representa 1 transação ({cod_prod_uniques} códigos <code>cod_produto</code> únicos para {nome_prod_uniques} nomes de produtos); não há coluna de quantidade de itens vendidos.</li>
                      <li><strong>Nomenclatura de produtos:</strong> existem grafias distintas na base original (ex.: <code>Micro-Ondas</code> e <code>Forno-Micro-Ondas</code>; <code>Morotola Moto G5</code>), preservadas sem fusão automática.</li>
                      <li><strong>Correlação descritiva:</strong> na base completa, séries anuais têm apenas {len(years_span)} observações; as correlações usam meses com vendas (n = {len(monthly)} no recorte) e não implicam causalidade.</li>
                      <li><strong>Integridade da base:</strong> {audit_stats['valid_rows']} registros válidos de {audit_stats['raw_rows']} linhas ({audit_stats['dropped_invalid']} inválidos, {audit_stats['exact_duplicates']} duplicatas exatas, {audit_stats['non_positive_values']} valores ≤ 0); sem dados de custos, margens ou clientes.</li>
                    </ul>
                  </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

        st.markdown("### Faturamento")
        left, right = st.columns([1.6, 1])
        with left:
            with st.container(border=True):
                cal_sub = (
                    "faturamento mensal no recorte"
                    if filtered_df["ano"].nunique() <= 1
                    else "faturamento acumulado por mês do calendário (soma dos anos)"
                )
                card_header("Por mês do calendário", cal_sub)
                if not cal_monthly.empty:
                    fig = px.bar(
                        cal_monthly,
                        x="mes_abrev",
                        y="Faturamento",
                        custom_data=["mes_nome", "Quantidade", "Ocorrencias"],
                        labels={"mes_abrev": "", "Faturamento": "Faturamento (R$)"},
                    )
                    fig.update_traces(
                        marker_color=CHART_PRIMARY,
                        hovertemplate="<b>%{customdata[0]}</b><br>Faturamento: R$ %{y:,.2f}<br>Vendas: %{customdata[1]}<br>Anos no recorte: %{customdata[2]}<extra></extra>",
                    )
                    chart_theme(fig, 340, legend=False, margin=dict(l=8, r=8, t=12, b=8))
                    fig.update_yaxes(tickprefix="R$ ", tickformat=",.0f", title=None)
                    fig.update_xaxes(title=None)
                    render_chart(fig)
        with right:
            with st.container(border=True):
                card_header("Por segmento", "participação no faturamento")
                if not segment_sales.empty:
                    fig = px.pie(
                        segment_sales,
                        names="segmento_produto",
                        values="valor_venda",
                        hole=0.64,
                        color_discrete_sequence=CHART_PALETTE,
                    )
                    fig.update_traces(
                        textposition="inside",
                        textinfo="percent",
                        textfont=dict(color="#FFFFFF", size=12),
                        marker=dict(line=dict(color=SURFACE, width=2)),
                    )
                    chart_theme(fig, 340, margin=dict(l=8, r=8, t=36, b=8))
                    fig.add_annotation(
                        text=f"<b>{money(revenue)}</b><br><span style='font-size:11px;color:{MUTED}'>total</span>",
                        x=0.5,
                        y=0.5,
                        showarrow=False,
                        font=dict(color=TEXT, size=14),
                    )
                    render_chart(fig)

        st.markdown("### Evolução mensal")
        c1, c2 = st.columns(2)
        with c1:
            with st.container(border=True):
                card_header("Volume de vendas", "transações por mês")
                if not monthly_series.empty:
                    fig = px.bar(monthly_series, x="ano_mes", y="Quantidade", labels={"ano_mes": "", "Quantidade": "Vendas"})
                    fig.update_traces(marker_color=CHART_PRIMARY)
                    chart_theme(fig, 300, legend=False, margin=dict(l=8, r=8, t=12, b=8))
                    fig.update_yaxes(title=None)
                    fig.update_xaxes(title=None)
                    render_chart(fig)
        with c2:
            with st.container(border=True):
                card_header("Ticket médio", "evolução nos meses com venda")
                if not monthly_series.empty:
                    fig = px.line(
                        monthly_series,
                        x="ano_mes",
                        y="Ticket",
                        markers=True,
                        labels={"ano_mes": "", "Ticket": "Ticket médio (R$)"},
                    )
                    fig.update_traces(line_color=TEAL, marker_color=TEAL, line_width=2.5, connectgaps=False)
                    chart_theme(fig, 300, legend=False, margin=dict(l=8, r=8, t=12, b=8))
                    fig.update_yaxes(tickprefix="R$ ", tickformat=",.0f", title=None)
                    fig.update_xaxes(title=None)
                    render_chart(fig)


# -----------------------------------------------------------------------------
# PAGE: SALES ANALYSIS
# -----------------------------------------------------------------------------
elif page == "Análise de Vendas":
    show_kpis()
    if filtered_df.empty:
        empty_state()
    else:
        st.markdown("### Desempenho temporal e portfólio")
        c1, c2 = st.columns(2)
        with c1:
            with st.container(border=True):
                card_header("Faturamento mensal", "série histórica no recorte")
                if not monthly_series.empty:
                    fig = px.bar(monthly_series, x="ano_mes", y="Faturamento", labels={"ano_mes": "", "Faturamento": "Faturamento (R$)"})
                    bar_kwargs = {"marker_color": CHART_PRIMARY}
                    if len(monthly_series) <= 12:
                        bar_kwargs.update(
                            text=monthly_series["Faturamento"].map(lambda v: money(v) if v > 0 else ""),
                            textposition="outside",
                            textfont=dict(color=TEXT, size=11),
                            cliponaxis=False,
                        )
                    fig.update_traces(**bar_kwargs)
                    chart_theme(fig, 350, legend=False, margin=dict(l=8, r=8, t=16, b=8))
                    fig.update_yaxes(tickprefix="R$ ", tickformat=",.0f", title=None)
                    fig.update_xaxes(title=None)
                    if len(monthly_series) <= 12:
                        max_rev = monthly_series["Faturamento"].max()
                        fig.update_yaxes(range=[0, max_rev * 1.15 if max_rev > 0 else 1])
                    render_chart(fig)
        with c2:
            with st.container(border=True):
                card_header("Quantidade de vendas", "transações por mês")
                if not monthly_series.empty:
                    fig = px.bar(monthly_series, x="ano_mes", y="Quantidade", labels={"ano_mes": "", "Quantidade": "Vendas"})
                    fig.update_traces(marker_color=SLATE_BAR)
                    chart_theme(fig, 350, legend=False, margin=dict(l=8, r=8, t=16, b=8))
                    fig.update_yaxes(title=None)
                    fig.update_xaxes(title=None)
                    render_chart(fig)

        c3, c4 = st.columns(2)
        with c3:
            with st.container(border=True):
                card_header("Faturamento por categoria", "distribuição por linha de produto")
                if "categoria_produto" in filtered_df.columns:
                    cat = filtered_df.groupby("categoria_produto", as_index=False)["valor_venda"].sum().sort_values("valor_venda", ascending=False)
                    fig = px.bar(cat, x="valor_venda", y="categoria_produto", orientation="h", labels={"valor_venda": "Faturamento (R$)", "categoria_produto": ""})
                    fig.update_traces(marker_color=CHART_PRIMARY)
                    chart_theme(fig, 350, legend=False, margin=dict(l=8, r=16, t=12, b=8))
                    style_horizontal_bar(fig, cat["valor_venda"].max() if not cat.empty else 0, cat["valor_venda"].map(money))
                    render_chart(fig)
        with c4:
            with st.container(border=True):
                card_header("Top 10 produtos", "maior faturamento acumulado")
                if "nome_produto" in filtered_df.columns:
                    products = filtered_df.groupby("nome_produto", as_index=False)["valor_venda"].sum().sort_values("valor_venda", ascending=False).head(10)
                    fig = px.bar(products, x="valor_venda", y="nome_produto", orientation="h", labels={"valor_venda": "Faturamento (R$)", "nome_produto": ""})
                    fig.update_traces(marker_color=TEAL)
                    chart_theme(fig, 350, legend=False, margin=dict(l=8, r=16, t=12, b=8))
                    style_horizontal_bar(fig, products["valor_venda"].max() if not products.empty else 0, products["valor_venda"].map(money))
                    render_chart(fig)


# -----------------------------------------------------------------------------
# PAGE: SALES PERFORMANCE
# -----------------------------------------------------------------------------
elif page == "Performance Comercial":
    show_kpis()
    if filtered_df.empty:
        empty_state()
    else:
        st.markdown("### Vendedores e lojas")
        c1, c2 = st.columns(2)
        with c1:
            with st.container(border=True):
                card_header("Faturamento por vendedor", "receita acumulada no recorte")
                if not seller_sales.empty:
                    fig = px.bar(
                        seller_sales,
                        x="valor_venda",
                        y="nome_vendedor",
                        orientation="h",
                        labels={"valor_venda": "Faturamento (R$)", "nome_vendedor": ""},
                    )
                    fig.update_traces(marker_color=CHART_PRIMARY)
                    chart_theme(fig, max(350, 36 * len(seller_sales)), legend=False, margin=dict(l=8, r=16, t=12, b=8))
                    style_horizontal_bar(fig, seller_sales["valor_venda"].max(), seller_sales["valor_venda"].map(money))
                    render_chart(fig)
        with c2:
            with st.container(border=True):
                card_header("Vendas por loja", "transações no recorte")
                if not store_sales.empty:
                    store_sorted = store_sales.sort_values("Quantidade", ascending=True)
                    fig = px.bar(
                        store_sorted,
                        x="Quantidade",
                        y="cod_loja",
                        orientation="h",
                        labels={"cod_loja": "", "Quantidade": "Quantidade de vendas"},
                    )
                    fig.update_traces(
                        marker_color=SLATE_BAR,
                        text=store_sorted["Quantidade"],
                        textposition="outside",
                        textfont=dict(color=TEXT, size=11),
                        cliponaxis=False,
                    )
                    chart_theme(fig, max(350, 30 * len(store_sorted)), legend=False, margin=dict(l=8, r=16, t=12, b=8))
                    max_store_q = store_sorted["Quantidade"].max()
                    fig.update_yaxes(title=None)
                    fig.update_xaxes(title=None, range=[0, max_store_q * 1.15 if max_store_q > 0 else 1])
                    render_chart(fig)

        if not seller_sales.empty:
            st.markdown("### Ranking de vendedores")
            ranking = seller_sales.copy()
            ranking["Participação"] = ranking["valor_venda"] / revenue * 100 if revenue else 0
            ranking = ranking.rename(columns={"nome_vendedor": "Vendedor", "valor_venda": "Faturamento"})
            ranking["Faturamento"] = ranking["Faturamento"].map(money)
            ranking["Participação"] = ranking["Participação"].map(lambda x: f"{x:.1f}%")
            ranking.insert(0, "Posição", range(1, len(ranking) + 1))
            render_ranking_table(ranking)


# -----------------------------------------------------------------------------
# PAGE: EXPLORATORY DATA
# -----------------------------------------------------------------------------
elif page == "Exploração de Dados":
    show_kpis()
    if filtered_df.empty:
        empty_state()
    else:
        st.markdown("### Correlação e dispersão mensal")
        if len(monthly) >= 3:
            c1, c2 = st.columns([1.05, 1.35])
            with c1:
                with st.container(border=True):
                    card_header("Correlação", f"meses com vendas no recorte (n = {len(monthly)})")
                    corr_df = monthly[["Faturamento", "Quantidade", "Ticket"]].corr()
                    fig = go.Figure(data=go.Heatmap(
                        z=corr_df.values,
                        x=corr_df.columns,
                        y=corr_df.index,
                        zmin=-1,
                        zmax=1,
                        colorscale=[[0, HEAT_NEG], [0.5, HEAT_MID], [1, HEAT_POS]],
                        showscale=False,
                    ))
                    text_threshold = 0.4
                    for linha in corr_df.index:
                        for coluna in corr_df.columns:
                            valor = corr_df.loc[linha, coluna]
                            cell_text = "—" if pd.isna(valor) else f"{valor:.2f}".replace(".", ",")
                            is_strong = False if pd.isna(valor) else abs(valor) >= text_threshold
                            fig.add_annotation(
                                x=coluna,
                                y=linha,
                                text=cell_text,
                                showarrow=False,
                                font=dict(
                                    color="#FFFFFF" if is_strong else TEXT,
                                    size=13,
                                ),
                            )
                    chart_theme(fig, 330, legend=False, margin=dict(l=8, r=8, t=12, b=8))
                    fig.update_xaxes(title=None)
                    fig.update_yaxes(title=None, autorange="reversed")
                    render_chart(fig)
                    note_txt = "Perto de 1 as variáveis sobem juntas; perto de -1 caminham em direções opostas; perto de 0 não há relação linear."
                    if len(monthly) < 12:
                        note_txt += f" Amostra reduzida (n = {len(monthly)} meses); interpretar apenas de forma descritiva."
                    st.caption(note_txt)

            with c2:
                with st.container(border=True):
                    card_header("Volume vs. Faturamento e Ticket médio", "observações mensais com tendência linear")
                    s1, s2 = st.columns(2)
                    with s1:
                        fig = px.scatter(
                            monthly,
                            x="Quantidade",
                            y="Faturamento",
                            labels={"Quantidade": "Vendas", "Faturamento": "Faturamento (R$)"},
                        )
                        fig.update_traces(marker=dict(color=CHART_PRIMARY, size=8, opacity=0.85))
                        add_linear_trend(fig, monthly["Quantidade"], monthly["Faturamento"], CHART_PRIMARY)
                        chart_theme(fig, 345, legend=False, margin=dict(l=8, r=8, t=12, b=8))
                        fig.update_yaxes(tickprefix="R$ ", tickformat=",.0f")
                        render_chart(fig)
                    with s2:
                        fig = px.scatter(
                            monthly,
                            x="Quantidade",
                            y="Ticket",
                            labels={"Quantidade": "Vendas", "Ticket": "Ticket médio (R$)"},
                        )
                        fig.update_traces(marker=dict(color=TEAL, size=8, opacity=0.85))
                        add_linear_trend(fig, monthly["Quantidade"], monthly["Ticket"], TEAL)
                        chart_theme(fig, 345, legend=False, margin=dict(l=8, r=8, t=12, b=8))
                        fig.update_yaxes(tickprefix="R$ ", tickformat=",.0f")
                        render_chart(fig)
        else:
            st.info("Selecione um período com pelo menos três meses com vendas para exibir a correlação.")

        st.markdown("### Dados")
        with st.expander(f"Ver as {number(len(filtered_df))} vendas do recorte", expanded=True):
            render_data_table(filtered_df)
            csv = filtered_df.to_csv(index=False).encode("utf-8-sig")
            st.download_button("Baixar CSV", data=csv, file_name="vendas_filtradas.csv", mime="text/csv")


# -----------------------------------------------------------------------------
# FOOTER
# -----------------------------------------------------------------------------
st.divider()
st.caption(f"Dados de {min_date.strftime('%d/%m/%Y')} a {max_date.strftime('%d/%m/%Y')} · {number(len(df))} registros na base · {DATA_PATH.name}")
