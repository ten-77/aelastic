/* aeLASTIC — interazioni comuni: smooth scroll, cursore PADDY, transizioni elastiche, tipografia che si allunga */
(() => {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const fine = matchMedia('(pointer: fine)').matches;
  const html = document.documentElement;
  gsap.registerPlugin(ScrollTrigger);

  /* ---------- smooth scroll ---------- */
  let lenis = null;
  if (!reduce && window.Lenis) {
    lenis = new Lenis({ lerp: .09, wheelMultiplier: 1 });
    lenis.on('scroll', ScrollTrigger.update);
    gsap.ticker.add(t => lenis.raf(t * 1000));
    gsap.ticker.lagSmoothing(0);
  }
  window.AE = { lenis, reduce, fine };

  /* ---------- header ---------- */
  const hd = document.querySelector('.hd');
  let lastY = 0;
  ScrollTrigger.create({
    start: 0, end: 'max',
    onUpdate: s => {
      const y = s.scroll();
      hd.classList.toggle('hide', y > 300 && y > lastY && !html.classList.contains('open'));
      lastY = y;
    }
  });
  document.querySelectorAll('section.dark,.worlds,section.cta,.ft').forEach(sec => ScrollTrigger.create({
    trigger: sec, start: 'top 50px', end: 'bottom 50px', onToggle: s => hd.classList.toggle('inv', s.isActive)
  }));
  document.querySelector('.burger')?.addEventListener('click', e => {
    const o = html.classList.toggle('open');
    e.currentTarget.setAttribute('aria-expanded', o);
    o ? lenis?.stop() : lenis?.start();
  });

  /* ---------- tipografia elastica ---------- */
  const setW = (el, v) => { el.style.fontStretch = v + '%'; };
  document.querySelectorAll('[data-stretch]').forEach(el => {
    if (reduce) return;
    const to = +el.dataset.stretch || 100;
    const p = { v: 62 }; setW(el, 62);
    ScrollTrigger.create({
      trigger: el, start: 'top 88%', once: true,
      onEnter: () => gsap.to(p, { v: to, duration: 1.8, ease: 'elastic.out(1,.32)', onUpdate: () => setW(el, p.v) })
    });
  });
  // al passaggio del mouse le parole si allungano
  document.querySelectorAll('[data-pull]').forEach(el => {
    if (reduce || !fine) return;
    const base = +el.dataset.pull || 100, p = { v: base };
    el.addEventListener('mouseenter', () => gsap.to(p, { v: Math.min(base + 25, 125), duration: .5, ease: 'power3.out', onUpdate: () => setW(el, p.v) }));
    el.addEventListener('mouseleave', () => gsap.to(p, { v: base, duration: 1.4, ease: 'elastic.out(1.1,.3)', onUpdate: () => setW(el, p.v) }));
  });

  /* ---------- cursore PADDY con elastico ---------- */
  if (fine) {
    const cur = document.createElement('div');
    cur.className = 'cur'; cur.setAttribute('aria-hidden', 'true');
    cur.innerHTML = '<svg class="line"><path fill="none" stroke="#c8140f" stroke-linecap="round"/></svg><div class="pad"><div class="bx"><span>paddy<sup>s</sup></span></div><div class="lab">Apri</div></div><div class="tip"></div>';
    document.body.appendChild(cur);
    html.classList.add('has-cursor');
    const path = cur.querySelector('path'), pad = cur.querySelector('.pad'), tip = cur.querySelector('.tip'), lab = cur.querySelector('.lab');
    const m = { x: innerWidth / 2, y: innerHeight / 2 }, p = { x: m.x, y: m.y, vx: 0, vy: 0 };
    let shown = false;
    addEventListener('pointermove', e => { m.x = e.clientX; m.y = e.clientY; if (!shown) { p.x = m.x + 40; p.y = m.y + 40; shown = true; } }, { passive: true });
    document.addEventListener('mouseleave', () => cur.style.opacity = 0);
    document.addEventListener('mouseenter', () => cur.style.opacity = 1);
    const OFF = { x: 34, y: 30 };
    gsap.ticker.add(() => {
      // molla: il PADDY è "legato" al puntatore da un elastico
      const tx = m.x + OFF.x, ty = m.y + OFF.y;
      p.vx += (tx - p.x) * .09; p.vy += (ty - p.y) * .09;
      p.vx *= .78; p.vy *= .78;
      p.x += p.vx; p.y += p.vy;
      const dx = p.x - m.x, dy = p.y - m.y, d = Math.hypot(dx, dy);
      const sag = Math.min(40, Math.hypot(p.vx, p.vy) * 1.4);
      const mx = (m.x + p.x) / 2 - p.vx * .6, my = (m.y + p.y) / 2 + sag * .3 - p.vy * .6;
      path.setAttribute('d', `M${m.x} ${m.y} Q${mx} ${my} ${p.x} ${p.y}`);
      path.setAttribute('stroke-width', Math.max(1.5, 5 - d / 40).toFixed(2));
      tip.style.transform = `translate(${m.x}px,${m.y}px)`;
      const rot = Math.max(-25, Math.min(25, p.vx * 1.5));
      pad.style.transform = `translate(${p.x}px,${p.y}px) rotate(${rot}deg) scale(${1 + Math.min(.25, d / 600)},${1 - Math.min(.15, d / 900)})`;
    });
    const over = e => {
      const a = e.target.closest('a,button,[data-cursor]');
      cur.classList.toggle('hover', !!a);
      if (a) lab.textContent = a.dataset.cursor || (a.target === '_blank' ? 'Vai' : 'Apri');
    };
    document.addEventListener('pointerover', over);
  }

  /* ---------- transizioni di pagina: tre elastici tirati dal punto del clic ---------- */
  const tr = document.querySelector('.tr');
  const svg = tr.querySelector('svg'), fill = tr.querySelector('.fill');
  const bands = [...tr.querySelectorAll('.band')], word = tr.querySelector('.word'), ph = tr.querySelector('.ph');
  const ROOT = new URL(document.querySelector('.hd .logo').getAttribute('href'), location.href).href;
  const IMG = { '': 'hero', 'services/': 'session', 'aelastic/': 'paddys-pack', 'contact/': 'silvia' };
  const imgFor = href => { const k = href.replace(ROOT, '').split('#')[0].split('?')[0]; return ROOT + 'img/' + (IMG[k] || 'hero') + '.webp'; };
  let W = innerWidth, H = innerHeight;
  const S = { panel: 1, bend: 0, mode: 'top', px: W / 2, pull: [0, 0, 0], off: [0, 0, 0], show: [0, 0, 0] };
  const BY = [.4, .5, .6];
  const draw = () => {
    W = innerWidth; H = innerHeight; svg.setAttribute('viewBox', `0 0 ${W} ${H}`);
    const y = S.panel * H, b = S.bend * H;
    fill.setAttribute('d', S.mode === 'bottom'
      ? `M0 ${H} L0 ${H - y} Q${S.px} ${H - y - b} ${W} ${H - y} L${W} ${H} Z`
      : `M0 0 L0 ${y} Q${S.px} ${y + b} ${W} ${y} L${W} 0 Z`);
    bands.forEach((el, i) => {
      const by = BY[i] * H + S.off[i] * H;
      el.setAttribute('d', `M-40 ${by} Q${S.px} ${by + S.pull[i] * H} ${W + 40} ${by}`);
      el.style.opacity = S.show[i];
    });
  };
  addEventListener('resize', draw);
  const stretchWord = (from, to, d = 1.3) => { const p = { v: from }; setW(word, from); return gsap.to(p, { v: to, duration: d, ease: 'elastic.out(1,.32)', onUpdate: () => setW(word, p.v) }); };

  function enter() {
    const first = !sessionStorage.getItem('ae-visited');
    const nav = JSON.parse(sessionStorage.getItem('ae-nav') || 'null');
    sessionStorage.setItem('ae-visited', 1); sessionStorage.removeItem('ae-nav');
    const done = () => { html.classList.remove('tr-on'); document.dispatchEvent(new Event('ae:ready')); };
    if (reduce || (!first && !nav)) { tr.style.display = 'none'; done(); return; }
    tr.classList.add('busy');
    Object.assign(S, { mode: 'top', panel: 1, bend: 0, px: nav ? nav.x * W : W / 2, pull: [0, 0, 0], off: [0, 0, 0], show: [1, 1, 1] });
    draw();
    const tl = gsap.timeline({ onComplete: () => { tr.classList.remove('busy'); tr.style.display = 'none'; } });
    if (first) {
      // intro: gli elastici vengono tirati e la parola si allunga con loro
      word.textContent = 'aeLASTIC'; gsap.set(word, { opacity: 1 }); setW(word, 62);
      S.show = [0, 0, 0];
      tl.to(S.show, { 0: 1, 1: 1, 2: 1, duration: .2, onUpdate: draw })
        .to(S.pull, { 0: .16, 1: .2, 2: .16, duration: .7, ease: 'power3.inOut', onUpdate: draw }, 0)
        .add(stretchWord(62, 125, 1.6), .55)
        .to(S.pull, { 0: 0, 1: 0, 2: 0, duration: 1.2, ease: 'elastic.out(1.2,.25)', onUpdate: draw }, .7)
        .to(word, { opacity: 0, duration: .25 }, 1.7);
    } else {
      word.textContent = nav.label; gsap.set(word, { opacity: 1 }); setW(word, 100);
      ph.style.backgroundImage = `url("${nav.img}")`; gsap.set(ph, { opacity: 1, scale: 1 });
      tl.to(ph, { scale: 1.6, opacity: 0, duration: .7, ease: 'power3.in' }, 0)
        .to(word, { opacity: 0, duration: .3 }, .2);
    }
    // il pannello si ritira verso l'alto, gli elastici schioccano
    const t0 = first ? 1.75 : .45;
    tl.to(S, { panel: 0, duration: 1, ease: 'power4.inOut', onUpdate: draw }, t0)
      .fromTo(S, { bend: 0 }, { bend: .22, duration: .5, ease: 'power2.out', immediateRender: false, onUpdate: draw }, t0)
      .to(S, { bend: 0, duration: .9, ease: 'elastic.out(1,.35)', onUpdate: draw }, t0 + .5)
      .to(S.off, { 0: -.6, 1: -.65, 2: -.7, duration: .9, ease: 'power3.in', onUpdate: draw }, t0 + .05)
      .to(S.pull, { 0: .08, 1: .12, 2: .08, duration: .9, ease: 'elastic.out(1,.3)', onUpdate: draw }, t0 + .05)
      .add(done, t0 + .25);
  }

  function leave(href, label, cx, cy) {
    if (reduce) { location.href = href; return; }
    const img = imgFor(href);
    sessionStorage.setItem('ae-nav', JSON.stringify({ label, img, x: cx / W }));
    new Image().src = img;
    tr.style.display = ''; tr.classList.add('busy');
    Object.assign(S, { mode: 'bottom', panel: 0, bend: 0, px: cx, pull: [0, 0, 0], off: [0, 0, 0], show: [0, 0, 0] });
    gsap.set([word, ph], { opacity: 0 });
    ph.style.backgroundImage = `url("${img}")`;
    draw(); lenis?.stop();
    const toY = i => (cy / H - BY[i]) * .9 + .1; // gli elastici si piegano verso il punto del clic
    gsap.timeline({ onComplete: () => { location.href = href; } })
      .to(S.show, { 0: 1, 1: 1, 2: 1, duration: .15, stagger: .04, onUpdate: draw })
      .to(S.pull, { 0: toY(0), 1: toY(1), 2: toY(2), duration: .45, ease: 'power3.out', stagger: .05, onUpdate: draw }, 0)
      .to(S, { panel: 1.05, duration: .8, ease: 'power4.inOut', onUpdate: draw }, .35)
      .fromTo(S, { bend: 0 }, { bend: .25, duration: .4, ease: 'power2.out', immediateRender: false, onUpdate: draw }, .35)
      .to(S, { bend: 0, duration: .8, ease: 'elastic.out(1,.35)', onUpdate: draw }, .75)
      .to(S.pull, { 0: 0, 1: 0, 2: 0, duration: .9, ease: 'elastic.out(1.1,.3)', onUpdate: draw }, .45)
      .fromTo(ph, { opacity: 0, scale: .4, rotate: -6 }, { opacity: 1, scale: 1, rotate: 0, duration: .9, ease: 'elastic.out(1,.5)' }, .75)
      .add(() => { word.textContent = label; gsap.set(word, { opacity: 1 }); }, .8)
      .add(stretchWord(62, 100, 1), .8)
      .to({}, { duration: .15 });
  }

  document.addEventListener('click', e => {
    const a = e.target.closest('a');
    if (!a || e.defaultPrevented || e.metaKey || e.ctrlKey || e.shiftKey || a.target === '_blank' || a.hasAttribute('download')) return;
    const url = new URL(a.href, location.href);
    if (url.origin !== location.origin || (url.pathname === location.pathname && url.hash)) return;
    if (url.protocol !== 'http:' && url.protocol !== 'https:') return;
    e.preventDefault();
    html.classList.remove('open');
    leave(url.href, a.dataset.label || a.textContent.trim().split('\n')[0], e.clientX || W / 2, e.clientY || H / 2);
  });
  addEventListener('pageshow', e => { if (e.persisted) { tr.style.display = 'none'; tr.classList.remove('busy'); lenis?.start(); } });

  // ancore interne con lenis
  document.querySelectorAll('a[href^="#"]').forEach(a => a.addEventListener('click', e => {
    const t = document.querySelector(a.getAttribute('href'));
    if (t && lenis) { e.preventDefault(); lenis.scrollTo(t, { offset: -20 }); }
  }));

  /* ---------- parallax immagini ---------- */
  if (!reduce) document.querySelectorAll('[data-par]').forEach(img => {
    gsap.fromTo(img, { yPercent: -(+img.dataset.par || 8) }, { yPercent: +img.dataset.par || 8, ease: 'none', scrollTrigger: { trigger: img.parentElement, start: 'top bottom', end: 'bottom top', scrub: true } });
  });

  const yr = document.getElementById('yr'); if (yr) yr.textContent = new Date().getFullYear();

  enter();
})();

