# aeLASTIC – sito web

Sito statico di [aelastic.it](https://www.aelastic.it), pubblicato con GitHub Pages.

- Pagine: `index.html`, `services/`, `aelastic/` (PADDYs in 3D), `contact/`, `404.html`, generate da `_build/build.py` (`python3 _build/build.py`). Modifica i testi lì e rigenera.
- `assets/js/paddy3d.js`: modello 3D procedurale di PADDYs (Three.js)
- `assets/js/app.js`: smooth scroll (Lenis), cursore PADDY, transizioni elastiche, tipografia che si allunga (GSAP)
- `assets/js/home.js`, `assets/js/product.js`: animazioni allo scroll di Home e PADDYs
- Librerie in `assets/vendor/` (three 0.170, gsap 3.13, lenis 1.3), nessun CDN esterno
