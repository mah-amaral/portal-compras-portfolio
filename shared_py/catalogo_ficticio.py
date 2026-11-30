"""
Catalogo FICTICIO do Bendito Cafe — rede de 15 cafeterias: lojas, formatos e regioes.

Unica fonte das lojas usadas pelo gerador de dados sinteticos
(scripts/gerar_dados_sinteticos.py) e pelo cruzamento loja -> codigo
(shared_py/casa_geo_map.py). O Bendito Cafe e' uma empresa ficticia: as cidades e os bairros sao reais, mas os
shoppings e centros empresariais foram inventados e nenhuma loja corresponde a um estabelecimento real.

No codigo dos modulos a unidade de venda continua se chamando "casa" (nome das colunas das bases); nas paginas ela
aparece como "loja".

Formatos (coluna VERTICAL da base de CMV / SEGMENTO da base de notas):
    RUA         - loja de rua: salao completo, metodos filtrados, padaria e confeitaria de vitrine
    SHOPPING    - loja em shopping: fluxo alto no fim de semana e nas ferias, mais bebidas prontas
    QUIOSQUE    - ponto compacto em estacao ou aeroporto: cafe para levar, mais descartaveis
    CORPORATIVO - loja em centro empresarial: pico no cafe da manha, movimento menor em janeiro e julho

Regioes: SP, RJ e BR (BR = outras capitais).

Campos de cada loja:
    fantasia  - nome por extenso, como aparece na base de notas fiscais (coluna CASAS)
    codigo    - codigo curto usado nas bases de CMC e CMV
    cidade    - cidade da loja (informativo)
    vertical  - RUA, SHOPPING, QUIOSQUE ou CORPORATIVO
    regiao    - SP, RJ ou BR
    porte     - peso relativo de compras/vendas (1.0 = loja media)
    abertura  - primeiro mes com movimento ('AAAA-MM'); None = desde o inicio da base
"""

CASAS = [
    # Sao Paulo
    {'fantasia': 'BENDITO CAFE PINHEIROS', 'codigo': 'BC-PINHEIROS', 'cidade': 'São Paulo', 'vertical': 'RUA', 'regiao': 'SP', 'porte': 1.4, 'abertura': None},
    {'fantasia': 'BENDITO CAFE VILA MADALENA', 'codigo': 'BC-VMADALENA', 'cidade': 'São Paulo', 'vertical': 'RUA', 'regiao': 'SP', 'porte': 1.3, 'abertura': None},
    {'fantasia': 'BENDITO CAFE MOEMA', 'codigo': 'BC-MOEMA', 'cidade': 'São Paulo', 'vertical': 'RUA', 'regiao': 'SP', 'porte': 1.15, 'abertura': None},
    {'fantasia': 'BENDITO CAFE SHOPPING JARDIM AURORA', 'codigo': 'BC-JAURORA', 'cidade': 'São Paulo', 'vertical': 'SHOPPING', 'regiao': 'SP', 'porte': 1.2, 'abertura': None},
    {'fantasia': 'BENDITO CAFE TORRE PAULISTA', 'codigo': 'BC-TPAULISTA', 'cidade': 'São Paulo', 'vertical': 'CORPORATIVO', 'regiao': 'SP', 'porte': 0.8, 'abertura': None},
    {'fantasia': 'BENDITO CAFE CAMBUI', 'codigo': 'BC-CAMBUI', 'cidade': 'Campinas', 'vertical': 'RUA', 'regiao': 'SP', 'porte': 1.0, 'abertura': None},
    {'fantasia': 'BENDITO CAFE QUIOSQUE ESTACAO NORTE', 'codigo': 'BC-ENORTE', 'cidade': 'São Paulo', 'vertical': 'QUIOSQUE', 'regiao': 'SP', 'porte': 0.5, 'abertura': None},
    # Rio de Janeiro
    {'fantasia': 'BENDITO CAFE BOTAFOGO', 'codigo': 'BC-BOTAFOGO', 'cidade': 'Rio de Janeiro', 'vertical': 'RUA', 'regiao': 'RJ', 'porte': 1.25, 'abertura': None},
    {'fantasia': 'BENDITO CAFE SHOPPING ORLA ATLANTICA', 'codigo': 'BC-OATLANTICA', 'cidade': 'Rio de Janeiro', 'vertical': 'SHOPPING', 'regiao': 'RJ', 'porte': 1.1, 'abertura': None},
    {'fantasia': 'BENDITO CAFE CENTRO EMPRESARIAL CANDELARIA', 'codigo': 'BC-CANDELARIA', 'cidade': 'Rio de Janeiro', 'vertical': 'CORPORATIVO', 'regiao': 'RJ', 'porte': 0.75, 'abertura': None},
    {'fantasia': 'BENDITO CAFE ICARAI', 'codigo': 'BC-ICARAI', 'cidade': 'Niterói', 'vertical': 'RUA', 'regiao': 'RJ', 'porte': 0.9, 'abertura': '2026-06'},
    # Outras capitais
    {'fantasia': 'BENDITO CAFE SAVASSI', 'codigo': 'BC-SAVASSI', 'cidade': 'Belo Horizonte', 'vertical': 'RUA', 'regiao': 'BR', 'porte': 1.05, 'abertura': None},
    {'fantasia': 'BENDITO CAFE SHOPPING ARAUCARIAS', 'codigo': 'BC-ARAUCARIAS', 'cidade': 'Curitiba', 'vertical': 'SHOPPING', 'regiao': 'BR', 'porte': 1.0, 'abertura': None},
    {'fantasia': 'BENDITO CAFE SHOPPING LAGO SUL', 'codigo': 'BC-LAGOSUL', 'cidade': 'Brasília', 'vertical': 'SHOPPING', 'regiao': 'BR', 'porte': 0.95, 'abertura': None},
    # Quiosque sem codigo nas bases de CMC/CMV: existe na base de notas, mas nao cruza com as bases de venda
    {'fantasia': 'BENDITO CAFE QUIOSQUE AEROPORTO SUL', 'codigo': None, 'cidade': 'Porto Alegre', 'vertical': 'QUIOSQUE', 'regiao': 'BR', 'porte': 0.45, 'abertura': None},
]

# Central de producao: torra o cafe verde, assa paes e bolos e abastece as lojas. Aparece so' na base de notas
# (segmento PRODUCAO CENTRAL); nao tem venda propria, por isso fica fora de CMC/CMV e nao conta como loja.
CENTRAL = {'fantasia': 'CPB CENTRAL DE PRODUCAO BENDITO', 'codigo': None, 'cidade': 'São Paulo', 'vertical': 'PRODUCAO CENTRAL',
           'regiao': 'SP', 'porte': 2.0, 'abertura': None}

# Empresa ficticia "intercompany": a central fatura para as lojas. Removida de todas as analises em
# shared_py/etl_common.py (FORNECEDORES_EXCLUIDOS), como uma transacao interna da propria rede.
FORNECEDOR_INTERCOMPANY = 'BENDITO CENTRAL DE PRODUCAO LTDA'

NOME_GRUPO = 'Bendito Café'
