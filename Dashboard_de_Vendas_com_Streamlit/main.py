"""Atalho de compatibilidade.

O código da aplicação fica em ``app.py``, na raiz do projeto. Este arquivo apenas
executa aquela aplicação, para quem estiver acostumado a rodar este caminho:

    streamlit run Dashboard_de_Vendas_com_Streamlit/main.py
"""

import runpy
from pathlib import Path

APP_PRINCIPAL = Path(__file__).resolve().parents[1] / "app.py"
runpy.run_path(str(APP_PRINCIPAL), run_name="__main__")
