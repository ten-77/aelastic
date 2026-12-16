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
  if (fine && !reduce) {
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

  /* ---------- transizioni di pagina elastiche ---------- */
  const tr = document.querySelector('.tr');
  const fill = tr.querySelector('.fill'), band = tr.querySelector('.band'), word = tr.querySelector('.word');
  const S = { y: 0, bend: 0, mode: 'top' };
  const draw = () => {
    if (S.mode === 'bottom') { // pannello che sale dal basso
      fill.setAttribute('d', `M0 100 L0 ${S.y} Q50 ${S.y - S.bend} 100 ${S.y} L100 100 Z`);
      band.setAttribute('d', `M-2 ${S.y} Q50 ${S.y - S.bend} 102 ${S.y}`);
    } else { // pannello che si ritira verso l'alto
      fill.setAttribute('d', `M0 0 L0 ${S.y} Q50 ${S.y + S.bend} 100 ${S.y} L100 0 Z`);
      band.setAttribute('d', `M-2 ${S.y} Q50 ${S.y + S.bend} 102 ${S.y}`);
    }
  };
  const showWord = (t, fromW = 62, toW = 115) => {
    word.textContent = t; const p = { v: fromW };
    gsap.set(word, { opacity: 1 }); setW(word, fromW);
    return gsap.to(p, { v: toW, duration: 1.1, ease: 'elastic.out(1,.35)', onUpdate: () => setW(word, p.v) });
  };

  function enter() {
    const first = !sessionStorage.getItem('ae-visited');
    const fromNav = sessionStorage.getItem('ae-nav');
    sessionStorage.setItem('ae-visited', 1); sessionStorage.removeItem('ae-nav');
    if (reduce || (!first && !fromNav)) { tr.style.display = 'none'; html.classList.remove('tr-on'); document.dispatchEvent(new Event('ae:ready')); return; }
    tr.classList.add('busy'); S.mode = 'top'; S.y = 100; S.bend = 0; draw();
    const tl = gsap.timeline({
      onComplete: () => { tr.classList.remove('busy'); tr.style.display = 'none'; }
    });
    if (first) tl.add(showWord('aeLASTIC', 62, 125)).to(word, { opacity: 0, duration: .25 }, '+=.15');
    else tl.add(showWord(fromNav, 100, 100)).to(word, { opacity: 0, duration: .2 }, '+=.05');
    // l'elastico viene tirato verso il basso e poi "schiocca" verso l'alto
    tl.to(S, { bend: 34, duration: .35, ease: 'power2.in', onUpdate: draw })
      .to(S, { y: -40, duration: .9, ease: 'power4.inOut', onUpdate: draw }, '<.2')
      .to(S, { bend: -10, duration: .9, ease: 'elastic.out(1,.4)', onUpdate: draw }, '<.25')
      .add(() => { html.classList.remove('tr-on'); document.dispatchEvent(new Event('ae:ready')); }, '-=.75');
  }

  function leave(href, label) {
    if (reduce) { location.href = href; return; }
    sessionStorage.setItem('ae-nav', label || '');
    tr.style.display = ''; tr.classList.add('busy');
    S.mode = 'bottom'; S.y = 100; S.bend = 0; draw();
    gsap.set(word, { opacity: 0 });
    lenis?.stop();
    gsap.timeline({ onComplete: () => { location.href = href; } })
      .to(S, { bend: -38, duration: .4, ease: 'power2.out', onUpdate: draw })
      .to(S, { y: -10, duration: .75, ease: 'power4.inOut', onUpdate: draw }, '<.1')
      .to(S, { bend: 12, duration: .7, ease: 'elastic.out(1,.4)', onUpdate: draw }, '<.35')
      .add(showWord(label || '', 100, 100), '-=.45');
  }

  document.addEventListener('click', e => {
    const a = e.target.closest('a');
    if (!a || e.defaultPrevented || e.metaKey || e.ctrlKey || e.shiftKey || a.target === '_blank' || a.hasAttribute('download')) return;
    const url = new URL(a.href, location.href);
    if (url.origin !== location.origin || (url.pathname === location.pathname && url.hash)) return;
    if (url.protocol !== 'http:' && url.protocol !== 'https:') return;
    e.preventDefault();
    html.classList.remove('open');
    leave(url.href, a.dataset.label || a.textContent.trim().split('\n')[0]);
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
