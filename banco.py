import sqlite3
import pandas as pd
from pathlib import Path


PASTA_PROJETO = Path(__file__).resolve().parent
PASTA_DADOS = PASTA_PROJETO / "dados"
PASTA_DADOS.mkdir(exist_ok=True)

CAMINHO_BANCO = PASTA_DADOS / "indicadores.db"


def conectar():
    return sqlite3.connect(CAMINHO_BANCO)


def criar_tabela():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS indicadores (
            data TEXT,
            indicador TEXT,
            valor REAL,
            coletado_em TEXT DEFAULT CURRENT_TIMESTAMP,
            PRIMARY KEY (data, indicador)
        )
    """)

    conexao.commit()
    conexao.close()


def salvar_dados(df):
    conexao = conectar()

    for _, linha in df.iterrows():
        conexao.execute("""
            INSERT OR REPLACE INTO indicadores (data, indicador, valor)
            VALUES (?, ?, ?)
        """, (
            linha["data"].strftime("%Y-%m-%d"),
            linha["indicador"],
            float(linha["valor"])
        ))

    conexao.commit()
    conexao.close()


def carregar_dados():
    criar_tabela()

    conexao = conectar()

    df = pd.read_sql_query("""
        SELECT data, indicador, valor, coletado_em
        FROM indicadores
        ORDER BY data, indicador
    """, conexao)

    conexao.close()

    if not df.empty:
        df["data"] = pd.to_datetime(df["data"])
        df["valor"] = pd.to_numeric(df["valor"], errors="coerce")

    return df


if __name__ == "__main__":
    criar_tabela()
    print("Banco criado/verificado com sucesso.")
    print("Banco usado:", CAMINHO_BANCO)