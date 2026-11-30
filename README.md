# Portal de Compras (versão de portfólio)

Portal de BI para a área de Compras do **Bendito Café**, uma rede fictícia de 15 cafeterias, com dez módulos de análise de gasto, fornecedores, preços, custo da mercadoria e entregas. Todos os dados são sintéticos.

[![Publicar no GitHub Pages](https://github.com/mah-amaral/portal-compras-portfolio/actions/workflows/pages.yml/badge.svg)](https://github.com/mah-amaral/portal-compras-portfolio/actions/workflows/pages.yml)

**Site publicado:** <https://mah-amaral.github.io/portal-compras-portfolio/>

![Menu principal do portal](docs/img/menu.webp)

> **O Bendito Café é uma empresa fictícia, e todos os dados deste repositório são sintéticos.** Lojas, fornecedores, compradores, itens, notas fiscais, valores, notícias e projetos foram inventados. Existe uma rede real chamada "Bendito" (cookies e cafés, no Rio de Janeiro) sem nenhuma relação com este projeto; por isso o aviso de empresa fictícia aparece no rodapé de todas as páginas.

## Contexto

No trabalho, desenvolvi um portal de BI que centraliza os dados de compras de uma holding de food service e é usado pela diretoria e pelos compradores no dia a dia. Este repositório é a versão pública desse projeto: mesma arquitetura, mesmas análises e mesmo pipeline, aplicados a uma empresa fictícia, o **Bendito Café**.

A rede tem 15 lojas em quatro formatos, em São Paulo, no Rio de Janeiro e em outras capitais, e uma central de produção que torra o café verde e assa pães e bolos para as lojas:

| Região | Loja de rua | Shopping | Quiosque | Corporativo |
|---|---|---|---|---|
| **SP** | Pinheiros, Vila Madalena, Moema, Cambuí (Campinas) | Jardim Aurora | Estação Norte | Torre Paulista |
| **RJ** | Botafogo, Icaraí (Niterói, inaugurada em jun/2026) | Orla Atlântica | — | Candelária |
| **Outras capitais** | Savassi (Belo Horizonte) | Araucárias (Curitiba), Lago Sul (Brasília) | Aeroporto Sul (Porto Alegre) | — |

As cidades e os bairros são reais; os shoppings e centros empresariais foram inventados.

| Formato | Perfil de compra |
|---|---|
| Loja de rua | Salão completo: cafés especiais e métodos filtrados, padaria e confeitaria de vitrine |
| Shopping | Movimento alto nas férias e nos fins de semana, mais bebidas prontas e descartáveis |
| Quiosque | Café para levar em estação e aeroporto: o maior peso de copos, tampas e embalagens |
| Corporativo | Pico no café da manhã, movimento menor em janeiro e julho |

As compras se dividem em oito categorias: café em grão, laticínios e bebidas vegetais, panificação e confeitaria, chás e infusões, xaropes e complementos, bebidas prontas, descartáveis e embalagens, limpeza e MRO. Máquinas e serviços também aparecem na base, como "não produto", e ficam fora das análises de compra de insumos.

## Problema

Uma área de Compras com dezenas de lojas recebe milhares de notas fiscais por mês, de centenas de fornecedores. Sem uma base consolidada, perguntas simples levam horas: quanto o preço de um item subiu, qual fornecedor entrega com atraso, quanto do gasto está concentrado em poucos fornecedores, qual loja tem o CMV fora da meta.

## O que foi feito

- **ETL em Python (pandas):** um script por módulo (`build_data.py`) lê as planilhas de notas, padroniza nomes de fornecedores, itens e categorias, converte unidades de medida e grava um `data.js` que o front-end lê.
- **Dez módulos independentes**, acessados por um menu central com grupos recolhíveis:

| Módulo | O que mostra |
|---|---|
| Overview Compras | Gasto, pedidos, fornecedores, ticket médio, inflação interna e histórico de CMV |
| Indicadores | KPIs mês a mês, CMV 2025 × 2026 com inflação, prazo médio de pagamento × dias de estoque |
| Fornecedores e Performance | Curva ABC, ranking, fornecedor × formato de loja, OTIF, regionalização por UF e saving potencial por item |
| CMV e CMC | Custo da mercadoria por loja, formato e região, com o CMC aberto em alimentos, cafés e bebidas, média, mediana e mapa |
| Análise de Itens | Histórico de preços, preço por formato e região, Curva ABC, top itens e tabela detalhada com exportação para Excel, sempre na unidade de referência de cada item |
| Categorias | Ranking, composição em treemap e evolução mensal |
| Commodities e Insights | Índice de preço pago (café, leite, trigo, açúcar, cacau e frutas) comparado ao IPCA e ao dólar, e notícias de mercado |
| Pipeline de Projetos | Kanban de projetos e calendário de rodadas de RFP, com edição |
| Gestão do Conhecimento | Biblioteca de materiais e guia de strategic sourcing em 8 etapas, com slides e PDF |
| Compliance | Concentração da numeração de notas por fornecedor, com farol de risco e cards clicáveis |

- **Componentes compartilhados** (`shared/`): topbar com botão de tema claro/escuro, filtros com busca, calendário de período com seleção de vários meses, padrão único de gráficos, estilos de impressão e o aviso de empresa fictícia no rodapé. Quando o usuário escolhe vários meses, um item ou fornecedor presente em mais de um mês é contado uma vez só.
- **Gerador de dados sintéticos** (`scripts/gerar_dados_sinteticos.py`), descrito abaixo.
- **Deploy com verificação de vazamento:** antes de publicar, um script procura chaves de API, tokens, caminhos da máquina e termos sensíveis no código e em todo o histórico do Git. Se encontrar algo, a publicação para.

## Imagens

| Fornecedores e Performance | Análise de Itens |
|---|---|
| ![Visão geral de fornecedores, com a Curva ABC](docs/img/fornecedores.webp) | ![Histórico de preços](docs/img/itens.webp) |
| **CMV e CMC** | **Compliance** |
| ![Evolução mensal do CMV por formato de loja](docs/img/cmv.webp) | ![Farol de NF sequencial por fornecedor](docs/img/compliance.webp) |

## Identidade visual

Tons de café, do grão torrado ao creme do leite, com verde musgo de apoio. **Todas as cores e fontes ficam em um único arquivo, [`shared/portal-tokens.css`](shared/portal-tokens.css)**: os CSS dos módulos usam só as variáveis dele, e o JavaScript dos gráficos lê as mesmas variáveis com `cor('--token')` (`shared/portal-tema.js`). Para mudar a identidade, basta editar esse arquivo.

| Papel | Claro | Escuro |
|---|---|---|
| Espresso: topbar, cabeçalhos e painel do menu | `#2E1D14` | `#0F0A07` |
| Café torrado: cor principal, dados e foco | `#5C3A21` | `#D6A77A` |
| Caramelo: aba, chip e ação primária ativos | `#C08B56` | `#D29B62` |
| Creme: fundo / card | `#F4ECE1` / `#FFFBF5` | `#17110D` / `#221913` |
| Verde musgo: apoio | `#3F4A2F` | `#A3B47E` |
| Texto / texto secundário | `#2E1D14` / `#6B5546` | `#F2E8DC` / `#C9B8A6` |
| Status positivo / atenção / negativo | `#3F6B35` / `#B2783A` / `#A23B2C` | `#8FBF7A` / `#E8B04F` / `#E8826F` |

- **Séries de gráfico:** 12 cores em ordem fixa (café, caramelo, musgo, ardósia, terracota, areia, ameixa, eucalipto, mel, oliva, rosé e cinza-areia). As oito primeiras têm contraste de pelo menos 3:1 sobre o card e se distinguem bem entre si, nos dois modos.
- **Contraste:** textos e controles atendem ao WCAG AA (4,5:1 para texto, 3:1 para texto grande e elementos gráficos) nos modos claro e escuro. Nos mapas de calor e no treemap, a cor do texto é escolhida pelo contraste com o fundo de cada célula.
- **Tipografia:** [Fraunces](https://fonts.google.com/specimen/Fraunces) nos títulos e [Inter](https://fonts.google.com/specimen/Inter) no texto e nos números, com algarismos tabulares para alinhar as tabelas. As duas têm licença aberta e são carregadas do Google Fonts, com fontes do sistema como reserva.
- **Modo escuro:** segue a preferência do sistema; o botão no topo troca o tema e lembra a escolha no navegador.
- **Logo:** um grão de café caramelo com uma folha verde musgo, num círculo espresso, em versão horizontal, ícone e favicon (`assets/`), gerados por `scripts/gerar_logo.py` a partir de formas geométricas simples.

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

Para gerar os dados de novo e reconstruir todos os módulos (cerca de 5 minutos):

```bash
python -m venv .venv
.venv/Scripts/pip install -r requirements.txt      # Linux/macOS: .venv/bin/pip
.venv/Scripts/python scripts/build_all.py
```

- `python scripts/gerar_dados_sinteticos.py` gera só as planilhas de `raw-data/`.
- `python scripts/build_all.py --so-build` reconstrói os módulos a partir das planilhas existentes.
- `python scripts/gerar_material_treinamento.py` gera de novo os slides e o PDF da Gestão do Conhecimento.
- `python scripts/gerar_logo.py` gera de novo o logo, o ícone e o favicon.
- `python scripts/verificar_vazamento.py --historico` roda localmente a mesma verificação do deploy.

Na demonstração, a edição do Pipeline de Projetos usa a senha `demo`, mostrada na própria janela. As edições ficam só no navegador de quem visita, e o botão "Restaurar dados de exemplo" volta aos dados originais.

## Dados sintéticos

O gerador usa semente fixa (`SEED = 20261030`): rodar de novo produz exatamente os mesmos dados. As planilhas seguem o mesmo esquema (abas, colunas e tipos) que os `build_data.py` esperam, por isso nenhuma página precisou de mudança de lógica.

| Arquivo | Conteúdo |
|---|---|
| `base-raw-compras.xlsx` | Cerca de 49 mil linhas de itens de nota fiscal (jan a ago/2026), 15 lojas e a central, cerca de 120 fornecedores e 170 itens, R$ 17 milhões no período |
| `complemento_fornecedores.xlsx` | CNPJ, UF e prazo médio de pagamento de cada fornecedor |
| `OTIF_base.xlsx` | Pedidos com previsão, entrega, atraso e completude |
| `base-CMC.xlsx` / `cmv-casas.xlsx` | Vendas, compras, CMC (alimentos, cafés e bebidas) e CMV por loja e mês |
| `base-KPIs.xlsx` | Inflação interna, PMP, DIO, cotações, contratos e CMV (jan/2025 a ago/2026) |
| `indices-mercado.json` | IPCA por grupo e dólar, séries simuladas |

Para os dados se comportarem como os de uma rede real:

- **Concentração de gasto:** a popularidade dos itens segue uma distribuição lognormal e o porte dos fornecedores, uma distribuição de Pareto, o que produz uma Curva ABC realista, com o blend de espresso e o leite barista no topo. O mix de compra muda por formato de loja.
- **Preços no tempo:** cada item tem uma tendência com ruído, mais um choque mensal da sua família de commodity (café, leite, cacau, trigo, açúcar e frutas), além de diferenças por região e fornecedor.
- **Sazonalidade:** as cafeterias vendem mais no frio e menos nas férias de verão; as lojas corporativas esvaziam em janeiro e julho, e shoppings e quiosques de estação e aeroporto enchem.
- **Coerência entre bases:** as compras da base de CMC somam as notas de cada loja e mês, os pedidos do OTIF são as próprias notas, e a inflação interna é calculada sobre as notas.
- **Casos de borda de propósito:** grafias diferentes do mesmo fornecedor, caixa faturada como unidade, item na categoria errada, transação intercompany, loja inaugurada no meio do período, quiosque sem código nas bases de CMC e linhas sem quantidade. O ETL precisa tratar cada um.

Os nomes de fornecedores são palavras inventadas, formadas por sílabas sorteadas. Os CNPJs têm dígitos verificadores válidos, com a raiz na faixa 90.000.000 a 99.999.999, reservada aqui para dados fictícios.

## Estrutura do repositório

```
index.html                 menu principal
404.html                   página de "não encontrada" do site publicado
assets/                    logo, ícone e favicon do Bendito Café
modules/<módulo>/          index.html, style.css, dashboard.js, data.js e build_data.py
shared/                    tema (portal-tokens.css, portal-tema.js), topbar, filtros, calendário, gráficos e impressão
shared_py/                 ETL comum (notas -> base consolidada) e catálogo das 15 lojas
scripts/                   gerador de dados, build, logo, material de treinamento, montagem do site e verificação de vazamento
docs/img/                  imagens deste README
.github/workflows/pages.yml  deploy no GitHub Pages
raw-data/                  planilhas geradas (fora do Git)
```

## Limitações

- O site é estático: não há banco de dados nem login. As edições do Pipeline de Projetos ficam no navegador de quem visita.
- A reconstrução completa dos dados leva cerca de 5 minutos.
- Os dados cobrem um período fixo (jan/2025 a ago/2026). Para outro período, é preciso ajustar o gerador.
- As fontes vêm do Google Fonts; sem internet, a página usa as fontes do sistema.
