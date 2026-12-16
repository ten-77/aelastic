import { mountPaddy } from './paddy3d.js?v=1797423619';

const { reduce } = window.AE;
const mob = innerWidth < 760;
let P = null;
try { P = mountPaddy(document.querySelector('.stage canvas'), { spin: .22, glb: new URL('../../img/paddy.glb', import.meta.url).href }); } catch (e) { document.querySelector('.stage')?.remove(); }

/* ---------- hero: parole che si allungano ---------- */
const words = [...document.querySelectorAll('.hero .big span')];
const setW = (el, v) => el.style.fontStretch = v + '%';
words.forEach(w => setW(w, reduce ? 100 : 62));
if (P) Object.assign(P.state, { scale: reduce ? (mob ? .62 : .78) : .2, y: mob ? -.35 : 0 });

function intro() {
  if (reduce) return;
  words.forEach((w, i) => {
    const p = { v: 62 };
    gsap.to(p, { v: mob ? 88 : 112, duration: 2, delay: .1 + i * .12, ease: 'elastic.out(1,.3)', onUpdate: () => setW(w, p.v) });
  });
  if (P) gsap.to(P.state, { scale: mob ? .62 : .78, duration: 2.2, ease: 'elastic.out(1,.45)' });
  gsap.from('.hero .foot > *', { y: 40, opacity: 0, duration: 1.2, stagger: .1, delay: .5, ease: 'power3.out' });
}
document.addEventListener('ae:ready', intro, { once: true });

if (!reduce) {
  // allo scroll le parole del titolo si comprimono
  const wp = { v: 112 };
  ScrollTrigger.create({
    trigger: '.hero', start: 'top top', end: 'bottom top', scrub: true,
    onUpdate: s => words.forEach(w => setW(w, (mob ? 88 : 112) - s.progress * (mob ? 26 : 50))),
  });
  gsap.to('.hero .big', { yPercent: -25, ease: 'none', scrollTrigger: { trigger: '.hero', start: 'top top', end: 'bottom top', scrub: true } });
}

/* ---------- anatomia: il PADDY si sposta, gli elastici si tendono ---------- */
if (P) {
  const st = P.state;
  gsap.timeline({ scrollTrigger: { trigger: '.hero', start: 'top top', end: 'bottom top', scrub: 1 } })
    .to(st, { x: mob ? 0 : 1.25, y: mob ? -.2 : -.05, rx: .25, ry: -.6, scale: mob ? .55 : .9, ease: 'none' });

  const tl = gsap.timeline({ scrollTrigger: { trigger: '.anat', start: 'top top', end: 'bottom bottom', scrub: 1 } });
  tl.to(st, { pull: 1.1, ry: .9, rx: .1, scale: mob ? .55 : .92, duration: 1, ease: 'none' })
    .to(st, { pull: .2, ry: 2.4, rx: .45, duration: 1, ease: 'none' })
    .to(st, { pull: 1.3, ry: 3.4, rx: 0, duration: 1, ease: 'none' });

  // callout
  document.querySelectorAll('.anat .callout').forEach((c, i) => {
    if (mob) Object.assign(c.style, { top: 'auto', bottom: (24 + (i % 2) * 8) + 'vh' });
    const at = +c.dataset.at;
    tl.fromTo(c, { opacity: 0, x: c.classList.contains('r') ? 30 : -30 }, { opacity: 1, x: 0, duration: .25 }, at)
      .fromTo(c.querySelector('.ln'), { scaleX: 0 }, { scaleX: 1, duration: .25 }, at)
      .to(c, { opacity: 0, duration: .2 }, at + .8);
  });
  // contatore punti di spinta
  const m = document.querySelector('.meter b');
  tl.fromTo('.meter', { opacity: 0 }, { opacity: 1, duration: .2 }, .1);
  tl.add(() => {}, 3);

  // spegni il 3D quando non si vede
  ScrollTrigger.create({ trigger: '.worlds', start: 'top 10%', end: 'max', onToggle: s => { st.active = !s.isActive; } });
}

/* ---------- tre mondi: scorrimento orizzontale ---------- */
const track = document.querySelector('.worlds .track');
if (track) {
  const dist = () => track.scrollWidth - innerWidth;
  const h = gsap.to(track, { x: () => -dist(), ease: 'none', scrollTrigger: { trigger: '.worlds', start: 'top top', end: 'bottom bottom', scrub: 1, invalidateOnRefresh: true } });
  document.querySelectorAll('.world img').forEach(img => {
    gsap.fromTo(img, { xPercent: -8 }, { xPercent: 8, ease: 'none', scrollTrigger: { trigger: img.closest('.world'), containerAnimation: h, start: 'left right', end: 'right left', scrub: true } });
  });
  document.querySelectorAll('.world h3').forEach(el => {
    const p = { v: 62 };
    ScrollTrigger.create({ trigger: el.closest('.world'), containerAnimation: h, start: 'left 70%', once: true,
      onEnter: () => gsap.to(p, { v: 100, duration: 1.8, ease: 'elastic.out(1,.3)', onUpdate: () => el.style.fontStretch = p.v + '%' }) });
    el.style.fontStretch = '62%';
  });
}

/* ---------- reformer: il carrello scorre, le molle si allungano ---------- */
const rf = document.querySelector('svg.rf');
if (rf) {
  const car = rf.querySelector('.car'), springs = [...rf.querySelectorAll('.spring')];
  const X0 = 250; // aggancio molle sul telaio
  const coil = (x1, y, n = 14, amp = 9) => {
    let d = `M${X0} ${y}`; const step = (x1 - X0) / (n * 2);
    for (let i = 1; i <= n * 2; i++) d += ` L${X0 + step * i} ${y + (i === n * 2 ? 0 : (i % 2 ? -amp : amp))}`;
    return d;
  };
  const s = { x: 0 };
  const render = () => {
    car.setAttribute('transform', `translate(${s.x} 0)`);
    springs.forEach((sp, i) => sp.setAttribute('d', coil(420 + s.x, 292 + i * 14, 12, 10 - s.x / 40)));
  };
  render();
  {
    gsap.timeline({ scrollTrigger: { trigger: '.reformer', start: 'top top', end: 'bottom bottom', scrub: 1 } })
      .to(s, { x: 240, ease: 'power1.inOut', duration: 1, onUpdate: render })
      .to(s, { x: 30, ease: 'elastic.out(1,.35)', duration: 1, onUpdate: render })
      .to(s, { x: 170, ease: 'power1.inOut', duration: .7, onUpdate: render });
  }
}
