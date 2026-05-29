from pathlib import Path

import pandas as pd
import streamlit as st
import plotly.express as px

from banco import criar_tabela, carregar_dados, CAMINHO_BANCO
from coletor import atualizar_banco


PASTA_PROJETO = Path(__file__).resolve().parent
PASTA_EXPORTS = PASTA_PROJETO / "exports"
PASTA_EXPORTS.mkdir(exist_ok=True)


st.set_page_config(
    page_title="Dashboard de Indicadores Econômicos",
    page_icon="📊",
    layout="wide"
)


st.title("📊 Dashboard de Indicadores Econômicos")
st.write("Projeto organizado: API Banco Central → Python → SQLite → Streamlit")

st.info(f"Banco usado: {CAMINHO_BANCO}")


criar_tabela()


with st.sidebar:
    st.header("Controles")

    dias = st.slider(
        "Quantidade de dias para buscar na API",
        min_value=365,
        max_value=3650,
        value=1825,
        step=365
    )

    atualizar = st.button("Atualizar dados agora")


if atualizar:
    with st.spinner("Buscando dados na API do Banco Central..."):
        atualizar_banco(dias=dias)
    st.success("Dados atualizados com sucesso!")


df = carregar_dados()


if df.empty:
    st.warning("Nenhum dado encontrado. Clique em 'Atualizar dados agora'.")
    st.stop()


colunas_necessarias = {"data", "indicador", "valor"}

if not colunas_necessarias.issubset(df.columns):
    st.error("Banco em formato incorreto.")
    st.write("Colunas encontradas:")
    st.write(list(df.columns))
    st.stop()


st.sidebar.subheader("Filtros")

indicadores = sorted(df["indicador"].unique())

indicadores_selecionados = st.sidebar.multiselect(
    "Indicadores",
    indicadores,
    default=indicadores
)

df = df[df["indicador"].isin(indicadores_selecionados)]

if df.empty:
    st.warning("Nenhum indicador selecionado.")
    st.stop()


data_min = df["data"].min()
data_max = df["data"].max()

periodo = st.sidebar.date_input(
    "Escolha o período",
    value=(data_min, data_max),
    min_value=data_min,
    max_value=data_max
)

if len(periodo) == 2:
    inicio, fim = periodo
    df_filtrado = df[
        (df["data"] >= pd.to_datetime(inicio)) &
        (df["data"] <= pd.to_datetime(fim))
    ]
else:
    df_filtrado = df.copy()


if df_filtrado.empty:
    st.warning("Nenhum dado no período selecionado.")
    st.stop()


st.subheader("Indicadores principais")

resumo = (
    df_filtrado.sort_values("data")
    .groupby("indicador")
    .agg(
        ultimo_valor=("valor", "last"),
        maior_valor=("valor", "max"),
        menor_valor=("valor", "min"),
        media=("valor", "mean"),
        registros=("valor", "count")
    )
    .reset_index()
)


cols = st.columns(len(resumo))

for i, linha in resumo.iterrows():
    with cols[i]:
        st.metric(
            label=linha["indicador"],
            value=f"{linha['ultimo_valor']:.4f}",
            help=f"Registros: {linha['registros']}"
        )


st.subheader("Resumo estatístico")
st.dataframe(resumo, use_container_width=True)


st.subheader("Evolução dos indicadores")

fig = px.line(
    df_filtrado,
    x="data",
    y="valor",
    color="indicador",
    markers=True,
    title="Selic x IPCA"
)

st.plotly_chart(fig, use_container_width=True)


st.subheader("Tabela de dados")
st.dataframe(df_filtrado, use_container_width=True)


st.subheader("Exportar dados")

csv = df_filtrado.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Baixar CSV",
    data=csv,
    file_name="indicadores_economicos.csv",
    mime="text/csv"
)


excel_path = PASTA_EXPORTS / "indicadores_economicos.xlsx"
df_filtrado.to_excel(excel_path, index=False)

with open(excel_path, "rb") as arquivo:
    st.download_button(
        label="Baixar Excel",
        data=arquivo,
        file_name="indicadores_economicos.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )