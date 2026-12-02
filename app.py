"""Dashboard de Vendas — aplicação Streamlit.

Execute com:
    streamlit run app.py
"""

import math
from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from plotly.subplots import make_subplots

st.set_page_config(
    page_title="Dashboard de Vendas",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="auto",
)

# ---------------------------------------------------------------------------
# Paleta
# ---------------------------------------------------------------------------
P = {
    "fundo": "#F7F8FA",
    "superficie": "#FFFFFF",
    "borda": "#E5E7EB",
    "borda_forte": "#D1D5DB",
    "texto": "#111827",
    "texto_2": "#374151",
    "sec": "#6B7280",
    "texto_3": "#4B5563",
    "acento": "#2563EB",
    "positivo": "#047857",
    "negativo": "#B91C1C",
    "grade": "#EEF0F3",
}
CORES = ["#2563EB", "#0F766E", "#B45309", "#64748B", "#7E22CE", "#BE123C"]

CSS = """
<style>
html, body, [data-testid="stAppViewContainer"] {
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto,
                 "Helvetica Neue", Arial, sans-serif;
}
html, body { background: __FUNDO__; color: __TEXTO__; }
[data-testid="stAppViewContainer"] { background: __FUNDO__; }
[data-testid="stHeader"] { background: transparent; height: 2.2rem; }
#MainMenu, footer, [data-testid="stToolbar"], [data-testid="stDecoration"],
[data-testid="stStatusWidget"] { display: none !important; }
.block-container { padding-top: 1.1rem; padding-bottom: 2.5rem; max-width: 1400px; }

/* Cabeçalhos: o Streamlit pinta o texto num <span> interno, então a cor
   precisa ser forçada também no filho para não herdar o tema do navegador. */
[data-testid="stMarkdownContainer"] :is(h1, h2, h3, h4, h5, h6),
[data-testid="stMarkdownContainer"] :is(h1, h2, h3, h4, h5, h6) span {
    color: __TEXTO__ !important; letter-spacing: 0;
}
[data-testid="stMarkdownContainer"] p { color: __TEXTO_2__; }
[data-testid="stMarkdownContainer"] li,
[data-testid="stMarkdownContainer"] strong,
[data-testid="stMarkdownContainer"] em { color: inherit; }
[data-testid="stWidgetLabel"] p {
    font-size: .78rem !important; font-weight: 500; color: __TEXTO_2__ !important;
}
[data-testid="stCaptionContainer"] p { color: __SEC__ !important; font-size: .76rem; }
[data-testid="stSidebarCollapseButton"] button,
[data-testid="stSidebarCollapseButton"] button span {
    color: __TEXTO_2__ !important;
}

/* ---------- Sidebar ---------- */
[data-testid="stSidebar"] {
    background: __SUPERFICIE__; border-right: 1px solid __BORDA__;
}
[data-testid="stSidebar"] .block-container { padding-top: .9rem; }
[data-testid="stSidebar"] hr { border-color: __BORDA__; }

/* ---------- Inputs ---------- */
[data-baseweb="select"] > div,
[data-baseweb="input"],
.stDateInput div[data-baseweb="input"] {
    background: __FUNDO__ !important;
    border: 1px solid rgba(17, 24, 39, .2) !important;
    border-radius: 8px !important;
    color: __TEXTO__ !important;
    box-shadow: none !important;
}
[data-baseweb="select"] > div:hover, .stDateInput div[data-baseweb="input"]:hover {
    border-color: __TEXTO_2__ !important;
}
[data-baseweb="select"] input,
.stDateInput input {
    color: __TEXTO__ !important;
}
[data-baseweb="select"] svg, .stDateInput svg {
    color: __SEC__ !important; fill: __SEC__ !important;
}
[data-baseweb="menu"] li { color: __TEXTO_2__ !important; }
[data-baseweb="menu"] li:hover { background: #EFF6FF !important; }
[data-baseweb="menu"] li[aria-selected="true"] {
    background: #EFF6FF !important; color: #1D4ED8 !important;
}
[data-baseweb="tag"] {
    background: #EFF6FF !important; color: #1D4ED8 !important;
    border-radius: 4px !important; font-weight: 500;
}
[data-baseweb="tag"] span { color: #1D4ED8 !important; }
[data-baseweb="tag"] svg { fill: #1D4ED8 !important; color: #1D4ED8 !important; }
/* Streamlit >= 1.58 usa React Aria nos widgets (sem os atributos baseweb). */
[data-testid="stMultiSelect"] [data-tag] {
    background: #EFF6FF !important; color: #1D4ED8 !important;
    border-radius: 4px !important;
}
[data-testid="stMultiSelect"] [data-tag] > span { color: #1D4ED8 !important; }
[data-testid="stMultiSelect"] [data-tag] svg {
    color: #1D4ED8 !important; stroke: #1D4ED8 !important;
}
[data-testid="stMultiSelect"] [data-tag]:hover { background: #DBEAFE !important; }

/* ---------- Botões ---------- */
.stButton > button, .stDownloadButton > button {
    width: 100%; border-radius: 6px; border: 1px solid __BORDA_FORTE__;
    background: __SUPERFICIE__; color: __TEXTO_2__; font-weight: 500;
    padding: .4rem 1rem; box-shadow: none;
}
.stButton > button:hover, .stDownloadButton > button:hover {
    background: #F3F4F6; border-color: __SEC__; color: __TEXTO__;
}
.stButton > button:focus-visible, .stDownloadButton > button:focus-visible,
.stButton > button:focus, .stDownloadButton > button:focus {
    outline: 2px solid __ACENTO__; outline-offset: 2px; box-shadow: none !important;
}

/* ---------- Cartões ---------- */
[data-testid="stVerticalBlockBorderWrapper"] {
    background: __SUPERFICIE__; border: 1px solid __BORDA__ !important;
    border-radius: 6px; padding: 6px 14px 4px;
    box-shadow: 0 1px 2px rgba(16, 24, 40, .04);
}
[data-testid="stExpander"] {
    background: __SUPERFICIE__; border: 1px solid __BORDA__; border-radius: 6px;
}
[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary p,
[data-testid="stExpander"] summary span {
    color: __TEXTO_2__ !important; font-weight: 500;
}
[data-testid="stExpander"] summary:hover { background: #F9FAFB; }
[data-testid="stDataFrame"] { border: 1px solid __BORDA__; border-radius: 6px; }

/* ---------- Cabeçalho ---------- */
.page-head {
    display: flex; justify-content: space-between; align-items: flex-end;
    gap: 16px; flex-wrap: wrap;
    padding: 2px 0 14px; margin-bottom: 16px;
    border-bottom: 1px solid __BORDA__;
}
.page-head h1 {
    font-size: 1.45rem !important; font-weight: 600 !important;
    margin: 0 !important; padding: 0 !important;
    color: __TEXTO__ !important; line-height: 1.2;
}
.page-head p {
    margin: 4px 0 0 !important; font-size: .8rem;
    color: __SEC__ !important; line-height: 1.3;
}
.page-head span { font-size: .76rem; color: __SEC__; white-space: nowrap; }

/* ---------- Indicadores ---------- */
.stats { display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; }
.stat {
    background: __SUPERFICIE__; border: 1px solid __BORDA__; border-radius: 6px;
    padding: 14px 16px; box-shadow: 0 1px 2px rgba(16, 24, 40, .04);
}
.stat__rotulo { font-size: .76rem; font-weight: 500; color: __SEC__; }
.stat__valor {
    font-size: 1.5rem; font-weight: 600; color: __TEXTO__; margin-top: 6px;
    font-variant-numeric: tabular-nums; letter-spacing: -.01em; white-space: nowrap;
}
.stat__rodape {
    margin-top: 7px; font-size: .74rem; color: __SEC__;
    display: flex; align-items: center; gap: 6px; flex-wrap: wrap;
}
.up { color: __POSITIVO__; font-weight: 600; }
.down { color: __NEGATIVO__; font-weight: 600; }
.neutro { color: __SEC__; font-weight: 600; }

/* ---------- Destaques ---------- */
.destaques {
    display: flex; flex-wrap: wrap; margin-top: 12px;
    background: __SUPERFICIE__; border: 1px solid __BORDA__; border-radius: 6px;
}
.destaque { flex: 1 1 220px; padding: 12px 16px; border-right: 1px solid __BORDA__; }
.destaque:last-child { border-right: none; }
.destaque__rotulo {
    font-size: .72rem; font-weight: 500; color: __SEC__;
    text-transform: uppercase; letter-spacing: .04em;
}
.destaque__valor { font-size: .92rem; font-weight: 600; color: __TEXTO__; margin-top: 5px; }
.destaque__sub { font-size: .76rem; color: __SEC__; margin-top: 3px; }

/* ---------- Seções e gráficos ---------- */
.secao {
    font-size: .95rem; font-weight: 600; color: __TEXTO__;
    margin: 30px 0 10px;
}
.chart-head {
    display: flex; align-items: baseline; justify-content: space-between;
    gap: 10px; margin: 2px 0 0;
}
.chart-head h4 { margin: 0; font-size: .84rem; font-weight: 600; color: __TEXTO__; }
.chart-head span { font-size: .74rem; color: __SEC__; }

/* ---------- Rodapé ---------- */
.rodape {
    margin-top: 28px; padding-top: 14px; border-top: 1px solid __BORDA__;
    display: flex; justify-content: space-between; gap: 12px; flex-wrap: wrap;
    color: __SEC__; font-size: .74rem;
}

@media (max-width: 1200px) {
    .stats { grid-template-columns: repeat(2, 1fr); }
    [data-testid="stHorizontalBlock"] { flex-wrap: wrap; gap: 12px; }
    [data-testid="stHorizontalBlock"] > [data-testid="stColumn"] {
        flex: 1 1 100% !important;
        min-width: 100% !important;
        width: auto !important;
    }
}
@media (max-width: 760px) {
    .stats { grid-template-columns: 1fr; }
    .block-container { padding-left: 1rem; padding-right: 1rem; }
}
</style>
"""

