# Cannoli Dashboard Interativo

MVP construído em Python (Dash + Plotly + Pandas) para analisar pedidos, campanhas e alertas da Cannoli Food Tech usando os arquivos `dados/brutos/*.csv`.

## Como executar

1. Crie e ative um ambiente virtual (opcional, mas recomendado):
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```
2. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
3. Rode o servidor Dash:
   ```bash
   python -m src.aplicacao
   ```
4. Acesse `http://127.0.0.1:8050` no navegador.

## Funcionalidades deste MVP
- Filtros por período, canal de venda e badge de campanha.
- KPIs principais: receita total, volume de pedidos, ticket médio, cancelamentos e tempo médio de preparo.
- Gráficos interativos (receita diária, distribuição por canal e status de campanhas).
- Alertas automáticos de variações anômalas na receita.
- Sugestões inteligentes baseadas no comportamento recente.
- Exportação de pedidos em CSV e campanhas em Excel.

## Próximos passos possíveis
- Autenticação e perfis (admin x cliente).
- Simulação de campanhas avançada e recomendações por IA.
- Módulo de benchmarking com anonimização entre restaurantes.
- Deploy em nuvem (Railway/Vercel) com agendamentos para atualizar os dados.
