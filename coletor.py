from datetime import datetime, timedelta

import requests
import pandas as pd

from banco import criar_tabela, salvar_dados


SERIES = {
    "Selic": 11,
    "IPCA": 433
}


def buscar_serie(nome_indicador, codigo_serie, data_inicial, data_final):
    url = (
        f"https://api.bcb.gov.br/dados/serie/bcdata.sgs.{codigo_serie}/dados"
        f"?formato=json&dataInicial={data_inicial}&dataFinal={data_final}"
    )

    resposta = requests.get(url, timeout=30)

    if resposta.status_code != 200:
        raise Exception(
            f"Erro ao acessar API para {nome_indicador}. "
            f"Status: {resposta.status_code}"
        )

    dados = resposta.json()

    if not dados:
        return pd.DataFrame(columns=["data", "indicador", "valor"])

    df = pd.DataFrame(dados)

    df["data"] = pd.to_datetime(df["data"], format="%d/%m/%Y")
    df["valor"] = pd.to_numeric(df["valor"], errors="coerce")
    df["indicador"] = nome_indicador

    df = df[["data", "indicador", "valor"]]
    df = df.dropna()
    df = df.drop_duplicates(subset=["data", "indicador"])

    return df


def atualizar_banco(dias=1825):
    criar_tabela()

    hoje = datetime.today()
    inicio = hoje - timedelta(days=dias)

    data_inicial = inicio.strftime("%d/%m/%Y")
    data_final = hoje.strftime("%d/%m/%Y")

    lista_dfs = []

    for nome, codigo in SERIES.items():
        df = buscar_serie(nome, codigo, data_inicial, data_final)
        lista_dfs.append(df)

    df_final = pd.concat(lista_dfs, ignore_index=True)

    if not df_final.empty:
        salvar_dados(df_final)

    return df_final


if __name__ == "__main__":
    df = atualizar_banco(dias=1825)

    print("Coleta finalizada com sucesso.")
    print("Colunas coletadas:")
    print(df.columns)
    print("\nIndicadores coletados:")
    print(df["indicador"].value_counts())
    print("\nÚltimos registros:")
    print(df.tail())