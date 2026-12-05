# Dashboard de Vendas | Python & Streamlit

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Aplica%C3%A7%C3%A3o-FF4B4B?logo=streamlit&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-An%C3%A1lise_de_Dados-150458?logo=pandas&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-Visualiza%C3%A7%C3%A3o-3F4F75?logo=plotly&logoColor=white)

Dashboard interativo desenvolvido com Python e Streamlit para análise de dados comerciais. O projeto combina análise exploratória de dados e visualizações interativas para investigar padrões de faturamento, comportamento das vendas e desempenho por segmento, produto, vendedor e localização.

## Sobre o Projeto

O objetivo é transformar dados comerciais em informações que permitam compreender melhor o desempenho das vendas e identificar padrões relevantes para a análise do negócio.

A aplicação utiliza uma base de dados com 457 transações, abrangendo o período de 2012 a 2015. A exploração foi desenvolvida em um notebook Jupyter (`analises.ipynb`), enquanto o dashboard (`app.py`) permite acompanhar os indicadores e investigar os resultados por meio de filtros interativos.

A análise considera diferentes dimensões comerciais, como produtos, categorias, segmentos, vendedores, lojas e distribuição geográfica.

## Visualização da Aplicação

<div align="center">
  <img src="img_dashboard1.png" width="100%" alt="Visão geral do dashboard"/>
  <br/><br/>
  <img src="img_dashboard2.png" width="100%" alt="Análise Performance Comercial"/>
  <br/><br/>
  <img src="img_dashboard3.png" width="100%" alt="Visualização Exploração de Dados"/>
</div>

<sub>*Observação: as capturas acima ilustram uma versão anterior da interface em tema claro; a versão atual do `app.py` utiliza tema escuro nativo, campos separados de data inicial/final e nomenclatura atualizada dos indicadores.*</sub>

## Acesso à Aplicação

A aplicação está disponível online por meio do Streamlit Cloud.

**[Acessar Dashboard](https://dashvendasprojeto.streamlit.app)**

## Funcionalidades

### Indicadores de Desempenho

Acompanhamento dos principais indicadores comerciais:

- Faturamento total;
- Quantidade de vendas;
- Ticket médio;
- Produtos distintos (`nome_produto`);
- Comparativo percentual `vs. ano anterior` (para recortes equivalentes de até 1 ano a partir de 2013).

Os indicadores são recalculados dinamicamente conforme os filtros selecionados.

### Filtros Interativos

A aplicação permite segmentar os dados por:

- Período de vendas (`Data inicial` e `Data final`);
- Estado;
- Categoria de produto;
- Ano;
- Mês.

### Análise de Vendas

| Análise | Descrição |
|---|---|
| Faturamento por Segmento | Participação dos segmentos no faturamento total |
| Desempenho por Vendedor | Comparação de faturamento e participação no `app.py`; análise conjunta de faturamento, volume e ticket médio no `analises.ipynb` |
| Vendas Mensais | Distribuição e evolução das vendas ao longo do período |
| Desempenho por Loja | Comparação do volume de vendas por loja no `app.py`; volume e faturamento por loja no `analises.ipynb` |
| Tendência de Indicadores | Evolução do faturamento, quantidade de vendas e ticket médio |
| Matriz de Correlação | Exploração das relações entre indicadores numéricos |

## Análise Exploratória de Dados

A análise exploratória foi desenvolvida em um notebook Jupyter (`analises.ipynb`), utilizando Pandas e bibliotecas de visualização para investigar a estrutura, distribuição e comportamento dos dados.

### Abordagem Analítica

- Análise descritiva das variáveis numéricas;
- Distribuição, dispersão e identificação de valores extremos;
- Evolução temporal do faturamento e volume de vendas;
- Comparação de desempenho entre segmentos e vendedores;
- Análise geográfica por estado e cidade;
- Investigação de correlações entre indicadores;
- Verificação de valores ausentes, duplicidades e inconsistências;
- Validação das métricas utilizadas no dashboard.

## Principais Insights da Análise

A análise das 457 transações identificou padrões importantes sobre a composição do faturamento, a evolução das vendas e as diferenças de desempenho entre as dimensões comerciais.

### 1. O faturamento é concentrado em pedidos de alto valor

A distribuição dos valores de venda apresenta forte assimetria, indicando que poucas transações de alto valor têm grande influência sobre o faturamento total.

- **Faturamento total:** R$ 3.880.728,21.
- **Ticket médio:** R$ 8.491,75.
- **Mediana:** R$ 713,00.
- **75% das transações:** valores de até R$ 1.234,00.
- **Concentração de receita:** os 10% maiores pedidos representam 91,4% do faturamento.
- **Pedidos de alto valor:** apenas 31 transações de R$ 50 mil ou mais concentram 84,8% da receita.

A diferença entre média e mediana demonstra que o ticket médio, isoladamente, não representa o comportamento da maioria das vendas. Nesse cenário, a mediana é uma medida complementar importante para compreender o valor típico das transações.

### 2. Mudança no perfil das vendas entre 2012 e 2015

A análise temporal revelou uma mudança significativa no comportamento comercial entre os dois primeiros e os dois últimos anos da série.

**2012–2013: período de maior faturamento e ticket médio**

- Concentraram 80,6% do faturamento total.
- Registraram R$ 1.368.323,21 em 2012 e R$ 1.759.509,00 em 2013.
- Representaram 154 transações, equivalentes a 33,7% do volume.
- Os tickets médios anuais foram de R$ 35.085,21 em 2012 e R$ 15.300,08 em 2013.
- O maior faturamento mensal da série ocorreu em maio de 2013, com R$ 285.448,00.

**2014–2015: período de maior volume e menor ticket**

- Concentraram 66,3% das transações, mas apenas 19,4% do faturamento.
- Em 2014, o faturamento foi de R$ 136.539,00, uma queda de 92,2% em relação a 2013.
- Em 2015, até 02/12, o faturamento alcançou R$ 616.357,00.
- As medianas das transações ficaram próximas de R$ 455 a R$ 456.

Os resultados evidenciam uma mudança no perfil das vendas: os primeiros anos foram marcados por transações de maior valor, enquanto os anos seguintes apresentaram maior quantidade de pedidos, mas com valores individuais significativamente menores.

### 3. Concentração do faturamento em segmentos e produtos

A distribuição da receita demonstra uma concentração expressiva em determinados segmentos, categorias e produtos.

**Segmentos comerciais**

| Segmento | Participação na receita | Participação nas vendas |
|---|---:|---:|
| Doméstico | 67,6% | 88,6% |
| Corporativo | 32,1% | 9,0% |
| Industrial | 0,3% | 2,4% |

O segmento Corporativo apresenta ticket médio de R$ 30.347,98, aproximadamente 4,7 vezes o ticket médio do segmento Doméstico, de R$ 6.478,78.

Isso demonstra que, apesar de representar uma parcela menor das transações, o segmento Corporativo possui maior valor médio por pedido.

**Categorias de produtos**

- Eletrodomésticos representam 58,9% do faturamento.
- Eletrônicos representam 36,1%.
- Juntas, as duas categorias concentram 95,0% da receita.
- Eletroportáteis representam 27,1% das transações, mas apenas 2,4% do faturamento.

**Produtos de maior participação**

- Geladeira Duplex: 37,1% do faturamento.
- Notebook Dell 8 GB: 24,4% do faturamento.
- Os cinco produtos mais representativos concentram 82,7% da receita.

Os resultados indicam que o faturamento está fortemente concentrado em poucas categorias e produtos, enquanto alguns itens apresentam maior participação no volume de vendas do que na receita.

### 4. Concentração geográfica e diferenças de desempenho entre lojas

A distribuição geográfica revelou uma forte concentração do faturamento na região Sudeste.

**Distribuição por estado**

- São Paulo concentra 78,0% do faturamento, equivalente a R$ 3.028.621,21.
- A capital paulista representa R$ 3.008.002,21 desse total.
- O Rio de Janeiro responde por 12,9% da receita e 36,3% das transações.
- Os estados do Sudeste concentram, juntos, 99,7% do faturamento.
- Paraná e Bahia somam apenas 11 transações, representando aproximadamente 0,3% da receita.

A comparação entre São Paulo e Rio de Janeiro também evidencia diferenças no valor das transações: enquanto São Paulo apresenta ticket médio de R$ 14.152,44, o Rio de Janeiro registra R$ 3.005,45.

**Desempenho das lojas**

A análise das lojas demonstra que o maior volume de transações não significa necessariamente maior faturamento.

| Loja | Quantidade de vendas | Faturamento |
|---|---:|---:|
| SP8822 | 98 | R$ 578.917,00 |
| R1295 | 89 | R$ 57.778,00 |
| SP8823 | 48 | R$ 1.312.622,00 |
| SP8821 | 59 | R$ 1.116.463,21 |

A loja SP8823, por exemplo, apresenta o maior faturamento entre as lojas destacadas, mesmo com menos transações do que SP8822 e R1295.

Esse comportamento reforça a importância de avaliar conjuntamente volume de vendas, faturamento e ticket médio.

### 5. Diferentes perfis de desempenho entre vendedores

A comparação entre vendedores revelou diferenças relevantes entre volume de vendas, faturamento e ticket médio.

| Vendedor | Vendas | Faturamento | Ticket médio |
|---|---:|---:|---:|
| Artur Moreira | 57 | R$ 913.187,89 | R$ 16.020,84 |
| André Pereira | 84 | R$ 354.597,00 | R$ 4.221,39 |
| Aline Sutter | 10 | R$ 261.471,00 | R$ 26.147,10 |
| Ana Teixeira | 38 | R$ 151.399,00 | R$ 3.984,18 |

Principais observações:

- **Artur Moreira** lidera em faturamento, representando 23,5% da receita total, com 57 vendas.
- **André Pereira** possui o maior volume de transações, com 84 vendas, mas ocupa a sexta posição em faturamento.
- **Aline Sutter** apresenta o maior ticket médio entre os vendedores, mesmo com apenas 10 transações.
- **Ana Teixeira** registra mais vendas que Aline, mas um faturamento inferior.

A análise evidencia que o desempenho comercial não deve ser avaliado exclusivamente pela quantidade de vendas. O valor médio das transações também exerce influência importante sobre a receita gerada.

### 6. Relações entre os indicadores comerciais

A análise de correlação foi utilizada para investigar associações entre faturamento, quantidade de vendas e ticket médio.

**Correlação mensal — 48 observações**

| Indicadores | Correlação |
|---|---:|
| Faturamento × Ticket médio | 0,71 |
| Quantidade × Ticket médio | -0,52 |
| Quantidade × Faturamento | -0,13 |

**Correlação anual — 4 observações**

| Indicadores | Correlação |
|---|---:|
| Faturamento × Ticket médio | 0,69 |
| Quantidade × Ticket médio | -0,64 |
| Quantidade × Faturamento | -0,21 |

Os resultados apontam para três padrões:

- Associação positiva entre faturamento e ticket médio.
- Associação negativa entre quantidade de vendas e ticket médio.
- Associação fraca e negativa entre quantidade de vendas e faturamento.

Em conjunto, esses resultados sugerem que os períodos com maior volume de transações tendem a apresentar tickets menores, enquanto o faturamento acompanha mais de perto a variação do valor médio dos pedidos.

As correlações são descritivas e não demonstram causalidade. A análise anual, em particular, possui apenas quatro observações, o que limita sua robustez.

## Qualidade e Tratamento dos Dados

Durante a exploração, também foram identificados pontos importantes relacionados à estrutura e à padronização da base.

- **Identificadores de produtos:** a coluna `cod_produto` apresenta 457 valores distintos, enquanto `nome_produto` possui 19 produtos distintos. Nesse conjunto, o código funciona como identificador individual dos registros, não como uma identificação única de cada produto do catálogo.
- **Padronização de nomes:** foram encontradas grafias diferentes para produtos aparentemente relacionados, como `Micro-Ondas` e `Forno-Micro-Ondas`.
- **Inconsistências de nomenclatura:** o registro `Morotola Moto G5` apresenta uma possível inconsistência de escrita.
- **Validação de agregações:** foi identificado um erro no cálculo da quantidade de vendas por vendedor no código original, comprometendo os resultados dessa agregação.
- **Definição de métricas:** uma implementação anterior utilizava o valor médio das transações por ano em vez do faturamento anual total.

Esses pontos demonstram a importância de compreender a granularidade das variáveis, padronizar categorias e validar as agregações antes de construir indicadores e interpretar resultados.

## Conclusões

A análise revelou que o faturamento da base é fortemente influenciado por transações de alto valor, com concentração expressiva em poucos produtos, categorias, segmentos e localidades.

Também foi identificada uma mudança no comportamento das vendas entre 2012–2013 e 2014–2015, caracterizada pela redução do ticket médio e pelo aumento da participação das transações de menor valor.

As diferenças observadas entre vendedores e lojas reforçam que indicadores como quantidade de vendas, faturamento e ticket médio precisam ser analisados em conjunto para proporcionar uma avaliação mais completa do desempenho comercial.

Do ponto de vista analítico, o projeto demonstra como a exploração, a validação e a visualização de dados podem contribuir para identificar padrões, investigar diferenças de desempenho e transformar registros operacionais em informações relevantes para o negócio.

## Limitações da Análise

- **Valores extremos:** transações de alto valor influenciam significativamente o faturamento acumulado e as medidas de tendência central.
- **Período analisado:** a base contempla 2012 a 2015, limitando análises de longo prazo.
- **Dados de 2015:** o período termina em 02/12/2015, portanto não representa um ano completo.
- **Correlação anual:** os cálculos anuais utilizam apenas quatro observações, restringindo a robustez das associações encontradas.
- **Correlação não implica causalidade:** as relações identificadas são descritivas e não permitem estabelecer relações de causa e efeito.
- **Variáveis comerciais limitadas:** não estão disponíveis informações sobre custos, margens, estoque, perfil de clientes ou campanhas comerciais, impossibilitando análises mais aprofundadas de rentabilidade e comportamento dos consumidores.

## Tecnologias Utilizadas

| Categoria | Tecnologias |
|---|---|
| Linguagem | Python |
| Dashboard | Streamlit |
| Análise de Dados | Pandas, NumPy |
| Manipulação de Dados | OpenPyXL |
| Visualização | Plotly Express, Plotly Graph Objects, Matplotlib, Seaborn |
| Ambiente de análise | Jupyter Notebook |

## Base de Dados

O dashboard utiliza uma base de dados comercial em formato Excel (`dataset_vendas.xlsx`), contendo 12 colunas com registros de vendas, produtos, vendedores e lojas.

| Campo | Descrição |
|---|---|
| `data_venda` | Data da transação |
| `valor_venda` | Valor da venda |
| `categoria_produto` | Categoria do produto |
| `segmento_produto` | Segmento comercial |
| `marca_produto` | Marca do produto |
| `nome_produto` | Nome do produto |
| `cod_produto` | Identificador do registro de venda |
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
git clone https://github.com/Christian-Farias/Dashboard_de_Vendas_com_Streamlit.git
cd Dashboard_de_Vendas_com_Streamlit
```

### 2. Instalar Dependências

Para executar o dashboard (`app.py`):

```bash
pip install -r requirements.txt
```

Para executar também o notebook exploratório (`analises.ipynb`), instale as dependências de visualização e notebook:

```bash
pip install matplotlib seaborn jupyter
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
- Padronização automatizada de nomes e categorias de produtos.

---

**Desenvolvido com Python e Streamlit.**
