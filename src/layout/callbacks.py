from __future__ import annotations

from typing import List, Optional

import pandas as pd
import base64
from dash import Input, Output, State, html, no_update, callback_context

from src.servicos.indicadores import (
    FiltrosPainel,
    calcular_resumo_pedidos,
    gerar_alertas_variacao,
    gerar_distribuicao_canais,
    gerar_serie_receita,
    gerar_status_campanhas,
    gerar_sugestoes,
)
from src.servicos.exportacao import gerar_csv_pedidos, gerar_excel_campanhas


def _converter_data(valor: Optional[str]) -> Optional[pd.Timestamp]:
    if valor is None:
        return None
    return pd.to_datetime(valor)


def _criar_filtros(start: Optional[str], end: Optional[str], canais: Optional[List[str]], tipos: Optional[List[str]]):
    return FiltrosPainel(
        data_inicial=_converter_data(start),
        data_final=_converter_data(end),
        canais=canais,
        tipos_campanha=tipos,
    )


def _formata_moeda(valor: float) -> str:
    return f'R$ {valor:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')


def registrar_callbacks(aplicacao):
    @aplicacao.callback(
        Output('kpi-receita', 'children'),
        Output('kpi-pedidos', 'children'),
        Output('kpi-ticket', 'children'),
        Output('kpi-cancelamento', 'children'),
        Output('kpi-preparo', 'children'),
        Output('grafico-receita', 'figure'),
        Output('grafico-canais', 'figure'),
        Output('grafico-campanhas', 'figure'),
        Output('lista-alertas', 'children'),
        Output('botao-alertas', 'children'),
        Output('lista-sugestoes', 'children'),
        Input('filtro-periodo', 'start_date'),
        Input('filtro-periodo', 'end_date'),
        Input('filtro-canais', 'value'),
        Input('filtro-tipos', 'value'),
        Input('botao-alertas', 'n_clicks'),
    )
    def atualizar_paineis(start_date, end_date, canais, tipos, n_clicks_alertas):
        filtros = _criar_filtros(start_date, end_date, canais, tipos)
        resumo = calcular_resumo_pedidos(filtros)
        grafico_receita = gerar_serie_receita(filtros)
        grafico_canais = gerar_distribuicao_canais(filtros)
        grafico_campanhas = gerar_status_campanhas(filtros)
        alertas_completos = gerar_alertas_variacao(filtros)
        mostrar_todos = bool(n_clicks_alertas and n_clicks_alertas % 2 == 1)
        limite_alertas = 3
        if len(alertas_completos) > limite_alertas:
            if mostrar_todos:
                alertas_visiveis = alertas_completos
                texto_botao_alertas = 'Ver menos alertas'
            else:
                alertas_visiveis = alertas_completos[:limite_alertas]
                texto_botao_alertas = f"Ver mais alertas ({len(alertas_completos) - limite_alertas})"
        else:
            alertas_visiveis = alertas_completos
            texto_botao_alertas = 'Todos os alertas exibidos'

        alertas = [html.Li(texto) for texto in alertas_visiveis]
        sugestoes = [html.Li(texto) for texto in gerar_sugestoes(filtros)]

        return (
            _formata_moeda(resumo['total_receita']),
            f"{resumo['total_pedidos']:,}".replace(',', '.'),
            _formata_moeda(resumo['ticket_medio']),
            f"{resumo['taxa_cancelamento']:.1f}%",
            f"{resumo['tempo_medio_preparo']:.0f} min",
            grafico_receita,
            grafico_canais,
            grafico_campanhas,
            alertas,
            texto_botao_alertas,
            sugestoes,
        )

    @aplicacao.callback(
        Output('download-pedidos', 'data'),
        Output('download-campanhas', 'data'),
        Input('botao-exportar-pedidos', 'n_clicks'),
        Input('botao-exportar-campanhas', 'n_clicks'),
        State('filtro-periodo', 'start_date'),
        State('filtro-periodo', 'end_date'),
        State('filtro-canais', 'value'),
        State('filtro-tipos', 'value'),
        prevent_initial_call=True,
    )
    def exportar_relatorios(n_csv, n_excel, start_date, end_date, canais, tipos):
        filtros = _criar_filtros(start_date, end_date, canais, tipos)
        disparo = callback_context.triggered
        if not disparo:
            return no_update, no_update
        prop_id = disparo[0]['prop_id']

        if prop_id.startswith('botao-exportar-pedidos'):
            conteudo = gerar_csv_pedidos(filtros)
            return (
                dict(content=conteudo.decode('utf-8'), filename='relatorio_pedidos.csv', type='text/csv'),
                no_update,
            )
        if prop_id.startswith('botao-exportar-campanhas'):
            conteudo = gerar_excel_campanhas(filtros)
            base64_bytes = base64.b64encode(conteudo).decode('utf-8')
            return (
                no_update,
                dict(
                    content=base64_bytes,
                    filename='relatorio_campanhas.xlsx',
                    type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
                    base64=True,
                ),
            )
        return no_update, no_update