for chave, valor in P.items():
    CSS = CSS.replace(f"__{chave.upper()}__", valor)

st.markdown(CSS, unsafe_allow_html=True)

MESES = [
    "janeiro", "fevereiro", "março", "abril", "maio", "junho",
    "julho", "agosto", "setembro", "outubro", "novembro", "dezembro",
]
MAPA_MESES = dict(enumerate(MESES, start=1))
MESES_CURTOS = {
    mes: abreviacao
    for mes, abreviacao in zip(
        MESES, ["jan", "fev", "mar", "abr", "mai", "jun",
                "jul", "ago", "set", "out", "nov", "dez"]
    )
}
ARQUIVO_DADOS = Path(__file__).resolve().parent / "dataset_vendas.xlsx"
TODOS = "Todos"


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def brl(valor: float, casas: int = 2) -> str:
    """Formata em reais no padrão brasileiro."""
    if valor is None or pd.isna(valor):
        return "—"
    texto = f"{valor:,.{casas}f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"R$ {texto}"


def inteiro(valor: float) -> str:
    return f"{int(valor):,}".replace(",", ".")


def plural(qtd: int, singular: str, varios: str) -> str:
    """Concorda o substantivo com a quantidade."""
    return singular if qtd == 1 else varios


def reais_curto(valor: float) -> str:
    """Rótulo compacto para eixos: R$ 500 mil, R$ 1,5 mi."""
    if valor >= 1_000_000:
        texto = f"{valor / 1_000_000:.1f}".replace(".", ",")
        return f"R$ {texto} mi"
    if valor >= 1_000:
        return f"R$ {valor / 1_000:.0f} mil"
    return f"R$ {valor:.0f}"


