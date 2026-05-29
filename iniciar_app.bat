@echo off
cd /d C:\Projetos\dashboard_indicadores_limpo
call .venv\Scripts\activate
python -m streamlit run app.py
pause