/* inclinazione 3D al passaggio del mouse */
(() => {
  if (window.AE.reduce || !window.AE.fine) return;
  document.querySelectorAll('[data-tilt]').forEach(box => {
    const img = box.querySelector('img');
    box.addEventListener('pointermove', e => {
      const r = box.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
      gsap.to(img, { rotateY: x * 28, rotateX: -y * 28, duration: .6, ease: 'power3.out' });
    });
    box.addEventListener('pointerleave', () => gsap.to(img, { rotateX: 0, rotateY: 0, duration: 1.4, ease: 'elastic.out(1,.3)' }));
  });
})();

/* foto: maschere, hero fotografici, gallerie, carte impilate */
(() => {
  const { reduce, fine } = window.AE;

  // maschera che si apre a tutto schermo
  document.querySelectorAll('.mask').forEach(m => {
    const win = m.querySelector('.win'), img = win.querySelector('img'), [a, b] = m.querySelectorAll('.say span'), cap = m.querySelector('.cap');
    gsap.timeline({ scrollTrigger: { trigger: m, start: 'top top', end: 'bottom bottom', scrub: 1 } })
      .fromTo(win, { clipPath: 'inset(30% 30% 30% 30% round 40px)' }, { clipPath: 'inset(0% 0% 0% 0% round 0px)', ease: 'power2.inOut', duration: 1 }, 0)
      .fromTo(img, { scale: 1.3 }, { scale: 1, ease: 'power2.inOut', duration: 1 }, 0)
      .to(a, { xPercent: -60, opacity: 0, ease: 'power2.in', duration: .8 }, 0)
      .to(b, { xPercent: 60, opacity: 0, ease: 'power2.in', duration: .8 }, 0)
      .to(cap, { opacity: 1, y: 0, duration: .3 }, .8);
  });

  // hero fotografico che si apre al caricamento
  document.querySelectorAll('.fhero').forEach(h => {
    const bg = h.querySelector('.bg'), img = bg.querySelector('img');
    const open = () => {
      if (reduce) { gsap.set(bg, { clipPath: 'inset(0% 0% 0% 0% round 0px)' }); gsap.set(img, { scale: 1 }); return; }
      gsap.timeline()
        .to(bg, { clipPath: 'inset(0% 0% 0% 0% round 0px)', duration: 1.6, ease: 'power4.inOut' })
        .to(img, { scale: 1, duration: 2, ease: 'power3.out' }, 0)
        .from(h.querySelectorAll('.wrap > *'), { y: 60, opacity: 0, stagger: .1, duration: 1.1, ease: 'power3.out' }, .5);
    };
    document.addEventListener('ae:ready', open, { once: true });
    if (!reduce) gsap.to(img, { yPercent: 12, ease: 'none', scrollTrigger: { trigger: h, start: 'top top', end: 'bottom top', scrub: true } });
  });

  // immagine che segue il cursore sulla lista programmi
  if (fine) document.querySelectorAll('.prog[data-hover]').forEach(list => {
    const box = document.createElement('div'); box.className = 'hoverimg'; box.setAttribute('aria-hidden', 'true');
    const items = [...list.querySelectorAll('li[data-img]')];
    items.forEach(li => { const im = new Image(); im.src = li.dataset.img; im.alt = ''; box.appendChild(im); });
    document.body.appendChild(box);
    const imgs = [...box.children];
    const qx = gsap.quickTo(box, 'x', { duration: .6, ease: 'power3' }), qy = gsap.quickTo(box, 'y', { duration: .6, ease: 'power3' });
    addEventListener('pointermove', e => { qx(e.clientX + 30); qy(e.clientY); }, { passive: true });
    items.forEach((li, i) => {
      li.addEventListener('mouseenter', () => { imgs.forEach((im, k) => im.classList.toggle('on', k === i)); gsap.to(box, { opacity: 1, scale: 1, rotate: (i % 2 ? 4 : -4), duration: .7, ease: 'elastic.out(1,.5)' }); });
    });
    list.addEventListener('mouseleave', () => gsap.to(box, { opacity: 0, scale: .6, duration: .35, ease: 'power2.in' }));
  });

  // galleria orizzontale
  document.querySelectorAll('.hgal').forEach(g => {
    const track = g.querySelector('.track');
    const tw = gsap.to(track, { x: () => -(track.scrollWidth - innerWidth), ease: 'none', scrollTrigger: { trigger: g, start: 'top top', end: 'bottom bottom', scrub: 1, invalidateOnRefresh: true } });
    if (!reduce) g.querySelectorAll('figure img').forEach(img => gsap.fromTo(img, { xPercent: -6 }, { xPercent: 6, ease: 'none', scrollTrigger: { trigger: img.parentElement, containerAnimation: tw, start: 'left right', end: 'right left', scrub: true } }));
  });

  // carte impilate: quella sotto si rimpicciolisce quando arriva la successiva
  document.querySelectorAll('.stack .scard').forEach((c, i, all) => {
    const next = all[i + 1]; if (!next) return;
    gsap.to(c, { scale: .9, filter: 'brightness(.55)', ease: 'none', scrollTrigger: { trigger: next, start: 'top bottom', end: 'top 10%', scrub: true } });
  });
})();