def eixo_moeda(valores, passos: int = 4):
    """Marcas de eixo arredondadas, já formatadas em pt-BR."""
    vmax = float(max(valores)) if len(valores) else 0.0
    if vmax <= 0:
        return [0], ["R$ 0"]
    bruto = vmax / passos
    expoente = math.floor(math.log10(bruto))
    base = bruto / 10 ** expoente
    if base <= 1:
        fator = 1
    elif base <= 2:
        fator = 2
    elif base <= 2.5:
        fator = 2.5
    elif base <= 5:
        fator = 5
    else:
        fator = 10
    passo = fator * 10 ** expoente
    ticks = [i * passo for i in range(int(vmax / passo) + 1)]
    return ticks, [reais_curto(v) for v in ticks]


def variacao(atual: float, anterior: float, rotulo: str = "vs. período anterior") -> str:
    """Variação percentual contra a base de comparação."""
    if anterior is None or pd.isna(anterior) or anterior == 0:
        return '<span class="neutro">—</span> sem base anterior'
    pct = (atual - anterior) / anterior * 100
    classe = "up" if pct >= 0 else "down"
    seta = "▲" if pct >= 0 else "▼"
    texto = f"{abs(pct):.1f}".replace(".", ",")
    return f'<span class="{classe}">{seta} {texto}%</span> {rotulo}'


