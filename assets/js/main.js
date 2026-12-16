(() => {
  const header = document.querySelector('.site-header');
  const burger = document.querySelector('.burger');
  let lastY = 0;

  const onScroll = () => {
    const y = window.scrollY;
    header.classList.toggle('solid', y > 40);
    header.classList.toggle('hide', y > 400 && y > lastY && !document.body.classList.contains('menu-open'));
    lastY = y;
  };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  burger?.addEventListener('click', () => {
    const open = document.body.classList.toggle('menu-open');
    burger.setAttribute('aria-expanded', open);
  });
  document.querySelectorAll('.nav a').forEach(a => a.addEventListener('click', () => {
    document.body.classList.remove('menu-open');
    burger?.setAttribute('aria-expanded', 'false');
  }));

  const io = new IntersectionObserver(entries => {
    entries.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
  }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
  document.querySelectorAll('.reveal').forEach(el => io.observe(el));

  const yr = document.getElementById('yr');
  if (yr) yr.textContent = new Date().getFullYear();
})();
