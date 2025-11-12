# FECAP - Fundação de Comércio Álvares Penteado

<p align="center">
  <a href="https://www.fecap.br/">
    <img src="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRhZPrRa89Kma0ZZogxm0pi-tCn_TLKeHGVxywp-LXAFGR3B1DPouAJYHgKZGV0XTEf4AE&usqp=CAU" alt="FECAP" border="0">
  </a>
</p>

# Foodlytics — Inteligência de dados para operações Cannoli

## Grupo Foodlytics

- **Integrantes:** [Leonardo Ferreira](https://www.linkedin.com/in/leoonaardoferreira/) e [Maria Kassandra Gomes](https://www.linkedin.com/in/maria-kassandra-a-a6b406284)
- **Professores Orientadores:** [Victor Bruno Alexander Rosetti de Quiroz](https://www.linkedin.com/in/victorbarq/), [Rafael Diogo Rossetti](https://www.linkedin.com/in/rafael-diogo-rossetti/), [Marcos Minoru Nakatsugawa](https://www.linkedin.com/in/marcosminorunakatsugawa/), [Rodrigo da Rosa](https://www.linkedin.com/in/rodrigo-da-rosa-phd/), [Renata Muniz do Nascimento](https://www.linkedin.com/in/remuniz/)

## Sumário

- [Contexto do desafio](#contexto-do-desafio)
- [Solução Foodlytics](#solução-foodlytics)
- [Principais funcionalidades do painel](#principais-funcionalidades-do-painel)
- [Arquitetura e tecnologias](#arquitetura-e-tecnologias)
- [Estrutura de pastas](#estrutura-de-pastas)
- [Dados e documentos de apoio](#dados-e-documentos-de-apoio)
- [Como executar localmente](#como-executar-localmente)
- [Imagens e ferramentas do projeto](#imagens-e-ferramentas-do-projeto)
- [Futuro do projeto](#futuro-do-projeto)
- [Sobre a equipe](#sobre-a-equipe)
- [Licença](#licença)
- [Referências](#referências)

## Contexto do desafio

Há dificuldade em demonstrar aos clientes diretos — restaurantes, esfiharias e pizzarias — o impacto positivo da Cannoli em seus negócios. As ofertas comerciais enviadas hoje não apresentam correlações claras entre campanhas e aumento real de pedidos finalizados.

Trabalhamos com bases semicolon e múltiplos relatórios no Kit de Dados Cannoli; contudo, os dados estavam dispersos, pouco visuais e sem rastreabilidade. O Foodlytics surge para organizar essa inteligência e transformar negociações em argumentos embasados.

## Solução Foodlytics

> “Criamos o Foodlytics, um painel online que reúne os principais dados da Cannoli e conta histórias acionáveis para os parceiros.”

- **Principais dados organizados** de forma visual, conectando campanhas, filas de disparo, clientes e pedidos.
- **Análises gráficas e preditivas** com foco na previsibilidade de pedidos finalizados e identificação de gargalos operacionais.
- **Modelos de Machine Learning** (em evolução) para projetar o volume de pedidos com maior precisão.
- **Interface acessível e interativa** construída com Dash/Plotly (Python) sobre Flask, com filtros dinâmicos e exportações instantâneas.
- **Linha do tempo completa** com indicadores operacionais, alertas automáticos e sugestões prescritivas por parceiro Cannoli.

## Principais funcionalidades do painel

- **Filtros e contexto** (`src/layout/componentes.py`): período, canais e badges com botões de exportação.
- **KPIs e visualizações** (`src/servicos/indicadores.py`): receita, pedidos, ticket médio, cancelamentos, tempo médio de preparo, séries temporais e distribuição por canal.
- **Alertas e sugestões automáticas** (`src/layout/callbacks.py`): detecção de variações diárias acima de 15% e recomendações imediatas para o time comercial.
- **Exportação pronta para entrega** (`src/servicos/exportacao.py`): relatórios CSV/Excel gerados diretamente no dashboard.
- **Governança de dados** (`src/dados/carga_dados.py`): normalização de datas, valores e status, com cache para ganho de performance.

## Arquitetura e tecnologias

| Camada | Tecnologias / arquivos |
| --- | --- |
| Coleta e preparação | `pandas`, `numpy`, `src/dados/carga_dados.py` (normalização dos CSV com `;`) |
| Aplicação web | Dash + Plotly (UI e gráficos), Flask (server do Dash), `src/aplicacao.py` |
| Lógica de negócio | Serviços em `src/servicos` para indicadores, alertas, sugestões e exportação |
| Visual | `assets/estilos.css` e `brand.css`, fontes Google Inter, paleta Foodlytics |
| Persistência | Arquivos `dados/brutos/*.csv` provenientes do Kit de Dados Cannoli |
| Relatórios | `openpyxl` para `.xlsx` e downloads configurados em Dash |

As dependências estão descritas em `requirements.txt`, garantindo reprodutibilidade.

## Estrutura de pastas

```
.
├── assets/
│   └── estilos.css
├── dados/
│   └── brutos/
│       ├── Campaign_semicolon.csv
│       ├── CampaignQueue_semicolon.csv
│       ├── Customer_semicolon.csv
│       └── Order_semicolon.csv
├── documentos/
│   ├── Entrega 1/
│   │   ├── Álgebra Linear, Vetores e Geometria Analítica
│   │   ├── Inteligência Artificial e Aprendizagem de Máquina
│   │   ├── Projeto Interdisciplinar Inteligência Artificial
│   │   ├── Psicologia, Liderança e Soft Skills
│   │   └── Sistemas Operacionais e Computação em Nuvem
│   ├── Entrega 2/
│   │   ├── Álgebra Linear, Vetores e Geometria Analítica/
│   │   │   └── Relatorio_Entrega2.pdf
│   │   ├── Inteligência Artificial e Aprendizagem de Máquina/
│   │   │   └── Entrega2_IAML.ipynb
│   │   ├── Psicologia, Liderança e Soft Skills/
│   │   │   └── Entrega 02 - Psicologia, Liderança e Soft Skills-1.pdf
│   │   └── Sistemas Operacionais e Computação em Nuvem/
│   │       ├── Dockerfile
│   │       ├── Entrega 2-Sistemas Operacionais-1.pdf
│   │       ├── meu-nginx/
│   │       │   ├── Dockerfile
│   │       │   ├── Dockerfile.txt
│   │       │   └── index.html
│   │       └── python-app/
│   │           ├── app.py
│   │           ├── app0.py
│   │           ├── Dockerfile
│   │           └── wait-for-db.sh
│   ├── Banner_PI_80x120 - Copiar2.pdf
│   ├── Documento - Projeto de Extensão - COM Empresa.docx
│   └── README.md
├── imagens/
│   ├── logo-laranja.png
│   └── logo.png
├── src/
│   ├── aplicacao.py
│   ├── dados/
│   │   └── carga_dados.py
│   ├── layout/
│   │   ├── componentes.py
│   │   └── callbacks.py
│   └── servicos/
│       ├── indicadores.py
│       └── exportacao.py
├── Kit_Dados_Cannoli_FECAP.docx
├── PI_5CCOMP_202502_Versão_Aluno.pdf
└── README.md
```

## Dados e documentos de apoio

- **Bases semicolon** em `dados/brutos`, com campanhas, filas, clientes e pedidos.
- **Kit de Dados Cannoli** (`Kit_Dados_Cannoli_FECAP.docx`): dicionário de dados, premissas e instruções de coleta.
- **Documentos acadêmicos** em `documentos/Entrega 1` e `documentos/Entrega 2`, com relatórios (`Relatorio_Entrega2.pdf`), notebooks (`Entrega2_IAML.ipynb`) e os exercícios de Docker/Deploy utilizados nas disciplinas.
- **Materiais institucionais e de divulgação**: `documentos/Banner_PI_80x120 - Copiar2.pdf` e o `Documento - Projeto de Extensão - COM Empresa.docx`.
- **Guia PI** (`PI_5CCOMP_202502_Versão_Aluno.pdf`): orientador oficial do Projeto Interdisciplinar 2025.

Esses insumos sustentam o storytelling com clientes e o processo avaliativo dentro da FECAP.

## Como executar localmente

1. **Pré-requisitos**: Python 3.10+, pip e (opcional) virtualenv.
2. **Baixar/clonar** o projeto e entrar na pasta `Projeto3-`.
3. **(Opcional) Criar ambiente virtual**:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\activate
   ```
4. **Instalar dependências**:
   ```powershell
   pip install -r requirements.txt
   ```
5. **Rodar o dashboard**:
   ```powershell
   python src\aplicacao.py
   ```
6. **Acessar** `http://127.0.0.1:8050` (ou endereço exibido no terminal) e navegar pelos filtros.

Os dados são carregados automaticamente do diretório `dados/brutos`; mantenha a estrutura para evitar erros de caminho.

## Imagens e ferramentas do projeto

- `imagens/logo-laranja.png` e `imagens/logo.png`: identidades visuais utilizadas em banners e no painel.
- `assets/estilos.css` e `brand.css`: camada de estilo com tipografia Inter, cards responsivos e esquema de cores inspirado na Cannoli.
- Stack tecnológica: Dash + Plotly, Pandas, NumPy, OpenPyXL e Flask (servidor interno do Dash).

## Futuro do projeto

1. **Próximos passos**: aperfeiçoar os modelos de Machine Learning integrando variáveis externas (clima, sazonalidade, comportamento do consumidor) para previsões mais precisas e adaptáveis.
2. **Longo prazo**: transformar o Foodlytics em uma plataforma analítica inteligente, capaz de aprender continuamente, gerar insights automatizados e oferecer recomendações com base em IA explicável.
3. **Visão 360°**: evoluir para um ecossistema autônomo de análise e decisão, impulsionando eficiência operacional e crescimento sustentável dos parceiros Cannoli.

## Sobre a equipe

Somos estudantes de Ciência da Computação com foco em análise de dados e inteligência artificial. O desenvolvimento foi colaborativo, cobrindo front-end do painel, visualização dos dados, modelagem preditiva, análises estatísticas e back-end. Estruturamos a lógica em matrizes para analisar pedidos mensais, implementamos recomendações baseadas no histórico de finalizações e utilizamos máquina virtual para integrar os componentes do sistema com melhor desempenho.

## Licença

Este projeto está licenciado sob **Creative Commons CC BY 4.0**. Saiba mais em <https://creativecommons.org/licenses/by/4.0/>.

## Referências

1. <https://github.com/iuricode/readme-template>
2. <https://github.com/gabrieldejesus/readme-model>
3. <https://plotly.com/python/>
4. <https://dash.plotly.com/>
5. <https://pandas.pydata.org/>
6. <https://chooser-beta.creativecommons.org/>