def estilizar(fig, altura: int = 320, legenda: bool = False):
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="-apple-system, Segoe UI, Roboto, Helvetica, Arial, sans-serif",
                  color=P["sec"], size=12),
        margin=dict(l=6, r=10, t=12, b=6),
        height=altura,
        separators=",.",
        showlegend=legenda,
        xaxis_title=None,
        yaxis_title=None,
        legend=dict(
            orientation="h", yanchor="bottom", y=1.02, x=0,
            bgcolor="rgba(0,0,0,0)", font=dict(size=11, color=P["texto_2"]),
        ),
        hoverlabel=dict(
            bgcolor="#FFFFFF", bordercolor=P["borda_forte"],
            font=dict(color=P["texto"], size=12),
        ),
    )
    fig.update_xaxes(
        showgrid=False, zeroline=False, showline=False,
        tickfont=dict(size=11, color=P["texto_3"]), ticks="",
    )
    fig.update_yaxes(
        showgrid=True, gridcolor=P["grade"], zeroline=False, showline=False,
        tickfont=dict(size=11, color=P["texto_3"]), ticks="",
    )
    return fig


def cabecalho_grafico(titulo: str, subtitulo: str = "") -> None:
    st.markdown(
        f'<div class="chart-head"><h4>{titulo}</h4><span>{subtitulo}</span></div>',
        unsafe_allow_html=True,
    )


def secao(titulo: str) -> None:
    st.markdown(f'<div class="secao">{titulo}</div>', unsafe_allow_html=True)


def barra_valor(fig, eixo: str = "x") -> None:
    fig.update_traces(
        texttemplate="R$ %{text:,.0f}",
        textposition="outside",
        cliponaxis=False,
        textfont=dict(size=11, color=P["texto_3"]),
        marker_line_width=0,
    )
    alvo = fig.update_xaxes if eixo == "x" else fig.update_yaxes
    alvo(showgrid=(eixo == "x"), gridcolor=P["grade"])


# ---------------------------------------------------------------------------
# Dados
# ---------------------------------------------------------------------------
@st.cache_data(show_spinner="Carregando dados...")
def carregar_dados(caminho: str) -> pd.DataFrame:
    dados = pd.read_excel(caminho)
    dados["data_venda"] = pd.to_datetime(dados["data_venda"], errors="coerce")
    dados = dados.dropna(subset=["data_venda"]).copy()
    dados["ano"] = dados["data_venda"].dt.year
    dados["mes"] = dados["data_venda"].dt.month
    dados["mes_nome"] = dados["mes"].map(MAPA_MESES)
    dados["ordem"] = dados["mes"] - 1
    return dados


if not ARQUIVO_DADOS.exists():
    st.error(f"Arquivo de dados não encontrado: `{ARQUIVO_DADOS.name}`.")
    st.stop()

try:
    df = carregar_dados(str(ARQUIVO_DADOS))
except Exception as erro:
    st.error(f"Não foi possível ler o arquivo de dados: {erro}")
    st.stop()

if df.empty:
    st.error("O arquivo de dados não possui nenhuma linha válida.")
    st.stop()

# ---------------------------------------------------------------------------
# Filtros
# ---------------------------------------------------------------------------
def limpar_filtros() -> None:
    for chave in ("f_inicio", "f_fim", "f_estado", "f_categoria", "f_ano", "f_mes"):
        st.session_state.pop(chave, None)


st.sidebar.markdown("#### Filtros")

data_min = df["data_venda"].min().date()
data_max = df["data_venda"].max().date()

data_inicio = st.sidebar.date_input(
    "Data inicial", value=data_min, min_value=data_min, max_value=data_max,
    format="DD/MM/YYYY", key="f_inicio",
)
data_fim = st.sidebar.date_input(
    "Data final", value=data_max, min_value=data_min, max_value=data_max,
    format="DD/MM/YYYY", key="f_fim",
)

if data_inicio > data_fim:
    st.sidebar.error("A data inicial não pode ser maior que a data final.")
    st.stop()

estados = sorted(df["estado_loja"].unique().tolist())
estado_selecionado = st.sidebar.multiselect(
    "Estado", estados, key="f_estado", placeholder="Todos",
)

categorias = sorted(df["categoria_produto"].unique().tolist())
categoria_selecionada = st.sidebar.multiselect(
    "Categoria", categorias, key="f_categoria", placeholder="Todas",
)

anos = sorted(int(ano) for ano in df["ano"].unique())
ano_selecionado = st.sidebar.selectbox("Ano", [TODOS, *anos], key="f_ano")

