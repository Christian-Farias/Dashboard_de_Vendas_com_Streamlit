import io
from pathlib import Path

import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

# -----------------------------------------------------------------------------
# CONFIGURATION
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="Dashboard de Vendas",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Palette
BG = "#0B0D12"
SURFACE = "#171A22"
SURFACE_2 = "#1D212B"
BORDER = "#292E39"
TEXT = "#F4F5F7"
MUTED = "#A1A7B3"
ACCENT = "#7773FF"
ACCENT_2 = "#43B9F5"
GREEN = "#39D9A2"
RED = "#FF6B78"
ORANGE = "#FFB86B"

MONTHS = [
    "janeiro", "fevereiro", "março", "abril", "maio", "junho",
    "julho", "agosto", "setembro", "outubro", "novembro", "dezembro",
]

MONTH_MAP = {i: month for i, month in enumerate(MONTHS, start=1)}

# -----------------------------------------------------------------------------
# STYLE
# -----------------------------------------------------------------------------
st.markdown(
    f"""
    <style>
      :root {{ color-scheme: dark; }}
      .stApp {{ background: {BG}; color: {TEXT}; }}
      [data-testid="stHeader"] {{ background: rgba(11,13,18,0.9); }}
      [data-testid="stSidebar"] {{ background: #151821; border-right: 1px solid {BORDER}; }}
      [data-testid="stSidebar"] > div:first-child {{ padding-top: 1.4rem; }}
      h1, h2, h3 {{ letter-spacing: -0.025em; }}
      h1 {{ font-weight: 750 !important; }}
      h2, h3 {{ font-weight: 650 !important; }}
      p, label, .stMarkdown {{ color: {TEXT}; }}
      div[data-testid="stMetric"] {{
        background: {SURFACE}; border: 1px solid {BORDER};
        padding: 18px 20px; border-radius: 14px;
      }}
      div[data-testid="stMetricLabel"] {{ color: {MUTED} !important; }}
      div[data-testid="stMetricValue"] {{ color: {TEXT} !important; font-weight: 750; }}
      div[data-testid="stMetricDelta"] {{ font-size: 0.85rem; }}
      div[data-testid="stVerticalBlockBorderWrapper"] {{ border-color: {BORDER} !important; }}
      .section-kicker {{ color: {MUTED}; font-size: 0.82rem; text-transform: uppercase; letter-spacing: .09em; }}
      .insight-card {{
        background: {SURFACE}; border: 1px solid {BORDER}; border-radius: 14px;
        padding: 16px 18px; min-height: 115px;
      }}
      .insight-title {{ color: {TEXT}; font-size: 0.98rem; font-weight: 650; margin-bottom: 6px; }}
      .insight-text {{ color: {MUTED}; font-size: 0.91rem; line-height: 1.5; }}
      .small-note {{ color: {MUTED}; font-size: .84rem; }}
      .stButton > button, .stDownloadButton > button {{
        border-radius: 9px; border: 1px solid {BORDER}; background: {SURFACE_2}; color: {TEXT};
      }}
      .stButton > button:hover, .stDownloadButton > button:hover {{
        border-color: {ACCENT}; color: white; background: #26283B;
      }}
      div[data-baseweb="select"] > div, div[data-testid="stDateInput"] input {{
        background-color: {SURFACE}; border-radius: 9px;
      }}
      hr {{ border-color: {BORDER}; }}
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


def chart_theme(fig, height=360, legend=True):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter, Arial, sans-serif", color=TEXT, size=12),
        height=height,
        margin=dict(l=12, r=12, t=35, b=12),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0) if legend else None,
        hoverlabel=dict(bgcolor=SURFACE, bordercolor=BORDER, font_color=TEXT),
    )
    fig.update_xaxes(showgrid=False, zeroline=False, linecolor=BORDER)
    fig.update_yaxes(gridcolor=BORDER, zeroline=False, linecolor=BORDER)
    return fig


def empty_state(message="Não há dados para exibir com os filtros selecionados."):
    st.info(message)



def insight_card(title, description, icon="•"):
    st.markdown(
        f"""<div class="insight-card"><div class="insight-title">{icon} &nbsp;{title}</div>
        <div class="insight-text">{description}</div></div>""",
        unsafe_allow_html=True,
    )


def clean_data(raw):
    df = raw.copy()
    required = ["data_venda", "valor_venda"]
    missing = [col for col in required if col not in df.columns]
    if missing:
        raise ValueError("Colunas obrigatórias ausentes: " + ", ".join(missing))

    df["data_venda"] = pd.to_datetime(df["data_venda"], errors="coerce")
    df["valor_venda"] = pd.to_numeric(df["valor_venda"], errors="coerce")
    df = df.dropna(subset=["data_venda", "valor_venda"]).copy()
    df["ano"] = df["data_venda"].dt.year
    df["mes"] = df["data_venda"].dt.month
    df["mes_nome"] = df["mes"].map(MONTH_MAP)
    df["ano_mes"] = df["data_venda"].dt.to_period("M").astype(str)
    return df


def apply_filters(df, start_date, end_date, states, categories, year, month):
    filtered = df.copy()
    filtered = filtered[
        (filtered["data_venda"].dt.date >= start_date)
        & (filtered["data_venda"].dt.date <= end_date)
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


def make_monthly(filtered):
    if filtered.empty:
        return pd.DataFrame(columns=["ano_mes", "Faturamento", "Quantidade", "Ticket"])
    grouped = filtered.groupby("ano_mes").agg(
        Faturamento=("valor_venda", "sum"),
        Quantidade=("valor_venda", "count"),
    ).reset_index().sort_values("ano_mes")
    grouped["Ticket"] = grouped["Faturamento"] / grouped["Quantidade"].replace(0, pd.NA)
    return grouped


# -----------------------------------------------------------------------------
# DATA LOAD
# -----------------------------------------------------------------------------
st.sidebar.markdown("# Dashboard de Vendas")
st.sidebar.caption("Exploração e análise de desempenho comercial")
st.sidebar.divider()
st.sidebar.markdown("### Fonte de dados")
uploaded_file = st.sidebar.file_uploader("Carregar planilha Excel", type=["xlsx", "xls"])



try:
    if uploaded_file is not None:
        raw_df = pd.read_excel(uploaded_file)
        file_label = uploaded_file.name
    else:
        default_path = Path("dataset_vendas.xlsx")
        if not default_path.exists():
            st.error("Arquivo dataset_vendas.xlsx não encontrado. Envie sua planilha pelo painel lateral.")
            st.stop()
        raw_df = pd.read_excel(default_path)
        file_label = default_path.name
    df = clean_data(raw_df)
except Exception as exc:
    st.error(f"Não foi possível carregar/organizar os dados: {exc}")
    st.stop()


# -----------------------------------------------------------------------------
# SIDEBAR FILTERS
# -----------------------------------------------------------------------------
st.sidebar.markdown("### Filtros")
min_date = df["data_venda"].min().date()
max_date = df["data_venda"].max().date()

selected_dates = st.sidebar.date_input(
    "Período",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date,
)
if isinstance(selected_dates, (tuple, list)) and len(selected_dates) == 2:
    start_date, end_date = selected_dates
else:
    start_date, end_date = min_date, max_date

states_options = sorted(df["estado_loja"].dropna().unique().tolist()) if "estado_loja" in df.columns else []
category_options = sorted(df["categoria_produto"].dropna().unique().tolist()) if "categoria_produto" in df.columns else []
selected_states = st.sidebar.multiselect("Estado", states_options)
selected_categories = st.sidebar.multiselect("Categoria", category_options)
years = sorted(df["ano"].dropna().unique().tolist())
selected_year = st.sidebar.selectbox("Ano", ["Todos"] + years)
selected_month = st.sidebar.selectbox("Mês", ["Todos"] + MONTHS)

if st.sidebar.button("Limpar filtros", use_container_width=True):
    st.rerun()

filtered_df = apply_filters(
    df, start_date, end_date, selected_states, selected_categories, selected_year, selected_month
)

st.sidebar.divider()
st.sidebar.caption(f"Arquivo: {file_label}")
st.sidebar.caption(f"{len(filtered_df):,} registros encontrados".replace(",", "."))

# -----------------------------------------------------------------------------
# HEADER / NAVIGATION
# -----------------------------------------------------------------------------
st.markdown("<div class='section-kicker'>Business intelligence · Vendas</div>", unsafe_allow_html=True)
st.title("Dashboard de Vendas")
st.caption(f"Período selecionado: {start_date.strftime('%d/%m/%Y')} — {end_date.strftime('%d/%m/%Y')}")
page = st.radio(
    "Navegação",
    ["Visão Geral", "Análise de Vendas", "Performance Comercial", "Exploração de Dados"],
    horizontal=True,
    label_visibility="collapsed",
)
st.divider()


# -----------------------------------------------------------------------------
# METRICS + COMMON DATA
# -----------------------------------------------------------------------------
revenue = filtered_df["valor_venda"].sum() if not filtered_df.empty else 0
sales_count = len(filtered_df)
average_ticket = filtered_df["valor_venda"].mean() if sales_count else 0
product_count = filtered_df["nome_produto"].nunique() if "nome_produto" in filtered_df.columns and not filtered_df.empty else 0
monthly = make_monthly(filtered_df)

# Helper groups, created once and used on page sections
if not filtered_df.empty:
    if "nome_vendedor" in filtered_df.columns:
        seller_sales = filtered_df.groupby("nome_vendedor", as_index=False)["valor_venda"].sum().sort_values("valor_venda", ascending=False)
    else:
        seller_sales = pd.DataFrame(columns=["nome_vendedor", "valor_venda"])
    if "cod_loja" in filtered_df.columns:
        store_sales = filtered_df.groupby("cod_loja").size().reset_index(name="Quantidade").sort_values("Quantidade", ascending=False)
    else:
        store_sales = pd.DataFrame(columns=["cod_loja", "Quantidade"])
    if "segmento_produto" in filtered_df.columns:
        segment_sales = filtered_df.groupby("segmento_produto", as_index=False)["valor_venda"].sum().sort_values("valor_venda", ascending=False)
    else:
        segment_sales = pd.DataFrame(columns=["segmento_produto", "valor_venda"])
else:
    seller_sales = pd.DataFrame(columns=["nome_vendedor", "valor_venda"])
    store_sales = pd.DataFrame(columns=["cod_loja", "Quantidade"])
    segment_sales = pd.DataFrame(columns=["segmento_produto", "valor_venda"])


def show_kpis():
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Faturamento", money(revenue))
    c2.metric("Quantidade de vendas", number(sales_count))
    c3.metric("Ticket médio", money(average_ticket))
    c4.metric("Produtos distintos", number(product_count))


# -----------------------------------------------------------------------------
# PAGE: OVERVIEW
# -----------------------------------------------------------------------------
if page == "Visão Geral":
    st.markdown("### Resumo executivo")
    show_kpis()

    if filtered_df.empty:
        empty_state()
    else:
        st.markdown("### Desempenho no período")
        left, right = st.columns([1.65, 1])
        with left:
            if not monthly.empty:
                fig = px.line(monthly, x="ano_mes", y="Faturamento", markers=True,
                              labels={"ano_mes": "Mês", "Faturamento": "Faturamento (R$)"})
                fig.update_traces(line_color=ACCENT_2, marker_color=ACCENT_2, line_width=3)
                chart_theme(fig, 390, legend=False)
                fig.update_yaxes(tickprefix="R$ ", tickformat=",.0f")
                st.plotly_chart(fig, use_container_width=True)
        with right:
            if not segment_sales.empty:
                fig = px.pie(segment_sales, names="segmento_produto", values="valor_venda", hole=0.68)
                fig.update_traces(textposition="outside", marker=dict(line=dict(color=BG, width=2)))
                chart_theme(fig, 390)
                st.plotly_chart(fig, use_container_width=True)

        st.markdown("### Outros indicadores")
        c1, c2 = st.columns(2)
        with c1:
            if not monthly.empty:
                fig = px.bar(monthly, x="ano_mes", y="Quantidade", labels={"ano_mes": "Mês", "Quantidade": "Vendas"})
                fig.update_traces(marker_color=ACCENT, text=monthly["Quantidade"], textposition="outside")
                chart_theme(fig, 330, legend=False)
                st.plotly_chart(fig, use_container_width=True)
        with c2:
            if not monthly.empty:
                fig = px.line(monthly, x="ano_mes", y="Ticket", markers=True,
                              labels={"ano_mes": "Mês", "Ticket": "Ticket médio (R$)"})
                fig.update_traces(line_color=GREEN, marker_color=GREEN, line_width=3)
                chart_theme(fig, 330, legend=False)
                fig.update_yaxes(tickprefix="R$ ", tickformat=",.0f")
                st.plotly_chart(fig, use_container_width=True)

        st.markdown("### Insights do período")
        i1, i2, i3 = st.columns(3)
        with i1:
            if not monthly.empty:
                peak = monthly.loc[monthly["Faturamento"].idxmax()]
                insight_card("Maior faturamento mensal", f"O maior faturamento mensal foi em {peak['ano_mes']}, com {money(peak['Faturamento'])}.", "↗")
            else:
                insight_card("Faturamento", "Não há dados suficientes para identificar o melhor mês.")
        with i2:
            if not segment_sales.empty:
                best_segment = segment_sales.iloc[0]
                share = (best_segment["valor_venda"] / revenue * 100) if revenue else 0
                insight_card("Segmento líder", f"{best_segment['segmento_produto']} representa {share:.1f}% do faturamento do período.", "◈")
            else:
                insight_card("Segmentos", "Não há dados de segmento para este recorte.")
        with i3:
            if not seller_sales.empty:
                top_seller = seller_sales.iloc[0]
                insight_card("Destaque comercial", f"{top_seller['nome_vendedor']} lidera o faturamento, com {money(top_seller['valor_venda'])}.", "★")
            else:
                insight_card("Vendedores", "Não há dados de vendedores para este recorte.")

# -----------------------------------------------------------------------------
# PAGE: SALES ANALYSIS
# -----------------------------------------------------------------------------
elif page == "Análise de Vendas":
    st.markdown("### Análise de vendas")
    show_kpis()
    if filtered_df.empty:
        empty_state()
    else:
        c1, c2 = st.columns(2)
        with c1:
            if not monthly.empty:
                fig = px.bar(monthly, x="ano_mes", y="Faturamento", labels={"ano_mes": "Mês", "Faturamento": "Faturamento (R$)"})
                fig.update_traces(marker_color=ACCENT, text=monthly["Faturamento"].map(lambda v: money(v)), textposition="outside")
                chart_theme(fig, 400, legend=False)
                fig.update_yaxes(tickprefix="R$ ", tickformat=",.0f")
                st.plotly_chart(fig, use_container_width=True)
        with c2:
            if not monthly.empty:
                fig = px.bar(monthly, x="ano_mes", y="Quantidade", labels={"ano_mes": "Mês", "Quantidade": "Quantidade de vendas"})
                fig.update_traces(marker_color=ACCENT_2)
                chart_theme(fig, 400, legend=False)
                st.plotly_chart(fig, use_container_width=True)

        c3, c4 = st.columns(2)
        with c3:
            if "categoria_produto" in filtered_df.columns:
                cat = filtered_df.groupby("categoria_produto", as_index=False)["valor_venda"].sum().sort_values("valor_venda", ascending=False)
                fig = px.bar(cat, x="valor_venda", y="categoria_produto", orientation="h", labels={"valor_venda": "Faturamento (R$)", "categoria_produto": "Categoria"})
                fig.update_traces(marker_color=ACCENT, text=cat["valor_venda"].map(money), textposition="outside")
                chart_theme(fig, 380, legend=False)
                fig.update_yaxes(categoryorder="total ascending")
                fig.update_xaxes(tickprefix="R$ ", tickformat=",.0f")
                st.plotly_chart(fig, use_container_width=True)
        with c4:
            if "nome_produto" in filtered_df.columns:
                products = filtered_df.groupby("nome_produto", as_index=False)["valor_venda"].sum().sort_values("valor_venda", ascending=False).head(10)
                fig = px.bar(products, x="valor_venda", y="nome_produto", orientation="h", labels={"valor_venda": "Faturamento (R$)", "nome_produto": "Produto"})
                fig.update_traces(marker_color=ACCENT_2, text=products["valor_venda"].map(money), textposition="outside")
                chart_theme(fig, 380, legend=False)
                fig.update_yaxes(categoryorder="total ascending")
                fig.update_xaxes(tickprefix="R$ ", tickformat=",.0f")
                st.plotly_chart(fig, use_container_width=True)

# -----------------------------------------------------------------------------
# PAGE: SALES PERFORMANCE
# -----------------------------------------------------------------------------
elif page == "Performance Comercial":
    st.markdown("### Performance comercial")
    show_kpis()
    if filtered_df.empty:
        empty_state()
    else:
        c1, c2 = st.columns(2)
        with c1:
            if not seller_sales.empty:
                fig = px.bar(seller_sales, x="valor_venda", y="nome_vendedor", orientation="h",
                             labels={"valor_venda": "Faturamento (R$)", "nome_vendedor": "Vendedor"})
                fig.update_traces(marker_color=ACCENT, text=seller_sales["valor_venda"].map(money), textposition="outside")
                chart_theme(fig, max(360, 35 * len(seller_sales)), legend=False)
                fig.update_yaxes(categoryorder="total ascending")
                fig.update_xaxes(tickprefix="R$ ", tickformat=",.0f")
                st.plotly_chart(fig, use_container_width=True)
        with c2:
            if not store_sales.empty:
                fig = px.bar(store_sales, x="cod_loja", y="Quantidade", labels={"cod_loja": "Loja", "Quantidade": "Quantidade de vendas"})
                fig.update_traces(marker_color=ACCENT_2, text=store_sales["Quantidade"], textposition="outside")
                chart_theme(fig, 400, legend=False)
                st.plotly_chart(fig, use_container_width=True)

        if not seller_sales.empty:
            st.markdown("### Ranking de vendedores")
            ranking = seller_sales.copy()
            ranking["Participação"] = ranking["valor_venda"] / revenue * 100 if revenue else 0
            ranking = ranking.rename(columns={"nome_vendedor": "Vendedor", "valor_venda": "Faturamento"})
            ranking["Faturamento"] = ranking["Faturamento"].map(money)
            ranking["Participação"] = ranking["Participação"].map(lambda x: f"{x:.1f}%")
            ranking.insert(0, "Posição", range(1, len(ranking) + 1))
            st.dataframe(ranking, hide_index=True, use_container_width=True)

# -----------------------------------------------------------------------------
# PAGE: EXPLORATORY DATA
# -----------------------------------------------------------------------------
elif page == "Exploração de Dados":
    st.markdown("### Exploração de dados")
    show_kpis()
    if filtered_df.empty:
        empty_state()
    else:
        # Monthly observations are used to avoid correlations based on only a few annual points.
        if len(monthly) >= 2:
            corr_df = monthly[["Faturamento", "Quantidade", "Ticket"]].corr()
            fig = go.Figure(data=go.Heatmap(
                z=corr_df.values,
                x=corr_df.columns,
                y=corr_df.index,
                zmin=-1,
                zmax=1,
                colorscale=[[0, "#2563EB"], [0.5, "#F3F4F6"], [1, "#EF4444"]],
                text=corr_df.round(2).values,
                texttemplate="%{text}",
                colorbar=dict(title="Correlação"),
            ))
            chart_theme(fig, 430, legend=False)
            fig.update_layout(title="Matriz de correlação mensal")
            st.plotly_chart(fig, use_container_width=True)
            st.caption("A correlação é calculada sobre os meses do recorte selecionado. Correlação não implica causalidade.")

            c1, c2 = st.columns(2)
            with c1:
                fig = px.scatter(monthly, x="Quantidade", y="Faturamento", trendline="ols",
                                labels={"Quantidade": "Quantidade de vendas", "Faturamento": "Faturamento (R$)"})
                fig.update_traces(marker=dict(color=ACCENT_2, size=10, opacity=0.8))
                chart_theme(fig, 360, legend=False)
                fig.update_yaxes(tickprefix="R$ ", tickformat=",.0f")
                st.plotly_chart(fig, use_container_width=True)
            with c2:
                fig = px.scatter(monthly, x="Quantidade", y="Ticket", trendline="ols",
                                labels={"Quantidade": "Quantidade de vendas", "Ticket": "Ticket médio (R$)"})
                fig.update_traces(marker=dict(color=GREEN, size=10, opacity=0.8))
                chart_theme(fig, 360, legend=False)
                fig.update_yaxes(tickprefix="R$ ", tickformat=",.0f")
                st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("Selecione um período com pelo menos dois meses de dados para exibir a correlação.")

        st.markdown("### Dados filtrados")
        st.dataframe(filtered_df, use_container_width=True, hide_index=True)
        csv = filtered_df.to_csv(index=False).encode("utf-8-sig")
        st.download_button("Exportar dados filtrados (CSV)", data=csv, file_name="vendas_filtradas.csv", mime="text/csv")

# -----------------------------------------------------------------------------
# FOOTER
# -----------------------------------------------------------------------------
st.divider()
st.caption("Dashboard de Vendas · Desenvolvido com Python, Streamlit, Pandas e Plotly")
