# Changelog

Todas as mudanças notáveis deste projeto serão documentadas neste arquivo.

O formato segue [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/) e o projeto usa
[Versionamento Semântico](https://semver.org/lang/pt-BR/) de forma leve.

## [Unreleased]

### Alterado
- O portal passa a representar o **Bendito Café**, rede fictícia de **15 cafeterias** em quatro formatos (loja de rua,
  shopping, quiosque e corporativo), em SP, RJ e outras capitais, com uma central de produção.
- Categorias de compra: café em grão, laticínios, panificação e confeitaria, chás e infusões, xaropes e complementos,
  bebidas prontas, descartáveis e embalagens, limpeza e MRO. Itens, fornecedores e compradores fictícios novos.
- Dados regenerados com a mesma semente: sazonalidade por formato, blend de espresso e leite barista no topo da Curva
  ABC e os mesmos casos de borda (grafias de fornecedor, intercompany, item reclassificado, loja nova, quiosque sem
  código no CMC).
- Nova identidade visual em tons de café com verde musgo: todas as cores e fontes centralizadas em
  `shared/portal-tokens.css`; gráficos leem as mesmas variáveis (`shared/portal-tema.js`). Contraste AA conferido.
- Tipografia Fraunces (títulos) e Inter (texto e números).
- Logo, ícone e favicon do Bendito Café (`scripts/gerar_logo.py`); slides e PDF do Guia de Strategic Sourcing
  refeitos na nova paleta.
- Nas páginas, "casa" passa a ser "loja" e "vertical" passa a ser "formato".

### Adicionado
- Modo escuro, que segue o sistema, com botão no topo de todas as páginas para trocar e lembrar a escolha.
- Aviso de empresa fictícia e dados sintéticos no rodapé de todas as páginas.
- Mapas de calor e treemap escolhem a cor do texto pelo contraste com cada célula.

### Removido
- Grupo "Assistente" do menu, com a página Supply Chat (`modules/supply-chat/`) e o servidor do assistente (`server/`).

### Adicionado
- Publicação no GitHub Pages com deploy automático a cada push na `main` (`.github/workflows/pages.yml`).
- Verificação de vazamento (`scripts/verificar_vazamento.py`) no código, no histórico do Git e no site montado,
  que bloqueia a publicação ao encontrar credenciais ou termos sensíveis.
- Montagem do site só com os arquivos do front-end (`scripts/montar_site.py`), `404.html` e `.nojekyll`.
- Pipeline de Projetos: aviso de demonstração e botão "Restaurar dados de exemplo".

### Alterado
- `requirements.txt` com versões fixas, para o workflow gerar os mesmos dados da máquina local.

## [1.0.0] - 2026-10-30

### Adicionado
- Versão de portfólio do Portal de Compras, com uma empresa fictícia de restaurantes (substituída depois pelo Bendito Café).
- Gerador de dados 100% sintéticos com semente fixa (`scripts/gerar_dados_sinteticos.py`) e reconstrução de todo o
  portal em um comando (`scripts/build_all.py`).
- Identidade visual própria: logo, favicon e paleta azul-anil.
- Guia de Strategic Sourcing com texto, slides e PDF originais (`scripts/gerar_material_treinamento.py`).
- Notícias de mercado, projetos e RFPs fictícios para as páginas de Commodities e Pipeline.