meses_disponiveis = [mes for mes in MESES if mes in set(df["mes_nome"])]
mes_selecionado = st.sidebar.selectbox("Mês", [TODOS, *meses_disponiveis], key="f_mes")

st.sidebar.write("")
st.sidebar.button("Limpar filtros", on_click=limpar_filtros)
st.sidebar.caption("Campos vazios incluem todas as opções.")

# ---------------------------------------------------------------------------
# Aplicação dos filtros
# ---------------------------------------------------------------------------
inicio = pd.Timestamp(data_inicio)
fim = pd.Timestamp(data_fim) + pd.Timedelta(days=1)  # inclui o dia final inteiro


def aplicar_filtros(base: pd.DataFrame, de: pd.Timestamp, ate: pd.Timestamp,
                    usar_ano: bool = True) -> pd.DataFrame:
    mascara = (base["data_venda"] >= de) & (base["data_venda"] < ate)
    if estado_selecionado:
        mascara &= base["estado_loja"].isin(estado_selecionado)
    if categoria_selecionada:
        mascara &= base["categoria_produto"].isin(categoria_selecionada)
    if usar_ano and ano_selecionado != TODOS:
        mascara &= base["ano"] == int(ano_selecionado)
    if mes_selecionado != TODOS:
        mascara &= base["mes_nome"] == mes_selecionado
    return base[mascara]


df_filtrado = aplicar_filtros(df, inicio, fim)

if df_filtrado.empty:
    st.sidebar.caption("**0** registros no recorte")
    st.warning(
        "Nenhuma venda encontrada para os filtros selecionados. "
        "Ajuste os filtros na barra lateral."
    )
    coluna_acao, _ = st.columns([1, 4])
    with coluna_acao:
        st.button("Limpar filtros", on_click=limpar_filtros, key="limpar_vazio")
    st.stop()

_registros = len(df_filtrado)
st.sidebar.caption(
    f"**{inteiro(_registros)}** {plural(_registros, 'registro', 'registros')} no recorte"
)

# ---------------------------------------------------------------------------
# Indicadores
# ---------------------------------------------------------------------------
inicio_real = df_filtrado["data_venda"].min()
fim_real = df_filtrado["data_venda"].max() + pd.Timedelta(days=1)
duracao = fim_real - inicio_real

inicio_yoy = inicio_real - pd.DateOffset(years=1)
fim_yoy = fim_real - pd.DateOffset(years=1)
df_anterior = aplicar_filtros(df, inicio_yoy, fim_yoy, usar_ano=False)
rotulo_comparacao = "mesmo período do ano anterior"
rotulo_curto = "vs. ano anterior"

if df_anterior.empty:
    df_anterior = aplicar_filtros(df, inicio_real - duracao, inicio_real, usar_ano=False)
    rotulo_comparacao = "período anterior de mesma duração"
    rotulo_curto = "vs. período anterior"

faturamento = float(df_filtrado["valor_venda"].sum())
qtde_vendas = int(len(df_filtrado))
ticket_medio = faturamento / qtde_vendas if qtde_vendas else 0.0
qtde_produtos = int(df_filtrado["nome_produto"].nunique())

fat_ant = float(df_anterior["valor_venda"].sum()) if not df_anterior.empty else None
vendas_ant = int(len(df_anterior)) if not df_anterior.empty else None
ticket_ant = (fat_ant / vendas_ant) if fat_ant and vendas_ant else None
produtos_ant = (
    int(df_anterior["nome_produto"].nunique()) if not df_anterior.empty else None
)

