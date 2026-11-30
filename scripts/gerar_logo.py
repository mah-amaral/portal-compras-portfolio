"""Gera o logo do Bendito Cafe (empresa ficticia) a partir de formas geometricas simples, sem fontes nem imagens:

    assets/bendito-cafe-icone.svg   icone: grao de cafe caramelo com uma folha verde musgo, num circulo espresso
    assets/bendito-cafe-logo.svg    versao horizontal (icone + "Bendito" + "CAFE"), para fundos escuros (topo e menu)
    assets/favicon.svg              favicon: grao creme sobre cafe torrado (sem a folha, para ler em 16 px)
    assets/favicon.png              o mesmo favicon em 64x64 (Pillow)

As mesmas coordenadas alimentam o SVG e o PNG, por isso os dois ficam identicos.
Uso: python scripts/gerar_logo.py
"""
import math
import os

from PIL import Image, ImageDraw

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
ASSETS = os.path.join(RAIZ, 'assets')

ESPRESSO, TORRADO, CARAMELO, CREME, MUSGO_CLARO = '#2E1D14', '#5C3A21', '#B07A45', '#F4ECE1', '#7E9460'
CARAMELO_CLARO = '#D3A06A'

# grao (em uma grade de 64 x 64): elipse girada e o sulco em "S" ao longo do eixo maior
CX, CY, RX, RY, ROT = 31.0, 35.0, 12.5, 17.0, -20.0


def girar(x, y, ang=ROT, cx=CX, cy=CY):
    a = math.radians(ang)
    return (cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a))


def contorno_grao(n=72, rx=RX, ry=RY):
    return [girar(rx * math.cos(2 * math.pi * i / n), ry * math.sin(2 * math.pi * i / n)) for i in range(n)]


def sulco(n=24):
    return [girar(3.0 * math.sin(math.pi * s), 13.5 * s) for s in [-1 + 2 * i / n for i in range(n + 1)]]


def folha(n=20):
    """folha em forma de lente entre a ponta do grao e o alto do circulo"""
    a, b = (38.5, 17.5), (50.0, 9.5)
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    dx, dy = b[0] - a[0], b[1] - a[1]
    comp = math.hypot(dx, dy)
    nx, ny = -dy / comp, dx / comp
    pts = []
    for lado in (1, -1):
        for i in range(n + 1):
            t = i / n if lado == 1 else 1 - i / n
            bojo = math.sin(math.pi * t) * 3.6 * lado
            pts.append((a[0] + dx * t + nx * bojo, a[1] + dy * t + ny * bojo))
    return pts


def caminho(pts, fechar=True):
    d = 'M' + ' L'.join(f'{x:.2f} {y:.2f}' for x, y in pts)
    return d + (' Z' if fechar else '')


def svg_icone(prefixo=''):
    return (f'{prefixo}<circle cx="32" cy="32" r="30" fill="{ESPRESSO}"/>'
            f'<path d="{caminho(contorno_grao())}" fill="{CARAMELO}"/>'
            f'<path d="{caminho(sulco(), False)}" fill="none" stroke="{ESPRESSO}" stroke-width="3" stroke-linecap="round"/>'
            f'<path d="{caminho(folha())}" fill="{MUSGO_CLARO}"/>')


def gravar(nome, conteudo):
    with open(os.path.join(ASSETS, nome), 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(conteudo)
    print('assets/' + nome)


def main():
    gravar('bendito-cafe-icone.svg',
           '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64" role="img" aria-label="Bendito Café">'
           '<title>Bendito Café</title>' + svg_icone() + '</svg>\n')

    gravar('bendito-cafe-logo.svg',
           '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 172 40" width="172" height="40" role="img" aria-label="Bendito Café">'
           '<title>Bendito Café</title><g transform="scale(0.625)">' + svg_icone() + '</g>'
           f'<text x="48" y="25" font-family="Fraunces, Georgia, \'Times New Roman\', serif" font-size="23" font-weight="600" '
           f'letter-spacing="-0.4" fill="{CREME}">Bendito</text>'
           f'<text x="49" y="37" font-family="Inter, \'Segoe UI\', -apple-system, Roboto, Arial, sans-serif" font-size="8.5" '
           f'font-weight="600" letter-spacing="3.2" fill="{CARAMELO_CLARO}">CAFÉ</text></svg>\n')

    # favicon: grao maior, creme sobre cafe torrado
    FAV_GRAO = [girar(14 * math.cos(2 * math.pi * i / 72), 19.5 * math.sin(2 * math.pi * i / 72), cx=32, cy=32) for i in range(72)]
    FAV_SULCO = [girar(3.6 * math.sin(math.pi * s), 15.5 * s, cx=32, cy=32) for s in [-1 + 2 * i / 24 for i in range(25)]]
    gravar('favicon.svg',
           '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64">'
           f'<rect width="64" height="64" rx="14" fill="{TORRADO}"/>'
           f'<path d="{caminho(FAV_GRAO)}" fill="{CREME}"/>'
           f'<path d="{caminho(FAV_SULCO, False)}" fill="none" stroke="{TORRADO}" stroke-width="4.5" stroke-linecap="round"/></svg>\n')

    S = 4
    img = Image.new('RGBA', (64 * S, 64 * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, 64 * S - 1, 64 * S - 1], radius=14 * S, fill=TORRADO)
    d.polygon([(x * S, y * S) for x, y in FAV_GRAO], fill=CREME)
    d.line([(x * S, y * S) for x, y in FAV_SULCO], fill=TORRADO, width=int(4.5 * S), joint='curve')
    for x, y in (FAV_SULCO[0], FAV_SULCO[-1]):
        r = 4.5 * S / 2
        d.ellipse([x * S - r, y * S - r, x * S + r, y * S + r], fill=TORRADO)
    img.resize((64, 64), Image.LANCZOS).save(os.path.join(ASSETS, 'favicon.png'), optimize=True)
    print('assets/favicon.png')


if __name__ == '__main__':
    main()
