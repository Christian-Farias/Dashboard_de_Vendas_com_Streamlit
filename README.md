# Dashboard de Vendas | Python & Streamlit

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Aplica%C3%A7%C3%A3o-FF4B4B?logo=streamlit&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-An%C3%A1lise_de_Dados-150458?logo=pandas&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-Visualiza%C3%A7%C3%A3o-3F4F75?logo=plotly&logoColor=white)

Dashboard interativo desenvolvido com Python e Streamlit para análise de dados comerciais, permitindo explorar indicadores de vendas, tendências temporais e desempenho por segmento, vendedor e localização.

## Sobre o Projeto

O projeto tem como objetivo transformar dados de vendas em informações que auxiliem na compreensão do desempenho comercial. A aplicação permite explorar indicadores, comparar resultados e investigar padrões por meio de filtros interativos.

A análise contempla dados do período de 2012 a 2015, abrangendo diferentes dimensões comerciais, como produtos, segmentos, vendedores e lojas.

## Visualização da Aplicação

<div align="center">
  <img src="img_dashboard1.png" width="100%" alt="Visão geral do dashboard"/>
  <br/><br/>
  <img src="img_dashboard2.png" width="100%" alt="Análise de vendas"/>
  <br/><br/>
  <img src="img_dashboard3.png" width="100%" alt="Visualização de indicadores comerciais"/>
</div>

## Acesso à Aplicação

A aplicação está disponível online por meio do Streamlit Cloud.

**[Acessar Dashboard](https://dashboardvends.streamlit.app)**

## Funcionalidades

### Indicadores de Desempenho

Acompanhamento dos principais indicadores comerciais:

- Faturamento total
- Quantidade de vendas
- Ticket médio
- Quantidade de produtos vendidos

Os indicadores são recalculados dinamicamente conforme os filtros selecionados.

### Filtros Interativos

A aplicação permite segmentar os dados por:

- Período de vendas
- Estado
- Categoria de produto
- Ano
- Mês

### Análise de Vendas

| Análise | Descrição |
|---|---|
| Faturamento por Segmento | Participação dos segmentos no faturamento total |
| Desempenho por Vendedor | Comparação de faturamento entre vendedores |
| Vendas Mensais | Distribuição e evolução das vendas ao longo do período |
| Desempenho por Loja | Comparação do volume de vendas por loja |
| Tendência de Indicadores | Evolução do faturamento, quantidade de vendas e ticket médio |
| Matriz de Correlação | Exploração de correlações entre indicadores numéricos |

## Análise Exploratória de Dados

A análise exploratória foi desenvolvida em um notebook Jupyter (`analises.ipynb`), utilizando Pandas e bibliotecas de visualização para investigar a estrutura, distribuição e comportamento dos dados.

### Abordagem Analítica

- Análise descritiva das variáveis numéricas.
- Distribuição e dispersão dos valores de venda.
- Evolução temporal do faturamento e volume de vendas.
- Comparação de desempenho entre segmentos e vendedores.
- Análise geográfica por estado.
- Investigação de correlações entre indicadores.
- Verificação de valores ausentes, duplicidades e inconsistências.

### Principais Resultados

- O faturamento apresenta diferenças de participação entre os segmentos comerciais.
- Foram observadas variações no desempenho ao longo do período e entre vendedores e localidades.
- Os valores das transações apresentam dispersão significativa e valores extremos que podem influenciar medidas como a média.
- A análise por vendedor evidencia a importância de considerar faturamento, volume de vendas e ticket médio conjuntamente.
- A exploração dos indicadores reforça a necessidade de validar cálculos e métricas antes de interpretar os resultados.

### Conclusões

A análise permitiu explorar o desempenho comercial sob diferentes perspectivas, identificando variações entre períodos, segmentos, vendedores e localidades.

A utilização conjunta de indicadores e visualizações possibilita uma compreensão mais abrangente dos dados e demonstra o potencial da análise exploratória como suporte ao monitoramento comercial e à tomada de decisão.

O projeto também evidenciou a importância da consistência metodológica e da validação dos dados, uma vez que erros de cálculo ou escolhas inadequadas de métricas podem comprometer as conclusões obtidas.

### Limitações

- **Valores extremos:** transações com valores elevados podem influenciar significativamente o faturamento acumulado e as medidas de tendência central.
- **Período analisado:** o dataset abrange 2012 a 2015, limitando análises de longo prazo.
- **Correlação anual:** as correlações calculadas com dados anuais possuem apenas quatro observações, restringindo sua robustez.
- **Definição de métricas:** uma análise do código original utilizava o valor médio das transações por ano, em vez do faturamento anual total.
- **Inconsistência nos dados calculados:** foi identificado um erro no cálculo da quantidade de vendas por vendedor, comprometendo os resultados dessa agregação no código original.
- **Variáveis comerciais limitadas:** não estão disponíveis informações sobre custos, margens, estoque, perfil de clientes ou campanhas comerciais, impossibilitando análises mais aprofundadas de rentabilidade.

## Tecnologias Utilizadas

| Categoria | Tecnologias |
|---|---|
| Linguagem | Python |
| Dashboard | Streamlit |
| Análise de Dados | Pandas |
| Manipulação de Dados | OpenPyXL |
| Visualização | Plotly Express, Plotly Graph Objects, Altair |

## Base de Dados

O dashboard utiliza uma base de dados comercial em formato Excel, contendo registros de vendas, produtos, vendedores e lojas.

| Campo | Descrição |
|---|---|
| `data_venda` | Data da transação |
| `valor_venda` | Valor da venda |
| `categoria_produto` | Categoria do produto |
| `segmento_produto` | Segmento comercial |
| `nome_produto` | Nome do produto |
| `cod_produto` | Código do produto |
| `nome_vendedor` | Nome do vendedor |
| `cod_vendedor` | Código do vendedor |
| `cod_loja` | Código da loja |
| `cidade_loja` | Cidade da loja |
| `estado_loja` | Estado da loja |

## Instalação e Execução

### Requisitos

- Python 3.10 ou superior
- pip

### 1. Clonar o Repositório

```bash
git clone https://github.com/seuusuario/dashboard-vendas-streamlit.git
cd dashboard-vendas-streamlit
```

### 2. Instalar Dependências

```bash
pip install -r requirements.txt
```

### 3. Executar a Aplicação

```bash
streamlit run app.py
```

Após a execução, o Streamlit disponibilizará o dashboard localmente no navegador.

## Melhorias Futuras

- Implementação de upload de datasets pela interface.
- Visualização geográfica do faturamento e volume de vendas.
- Desenvolvimento de modelos de previsão de vendas.
- Integração com bancos de dados SQL.
- Ampliação das análises estatísticas e indicadores comerciais.

---

*Desenvolvido com Python e Streamlit.*