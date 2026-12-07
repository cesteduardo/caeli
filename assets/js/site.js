/* Caeli · tema, topo, gota de vidro, pop-ups, visor de fotos, carrossel e formulário (padrão GR) */
(() => {
  const doc = document.documentElement;
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const calmo = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const TX = window.CAELI || {};

  /* ---------- chave claro/escuro ---------- */
  const chave = $('[data-tema]');
  const pintarChave = () => {
    const escuro = doc.dataset.tema === 'escuro';
    chave.setAttribute('aria-checked', String(escuro));
    chave.setAttribute('aria-label', escuro ? chave.dataset.claro : chave.dataset.escuro);
  };
  pintarChave();
  chave.addEventListener('click', () => {
    const escuro = doc.dataset.tema !== 'escuro';
    if (escuro) doc.dataset.tema = 'escuro'; else delete doc.dataset.tema;
    try { localStorage.setItem('caeli-tema', escuro ? 'escuro' : 'claro'); } catch (_) { /* navegação privada */ }
    pintarChave();
  });

  /* ---------- topo: se solta em pílula ao rolar ---------- */
  const marcar = () => doc.classList.toggle('solto', scrollY > 24);
  marcar();
  addEventListener('scroll', marcar, { passive: true });

  /* ---------- gota de vidro: mola k=260 c=24, estica com a velocidade ----------
     Pela rolagem ela só troca de lugar; correr de lado, só no clique. */
  const gotas = $$('.liquido').map((barra) => {
    const itens = $$('a', barra);
    const est = { x: 0, w: 0, vx: 0, vw: 0, tx: 0, tw: 0, o: 0, quadro: 0, ultimo: 0, atual: null };
    const pintar = () => {
      const v = Math.min(Math.abs(est.vx) / 2600, 0.22);
      barra.style.setProperty('--gota-x', est.x.toFixed(2) + 'px');
      barra.style.setProperty('--gota-w', Math.max(0, est.w).toFixed(2) + 'px');
      barra.style.setProperty('--gota-sx', (1 + v).toFixed(4));
      barra.style.setProperty('--gota-sy', (1 - v * 0.55).toFixed(4));
      barra.style.setProperty('--gota-o', String(est.o));
    };
    const passo = (agora) => {
      const dt = Math.min((agora - (est.ultimo || agora)) / 1000, 1 / 30);
      est.ultimo = agora;
      const k = 260, c = 24;
      est.vx += (k * (est.tx - est.x) - c * est.vx) * dt;
      est.vw += (k * (est.tw - est.w) - c * est.vw) * dt;
      est.x += est.vx * dt;
      est.w += est.vw * dt;
      pintar();
      if (Math.abs(est.tx - est.x) < 0.3 && Math.abs(est.vx) < 4 && Math.abs(est.tw - est.w) < 0.3) {
        est.x = est.tx; est.w = est.tw; est.vx = est.vw = 0; pintar(); est.quadro = 0; est.ultimo = 0; return;
      }
      est.quadro = requestAnimationFrame(passo);
    };
    const ir = (a, correr) => {
      itens.forEach((b) => (b === a ? b.setAttribute('aria-current', 'true') : b.removeAttribute('aria-current')));
      est.atual = a;
      if (!a) { est.o = 0; pintar(); return; }
      barra.style.setProperty('--gota-y', a.offsetTop + 'px');
      barra.style.setProperty('--gota-h', a.offsetHeight + 'px');
      est.tx = a.offsetLeft; est.tw = a.offsetWidth;
      if (!correr || calmo || !est.o) {
        if (est.quadro) { cancelAnimationFrame(est.quadro); est.quadro = 0; est.ultimo = 0; }
        est.x = est.tx; est.w = est.tw; est.vx = est.vw = 0; est.o = 1; pintar();
        return;
      }
      est.o = 1;
      if (!est.quadro) est.quadro = requestAnimationFrame(passo);
    };
    barra.classList.add('liquido--vivo');
    new ResizeObserver(() => ir(est.atual, false)).observe(barra);
    return { barra, itens, ir, est };
  });

  // seção atual pela rolagem
  const secoes = $$('main > section[id]');
  let travado = 0;
  const secaoAtual = () => {
    const linha = innerHeight * 0.38;
    let atual = secoes[0];
    for (const s of secoes) if (s.getBoundingClientRect().top <= linha) atual = s;
    if (innerHeight + scrollY >= document.documentElement.scrollHeight - 4) atual = secoes[secoes.length - 1];
    return atual.id;
  };
  const espiar = () => {
    if (travado) return;
    const id = secaoAtual();
    gotas.forEach((g) => {
      const a = g.itens.find((x) => x.dataset.secao === id) || null;
      if (a !== g.est.atual) g.ir(a, false);
    });
  };
  let espera = 0;
  addEventListener('scroll', () => { if (!espera) espera = requestAnimationFrame(() => { espera = 0; espiar(); }); }, { passive: true });
  addEventListener('resize', espiar);
  espiar();

  // clique: a gota corre até o item e a página rola até a seção
  const destravar = () => { travado = 0; espiar(); };
  gotas.forEach((g) => g.itens.forEach((a) => a.addEventListener('click', () => {
    const id = a.dataset.secao;
    gotas.forEach((h) => h.ir(h.itens.find((x) => x.dataset.secao === id) || null, h === g));
    clearTimeout(travado);
    travado = setTimeout(destravar, 1400);
  })));
  addEventListener('scrollend', () => { if (travado) { clearTimeout(travado); destravar(); } });
  addEventListener('wheel', () => { if (travado) { clearTimeout(travado); destravar(); } }, { passive: true });

  /* ---------- luz que segue o cursor ---------- */
  if (matchMedia('(hover: hover) and (pointer: fine)').matches && !calmo) {
    const LUZ = '.btn, .trat__abre, .parceiro, .pq';
    let ev = null, q = 0;
    addEventListener('pointermove', (e) => {
      ev = e;
      if (q) return;
      q = requestAnimationFrame(() => {
        q = 0;
        const el = ev.target instanceof Element && ev.target.closest(LUZ);
        if (!el) return;
        const r = el.getBoundingClientRect();
        el.style.setProperty('--mx', (ev.clientX - r.left).toFixed(1) + 'px');
        el.style.setProperty('--my', (ev.clientY - r.top).toFixed(1) + 'px');
      });
    }, { passive: true });
  }

  /* ---------- carrossel infinito ---------- */
  $$('[data-carrossel]').forEach((c) => {
    const t = $('.carrossel__trilho', c);
    const passo = (dir) => {
      const item = t.firstElementChild;
      const gap = parseFloat(getComputedStyle(t).columnGap) || 0;
      const largura = item.getBoundingClientRect().width + gap;
      const fim = t.scrollWidth - t.clientWidth;
      const behavior = calmo ? 'auto' : 'smooth';
      if (dir > 0 && t.scrollLeft >= fim - 4) t.scrollTo({ left: 0, behavior });
      else if (dir < 0 && t.scrollLeft <= 4) t.scrollTo({ left: fim, behavior });
      else t.scrollBy({ left: dir * largura, behavior });
    };
    $('[data-ant]', c).addEventListener('click', () => passo(-1));
    $('[data-prox]', c).addEventListener('click', () => passo(1));
    t.addEventListener('keydown', (e) => {
      if (e.key === 'ArrowRight') { e.preventDefault(); passo(1); }
      if (e.key === 'ArrowLeft') { e.preventDefault(); passo(-1); }
    });
  });

  /* ---------- pop-ups centrais ---------- */
  const abrir = (dlg) => { if (!dlg.open) dlg.showModal(); doc.style.overflow = 'hidden'; };
  const fecharTudo = () => { if (!$$('dialog[open]').length) doc.style.overflow = ''; };
  $$('dialog').forEach((dlg) => {
    dlg.addEventListener('close', fecharTudo);
    // clique fora da caixa fecha
    dlg.addEventListener('click', (e) => { if (e.target === dlg) dlg.close(); });
    $$('[data-fecha]', dlg).forEach((b) => b.addEventListener('click', () => {
      dlg.close();
      const trat = b.dataset.interesse;
      if (trat) marcarInteresse(trat);
    }));
  });
  $$('[data-abre]').forEach((b) => b.addEventListener('click', () => abrir(document.getElementById(b.dataset.abre))));

  /* ---------- visor de fotos (grupos: carrossel e cada tratamento) ---------- */
  const lb = $('#lb');
  const lbImg = $('[data-lb-img]', lb), lbLeg = $('[data-lb-leg]', lb), lbNum = $('[data-lb-num]', lb);
  const lbA = $('[data-lb-a]', lb), lbD = $('[data-lb-d]', lb);
  let grupo = [], idx = 0;
  const mostrar = (i) => {
    idx = (i + grupo.length) % grupo.length;
    const f = grupo[idx];
    lbImg.src = f.dataset.src;
    lbImg.alt = f.dataset.leg;
    lbLeg.textContent = f.dataset.leg;
    lbNum.textContent = `${idx + 1} / ${grupo.length}`;
    const ori = f.dataset.ori;
    [lbA, lbD].forEach((tag) => { tag.className = 'tag ' + (tag === lbA ? 'tag--a' : 'tag--d') + (ori ? ' tag--' + ori : ''); tag.style.display = ori ? 'block' : 'none'; });
  };
  $$('.foto[data-lb]').forEach((f) => f.addEventListener('click', () => {
    grupo = $$(`.foto[data-lb="${f.dataset.lb}"]`);
    mostrar(grupo.indexOf(f));
    abrir(lb);
  }));
  $('[data-lb-ant]', lb).addEventListener('click', () => mostrar(idx - 1));
  $('[data-lb-prox]', lb).addEventListener('click', () => mostrar(idx + 1));
  lb.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowRight') { e.preventDefault(); mostrar(idx + 1); }
    if (e.key === 'ArrowLeft') { e.preventDefault(); mostrar(idx - 1); }
  });
  // arrastar para os lados no celular
  let x0 = null;
  lb.addEventListener('touchstart', (e) => { x0 = e.touches[0].clientX; }, { passive: true });
  lb.addEventListener('touchend', (e) => {
    if (x0 === null) return;
    const dx = e.changedTouches[0].clientX - x0;
    if (Math.abs(dx) > 48) mostrar(idx + (dx < 0 ? 1 : -1));
    x0 = null;
  });
  // as etiquetas do visor ficam sobre a própria imagem
  const posicionarTags = () => {
    const r = lbImg.getBoundingClientRect(), p = lbImg.parentElement.getBoundingClientRect();
    lb.style.setProperty('--img-l', (r.left - p.left) + 'px');
    lb.style.setProperty('--img-t', (r.top - p.top) + 'px');
    lb.style.setProperty('--img-r', (p.right - r.right) + 'px');
    lb.style.setProperty('--img-b', (p.bottom - r.bottom) + 'px');
  };
  lbImg.addEventListener('load', posicionarTags);
  addEventListener('resize', () => { if (lb.open) posicionarTags(); });

  /* ---------- formulário (padrão GR 2) ---------- */
  const form = $('#form');
  const nome = $('#f-nome'), tel = $('#f-tel');
  const NOME_OK = /[^A-Za-zÀ-ÖØ-öø-ÿ'’\- ]/g;
  const limparNome = (v) => v.replace(NOME_OK, '').replace(/ {2,}/g, ' ').replace(/^ +/, '');
  const digitosTel = (bruto) => {
    let d = bruto.replace(/\D/g, '');
    const comMais = /^\s*\+\s*55/.test(bruto);
    // 55 só sai quando é código do país: veio com +55, ou sobra DDD + número depois dele
    if (comMais || (d.startsWith('55') && d.length >= 12)) d = d.slice(2);
    if (d.startsWith('0')) d = d.replace(/^0+/, '');
    return d.slice(0, 11);
  };
  const mascara = (d) => {
    if (!d) return '';
    if (d.length <= 2) return '(' + d;
    const ddd = d.slice(0, 2), r = d.slice(2);
    if (d.length <= 6) return `(${ddd}) ${r}`;
    if (d.length <= 10) return `(${ddd}) ${r.slice(0, 4)}-${r.slice(4)}`;
    return `(${ddd}) ${r.slice(0, 5)}-${r.slice(5)}`;
  };
  const telValido = (d) => {
    if (!/^[1-9][1-9]\d{8,9}$/.test(d)) return false;
    return d.length === 11 ? d[2] === '9' : /[2-5]/.test(d[2]);
  };
  const erro = (campo, msg) => {
    const caixa = campo.closest('.campo');
    caixa.classList.toggle('tem-erro', !!msg);
    $('.erro', caixa).textContent = msg || '';
    if (campo.setAttribute) campo.setAttribute('aria-invalid', msg ? 'true' : 'false');
  };

  nome.addEventListener('beforeinput', (e) => {
    if (e.data && e.inputType.startsWith('insert') && e.inputType !== 'insertFromPaste' && NOME_OK.test(e.data)) e.preventDefault();
    NOME_OK.lastIndex = 0;
  });
  nome.addEventListener('input', () => {
    const v = limparNome(nome.value);
    if (v !== nome.value) { const p = nome.selectionStart - (nome.value.length - v.length); nome.value = v; nome.setSelectionRange(Math.max(0, p), Math.max(0, p)); }
    if (nome.closest('.campo').classList.contains('tem-erro')) validarNome();
  });
  nome.addEventListener('paste', (e) => {
    e.preventDefault();
    const txt = limparNome((e.clipboardData || window.clipboardData).getData('text').replace(/\s+/g, ' '));
    const ini = nome.selectionStart, fim = nome.selectionEnd;
    nome.value = limparNome(nome.value.slice(0, ini) + txt + nome.value.slice(fim)).slice(0, 80);
    const p = Math.min(ini + txt.length, nome.value.length);
    nome.setSelectionRange(p, p);
    nome.dispatchEvent(new Event('input'));
  });

  tel.addEventListener('beforeinput', (e) => {
    if (e.data && e.inputType === 'insertText' && /\D/.test(e.data)) e.preventDefault();
    if (e.inputType === 'insertText' && tel.value.replace(/\D/g, '').length >= 11 && tel.selectionStart === tel.selectionEnd) e.preventDefault();
  });
  const aplicarTel = (bruto) => {
    const d = digitosTel(bruto);
    tel.value = mascara(d);
    tel.dataset.d = d;
    if (tel.closest('.campo').classList.contains('tem-erro')) validarTel();
  };
  tel.addEventListener('input', () => aplicarTel(tel.value));
  tel.addEventListener('paste', (e) => {
    e.preventDefault();
    aplicarTel((e.clipboardData || window.clipboardData).getData('text'));
  });

  const validarNome = () => {
    const v = nome.value.trim();
    const ok = v.replace(/[^A-Za-zÀ-ÖØ-öø-ÿ]/g, '').length >= 2;
    erro(nome, ok ? '' : TX.e_nome);
    return ok;
  };
  const validarTel = () => {
    const ok = telValido(digitosTel(tel.value));
    erro(tel, ok ? '' : TX.e_tel);
    return ok;
  };
  const radios = $$('input[name="trat"]', form);
  const validarTrat = () => {
    const ok = radios.some((r) => r.checked);
    erro(radios[0], ok ? '' : TX.e_trat);
    return ok;
  };
  nome.addEventListener('blur', () => { if (nome.value) validarNome(); });
  tel.addEventListener('blur', () => { if (tel.value) validarTel(); });
  radios.forEach((r) => r.addEventListener('change', validarTrat));

  function marcarInteresse(titulo) {
    const r = radios.find((x) => x.value === titulo);
    if (r) { r.checked = true; validarTrat(); }
  }

  form.addEventListener('submit', (e) => {
    e.preventDefault();
    nome.value = limparNome(nome.value).trim();
    aplicarTel(tel.value);
    const okN = validarNome(), okT = validarTel(), okR = validarTrat();
    if (!(okN && okT && okR)) {
      const primeiro = !okN ? nome : !okT ? tel : radios[0];
      primeiro.focus();
      return;
    }
    const d = digitosTel(tel.value);
    const trat = radios.find((r) => r.checked).value;
    const msg = TX.zap_msg.replace('{nome}', nome.value).replace('{trat}', trat).replace('{tel}', mascara(d));
    const url = `https://wa.me/${TX.zap}?text=${encodeURIComponent(msg)}`;
    const w = window.open(url, '_blank');
    if (w) w.opener = null; else location.href = url;
  });

  /* ---------- entradas suaves ---------- */
  if (!calmo && 'IntersectionObserver' in window) {
    const alvos = $$('main .sec .cab, main .trats, main .sobre, main .pqs, main .carrossel, main .local, main .form');
    alvos.forEach((el) => el.classList.add('surge'));
    const io = new IntersectionObserver((itens) => {
      itens.filter((it) => it.isIntersecting).forEach((it, k) => {
        it.target.style.setProperty('--d', `${Math.min(k, 3) * 80}ms`);
        it.target.classList.add('visto');
        io.unobserve(it.target);
      });
    }, { rootMargin: '0px 0px -6% 0px' });
    alvos.forEach((el) => io.observe(el));
  }
})();