# ---------------------------------------------------------------------------
# Cabeçalho
# ---------------------------------------------------------------------------
periodo = f"{inicio_real:%d/%m/%Y} – {fim_real - pd.Timedelta(days=1):%d/%m/%Y}"
_pracas = df_filtrado["estado_loja"].nunique()
_categorias = df_filtrado["categoria_produto"].nunique()
st.markdown(
    f"""
    <div class="page-head">
        <div>
            <h1>Dashboard de Vendas</h1>
            <p>{periodo} · {inteiro(qtde_vendas)}
            {plural(qtde_vendas, 'venda', 'vendas')} ·
            {_pracas} {plural(_pracas, 'praça', 'praças')} ·
            {_categorias} {plural(_categorias, 'categoria', 'categorias')}</p>
        </div>
        <span>Base: {ARQUIVO_DADOS.name}</span>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    f"""
    <div class="stats">
        <div class="stat">
            <div class="stat__rotulo">Faturamento</div>
            <div class="stat__valor">{brl(faturamento)}</div>
            <div class="stat__rodape">{variacao(faturamento, fat_ant, rotulo_curto)}</div>
        </div>
        <div class="stat">
            <div class="stat__rotulo">Vendas</div>
            <div class="stat__valor">{inteiro(qtde_vendas)}</div>
            <div class="stat__rodape">{variacao(qtde_vendas, vendas_ant, rotulo_curto)}</div>
        </div>
        <div class="stat">
            <div class="stat__rotulo">Ticket médio</div>
            <div class="stat__valor">{brl(ticket_medio)}</div>
            <div class="stat__rodape">{variacao(ticket_medio, ticket_ant, rotulo_curto)}</div>
        </div>
        <div class="stat">
            <div class="stat__rotulo">Produtos vendidos</div>
            <div class="stat__valor">{inteiro(qtde_produtos)}</div>
            <div class="stat__rodape">{variacao(qtde_produtos, produtos_ant, rotulo_curto)}</div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# Destaques
# ---------------------------------------------------------------------------
faturamento_vendedor = (
    df_filtrado.groupby("nome_vendedor")["valor_venda"].sum().sort_values(ascending=False)
)
faturamento_estado = (
    df_filtrado.groupby("estado_loja")["valor_venda"].sum().sort_values(ascending=False)
)
faturamento_mes = (
    df_filtrado.groupby(["ordem", "mes_nome"])["valor_venda"].sum()
    .reset_index().sort_values("valor_venda", ascending=False)
)

st.markdown(
    f"""
    <div class="destaques">
        <div class="destaque">
            <div class="destaque__rotulo">Top vendedor</div>
            <div class="destaque__valor">{faturamento_vendedor.index[0]}</div>
            <div class="destaque__sub">{brl(faturamento_vendedor.iloc[0], 0)}</div>
        </div>
        <div class="destaque">
            <div class="destaque__rotulo">Melhor mês</div>
            <div class="destaque__valor">{faturamento_mes.iloc[0]['mes_nome'].capitalize()}</div>
            <div class="destaque__sub">{brl(faturamento_mes.iloc[0]['valor_venda'], 0)}</div>
        </div>
        <div class="destaque">
            <div class="destaque__rotulo">Praça líder</div>
            <div class="destaque__valor">{faturamento_estado.index[0]}</div>
            <div class="destaque__sub">{brl(faturamento_estado.iloc[0], 0)}</div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

with st.expander("Sobre os indicadores"):
    st.markdown(
        f"""
- **Faturamento** — soma de `valor_venda` no recorte.
- **Vendas** — número de transações do recorte.
- **Ticket médio** — faturamento ÷ vendas.
- **Produtos vendidos** — produtos distintos no recorte.

A variação compara o {rotulo_comparacao}, mantendo praça, categoria e mês.
        """
    )

# ---------------------------------------------------------------------------
# Agregações
# ---------------------------------------------------------------------------
vendas_segmento = (
    df_filtrado.groupby("segmento_produto", as_index=False)["valor_venda"].sum()
)
vendas_vendedor = (
    df_filtrado.groupby("nome_vendedor", as_index=False)["valor_venda"]
    .sum().sort_values("valor_venda")
)
vendas_loja = (
    df_filtrado.groupby("cod_loja").size().reset_index(name="Qtd_Vendas")
    .sort_values("Qtd_Vendas")
)
vendas_mes = (
    df_filtrado.groupby(["ordem", "mes_nome"], as_index=False)["valor_venda"]
    .sum().sort_values("ordem")
)
grafico_linha = (
    df_filtrado.groupby("ano", as_index=False)
    .agg(Faturamento=("valor_venda", "sum"), Qtde_vendas=("valor_venda", "size"))
)
grafico_linha["Ticket"] = grafico_linha["Faturamento"] / grafico_linha["Qtde_vendas"]

# ---------------------------------------------------------------------------
# Faturamento
# ---------------------------------------------------------------------------
secao("Faturamento")

col_esq, col_dir = st.columns([1.55, 1])

with col_esq:
    with st.container(border=True):
        cabecalho_grafico("Por mês", "faturamento total no recorte")
        fig_mes = px.bar(
            vendas_mes.assign(mes=vendas_mes["mes_nome"].map(MESES_CURTOS)),
            x="mes", y="valor_venda",
        )
        fig_mes.update_traces(marker_color=P["acento"], marker_line_width=0)
        fig_mes = estilizar(fig_mes, altura=330)
        marcas, rotulos = eixo_moeda(vendas_mes["valor_venda"])
        fig_mes.update_yaxes(tickvals=marcas, ticktext=rotulos)
        st.plotly_chart(fig_mes, width="stretch", config={"displayModeBar": False})

with col_dir:
    with st.container(border=True):
        cabecalho_grafico("Por segmento", "participação no faturamento")
        fig_seg = px.pie(
            vendas_segmento, values="valor_venda", names="segmento_produto",
            hole=0.55, color_discrete_sequence=CORES,
        )
        fig_seg.update_traces(
            textinfo="percent", textposition="inside",
            insidetextfont=dict(size=12, color="#FFFFFF"),
            marker=dict(line=dict(color="#FFFFFF", width=1)),
            hovertemplate="<b>%{label}</b><br>R$ %{value:,.0f}<br>%{percent}<extra></extra>",
        )
        fig_seg.add_annotation(
            text=f"<b>{brl(faturamento, 0)}</b><br><span style='font-size:10px'>total</span>",
            showarrow=False, font=dict(size=13, color=P["texto"]),
        )
        fig_seg = estilizar(fig_seg, altura=330, legenda=True)
        fig_seg.update_layout(margin=dict(l=0, r=0, t=28, b=0))
        st.plotly_chart(fig_seg, width="stretch", config={"displayModeBar": False})

# ---------------------------------------------------------------------------
# Vendedores e lojas
# ---------------------------------------------------------------------------
secao("Vendedores e lojas")

col_esq, col_dir = st.columns(2)

with col_esq:
    with st.container(border=True):
        cabecalho_grafico("Faturamento por vendedor")
        fig_vend = px.bar(
            vendas_vendedor, x="valor_venda", y="nome_vendedor", text="valor_venda",
        )
        barra_valor(fig_vend, "x")
        fig_vend.update_traces(marker_color=P["acento"])
        marcas, rotulos = eixo_moeda(vendas_vendedor["valor_venda"])
        fig_vend = estilizar(fig_vend, altura=380)
        fig_vend.update_xaxes(tickvals=marcas, ticktext=rotulos)
        fig_vend.update_yaxes(showgrid=False)
        fig_vend.update_layout(margin=dict(r=74))
        st.plotly_chart(fig_vend, width="stretch", config={"displayModeBar": False})

with col_dir:
    with st.container(border=True):
        cabecalho_grafico("Vendas por loja", "transações no recorte")
        fig_loja = px.bar(
            vendas_loja, x="Qtd_Vendas", y="cod_loja", text="Qtd_Vendas",
        )
        fig_loja.update_traces(
            textposition="outside", cliponaxis=False,
            textfont=dict(size=11, color=P["texto_3"]),
            marker_color="#64748B", marker_line_width=0,
        )
        fig_loja = estilizar(fig_loja, altura=380)
        fig_loja.update_xaxes(showgrid=True, gridcolor=P["grade"])
        fig_loja.update_yaxes(showgrid=False)
        fig_loja.update_layout(margin=dict(r=34))
        st.plotly_chart(fig_loja, width="stretch", config={"displayModeBar": False})

# ---------------------------------------------------------------------------
# Evolução
# ---------------------------------------------------------------------------
secao("Evolução anual")

col_trend, col_corr = st.columns([1.55, 1])

with col_trend:
    with st.container(border=True):
        cabecalho_grafico("Faturamento e ticket médio", "barras: faturamento · linha: ticket")
        fig_trend = make_subplots(specs=[[{"secondary_y": True}]])
        fig_trend.add_trace(
            go.Bar(
                x=grafico_linha["ano"], y=grafico_linha["Faturamento"],
                name="Faturamento",
                marker=dict(color=P["acento"], cornerradius=3),
                hovertemplate="<b>%{x}</b><br>R$ %{y:,.0f}<extra>Faturamento</extra>",
            ),
            secondary_y=False,
        )
        fig_trend.add_trace(
            go.Scatter(
                x=grafico_linha["ano"], y=grafico_linha["Ticket"],
                name="Ticket médio", mode="lines+markers",
                line=dict(color="#111827", width=2),
                marker=dict(size=7, color="#111827",
                            line=dict(color="#FFFFFF", width=2)),
                hovertemplate="<b>%{x}</b><br>R$ %{y:,.2f}<extra>Ticket médio</extra>",
            ),
            secondary_y=True,
        )
        marcas_fat, rotulos_fat = eixo_moeda(grafico_linha["Faturamento"])
        marcas_ticket, rotulos_ticket = eixo_moeda(grafico_linha["Ticket"])

        fig_trend.update_xaxes(type="category")
        fig_trend = estilizar(fig_trend, altura=350, legenda=True)
        fig_trend.update_yaxes(tickvals=marcas_fat, ticktext=rotulos_fat,
                               secondary_y=False)
        fig_trend.update_yaxes(tickvals=marcas_ticket, ticktext=rotulos_ticket,
                               gridcolor="rgba(0,0,0,0)", secondary_y=True)
        st.plotly_chart(fig_trend, width="stretch", config={"displayModeBar": False})

with col_corr:
    with st.container(border=True):
        cabecalho_grafico("Correlação", "entre os indicadores")
        if len(grafico_linha) > 1:
            corr = grafico_linha[["Faturamento", "Qtde_vendas", "Ticket"]].corr()
            rotulos = {
                "Faturamento": "Faturamento",
                "Qtde_vendas": "Vendas",
                "Ticket": "Ticket",
            }
            corr = corr.rename(index=rotulos, columns=rotulos)
            fig_corr = px.imshow(
                corr, text_auto=".2f", zmin=-1, zmax=1, aspect="auto",
                color_continuous_scale=["#FCA5A5", "#F8FAFC", "#93C5FD"],
            )
            fig_corr.update_traces(textfont=dict(size=13, color=P["texto"]))
            fig_corr.update_coloraxes(showscale=False)
            fig_corr = estilizar(fig_corr, altura=280)
            fig_corr.update_layout(margin=dict(l=0, r=0, t=8, b=0))
            st.plotly_chart(fig_corr, width="stretch", config={"displayModeBar": False})
            st.caption(
                "Perto de 1 as variáveis sobem juntas; perto de -1 caminham em "
                "direções opostas; perto de 0 não há relação linear."
            )
        else:
            st.info(
                "Com apenas um ano no recorte não há como calcular correlação. "
                "Os totais do ano estão abaixo."
            )
            st.dataframe(
                grafico_linha.rename(columns={"ano": "Ano"}),
                width="stretch", hide_index=True,
            )

# ---------------------------------------------------------------------------
# Dados
# ---------------------------------------------------------------------------
secao("Dados")

_artigo = "a" if qtde_vendas == 1 else "as"
with st.expander(
    f"Ver {_artigo} {inteiro(qtde_vendas)} "
    f"{plural(qtde_vendas, 'venda', 'vendas')} do recorte"
):
    colunas = [
        "data_venda", "ano", "mes_nome", "nome_produto", "categoria_produto",
        "segmento_produto", "nome_vendedor", "cod_loja", "estado_loja", "valor_venda",
    ]
    tabela = df_filtrado[colunas].sort_values("data_venda")
    exibicao = tabela.assign(
        valor_venda=tabela["valor_venda"].map(
            lambda valor: f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
        )
    )
    st.dataframe(
        exibicao,
        width="stretch",
        hide_index=True,
        column_config={
            "data_venda": st.column_config.DateColumn("Data", format="DD/MM/YYYY"),
            "valor_venda": st.column_config.TextColumn("Valor (R$)"),
            "ano": st.column_config.NumberColumn("Ano", format="%d"),
            "mes_nome": "Mês",
            "nome_produto": "Produto",
            "categoria_produto": "Categoria",
            "segmento_produto": "Segmento",
            "nome_vendedor": "Vendedor",
            "cod_loja": "Loja",
            "estado_loja": "Estado",
        },
    )
    csv = tabela.to_csv(index=False, sep=";", decimal=",").encode("utf-8-sig")
    st.download_button(
        "Baixar CSV",
        data=csv,
        file_name="vendas_filtradas.csv",
        mime="text/csv",
    )

st.markdown(
    f"""
    <div class="rodape">
        <span>Dados de {inicio_real:%d/%m/%Y} a
        {fim_real - pd.Timedelta(days=1):%d/%m/%Y}</span>
        <span>{inteiro(len(df))} {plural(len(df), 'registro', 'registros')} na base ·
        {ARQUIVO_DADOS.name}</span>
    </div>
    """,
    unsafe_allow_html=True,
)
