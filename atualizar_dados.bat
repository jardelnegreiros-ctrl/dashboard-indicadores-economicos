@echo off
cd /d C:\Projetos\dashboard_indicadores_limpo
call .venv\Scripts\activate
python coletor.py >> logs\atualizacao.log 2>&1