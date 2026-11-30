/* =====================================================================
   Tema do Portal (Bendito Café): modo claro/escuro e cores para o JS
   ---------------------------------------------------------------------
   Carregado no <head> de todas as páginas, antes de qualquer outro script:
     - aplica o tema salvo (localStorage) antes da primeira pintura;
     - cor('--token') / corA('--token', alfa): cores do portal-tokens.css para
       gráficos e estilos montados em JS (a única fonte de cor continua
       sendo o CSS);
     - criarBotaoTema(): botão claro/escuro usado no topo das páginas;
     - inserirAvisoFicticio(): aviso de empresa fictícia no rodapé.
   ===================================================================== */
(function(){
  const CHAVE = 'bendito_cafe_tema';
  const ICONE_MARCA = (document.currentScript && document.currentScript.src)
    ? new URL('../assets/bendito-cafe-icone.svg', document.currentScript.src).href : '';
  let salvo = null;
  try { salvo = localStorage.getItem(CHAVE); } catch(e) { salvo = null; }
  if(salvo === 'dark' || salvo === 'light') document.documentElement.setAttribute('data-theme', salvo);

  function temaAtual(){
    const t = document.documentElement.getAttribute('data-theme');
    if(t === 'dark' || t === 'light') return t;
    return (window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches) ? 'dark' : 'light';
  }

  function cor(nome){
    const v = getComputedStyle(document.documentElement).getPropertyValue(nome).trim();
    return v || '#888888';
  }

  function corA(nome, alfa){
    let h = cor(nome).replace('#', '');
    if(h.length === 3) h = h.split('').map(c => c + c).join('');
    const n = parseInt(h.slice(0, 6), 16);
    if(Number.isNaN(n)) return cor(nome);
    return `rgba(${n >> 16 & 255},${n >> 8 & 255},${n & 255},${alfa})`;
  }

  // mistura duas cores do tema (t = 0 -> a, t = 1 -> b): usada nos mapas de calor
  // (aceita nomes de token, como '--surface', ou cores prontas, como '#5C3A21')
  function misturarCor(nomeA, nomeB, t){
    const rgb = (nome) => { let h = (nome.startsWith('--') ? cor(nome) : nome).replace('#', '');
      if(h.length === 3) h = h.split('').map(c => c + c).join('');
      const n = parseInt(h.slice(0, 6), 16); return [n >> 16 & 255, n >> 8 & 255, n & 255]; };
    const a = rgb(nomeA), b = rgb(nomeB);
    return `rgb(${a.map((x, i) => Math.round(x + (b[i] - x) * t)).join(',')})`;
  }

  // cor de texto (var(--text) ou var(--on-accent)) com mais contraste sobre um fundo qualquer (rgb(), #hex ou var())
  function textoSobre(fundo){
    const canal = (c) => { c /= 255; return c <= .03928 ? c / 12.92 : Math.pow((c + .055) / 1.055, 2.4); };
    const lum = (txt) => {
      const el = document.createElement('span'); el.style.color = txt; document.body.appendChild(el);
      const m = getComputedStyle(el).color.match(/[\d.]+/g).map(Number); el.remove();
      return .2126 * canal(m[0]) + .7152 * canal(m[1]) + .0722 * canal(m[2]);
    };
    const contraste = (a, b) => (Math.max(a, b) + .05) / (Math.min(a, b) + .05);
    const lf = lum(fundo);
    return contraste(lum(cor('--text')), lf) >= contraste(lum(cor('--on-accent')), lf) ? 'var(--text)' : 'var(--on-accent)';
  }

  // fundo + texto legíveis (AA): escolhe o texto de maior contraste e, se nem assim chega a 4,5:1, aproxima o fundo
  // do card aos poucos até chegar (usado em mapas de calor e no treemap, cujos tons médios ficam no limite)
  function legivel(fundo){
    const canal = (c) => { c /= 255; return c <= .03928 ? c / 12.92 : Math.pow((c + .055) / 1.055, 2.4); };
    const rgbDe = (txt) => {
      const el = document.createElement('span'); el.style.color = txt; document.body.appendChild(el);
      const m = getComputedStyle(el).color.match(/[\d.]+/g).map(Number); el.remove(); return m.slice(0, 3);
    };
    const lum = (c) => .2126 * canal(c[0]) + .7152 * canal(c[1]) + .0722 * canal(c[2]);
    const contraste = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + .05) / (Math.min(x, y) + .05); };
    const texto = rgbDe(cor('--text')), sobreCor = rgbDe(cor('--on-accent')), card = rgbDe(cor('--surface'));
    let bg = rgbDe(fundo);
    for(let i = 0; i < 12; i++){
      const ct = contraste(texto, bg), co = contraste(sobreCor, bg);
      if(Math.max(ct, co) >= 4.5) return {bg: `rgb(${bg.map(Math.round).join(',')})`, color: ct >= co ? 'var(--text)' : 'var(--on-accent)'};
      bg = bg.map((v, k) => v + (card[k] - v) * 0.15);
    }
    return {bg: `rgb(${bg.map(Math.round).join(',')})`, color: 'var(--text)'};
  }

  // aplica legivel() em elementos com fundo colorido (ex.: celulas do treemap)
  function ajustarTextoSobreFundo(elementos){
    Array.prototype.forEach.call(elementos, el => {
      const r = legivel(getComputedStyle(el).backgroundColor);
      el.style.background = r.bg; el.style.color = r.color;
    });
  }

  const ICONE_LUA = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>';
  const ICONE_SOL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>';

  function criarBotaoTema(){
    const b = document.createElement('button');
    b.type = 'button';
    b.className = 'theme-toggle';
    const pintar = () => {
      const escuro = temaAtual() === 'dark';
      b.innerHTML = escuro ? ICONE_SOL : ICONE_LUA;
      b.setAttribute('aria-label', escuro ? 'Usar tema claro' : 'Usar tema escuro');
      b.title = escuro ? 'Tema claro' : 'Tema escuro';
    };
    pintar();
    b.addEventListener('click', () => {
      const novo = temaAtual() === 'dark' ? 'light' : 'dark';
      try { localStorage.setItem(CHAVE, novo); } catch(e) { /* sem armazenamento: vale só nesta visita */ }
      document.documentElement.setAttribute('data-theme', novo);
      // os gráficos (canvas) guardam as cores do momento em que foram desenhados: recarrega para redesenhar
      location.reload();
    });
    return b;
  }

  function inserirAvisoFicticio(){
    if(document.querySelector('.portal-aviso')) return;
    const p = document.createElement('p');
    p.className = 'portal-aviso';
    p.innerHTML = (ICONE_MARCA ? '<img src="' + ICONE_MARCA + '" alt="" width="18" height="18">' : '') + '<strong>Bendito Café é uma empresa fictícia.</strong> Todos os dados deste portal são sintéticos, ' +
      'gerados para demonstração; qualquer semelhança com empresas reais é coincidência.';
    document.body.appendChild(p);
  }

  window.cor = cor;
  window.corA = corA;
  window.misturarCor = misturarCor;
  window.textoSobre = textoSobre;
  window.legivel = legivel;
  window.ajustarTextoSobreFundo = ajustarTextoSobreFundo;
  window.temaAtual = temaAtual;
  window.criarBotaoTema = criarBotaoTema;
  window.inserirAvisoFicticio = inserirAvisoFicticio;
  document.addEventListener('DOMContentLoaded', inserirAvisoFicticio);
})();
