from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Iterable, List, Optional

import pandas as pd
import plotly.express as px

from src.dados.carga_dados import (
    carregar_campanhas,
    carregar_fila_campanhas,
    carregar_pedidos,
    MAPEAMENTO_STATUS_CAMPANHA,
    MAPEAMENTO_TIPO_CAMPANHA,
)


@dataclass
class FiltrosPainel:
    data_inicial: Optional[pd.Timestamp]
    data_final: Optional[pd.Timestamp]
    canais: Optional[Iterable[str]]
    tipos_campanha: Optional[Iterable[str]]


COLORIR_CANAIS = {
    'WHATSAPP': '#25D366',
    'APP': '#F97316',
    'WEB': '#55392B',
    'EPADOCA': '#FF6D38',
    'ANOTAAI': '#FF9248',
    '99FOOD': '#55312B',
}

COLORIR_STATUS_CAMPANHA = {
    'Rascunho': '#CBD5F5',
    'Cancelada': '#F43F5E',
    'Publicada': '#FACC15',
    'Concluída': '#16A34A',
}

CAMADAS_CARDS = [
    'Receita total',
    'Pedidos',
    'Ticket médio',
    'Cancelamentos',
    'Tempo médio de preparo',
]


def _aplicar_filtros_pedidos(base: pd.DataFrame, filtros: FiltrosPainel) -> pd.DataFrame:
    dados = base.copy()
    if filtros.data_inicial is not None:
        dados = dados[dados['createdAt'] >= filtros.data_inicial]
    if filtros.data_final is not None:
        dados = dados[dados['createdAt'] <= filtros.data_final]
    if filtros.canais:
        dados = dados[dados['salesChannel'].isin(filtros.canais)]
    return dados


def _aplicar_filtros_campanhas(base: pd.DataFrame, filtros: FiltrosPainel) -> pd.DataFrame:
    dados = base.copy()
    if filtros.tipos_campanha:
        dados = dados[dados['badge'].isin(filtros.tipos_campanha)]
    return dados


def calcular_resumo_pedidos(filtros: FiltrosPainel) -> Dict[str, float]:
    pedidos = _aplicar_filtros_pedidos(carregar_pedidos(), filtros)
    total_receita = pedidos['totalAmount'].sum()
    total_pedidos = len(pedidos)
    ticket_médio = total_receita / total_pedidos if total_pedidos else 0
    taxa_cancelamento = (
        len(pedidos[pedidos['statusLegivel'] == 'Cancelado']) / total_pedidos * 100 if total_pedidos else 0
    )
    tempo_medio_preparo = pedidos['preparationTime'].mean()

    return {
        'total_receita': total_receita,
        'total_pedidos': total_pedidos,
        'ticket_medio': ticket_médio,
        'taxa_cancelamento': taxa_cancelamento,
        'tempo_medio_preparo': tempo_medio_preparo or 0,
    }


def gerar_serie_receita(filtros: FiltrosPainel):
    pedidos = _aplicar_filtros_pedidos(carregar_pedidos(), filtros)
    if pedidos.empty:
        return px.line(title='Sem dados para o período selecionado')

    serie = (
        pedidos.groupby(pedidos['createdAt'].dt.date)['totalAmount']
        .sum()
        .reset_index(name='receita')
    )
    figura = px.line(serie, x='createdAt', y='receita', title='Receita diária')
    figura.update_traces(line_color='#FF6D38')
    figura.update_layout(margin=dict(l=20, r=20, t=50, b=30))
    return figura


def gerar_distribuicao_canais(filtros: FiltrosPainel):
    pedidos = _aplicar_filtros_pedidos(carregar_pedidos(), filtros)
    if pedidos.empty:
        return px.bar(title='Sem pedidos para exibir')

    distribuicao = (
        pedidos.groupby('salesChannel')['totalAmount']
        .sum()
        .reset_index(name='receita')
        .sort_values('receita', ascending=False)
    )
    figura = px.bar(
        distribuicao,
        x='salesChannel',
        y='receita',
        title='Receita por canal',
        color='salesChannel',
        color_discrete_map=COLORIR_CANAIS,
    )
    figura.update_layout(showlegend=False, margin=dict(l=20, r=20, t=50, b=30))
    return figura


def gerar_status_campanhas(filtros: FiltrosPainel):
    campanhas = _aplicar_filtros_campanhas(carregar_campanhas(), filtros)
    if campanhas.empty:
        return px.bar(title='Sem campanhas filtradas')

    estatisticas = (
        campanhas.groupby(['badge', 'statusLegivel'])['id']
        .count()
        .reset_index(name='quantidade')
    )
    figura = px.bar(
        estatisticas,
        x='badge',
        y='quantidade',
        color='statusLegivel',
        title='Status das campanhas por tipo',
        barmode='group',
        color_discrete_map=COLORIR_STATUS_CAMPANHA,
    )
    figura.update_layout(margin=dict(l=20, r=20, t=50, b=30), legend_title_text='Status')
    return figura


def gerar_alertas_variacao(filtros: FiltrosPainel) -> List[str]:
    pedidos = _aplicar_filtros_pedidos(carregar_pedidos(), filtros)
    if len(pedidos) < 2:
        return ["Volume de dados insuficiente para detectar variações."]

    serie = (
        pedidos.groupby(pedidos['createdAt'].dt.date)['totalAmount']
        .sum()
        .sort_index()
    )
    variacao = serie.pct_change().dropna() * 100
    alertas = []

    for data, percentual in variacao.items():
        if percentual >= 15:
            alertas.append(
                f"Receita de {data} cresceu {percentual:.1f}% em relação ao dia anterior. Reforce os canais que performaram bem."
            )
        elif percentual <= -15:
            alertas.append(
                f"Receita de {data} caiu {abs(percentual):.1f}% em relação ao dia anterior. Investigue possíveis falhas operacionais ou falta de campanha."
            )

    return alertas or ["Sem variações relevantes detectadas." ]

def gerar_sugestoes(filtros: FiltrosPainel) -> List[str]:
    pedidos = _aplicar_filtros_pedidos(carregar_pedidos(), filtros)
    campanhas = _aplicar_filtros_campanhas(carregar_campanhas(), filtros)
    sugerencias: List[str] = []

    if not pedidos.empty:
        cancela = (
            len(pedidos[pedidos['statusLegivel'] == 'Cancelado']) / len(pedidos) * 100 if len(pedidos) else 0
        )
        if cancela > 8:
            sugerencias.append('Taxa de cancelamento elevada. Reforce comunicação de prazo e confirmações.')

        canal_top = (
            pedidos.groupby('salesChannel')['totalAmount'].sum().sort_values(ascending=False).head(1)
        )
        if not canal_top.empty:
            canal = canal_top.index[0]
            sugerencias.append(f'O canal {canal} lidera a receita. Considere campanhas adicionais focadas nele.')

    if not campanhas.empty:
        badge_popular = campanhas['badge'].value_counts().idxmax()
        status_prev = campanhas['statusLegivel'].value_counts().idxmax()
        sugerencias.append(
            f'O tipo "{badge_popular}" tem maior volume recente e status predominante {status_prev}. Replique o formato.'
        )

    return sugerencias or ['Sem sugestões automáticas para o filtro atual.']

