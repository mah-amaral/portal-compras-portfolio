# Portal de Compras (versão de portfólio)

Portal de BI para a área de Compras de uma rede de cafeterias, com dez módulos de análise de gasto, fornecedores, preços, custo da mercadoria e entregas. Todos os dados são sintéticos.

[![Publicar no GitHub Pages](https://github.com/mah-amaral/portal-compras-portfolio/actions/workflows/pages.yml/badge.svg)](https://github.com/mah-amaral/portal-compras-portfolio/actions/workflows/pages.yml)

**Site publicado:** <https://mah-amaral.github.io/portal-compras-portfolio/>

![Menu principal do portal](docs/img/menu.webp)

## Contexto

No trabalho, desenvolvi um portal de BI que centraliza os dados de compras de uma holding de food service e é usado pela diretoria e pelos compradores no dia a dia. Este repositório é a versão pública desse projeto: mesma arquitetura, mesmas análises e mesmo pipeline, aplicados a uma empresa fictícia, a **Quintaluz Cafés**.

A rede fictícia tem 23 lojas em três formatos e uma central de produção:

| Formato | Lojas | Perfil de compra |
|---|---|---|
| Cafeteria | 10 lojas de rua | Cafés especiais, leites, padaria e confeitaria |
| Bistrô | 5 lojas com cozinha | O mesmo da cafeteria, mais frios, hortifrúti e pratos de brunch |
| Quiosque | 8 pontos em shoppings e estações | Café para levar: mais descartáveis e itens prontos |
| Central de produção | 1 | Torra café verde e produz pães e bolos para as lojas |

## Problema

Uma área de Compras com dezenas de lojas recebe milhares de notas fiscais por mês, de centenas de fornecedores. Sem uma base consolidada, perguntas simples levam horas: quanto o preço de um item subiu, qual fornecedor entrega com atraso, quanto do gasto está concentrado em poucos fornecedores, qual loja tem o CMV fora da meta.

## O que foi feito

- **ETL em Python (pandas):** um script por módulo (`build_data.py`) lê as planilhas de notas, padroniza nomes de fornecedores, itens e categorias, converte unidades de medida e grava um `data.js` que o front-end lê.
- **Dez módulos independentes**, acessados por um menu central:

| Módulo | O que mostra |
|---|---|
| Overview Compras | Gasto, pedidos, fornecedores, ticket médio, inflação interna e histórico de CMV |
| Indicadores | KPIs mês a mês, CMV 2025 × 2026 com inflação, prazo médio de pagamento × dias de estoque |
| Fornecedores e Performance | Curva ABC, ranking, fornecedor × formato de loja, OTIF, regionalização por UF e saving potencial por item |
| CMV e CMC | Custo da mercadoria por loja, formato e região, com média, mediana e mapa |
| Análise de Itens | Histórico de preços, preço por região, Curva ABC, top itens e tabela detalhada com exportação para Excel |
| Categorias | Ranking, composição em treemap e evolução mensal |
| Commodities e Insights | Índice de preço pago comparado ao IPCA e ao dólar, e notícias de mercado |
| Pipeline de Projetos | Kanban de projetos e calendário de rodadas de RFP, com edição |
| Gestão do Conhecimento | Biblioteca de materiais e guia de strategic sourcing em 8 etapas |
| Compliance | Concentração da numeração de notas por fornecedor, com farol de risco |

- **Componentes compartilhados** (`shared/`): filtros com busca, calendário de período com seleção de vários meses, padrão único de gráficos e estilos de impressão. Quando o usuário escolhe vários meses, um item ou fornecedor presente em mais de um mês é contado uma vez só.
- **Gerador de dados sintéticos** (`scripts/gerar_dados_sinteticos.py`), descrito abaixo.
- **Deploy com verificação de vazamento:** antes de publicar, um script procura chaves de API, tokens, caminhos da máquina e termos sensíveis no código e em todo o histórico do Git. Se encontrar algo, a publicação para.

## Imagens

| Fornecedores e Performance | Análise de Itens |
|---|---|
| ![Visão geral de fornecedores, com a Curva ABC](docs/img/fornecedores.webp) | ![Histórico de preços](docs/img/itens.webp) |
| **CMV e CMC** | **Compliance** |
| ![Evolução mensal do CMV por formato de loja](docs/img/cmv.webp) | ![Farol de NF sequencial por fornecedor](docs/img/compliance.webp) |

## Tecnologias

- **Dados e ETL:** Python 3, pandas, NumPy, openpyxl
- **Front-end:** HTML, CSS e JavaScript sem framework, [Chart.js](https://www.chartjs.org/) para os gráficos e [SheetJS](https://sheetjs.com/) para a exportação em Excel (as duas incluídas no repositório)
- **Material gráfico:** Pillow
- **Publicação:** GitHub Pages, com deploy pelo GitHub Actions

## Como executar

Os arquivos `data.js` já estão no repositório. Para ver o portal, não é preciso instalar nada:

1. Abra `index.html` no navegador (os links são relativos e funcionam via `file://`), ou
2. Suba um servidor local e acesse <http://localhost:8743/index.html>:

   ```bash
   python -m http.server 8743
   ```

Para gerar os dados de novo e reconstruir todos os módulos (cerca de 10 minutos):

```bash
python -m venv .venv
.venv/Scripts/pip install -r requirements.txt      # Linux/macOS: .venv/bin/pip
.venv/Scripts/python scripts/build_all.py
```

- `python scripts/gerar_dados_sinteticos.py` gera só as planilhas de `raw-data/`.
- `python scripts/build_all.py --so-build` reconstrói os módulos a partir das planilhas existentes.
- `python scripts/verificar_vazamento.py --historico` roda localmente a mesma verificação do deploy.

Na demonstração, a edição do Pipeline de Projetos usa a senha `demo`, mostrada na própria janela. As edições ficam só no navegador de quem visita, e o botão "Restaurar dados de exemplo" volta aos dados originais.

## Dados sintéticos

O gerador usa semente fixa (`SEED = 20261030`): rodar de novo produz exatamente os mesmos dados. As planilhas seguem o mesmo esquema (abas, colunas e tipos) que os `build_data.py` esperam.

| Arquivo | Conteúdo |
|---|---|
| `base-raw-compras.xlsx` | Cerca de 60 mil linhas de itens de nota fiscal (jan a ago/2026), cerca de 150 fornecedores e 225 itens |
| `complemento_fornecedores.xlsx` | CNPJ, UF e prazo médio de pagamento de cada fornecedor |
| `OTIF_base.xlsx` | Pedidos com previsão, entrega, atraso e completude |
| `base-CMC.xlsx` / `cmv-casas.xlsx` | Vendas, compras, CMC e CMV por loja e mês |
| `base-KPIs.xlsx` | Inflação interna, PMP, DIO, cotações, contratos e CMV (jan/2025 a ago/2026) |
| `indices-mercado.json` | IPCA por grupo e dólar, séries simuladas |

Para os dados se comportarem como os de uma rede real:

- **Concentração de gasto:** a popularidade dos itens segue uma distribuição lognormal e o porte dos fornecedores, uma distribuição de Pareto, o que produz uma Curva ABC realista. O mix de compra muda por formato de loja.
- **Preços no tempo:** cada item tem uma tendência com ruído, mais um choque mensal da sua família de commodity (café, leite, cacau, trigo, açúcar e frutas), além de diferenças por região e fornecedor.
- **Sazonalidade:** as cafeterias vendem mais no frio e menos nas férias de verão.
- **Coerência entre bases:** as compras da base de CMC somam as notas de cada loja e mês, os pedidos do OTIF são as próprias notas, e a inflação interna é calculada sobre as notas.
- **Casos de borda de propósito:** grafias diferentes do mesmo fornecedor, caixa faturada como unidade, item na categoria errada, transação intercompany, loja inaugurada no meio do período e linhas sem quantidade. O ETL precisa tratar cada um.

Os nomes de fornecedores são formados por sílabas sorteadas. Os CNPJs têm dígitos verificadores válidos, com a raiz na faixa 90.000.000 a 99.999.999, reservada aqui para dados fictícios.

## Estrutura do repositório

```
index.html                 menu principal
modules/<módulo>/          index.html, style.css, dashboard.js, data.js e build_data.py
shared/                    filtros, calendário, gráficos, tema e impressão
shared_py/                 ETL comum (notas -> base consolidada) e catálogo da rede fictícia
scripts/                   gerador de dados, build, montagem do site e verificação de vazamento
.github/workflows/pages.yml  deploy no GitHub Pages
raw-data/                  planilhas geradas (fora do Git)
```

## Limitações

- O site é estático: não há banco de dados nem login. As edições do Pipeline de Projetos ficam no navegador de quem visita.
- A reconstrução completa dos dados leva cerca de 10 minutos.
- Os dados cobrem um período fixo (jan/2025 a ago/2026). Para outro período, é preciso ajustar o gerador.
