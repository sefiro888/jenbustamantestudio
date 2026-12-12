/* Jen Bustamante Studio — interacción */
(() => {
  const $ = (s, c = document) => c.querySelector(s), $$ = (s, c = document) => [...c.querySelectorAll(s)];
  const reducido = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const VENUE = 432199, WA = '34635891097';
  const CARTA = window.CARTA || [];
  const porId = Object.fromEntries(CARTA.map(s => [s.k, s]));

  /* ---------- Polvo dorado (canvas) ---------- */
  const polvo = (cv, n = 80) => {
    if (!cv || reducido) return { stop() {} };
    const ctx = cv.getContext('2d'), dpr = Math.min(2, devicePixelRatio || 1);
    let W, H, run = true;
    const size = () => { const r = cv.getBoundingClientRect(); W = cv.width = r.width * dpr; H = cv.height = r.height * dpr; };
    size(); addEventListener('resize', size);
    const P = Array.from({ length: n }, () => ({ x: Math.random(), y: Math.random(), r: Math.random() * 1.5 + .4, v: Math.random() * .0007 + .00015, f: Math.random() * 6.3, a: Math.random() * .55 + .25 }));
    const loop = t => {
      if (!run) return;
      ctx.clearRect(0, 0, W, H);
      for (const p of P) {
        p.y -= p.v; if (p.y < -.03) { p.y = 1.03; p.x = Math.random(); }
        const tw = .45 + .55 * Math.sin(t / 650 + p.f);
        ctx.beginPath(); ctx.fillStyle = `rgba(236,208,140,${p.a * tw})`; ctx.shadowColor = 'rgba(239,217,154,.9)'; ctx.shadowBlur = 7 * dpr;
        ctx.arc(p.x * W + Math.sin(t / 2200 + p.f) * 18 * dpr, p.y * H, p.r * dpr, 0, 6.29); ctx.fill();
      }
      requestAnimationFrame(loop);
    };
    requestAnimationFrame(loop);
    return { stop() { run = false; ctx.clearRect(0, 0, W, H); } };
  };

  /* ---------- Intro con el logo (una vez por sesión) ---------- */
  const intro = $('#intro');
  if (intro) {
    if (sessionStorage.getItem('jb-intro') || reducido) intro.classList.add('fuera');
    else {
      document.body.classList.add('intro-on'); document.body.style.overflow = 'hidden';
      const p = polvo($('.polvo', intro), 90);
      let hecho = false;
      const cerrar = () => {
        if (hecho) return; hecho = true; sessionStorage.setItem('jb-intro', '1');
        const w = $('.logo-wrap', intro), dest = $('.marca img');
        // el logo de la intro termina su animación y vuela hasta su sitio en la barra de menú
        $('.logo-intro', w).style.cssText = 'animation:none;clip-path:none;filter:none';
        const a = w.getBoundingClientRect(), b = dest?.getBoundingClientRect();
        intro.classList.add('salida');
        if (b && b.width) {
          const sc = b.width / a.width, dx = (b.left + b.width / 2) - (a.left + a.width / 2), dy = (b.top + b.height / 2) - (a.top + a.height / 2);
          w.animate([{ transform: 'none' }, { transform: `translate(${dx}px,${dy}px) scale(${sc})` }], { duration: 1150, easing: 'cubic-bezier(.75,0,.2,1)', fill: 'forwards' });
        }
        setTimeout(() => $$('.portada:not([hidden]) .rv,.portada:not([hidden]) .palabras,.hero .rv,.hero .palabras').forEach(el => el.classList.add('visto')), 700);
        setTimeout(() => { document.body.classList.remove('intro-on'); intro.classList.add('fuera'); document.body.style.overflow = ''; p.stop(); }, 1200);
      };
      setTimeout(cerrar, 4300);
      $('.saltar', intro)?.addEventListener('click', cerrar);
      intro.addEventListener('click', e => { if (e.target.closest('.saltar')) return; cerrar(); });
    }
  }

  /* ---------- Portadas del inicio (selector) ---------- */
  const portadas = $$('.portada');
  if (portadas.length) {
    let polvoPortada = null, slideTimer = null;
    const total = portadas.length;
    const iniciarSlides = sec => {
      clearInterval(slideTimer);
      const sl = $$('.slide', sec), caps = $$('.sl-cap', sec), dots = $$('.sl-dot', sec);
      if (!sl.length) return;
      let i = 0;
      const ir = n => {
        i = (n + sl.length) % sl.length;
        [sl, caps, dots].forEach(g => g.forEach((x, k) => x.classList.toggle('on', k === i)));
        dots.forEach(d => { const b = $('i', d); b.style.animation = 'none'; b.offsetWidth; b.style.animation = ''; });
      };
      dots.forEach((d, k) => d.onclick = () => { ir(k); clearInterval(slideTimer); slideTimer = setInterval(() => ir(i + 1), 6000); });
      ir(0); slideTimer = setInterval(() => ir(i + 1), 6000);
    };
    const mostrar = n => {
      n = ((n - 1 + total) % total) + 1;
      portadas.forEach(p => { const on = +p.dataset.portada === n; p.hidden = !on; if (!on) $$('video', p).forEach(v => v.pause()); });
      const sec = portadas.find(p => +p.dataset.portada === n);
      $$('.rv,.palabras', sec).forEach(el => { el.classList.remove('visto'); void el.offsetWidth; });
      setTimeout(() => $$('.rv,.palabras', sec).forEach(el => el.classList.add('visto')), 60);
      $$('video', sec).forEach(v => { v.muted = true; v.play().catch(() => {}); });
      polvoPortada?.stop(); polvoPortada = $('.polvo', sec) ? polvo($('.polvo', sec), 60) : null;
      iniciarSlides(sec);
      const t = $('.sp-txt b'); if (t) t.textContent = `${n}/${total} · ${sec.dataset.nombre}`;
      localStorage.setItem('jb-portada', n);
      return n;
    };
    let actual = +(new URLSearchParams(location.search).get('portada') || localStorage.getItem('jb-portada') || 1);
    actual = mostrar(actual);
    $('.sp-ant')?.addEventListener('click', () => { actual = mostrar(actual - 1); scrollTo({ top: 0 }); });
    $('.sp-sig')?.addEventListener('click', () => { actual = mostrar(actual + 1); scrollTo({ top: 0 }); });
  }

  /* ---------- Cabecera ---------- */
  const top = $('.top'), flot = $('.flotante');
  const onScroll = () => {
    const y = scrollY;
    top?.classList.toggle('solido', y > 40);
    flot?.classList.toggle('on', y > innerHeight * .7);
    $('.carril')?.classList.toggle('on', y > innerHeight * .7);
  };
  addEventListener('scroll', onScroll, { passive: true }); onScroll();
  $('.hamb')?.addEventListener('click', () => document.body.classList.toggle('menu-abierto'));
  $$('.movil a').forEach(a => a.addEventListener('click', () => document.body.classList.remove('menu-abierto')));

  /* ---------- Reveals ---------- */
  $$('.palabras').forEach(el => {
    el.innerHTML = el.innerHTML.split(/(<[^>]+>|\s+)/).map(t => (!t.trim() || t.startsWith('<')) ? t : `<span class="w"><span>${t}</span></span>`).join('');
    $$('.w>span', el).forEach((s, i) => s.style.transitionDelay = (i * 0.06) + 's');
  });
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('visto'); io.unobserve(e.target); } }), { threshold: .15, rootMargin: '0px 0px -40px 0px' });
  // la cabecera se revela al terminar la intro (o enseguida), aunque el navegador restaure el scroll más abajo
  const introActiva = intro && !intro.classList.contains('fuera');
  $$('.rv,.rv-img,.palabras,.veta').filter(el => !el.closest('.hero')).forEach(el => io.observe(el));
  setTimeout(() => $$('.hero .rv,.hero .palabras').forEach(el => el.classList.add('visto')), introActiva ? 4500 : 120);
  // red de seguridad: nada debe quedarse oculto si el observador no lo detecta
  const repaso = () => $$('.rv:not(.visto),.rv-img:not(.visto),.palabras:not(.visto),.veta:not(.visto)').forEach(el => {
    if (el.closest('.hero') && document.querySelector('#intro:not(.fuera)')) return;
    if (el.getBoundingClientRect().top < innerHeight * .95) el.classList.add('visto');
  });
  let tRep = 0;
  addEventListener('scroll', () => { if (tRep) return; tRep = setTimeout(() => { tRep = 0; repaso(); }, 90); }, { passive: true });
  addEventListener('resize', repaso); addEventListener('pageshow', repaso);
  document.addEventListener('visibilitychange', () => { if (!document.hidden) repaso(); });
  setTimeout(repaso, 1500); setTimeout(repaso, 4000);
  $$('.veta path').forEach(p => { try { p.style.setProperty('--l', Math.ceil(p.getTotalLength())); } catch (e) {} });

  /* ---------- Contadores ---------- */
  const ioC = new IntersectionObserver(es => es.forEach(e => {
    if (!e.isIntersecting) return; ioC.unobserve(e.target);
    const el = e.target, fin = parseFloat(el.dataset.n), dec = (el.dataset.n.split('.')[1] || '').length, suf = el.dataset.suf || '';
    const t0 = performance.now(), D = 1800;
    const paso = t => { const k = Math.min(1, (t - t0) / D), v = fin * (1 - Math.pow(1 - k, 3)); el.textContent = v.toFixed(dec).replace('.', ',') + suf; if (k < 1) requestAnimationFrame(paso); };
    requestAnimationFrame(paso);
  }), { threshold: .5 });
  $$('[data-n]').forEach(el => ioC.observe(el));

  /* ---------- Vídeos: reproducir solo visibles ---------- */
  const ioV = new IntersectionObserver(es => es.forEach(e => { const v = e.target; if (e.isIntersecting) { v.play().catch(() => {}); } else v.pause(); }), { threshold: .2 });
  $$('video[data-auto]').forEach(v => { v.muted = true; v.playsInline = true; ioV.observe(v); });
  $$('.tarjeta').forEach(t => { const v = $('video', t); if (!v) return; t.addEventListener('mouseenter', () => { v.preload = 'auto'; v.play().catch(() => {}); }); t.addEventListener('mouseleave', () => v.pause()); });
  $$('.reel .sonido').forEach(b => b.addEventListener('click', () => {
    const v = $('video', b.closest('.reel')); const on = v.muted; $$('.reel video').forEach(x => x.muted = true); v.muted = !on; b.innerHTML = v.muted ? ICO.mute : ICO.sound; if (!v.muted) v.play();
  }));

  /* ---------- Antes / después ---------- */
  $$('.ad').forEach(ad => {
    const set = x => { const r = ad.getBoundingClientRect(); const p = Math.max(2, Math.min(98, (x - r.left) / r.width * 100)); ad.style.setProperty('--p', p + '%'); };
    let on = false;
    ad.addEventListener('pointerdown', e => { on = true; ad.setPointerCapture(e.pointerId); set(e.clientX); });
    ad.addEventListener('pointermove', e => { if (on) set(e.clientX); });
    ad.addEventListener('pointerup', () => on = false);
    ad.tabIndex = 0; ad.setAttribute('role', 'slider'); ad.setAttribute('aria-label', 'Comparador antes y después');
    ad.addEventListener('keydown', e => { const p = parseFloat(getComputedStyle(ad).getPropertyValue('--p')) || 50; if (e.key === 'ArrowLeft') ad.style.setProperty('--p', Math.max(2, p - 5) + '%'); if (e.key === 'ArrowRight') ad.style.setProperty('--p', Math.min(98, p + 5) + '%'); });
    // pequeña demostración al entrar en pantalla
    const demo = new IntersectionObserver(es => es.forEach(e => { if (!e.isIntersecting || reducido) return; demo.disconnect(); let t0 = null; const a = t => { t0 ??= t; const k = (t - t0) / 1600; ad.style.setProperty('--p', (50 + Math.sin(k * Math.PI * 2) * 22 * (1 - Math.min(k, 1))) + '%'); if (k < 1) requestAnimationFrame(a); else ad.style.setProperty('--p', '50%'); }; requestAnimationFrame(a); }), { threshold: .6 });
    demo.observe(ad);
  });

  /* ---------- Carrusel de reseñas ---------- */
  $$('[data-carrusel]').forEach(w => {
    const pista = $('.resenas', w); if (!pista) return;
    const mover = d => pista.scrollBy({ left: d * Math.min(420, innerWidth * .8), behavior: 'smooth' });
    $('.ant', w)?.addEventListener('click', () => mover(-1)); $('.sig', w)?.addEventListener('click', () => mover(1));
    let t = setInterval(() => { if (pista.scrollLeft + pista.clientWidth >= pista.scrollWidth - 10) pista.scrollTo({ left: 0, behavior: 'smooth' }); else mover(1); }, 5200);
    pista.addEventListener('pointerenter', () => clearInterval(t));
  });

  /* ---------- Índice de servicio (scrollspy) ---------- */
  const ind = $$('.indice a[href^="#"]');
  if (ind.length) {
    const ioI = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) ind.forEach(a => a.classList.toggle('on', a.getAttribute('href') === '#' + e.target.id)); }), { rootMargin: '-45% 0px -50% 0px' });
    ind.forEach(a => { const s = $(a.getAttribute('href')); s && ioI.observe(s); });
  }

  /* ---------- Galería con filtros + lightbox ---------- */
  $$('.filtros').forEach(f => f.addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    $$('button', f).forEach(x => x.classList.toggle('on', x === b));
    const cat = b.dataset.f, obj = $(f.dataset.objetivo);
    $$('[data-cat]', obj).forEach(it => it.classList.toggle('oculto', cat !== 'todo' && !it.dataset.cat.split(' ').includes(cat)));
  }));
  const lb = $('.lightbox');
  if (lb) {
    let lista = [], i = 0;
    const ver = () => { if (!lista[i]) return; $('img', lb).src = lista[i].href; $('img', lb).alt = $('img', lista[i])?.alt || ''; };
    document.addEventListener('click', e => {
      const a = e.target.closest('[data-lb] a'); if (!a) return; e.preventDefault();
      lista = $$('a', a.closest('[data-lb]')).filter(x => !x.classList.contains('oculto')); i = lista.indexOf(a); ver(); lb.classList.add('on');
    });
    $('.cerrar', lb).onclick = () => lb.classList.remove('on');
    $('.ant', lb).onclick = () => { i = (i - 1 + lista.length) % lista.length; ver(); };
    $('.sig', lb).onclick = () => { i = (i + 1) % lista.length; ver(); };
    lb.addEventListener('click', e => { if (e.target === lb) lb.classList.remove('on'); });
    addEventListener('keydown', e => { if (!lb.classList.contains('on')) return; if (e.key === 'Escape') lb.classList.remove('on'); if (e.key === 'ArrowLeft') $('.ant', lb).click(); if (e.key === 'ArrowRight') $('.sig', lb).click(); });
  }

  /* ---------- Visor de historias destacadas ---------- */
  const visor = $('.visor');
  if (visor && window.HISTORIAS) {
    let h = null, i = 0, timer = null;
    const caja = $('.caja', visor), barras = $('.barras', visor), tit = $('.titulo-h', visor);
    const mostrar = () => {
      clearTimeout(timer);
      const it = h.items[i]; $$('img,video', caja).forEach(x => x.remove());
      barras.innerHTML = h.items.map((_, k) => `<i><b style="width:${k < i ? 100 : 0}%"></b></i>`).join('');
      let el; if (it.endsWith('.mp4')) { el = document.createElement('video'); el.src = it; el.autoplay = true; el.playsInline = true; el.muted = true; el.onended = sig; } else { el = document.createElement('img'); el.src = it; el.alt = h.t; }
      caja.prepend(el);
      const b = $$('b', barras)[i]; const dur = it.endsWith('.mp4') ? 9000 : 5000;
      b.animate([{ width: '0%' }, { width: '100%' }], { duration: dur, fill: 'forwards' });
      timer = setTimeout(sig, dur);
    };
    const sig = () => { i++; if (i >= h.items.length) return cerrarV(); mostrar(); };
    const ant = () => { i = Math.max(0, i - 1); mostrar(); };
    const cerrarV = () => { clearTimeout(timer); visor.classList.remove('on'); $$('video', caja).forEach(v => v.pause()); };
    $$('[data-historia]').forEach(b => b.addEventListener('click', () => { h = window.HISTORIAS[b.dataset.historia]; i = 0; tit.textContent = h.t; visor.classList.add('on'); mostrar(); }));
    $('.zona.der', visor).onclick = sig; $('.zona.izq', visor).onclick = ant; $('.cerrar', visor).onclick = cerrarV;
    visor.addEventListener('click', e => { if (e.target === visor) cerrarV(); });
    addEventListener('keydown', e => { if (!visor.classList.contains('on')) return; if (e.key === 'Escape') cerrarV(); if (e.key === 'ArrowRight') sig(); if (e.key === 'ArrowLeft') ant(); });
  }

  /* ---------- Barra inferior móvil: hoja de información ---------- */
  const hoja = $('.hoja-info');
  if (hoja) {
    const H = { 0: null, 1: [11, 19], 2: [10, 19], 3: [10, 19], 4: [10, 19], 5: [10, 19], 6: [11, 15] };
    const dias = ['domingo', 'lunes', 'martes', 'miércoles', 'jueves', 'viernes', 'sábado'];
    const ahora = new Date(), d = ahora.getDay(), h = ahora.getHours() + ahora.getMinutes() / 60, est = $('.hi-estado', hoja);
    if (H[d] && h >= H[d][0] && h < H[d][1]) { est.classList.add('abierto'); est.innerHTML = `<i></i>Abierto ahora · hasta las ${H[d][1]}:00`; }
    else {
      let k = 0, dd = d; if (H[d] && h < H[d][0]) k = 0; else { do { k++; dd = (d + k) % 7; } while (!H[dd]); }
      const cuando = k === 0 ? 'hoy' : k === 1 ? 'mañana' : 'el ' + dias[dd];
      est.innerHTML = `<i></i>Cerrado · abre ${cuando} a las ${H[k === 0 ? d : dd][0]}:00`;
    }
    const velo = $('.velo');
    const abrirH = () => { hoja.classList.add('on'); hoja.setAttribute('aria-hidden', 'false'); velo.classList.add('on'); };
    const cerrarH = () => { hoja.classList.remove('on'); hoja.setAttribute('aria-hidden', 'true'); if (!$('.cajon.on')) velo.classList.remove('on'); };
    $('.bm-info')?.addEventListener('click', abrirH);
    $('.hi-x', hoja).addEventListener('click', cerrarH);
    velo.addEventListener('click', cerrarH);
    let y0 = null; hoja.addEventListener('touchstart', e => y0 = e.touches[0].clientY, { passive: true });
    hoja.addEventListener('touchend', e => { if (y0 !== null && e.changedTouches[0].clientY - y0 > 70 && hoja.scrollTop <= 0) cerrarH(); y0 = null; });
  }

  /* ---------- Horario: marcar hoy ---------- */
  const d = new Date().getDay(); $$('.horario tr[data-d]').forEach(tr => tr.classList.toggle('hoy', +tr.dataset.d === d));

  /* ================= CESTA DE RESERVA ================= */
  const cajon = $('.cajon'), velo = $('.velo');
  if (!cajon) return;
  let cesta = JSON.parse(localStorage.getItem('jb-cesta') || '[]').filter(k => porId[k]);
  const euros = n => (Math.round(n * 100) / 100).toString().replace('.', ',') + ' €';
  const dur = m => m >= 60 ? (Math.floor(m / 60) + ' h' + (m % 60 ? ' ' + (m % 60) + ' min' : '')) : m + ' min';
  const guardar = () => localStorage.setItem('jb-cesta', JSON.stringify(cesta));
  const toast = (html) => { const t = $('.aviso-toast'); t.innerHTML = html; t.classList.add('on'); clearTimeout(t._t); t._t = setTimeout(() => t.classList.remove('on'), 2600); };
  const urlTreatwell = () => {
    const ps = cesta.map(k => { const s = porId[k]; return { menuItemId: s.m, optionIds: [s.o] }; });
    return `https://www.treatwell.es/availability?venueId=${VENUE}&proposedServices=${encodeURIComponent(JSON.stringify(ps))}`;
  };
  const urlWA = () => {
    const txt = cesta.length ? `¡Hola Jen! 👋 Me gustaría reservar en Jen Bustamante Studio:\n${cesta.map(k => '• ' + porId[k].n).join('\n')}\n¿Qué disponibilidad tienes?` : '¡Hola Jen! 👋 Me gustaría información para reservar una cita en Jen Bustamante Studio.';
    return `https://wa.me/${WA}?text=${encodeURIComponent(txt)}`;
  };
  const pintar = () => {
    const c = $('.c-lista', cajon), tot = cesta.reduce((a, k) => a + porId[k].p, 0), min = cesta.reduce((a, k) => a + porId[k].d, 0);
    c.innerHTML = cesta.length ? cesta.map(k => { const s = porId[k]; return `<div class="linea-cesta"><img src="${s.img}" alt=""><div class="n"><b>${s.n}</b><small>${dur(s.d)} · ${s.g}</small></div><span class="p">${euros(s.p)}</span><button class="q" data-quitar="${k}" aria-label="Quitar ${s.n}">×</button></div>`; }).join('')
      : `<div class="vacia"><span class="vacia-ico">✦</span>Tu selección está vacía. Añade aquí abajo uno o varios tratamientos.</div>`;
    $('.totales b', cajon).textContent = euros(tot);
    $('.totales .t-dur', cajon).textContent = cesta.length ? `${cesta.length} tratamiento${cesta.length > 1 ? 's' : ''} · ${dur(min)}` : 'Total';
    $('.ir-horas', cajon).toggleAttribute('disabled', !cesta.length);
    $('.ir-horas', cajon).style.opacity = cesta.length ? 1 : .45;
    $('.ir-wa', cajon).href = urlWA();
    $$('.pasos span', cajon).forEach((s, i) => s.classList.toggle('on', i === 0 || (i === 1 && cesta.length)));
    $$('.cesta-btn i,.bm-num').forEach(i => { i.textContent = cesta.length; i.classList.toggle('on', cesta.length > 0); });
    $$('[data-reservar]').forEach(b => { const on = cesta.includes(b.dataset.reservar); b.classList.toggle('add', on); if (b.classList.contains('btn-res')) b.innerHTML = on ? '✓ Añadido' : 'Reservar'; });
    $$('.flotante .btn span').forEach(s => s.textContent = cesta.length ? `Reservar (${cesta.length})` : 'Reservar cita');
  };
  const abrir = () => { document.body.classList.add('cajon-abierto'); $('.hoja-info')?.classList.remove('on'); cajon.classList.add('on'); velo.classList.add('on'); cajon.setAttribute('aria-hidden', 'false'); setTimeout(() => $('.x', cajon).focus(), 300); };
  const cerrarC = () => { document.body.classList.remove('cajon-abierto'); cajon.classList.remove('on'); velo.classList.remove('on'); cajon.setAttribute('aria-hidden', 'true'); };
  const anadir = (k, abrirTras = true) => {
    if (!porId[k]) return;
    if (!cesta.includes(k)) { cesta.push(k); guardar(); toast(`<b>✓</b> ${porId[k].n} añadido a tu reserva`); }
    pintar(); if (abrirTras) abrir();
  };
  document.addEventListener('click', e => {
    const r = e.target.closest('[data-reservar]');
    if (r) { e.preventDefault(); const k = r.dataset.reservar; if (r.classList.contains('btn-res') && cesta.includes(k)) { abrir(); return; } anadir(k); return; }
    if (e.target.closest('[data-abrir-cesta]')) { e.preventDefault(); abrir(); return; }
    const q = e.target.closest('[data-quitar]'); if (q) { cesta = cesta.filter(k => k !== q.dataset.quitar); guardar(); pintar(); return; }
    const s = e.target.closest('[data-sug]'); if (s) { anadir(s.dataset.sug, false); $('.buscador', cajon).value = ''; buscar(''); }
  });
  velo.addEventListener('click', cerrarC); $('.x', cajon).addEventListener('click', cerrarC);
  addEventListener('keydown', e => { if (e.key === 'Escape') cerrarC(); });
  // Buscador dentro del cajón
  const buscar = q => {
    q = q.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');
    const res = CARTA.filter(s => !cesta.includes(s.k) && (!q || (s.n + ' ' + s.g).toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').includes(q))).slice(0, q ? 30 : 8);
    $('.sugerencias', cajon).innerHTML = res.map(s => `<button class="sug" data-sug="${s.k}"><span>${s.n}<small>${s.g} · ${dur(s.d)}</small></span><em>+ ${euros(s.p)}</em></button>`).join('') || '<p class="vacia">Sin resultados</p>';
  };
  $('.buscador', cajon).addEventListener('input', e => buscar(e.target.value)); buscar('');
  // Paso final: transición elegante hacia la agenda online
  $('.ir-horas', cajon).addEventListener('click', () => {
    if (!cesta.length) return;
    const p = $('.puente'), url = urlTreatwell();
    // Se abre en una pestaña nueva dentro del mismo clic (así el navegador no lo bloquea)
    // y la web se queda donde estaba: nunca se navega fuera de ella.
    const w = window.open(url, '_blank');
    if (w) {
      $('p', p).textContent = 'Abriendo la agenda de Jen…';
      try { w.opener = null; } catch (e) {}
      p.classList.add('on');
      setTimeout(() => { p.classList.remove('on'); cerrarC(); }, 1600);
    } else {
      // Ventana emergente bloqueada: ofrecemos el enlace para abrirla con un toque
      p.classList.add('on', 'bloqueado');
      const a = $('.puente-link', p); a.href = url;
      $('p', p).textContent = 'Tu agenda está lista';
      $('small', p).textContent = 'Pulsa para abrirla en una pestaña nueva · tus tratamientos ya están seleccionados';
    }
  });
  const pu = $('.puente');
  $('.puente-link', pu)?.addEventListener('click', () => setTimeout(() => { pu.classList.remove('on', 'bloqueado'); cerrarC(); }, 300));
  $('.puente-volver', pu)?.addEventListener('click', () => pu.classList.remove('on', 'bloqueado'));
  // ?reservar=clave en la URL abre directamente
  const qs = new URLSearchParams(location.search).get('reservar'); if (qs) setTimeout(() => anadir(qs), 600);
  pintar();
})();

var ICO = {
  mute: '<svg viewBox="0 0 24 24" width="18" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M11 5 6 9H2v6h4l5 4V5zM23 9l-6 6M17 9l6 6"/></svg>',
  sound: '<svg viewBox="0 0 24 24" width="18" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M11 5 6 9H2v6h4l5 4V5zM15.5 8.5a5 5 0 0 1 0 7M19 5a10 10 0 0 1 0 14"/></svg>'
};
