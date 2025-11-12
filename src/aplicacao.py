from __future__ import annotations

from pathlib import Path

from dash import Dash

from src.dados.carga_dados import carregar_campanhas, carregar_pedidos
from src.layout.callbacks import registrar_callbacks
from src.layout.componentes import construir_layout

GOOGLE_FONTS = 'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap'
ASSETS_PASTA = Path(__file__).resolve().parents[1] / 'assets'


def _obter_opcoes() -> tuple[list[str], list[str]]:
    pedidos = carregar_pedidos()
    campanhas = carregar_campanhas()
    canais = sorted(pedidos['salesChannel'].dropna().unique())
    badges = sorted(campanhas['badge'].fillna('Sem badge').unique())
    return canais, badges


def criar_aplicacao() -> Dash:
    canais, badges = _obter_opcoes()
    app = Dash(
        __name__,
        suppress_callback_exceptions=True,
        title='Cannoli Dashboard',
        external_stylesheets=[GOOGLE_FONTS],
        assets_folder=str(ASSETS_PASTA),
    )
    app.layout = construir_layout(canais, badges)
    registrar_callbacks(app)
    return app


aplicacao = criar_aplicacao()
servidor = aplicacao.server

if __name__ == '__main__':
    aplicacao.run_server(debug=True)
