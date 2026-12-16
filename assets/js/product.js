import { mountPaddy } from './paddy3d.js?v=1797423619';

const { reduce } = window.AE;
const mob = innerWidth < 760;
let P = null;
try { P = mountPaddy(document.querySelector('.pstage canvas'), { spin: .25, draggable: true, mouse: .6, glb: new URL('../../img/paddy.glb', import.meta.url).href }); } catch (e) { console.warn(e); }

const title = document.querySelector('.pstage .title h1');
const setW = v => title.style.fontStretch = v + '%';
setW(reduce ? 100 : 62);
if (P) Object.assign(P.state, { scale: reduce ? (mob ? .8 : 1.05) : .2, y: mob ? .2 : -.05 });

document.addEventListener('ae:ready', () => {
  if (reduce) return;
  const p = { v: 62 };
  gsap.to(p, { v: 125, duration: 2.2, ease: 'elastic.out(1,.3)', onUpdate: () => setW(p.v) });
  if (P) gsap.to(P.state, { scale: mob ? .8 : 1.05, duration: 2.2, ease: 'elastic.out(1,.45)', delay: .1 });
  gsap.from('.pstage .bottom > *', { y: 30, opacity: 0, stagger: .1, duration: 1, delay: .5, ease: 'power3.out' });
}, { once: true });

if (P) {
  const st = P.state;
  const tl = gsap.timeline({ scrollTrigger: { trigger: '.pstage', start: 'top top', end: 'bottom bottom', scrub: 1 } });
  tl.to(title, { opacity: .12, duration: .5 }, 0)
    .to(st, { explode: 1, rx: .5, ry: '+=1.2', y: mob ? .9 : -.05, scale: mob ? .48 : .95, duration: 1, ease: 'power2.inOut' }, 0)
    .to(st, { ry: '+=1', duration: 1.4, ease: 'none' }, 1)
    .to(st, { explode: 0, pull: 1.1, rx: .1, y: mob ? .2 : -.05, scale: mob ? .55 : .85, duration: 1, ease: 'power2.inOut' }, 2.4)
    .to(st, { pull: .1, duration: .6, ease: 'elastic.out(1,.3)' }, 3.4)
    .to(title, { opacity: 1, duration: .5 }, 3.2);
  document.querySelectorAll('.pstage .callout').forEach((c, i) => {
    if (mob) c.style.top = (60 + i * 6.5) + 'vh';
    const at = +c.dataset.at;
    tl.fromTo(c, { opacity: 0, x: c.classList.contains('r') ? 30 : -30 }, { opacity: 1, x: 0, duration: .3 }, at)
      .fromTo(c.querySelector('.ln'), { scaleX: 0 }, { scaleX: 1, duration: .3 }, at)
      .to(c, { opacity: 0, duration: .25 }, 2.4);
  });
  tl.to('.pstage .bottom', { opacity: 0, duration: .3 }, 0).to('.pstage .bottom', { opacity: 1, duration: .3 }, 3.5);
  ScrollTrigger.create({ trigger: '.pstage', start: 'top top', end: 'bottom top', onToggle: s => { st.active = s.isActive; } });
}
