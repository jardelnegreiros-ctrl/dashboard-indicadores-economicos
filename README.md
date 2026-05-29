# Dashboard de Indicadores Econômicos

Projeto prático de análise de dados usando Python, API pública do Banco Central, SQLite e Streamlit.

## O Projeto

Criei um dashboard de indicadores econômicos em Python. O projeto consome dados da API pública do Banco Central, trata os dados com Pandas, salva em SQLite e apresenta um painel interativo com Streamlit e Plotly. Também organizei o projeto em módulos separados, criei automação local com arquivos .bat e registrei logs de atualização.

## Objetivo

Este projeto coleta dados econômicos da API pública do Banco Central do Brasil, armazena os dados em um banco SQLite local e apresenta as informações em um dashboard interativo.

O fluxo do projeto é:

API pública → Python → SQLite → Streamlit → Dashboard

## Indicadores coletados

- Selic
- IPCA

## Tecnologias utilizadas

- Python
- Requests
- Pandas
- SQLite
- Streamlit
- Plotly
- OpenPyXL
- Windows Batch Script

## Funcionalidades

- Coleta de dados via API pública
- Armazenamento em banco SQLite
- Dashboard interativo
- Filtro por indicador
- Filtro por período
- Cards com indicadores principais
- Gráfico de linha
- Tabela de dados
- Exportação para CSV
- Exportação para Excel
- Atualização por duplo clique no Windows
- Registro de logs de atualização

## Estrutura do projeto

```text

dashboard_indicadores_limpo/
│
├── app.py
├── banco.py
├── coletor.py
├── requirements.txt
├── README.md
├── iniciar_app.bat
├── atualizar_dados.bat
│
├── dados/
│   └── indicadores.db
│
├── exports/
│   └── indicadores_economicos.xlsx
│
└── logs/
    └── atualizacao.log
```

# 2. Como rodar o projeto

## Criar ambiente virtual

python -m venv .venv

## Ativar ambiente virtual

.venv\Scripts\activate

## Instalar dependências

pip install -r requirements.txt

## Atualizar os dados

python coletor.py

## Abrir o dashboard

python -m streamlit run app.py

## Execução no Windows

Para abrir o dashboard com duplo clique:

iniciar_app.bat

## Para atualizar os dados com duplo clique:

atualizar_dados.bat

## Aprendizados

Neste projeto foram praticados:

* Consumo de API pública
* Tratamento de JSON
* Manipulação de dados com Pandas
* Armazenamento em SQLite
* Criação de dashboard com Streamlit
* Visualização com Plotly
* Exportação CSV e Excel
* Organização modular de projeto Python
* Automação local com arquivos .bat
* Registro de logs## Possíveis melhorias futuras

## Possíveis melhorias futuras

* Adicionar mais indicadores econômicos
* Criar comparação entre séries normalizadas
* Adicionar média móvel
* Criar variação mensal e acumulada
* Publicar o dashboard na nuvem
* Integrar com Power BI
* Migrar o banco de SQLite para PostgreSQL

## Autor

Projeto desenvolvido como exercício prático de aprendizagem em análise de dados.
