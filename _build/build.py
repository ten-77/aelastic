#!/usr/bin/env python3
"""Genera le pagine HTML statiche del sito aeLASTIC (python3 _build/build.py)."""
import os, re, time
V = str(int(time.time()))
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')

IG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>'
FB = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M14 8h3V4h-3c-2.8 0-4.5 1.8-4.5 4.6V11H7v4h2.5v9h4v-9h3l.5-4h-3.5V8.8c0-.5.3-.8.5-.8z"/></svg>'
LI = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.5h4V21H3zM9.5 9.5h3.8v1.6h.1c.5-1 1.8-2 3.7-2 4 0 4.7 2.6 4.7 6V21h-4v-5.2c0-1.2 0-2.9-1.8-2.9s-2 1.4-2 2.8V21h-4z"/></svg>'
YT = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M23 7.2a3 3 0 0 0-2.1-2.1C19 4.6 12 4.6 12 4.6s-7 0-8.9.5A3 3 0 0 0 1 7.2 31 31 0 0 0 .5 12a31 31 0 0 0 .5 4.8 3 3 0 0 0 2.1 2.1c1.9.5 8.9.5 8.9.5s7 0 8.9-.5a3 3 0 0 0 2.1-2.1 31 31 0 0 0 .5-4.8 31 31 0 0 0-.5-4.8zM9.7 15.1V8.9l5.8 3.1z"/></svg>'

EMAIL = 'parcodelfitness@gmail.com'
PHONE = '+39 338 654 5537'
PHONE_RAW = '+393386545537'
REVIEW = 'https://g.page/r/CfL672tOtoFeEB0/review'
AMORINI = 'https://www.amorini.it/prodotto/aelastic-paddy-s/'
ADITECH = 'http://shop.aditechsrl.com/prodotto/1286/tutti-i-prodotti/aelastic-paddy'
RG = 'https://www.researchgate.net/profile/Silvia-Porzi/research'
SITE = 'https://www.aelastic.it'
ADDR = 'Via del Giaggiolo 150, 06131 Perugia'
MAPS = 'https://maps.google.com/?q=Via%20del%20Giaggiolo%20150%2C%20Perugia'
SOC = [('Instagram', 'https://www.instagram.com/aelasticbysilviaporzi/', IG), ('Facebook', 'https://www.facebook.com/aelastic.it/', FB),
       ('LinkedIn', 'https://www.linkedin.com/in/silvia-porzi-26b814130/', LI), ('YouTube', 'https://www.youtube.com/channel/UC-IYCJgsPMrljaD99DRi9sQ', YT)]


def soc():
    return '<div class="soc">' + ''.join(f'<a href="{u}" target="_blank" rel="noopener" aria-label="{n}">{i}</a>' for n, u, i in SOC) + '</div>'


def page(path, title, desc, body, active, module=None, og='img/hero.webp'):
    R = '../' * path.count('/')
    RM = R or './'
    canon = SITE + '/' + path.rsplit('index.html', 1)[0]
    cur = lambda k: ' aria-current="page"' if k == active else ''
    mod = ''
    if module:
        mod = f'''<script type="importmap">{{"imports":{{"three":"{RM}assets/vendor/three/three.module.min.js","three/addons/":"{RM}assets/vendor/three/addons/"}}}}</script>
<script type="module" src="{R}assets/js/{module}?v={V}"></script>'''
    html = f'''<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE}/{og}">
<meta property="og:locale" content="it_IT">
<meta name="theme-color" content="#ece9e4">
<link rel="icon" href="{R}img/favicon.png?v={V}" type="image/png">
<link rel="apple-touch-icon" href="{R}img/apple-touch-icon.png?v={V}">
<script>(function(){{try{{var s=sessionStorage,r=matchMedia('(prefers-reduced-motion: reduce)').matches;if(r||(s.getItem('ae-visited')&&!s.getItem('ae-nav')))document.documentElement.classList.add('no-tr');}}catch(e){{document.documentElement.classList.add('no-tr')}}setTimeout(function(){{var t=document.querySelector('.tr');if(t&&!window.AE)t.style.display='none'}},5000)}})();</script>
<style>html.no-tr .tr{{display:none}}</style>
<noscript><style>.tr{{display:none}}</style></noscript>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&family=Hanken+Grotesk:wght@400;500;600&family=Quicksand:wght@600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{R}assets/css/app.css?v={V}">
</head>
<body>
<div class="tr" aria-hidden="true"><svg viewBox="0 0 100 100" preserveAspectRatio="none"><path class="fill" d="M0 0 L0 100 L100 100 L100 0 Z"/><path class="band" d=""/><path class="band g" d=""/><path class="band" d=""/></svg><div class="ph"></div><div class="word"></div></div>
<a class="skip" href="#main">Vai al contenuto</a>
<header class="hd">
  <div class="wrap">
    <a class="logo" href="{R}" aria-label="aeLASTIC, home" data-label="aeLASTIC"><img class="on-light" src="{R}img/logo.png" alt="aeLASTIC" width="520" height="168"><img class="on-dark" src="{R}img/logo-white.png" alt="" width="520" height="168"></a>
    <nav class="nav" aria-label="Principale">
      <a href="{R}"{cur('home')} data-label="Home">Home</a>
      <a href="{R}services/"{cur('services')} data-label="Servizi">Servizi</a>
      <a href="{R}aelastic/"{cur('aelastic')} data-label="PADDYs">PADDYs</a>
      <a href="{R}contact/"{cur('contact')} data-label="Contatti">Contatti</a>
      <a class="cta" href="{R}contact/" data-label="Contatti">Prenota una valutazione</a>
    </nav>
    <button class="burger" aria-label="Apri il menu" aria-expanded="false"><i></i><i></i></button>
  </div>
</header>
<main id="main">
{body.replace('{R}', R)}
</main>
<footer class="ft">
  <div class="wrap">
    <div class="cols">
      <div><img src="{R}img/logo-white.png" alt="aeLASTIC" width="520" height="168"><p>Metodo di stabilizzazione motoria ideato da Silvia Porzi, chinesiologa a Perugia.</p></div>
      <div><h4>Pagine</h4><ul><li><a href="{R}">Home</a></li><li><a href="{R}services/">Servizi</a></li><li><a href="{R}aelastic/">PADDYs</a></li><li><a href="{R}contact/">Contatti</a></li></ul></div>
      <div><h4>Contatti</h4><ul class="fc"><li><span>Email</span><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><span>Telefono e WhatsApp</span><a href="tel:{PHONE_RAW}">{PHONE}</a></li><li><span>Studio</span><a href="{MAPS}" target="_blank" rel="noopener">{ADDR}</a></li><li class="onl"><span>Online</span>Valutazioni e trattamenti anche online</li></ul></div>
      <div><h4>Social</h4>{soc()}</div>
    </div>
    <div class="word" data-pull="100" aria-hidden="true">ae<span>lastic</span></div>
    <div class="bot"><span>© <span id="yr">2026</span> aeLASTIC. Tutti i diritti riservati.</span><span>Through the movement</span></div>
  </div>
</footer>
<script src="{R}assets/vendor/gsap.min.js"></script>
<script src="{R}assets/vendor/ScrollTrigger.min.js"></script>
<script src="{R}assets/vendor/lenis.min.js"></script>
<script src="{R}assets/js/app.js?v={V}"></script>
{mod}
</body>
</html>
'''
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full) or OUT, exist_ok=True)
    open(full, 'w').write(html)
    print('scritto', path)


def callout(t, s, at, pos, right=False):
    return f'<div class="callout{" r" if right else ""}" data-at="{at}" style="{pos}"><span class="ln"></span><div>{t}<small>{s}</small></div></div>'


REFORMER_SVG = '''<svg class="rf" viewBox="0 0 1200 460" role="img" aria-label="Reformer Pilates visto di lato: il carrello scorre sulle rotaie e le molle si allungano">
  <defs>
    <linearGradient id="rfWood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d9b98f"/><stop offset=".5" stop-color="#c49a6c"/><stop offset="1" stop-color="#9c7448"/></linearGradient>
    <linearGradient id="rfAlu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f4f5f6"/><stop offset=".45" stop-color="#b9bdc2"/><stop offset="1" stop-color="#7d8288"/></linearGradient>
    <linearGradient id="rfAluV" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8d9298"/><stop offset=".4" stop-color="#eef0f2"/><stop offset="1" stop-color="#9aa0a6"/></linearGradient>
    <linearGradient id="rfLeather" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a4a50"/><stop offset=".25" stop-color="#26262a"/><stop offset="1" stop-color="#111113"/></linearGradient>
    <linearGradient id="rfBase" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a3a3f"/><stop offset="1" stop-color="#1a1a1d"/></linearGradient>
    <filter id="rfBlur" x="-10%" y="-200%" width="120%" height="500%"><feGaussianBlur stdDeviation="8"/></filter>
  </defs>
  <ellipse cx="600" cy="428" rx="560" ry="12" fill="#000" opacity=".18" filter="url(#rfBlur)"/>
  <!-- gambe -->
  <g fill="#2b2b30"><rect x="96" y="356" width="34" height="62" rx="7"/><rect x="1070" y="356" width="34" height="62" rx="7"/><rect x="584" y="356" width="30" height="58" rx="7"/></g>
  <g fill="#111"><rect x="92" y="412" width="42" height="9" rx="4"/><rect x="1066" y="412" width="42" height="9" rx="4"/><rect x="580" y="410" width="38" height="9" rx="4"/></g>
  <!-- riser con carrucole -->
  <path d="M1088 330 V148" stroke="url(#rfAluV)" stroke-width="12" stroke-linecap="round" fill="none"/>
  <circle cx="1088" cy="148" r="15" fill="url(#rfAlu)" stroke="#6f747a" stroke-width="2"/><circle cx="1088" cy="148" r="5" fill="#2b2b30"/>
  <!-- telaio in legno con rotaia in alluminio -->
  <rect x="70" y="316" width="1060" height="46" rx="11" fill="url(#rfWood)"/>
  <path d="M84 330 H1116 M84 346 H1116" stroke="#8a6440" stroke-opacity=".25" stroke-width="1.5"/>
  <rect x="80" y="306" width="1040" height="12" rx="5" fill="url(#rfAlu)"/>
  <!-- poggiapiedi (footbar) -->
  <path d="M150 318 V236 Q150 200 182 194" stroke="url(#rfAluV)" stroke-width="12" stroke-linecap="round" fill="none"/>
  <rect x="160" y="178" width="58" height="30" rx="15" fill="url(#rfLeather)"/>
  <rect x="166" y="182" width="40" height="5" rx="2.5" fill="#fff" opacity=".12"/>
  <!-- barra molle -->
  <rect x="204" y="252" width="16" height="64" rx="5" fill="url(#rfAluV)"/>
  <g fill="#6f747a"><circle cx="220" cy="268" r="3.5"/><circle cx="220" cy="282" r="3.5"/><circle cx="220" cy="296" r="3.5"/></g>
  <!-- molle -->
  <path class="sp" d="" stroke="#c8140f"/><path class="sp" d="" stroke="#55585c"/><path class="sp" d="" stroke="#c8140f"/>
  <!-- corde -->
  <path class="rope" d="" stroke="#2b2b30" stroke-width="3" fill="none" stroke-linecap="round"/>
  <path d="M1094 160 L1104 236" stroke="#2b2b30" stroke-width="3" fill="none"/>
  <rect x="1092" y="234" width="26" height="40" rx="8" fill="none" stroke="#c8140f" stroke-width="6"/>
  <!-- carrello -->
  <g class="car">
    <rect x="360" y="262" width="400" height="44" rx="9" fill="url(#rfBase)"/>
    <g fill="#111"><circle cx="392" cy="306" r="10"/><circle cx="728" cy="306" r="10"/></g>
    <g fill="url(#rfAlu)"><circle cx="392" cy="306" r="4"/><circle cx="728" cy="306" r="4"/></g>
    <rect x="356" y="232" width="408" height="34" rx="15" fill="url(#rfLeather)"/>
    <path d="M370 262 H750" stroke="#c8140f" stroke-width="3" stroke-linecap="round"/>
    <path d="M372 239 H748" stroke="#fff" stroke-opacity=".1" stroke-width="3" stroke-linecap="round"/>
    <path d="M766 262 L834 246 Q846 243 846 232 V228 Q846 220 836 222 L772 236 Z" fill="url(#rfLeather)"/>
    <rect x="690" y="176" width="34" height="58" rx="13" fill="url(#rfLeather)"/>
    <rect x="690" y="176" width="34" height="10" rx="5" fill="#c8140f"/>
    <rect x="740" y="250" width="16" height="8" rx="3" fill="url(#rfAlu)"/>
  </g>
</svg>'''

# versione dei moduli (evita la cache dopo un aggiornamento)
for m in ('home.js', 'product.js'):
    f = os.path.join(OUT, 'assets/js', m)
    js = open(f).read()
    js = re.sub(r"from './paddy3d\.js(\?v=\d+)?'", f"from './paddy3d.js?v={V}'", js)
    open(f, 'w').write(js)

# ---------------- HOME ----------------
home = f'''
<div class="stage" aria-hidden="true"><canvas></canvas></div>

<section class="hero" aria-label="Introduzione">
  <h1 class="big stretch" aria-label="Active energy training"><span>Active</span><span>Energy</span><span>Training</span></h1>
  <div></div>
  <div class="wrap foot">
    <p>Il metodo di stabilizzazione motoria che usa il corpo per generare spinta: postura, coordinazione e gesto sportivo, through the movement.</p>
    <div class="scrollhint"><i></i>Scorri</div>
    <div class="ctas"><a class="btn red" href="{{R}}aelastic/" data-label="PADDYs">Scopri PADDYs</a><a class="btn line" href="{{R}}contact/" data-label="Contatti">Contattami</a></div>
  </div>
</section>

<section class="mask" aria-label="PADDYs indossato">
  <div class="pin">
    <div class="win"><img src="{{R}}img/hero.webp" alt="PADDYs indossato in vita, con la cinta rossa e le manopole elastiche" loading="lazy"></div>
    <div class="say" aria-hidden="true"><span>Through the</span><span>movement</span></div>
    <div class="cap"><span class="kicker" style="color:#fff">Indossato</span><p>Si porta in vita e lavora con te: due punti di spinta, core attivo, baricentro stabile.</p></div>
  </div>
</section>

<section class="anat" aria-label="Come funziona PADDYs">
  <div class="pin">
    <div class="head">
      <span class="kicker">Come funziona</span>
      <h2 class="stretch" data-stretch="85">Due punti di spinta</h2>
      <p class="lead">PADDYs usa il sistema corpo per generare due punti di spinta, attiva la core stability e mantiene la posizione del baricentro. Ti guida nell'esecuzione del movimento.</p>
    </div>
    {callout('Manopola elastica', 'Prese a manopola che lasciano libere le mani.', 0.15, 'left:42%;top:16%')}
    {callout('Cinta regolabile', 'Si adatta a ogni corporatura.', 0.95, 'right:4%;top:16%', True)}
    {callout('Ricamo a punto raso', 'Il marchio cucito sul marsupio.', 1.25, 'left:42%;top:76%')}
    {callout('Cuciture artigianali', 'Lavabile in lavatrice, sanificabile.', 2.0, 'right:4%;top:16%', True)}
    {callout('Ideale per lo stretching', 'Utilissimo anche a riposo.', 2.2, 'left:42%;top:76%')}
    <div class="meter"><b>14×10</b><span>centimetri, senza parti metalliche</span></div>
  </div>
</section>

<section class="worlds" aria-label="Wellness, fitness, sport">
  <div class="pin">
    <div class="track">
      <div class="intro">
        <span class="kicker">Per chi è</span>
        <h2 class="stretch">Un attrezzo, tre mondi</h2>
        <p class="lead" style="margin-top:24px">Dalla camminata in città alla gara: aeLASTIC lavora su spinta, simmetria e controllo posturale.</p>
      </div>
      <article class="world"><img src="{{R}}img/walking.webp" alt="Camminata su tapis roulant con aeLASTIC" loading="lazy"><div class="tx"><h3 class="stretch">Wellness</h3><p>Camminare con aeLASTIC ti permette di attivare la spinta del passo, controllando la coordinazione, la simmetria ed il controllo posturale.</p></div></article>
      <article class="world"><img src="{{R}}img/training.webp" alt="Allenamento guidato con aeLASTIC" loading="lazy"><div class="tx"><h3 class="stretch">Fitness</h3><p>Lo scopo di aeLASTIC è aiutarti a svolgere il miglior gesto sportivo, con gli attrezzi o a corpo libero.</p></div></article>
      <article class="world"><img src="{{R}}img/race.webp" alt="Atleta all'arrivo di una gara con PADDYs" loading="lazy"><div class="tx"><h3 class="stretch">Sport</h3><p>Testato e sviluppato per gli sportivi, dalla riabilitazione post-infortunio al miglioramento del gesto tecnico.</p></div></article>
    </div>
  </div>
</section>

<section class="founder" aria-label="Silvia Porzi">
  <div class="wrap grid">
    <div class="ph"><img src="{{R}}img/silvia.webp" alt="Silvia Porzi, chinesiologa e ideatrice di aeLASTIC" loading="lazy" width="933" height="1400"></div>
    <div>
      <span class="kicker">Come nasce aeLASTIC</span>
      <h2 class="stretch" data-stretch="90">Silvia Porzi</h2>
      <p class="lead">Chinesiologa diplomata I.S.E.F., allenatrice FIPAV e rappresentante dell'outdoor con 30 anni di esperienza in montagna. Da anni studio la tecnica e la didattica sportiva per migliorare la performance e prevenire gli infortuni.</p>
      <ul class="creds">
        <li><b>2021</b><span>Master universitario di I livello in Management dello sport e delle attività motorie, Università di Perugia</span></li>
        <li><b>2015</b><span>Master universitario di I livello, Tecnico Nazionale di Nordic Walking, Università di Verona</span></li>
        <li><b>30 anni</b><span>di esperienza in montagna come rappresentante dell'outdoor</span></li>
      </ul>
      <p class="quote">Gran parte dei dolori alla colonna e alle articolazioni nasce da posture errate e allenamenti in sovraccarico articolare.</p>
    </div>
  </div>
</section>

<section class="reformer" aria-label="Reformer Pilates">
  <div class="pin">
    <div class="wrap top">
      <div><span class="kicker">In studio</span><h2 class="stretch" data-stretch="80">Reformer Pilates</h2></div>
      <div><p class="lead">Carrello scorrevole e molle a resistenza variabile: un allenamento sicuro e personalizzato per postura, flessibilità, forza ed equilibrio.</p><p style="margin-top:22px"><a class="btn" href="{{R}}services/" data-label="Servizi">Tutti i servizi</a></p></div>
    </div>
    <div class="wrap" style="display:flex;align-items:flex-end">{REFORMER_SVG}</div>
  </div>
</section>

<section class="uni" aria-label="Collaborazione universitaria">
  <div class="wrap grid">
    <img class="uvl" src="{{R}}img/uvl.webp" alt="Logo University of Victoria, London (UK)" width="512" height="512" loading="lazy">
    <div>
      <span class="kicker">In università</span>
      <h3 style="font-size:clamp(30px,3.6vw,56px);font-stretch:80%;margin-bottom:20px">In collaborazione con la University of Victoria, London (UK)</h3>
      <p class="lead">Il metodo aeLASTIC collabora con la University of Victoria di Londra.</p>
    </div>
  </div>
</section>

<section class="online" aria-label="Valutazioni e trattamenti online">
  <div class="wrap">
    <div><span class="kicker" style="color:#fff">Anche a distanza</span><h2 class="stretch" data-stretch="85">Valutazioni e trattamenti online</h2></div>
    <div><p>Non sei a Perugia? Le valutazioni e i trattamenti si possono fare anche online, in videochiamata. Per informazioni chiama o scrivi su WhatsApp:</p><a class="tel" href="tel:{PHONE_RAW}">{PHONE}</a></div>
  </div>
</section>

<section class="partners" aria-label="Partner">
  <div class="wrap"><span class="kicker" style="margin:0">I nostri partner</span><img src="{{R}}img/partners.webp" alt="Aditech, Amorini, Basket Academy" loading="lazy" width="1150" height="250"><img class="uvl-s" src="{{R}}img/uvl.webp" alt="University of Victoria, London (UK)" width="512" height="512" loading="lazy"></div>
</section>

<section class="cta" aria-label="Contatti">
  <div class="wrap">
    <a href="{{R}}contact/" data-label="Contatti" data-cursor="Scrivimi"><span class="huge stretch" data-pull="100">Parliamone</span></a>
    <div class="row"><p>Vuoi sapere se il tuo problema può essere risolto con aeLASTIC? Scrivimi o chiamami al {PHONE}, anche per una valutazione online.</p><a class="btn light" href="{{R}}contact/" data-label="Contatti">Contattami</a></div>
  </div>
</section>
'''
page('index.html', 'aeLASTIC – Active Energy Training · Through The Movement',
     'aeLASTIC è il metodo di stabilizzazione motoria ideato da Silvia Porzi a Perugia: PADDYs, postura, core stability e gesto sportivo per wellness, fitness e sport.',
     home, 'home', module='home.js')

# ---------------- PADDYs ----------------
paddy = f'''
<section class="pstage" aria-label="PADDYs in 3D">
  <div class="pin">
    <div class="title"><h1 class="stretch">Paddys</h1></div>
    <canvas aria-label="Modello 3D di PADDYs: trascina per ruotarlo" data-cursor="Ruota"></canvas>
    {callout('Manopola elastica', 'Le mani restano libere.', 1.0, 'left:8%;top:30%')}
    {callout('Cinta regolabile', 'Fibbia a sgancio rapido.', 1.25, 'right:7%;top:62%', True)}
    {callout('Ricamo a punto raso', 'Il marchio paddys.', 1.5, 'left:10%;top:60%')}
    {callout('Cuciture artigianali', 'Robusto e lavabile.', 1.75, 'right:8%;top:28%', True)}
    <div class="bottom">
      <p>La cintura ventrale con adattatore meccanico di movimento, concepita secondo il sistema aeLASTIC di stabilizzazione motoria.</p>
      <span class="drag"><i></i>Trascina per ruotare</span>
      <a class="btn red" href="{AMORINI}" target="_blank" rel="noopener">Acquista PADDYs</a>
    </div>
  </div>
</section>

<section class="sec" aria-label="Perché PADDYs" style="background:var(--chalk)">
  <div class="wrap split">
    <div><span class="kicker">Il nome</span><h2 class="stretch" data-stretch="85">Leggera, compatta, versatile</h2></div>
    <div>
      <p class="lead">PADDY, termine cinese per indicare la risaia, è l'attrezzo di aeLASTIC che racchiude versatilità, compattezza e leggerezza.</p>
      <p style="margin-top:18px">Progettata per gli atleti sempre alla ricerca della leggerezza e del miglioramento della performance: funzionale nel training con attrezzi, ideale nelle sessioni a corpo libero, nei percorsi di trekking, trail e walking cittadino. Utilissima anche come strumento di stretching a riposo.</p>
      <p style="margin-top:26px;display:flex;align-items:center;gap:14px"><span class="stars" aria-hidden="true">★★★★★</span><b>4.7/5</b> dai nostri clienti</p>
    </div>
  </div>
</section>

<section class="stack" aria-label="Dove si usa">
  <div class="wrap">
    <div class="split" style="margin-bottom:60px;align-items:end"><div><span class="kicker">Dove si usa</span><h2 class="stretch" data-stretch="85">Ovunque ti muovi</h2></div><p class="lead">Dalla camminata in città alla gara, fino allo stretching a riposo.</p></div>
    <div class="cards">
      <article class="scard"><img src="{{R}}img/hero.webp" alt="PADDYs indossato in vita" loading="lazy"><div class="tx"><h3>In vita</h3><p>La cinta si regola e il marsupio resta al centro: le manopole elastiche lasciano libere le mani.</p></div></article>
      <article class="scard"><img src="{{R}}img/walking.webp" alt="Camminata su tapis roulant con PADDYs" loading="lazy"><div class="tx"><h3>Walking</h3><p>Trekking, trail e walking cittadino per una migliore mobilità di tutto il corpo.</p></div></article>
      <article class="scard"><img src="{{R}}img/training.webp" alt="Esercizio guidato con le manopole elastiche" loading="lazy"><div class="tx"><h3>Training</h3><p>Funzionale nel training con attrezzi, ideale nelle sessioni a corpo libero.</p></div></article>
      <article class="scard"><img src="{{R}}img/race.webp" alt="Atleta in gara con PADDYs" loading="lazy"><div class="tx"><h3>Gara</h3><p>Pensata per gli atleti sempre alla ricerca di leggerezza e performance.</p></div></article>
    </div>
  </div>
</section>

<section class="sec dark" aria-label="Caratteristiche tecniche">
  <div class="wrap">
    <div class="split" style="margin-bottom:70px;align-items:end"><div><span class="kicker">Caratteristiche tecniche</span><h2 class="stretch" data-stretch="85">Fatta per muoversi</h2></div><p class="lead">Nell'essenza degli elastici trovi il comfort delle prese a manopola, che lasciano libere le mani: il vero punto di forza di questa tecnologia.</p></div>
    <div class="facts">
      <div class="fact"><b>14×10</b><p>Centimetri. Senza componenti metalliche, viaggia nel bagaglio a mano.</p></div>
      <div class="fact"><b>2</b><p>Punti di spinta che attivano la core stability e stabilizzano il baricentro.</p></div>
      <div class="fact"><b>100%</b><p>Lavabile in lavatrice e sanificabile dopo ogni utilizzo.</p></div>
      <div class="fact"><b>1</b><p>Custodia che diventa un comodo marsupio.</p></div>
    </div>
  </div>
</section>

<section class="sec" aria-label="Dettagli" style="background:#fff;padding-block:40px">
  <img class="anno" src="{{R}}img/paddys-2.webp" alt="PADDYs con le parti indicate: manopola elastica, cinta regolabile, ricamo a punto raso, cuciture artigianali, ideale per lo stretching" loading="lazy">
  <ul class="anno-list"><li>Manopola elastica</li><li>Cinta regolabile</li><li>Ricamo a punto raso</li><li>Cuciture artigianali</li><li>Ideale per lo stretching</li></ul>
</section>

<section class="sec" aria-label="Dove acquistare" style="background:var(--chalk)">
  <div class="wrap">
    <div class="split" style="margin-bottom:60px;align-items:end"><div><span class="kicker">Dove trovarla</span><h2 class="stretch" data-stretch="85">Prendi la tua</h2></div><p class="lead">Acquistala dai rivenditori ufficiali, oppure leggi le ricerche dietro il metodo.</p></div>
    <div class="shops">
      <a class="shop" href="{AMORINI}" target="_blank" rel="noopener"><small>Per tutti</small><h3>Acquista aeLASTIC</h3><p>PADDYs è disponibile online su Amorini.</p><small>amorini.it</small></a>
      <a class="shop" href="{ADITECH}" target="_blank" rel="noopener"><small>Per i professionisti</small><h3>Sei un professionista?</h3><p>Trovi PADDYs nello shop Aditech.</p><small>aditechsrl.com</small></a>
      <a class="shop" href="{RG}" target="_blank" rel="noopener"><small>Ricerca</small><h3>Research Gate</h3><p>Le pubblicazioni di Silvia Porzi sul metodo aeLASTIC.</p><small>researchgate.net</small></a>
    </div>
  </div>
</section>
'''
page('aelastic/index.html', 'PADDYs – La cintura aeLASTIC in 3D',
     'PADDYs è la cintura ventrale aeLASTIC con adattatore meccanico di movimento: due punti di spinta, core stability, 14x10 cm, lavabile. Guardala in 3D.',
     paddy, 'aelastic', module='product.js', og='img/paddys-pack.webp')

# ---------------- SERVIZI ----------------
progs = [
    ('Valutazione chinesiologica, posturometrica e stabilometrica', 'Il punto di partenza di ogni percorso.'),
    ('Salute della donna', 'Gravidanza, post parto e pavimento pelvico.'),
    ('Programmi posturali in correzione', 'Piede piatto, piede cavo, alluce valgo, ginocchio valgo, iperlordosi lombare, ipercifosi dorsale e iperlordosi cervicale.'),
    ('Rieducazione funzionale post infortunio', 'Per una ripresa in sicurezza dell\'allenamento sportivo.'),
    ('Programmi preparatori e post riabilitativi', 'Alluce valgo, piede piatto, LCA, protesi di ginocchio e protesi d\'anca.'),
    ('Programma specifico per la gonartrosi', 'Un percorso dedicato al ginocchio.'),
]
PIMG = ['lizard-2', 'training', 'session', 'walking', 'reformer-2', 'reformer-3']
prog_html = ''.join(f'<li data-img="{{R}}img/{PIMG[i]}.webp"><h3>{t}</h3><span>{s}</span></li>' for i, (t, s) in enumerate(progs))
services = f'''
<section class="fhero" aria-label="Servizi">
  <div class="bg"><img src="{{R}}img/reformer-6.webp" alt="Allenamento al Reformer Pilates nello studio aeLASTIC" fetchpriority="high"></div>
  <div class="wrap">
    <span class="kicker">Servizi</span>
    <h1 class="stretch">Valuta, allena</h1>
    <div class="row"><p>Valutazioni strumentali e programmi su misura per postura, salute della donna, recupero post infortunio e performance. In studio a Perugia o online.</p><a class="btn red" href="#programmi">I programmi</a></div>
  </div>
</section>

<section class="sec" id="programmi" aria-label="Programmi e valutazioni">
  <div class="wrap"><span class="kicker">Programmi e valutazioni</span><ul class="prog" data-hover>{prog_html}</ul></div>
</section>

<section class="online" aria-label="Valutazioni e trattamenti online">
  <div class="wrap">
    <div><span class="kicker" style="color:#fff">Anche a distanza</span><h2 class="stretch" data-stretch="85">Valutazioni e trattamenti online</h2></div>
    <div><p>Non sei a Perugia? Le valutazioni e i trattamenti si possono fare anche online, in videochiamata. Per informazioni chiama o scrivi su WhatsApp:</p><a class="tel" href="tel:{PHONE_RAW}">{PHONE}</a></div>
  </div>
</section>

<section class="sec dark" aria-label="Pedana Lizard">
  <div class="wrap split">
    <div>
      <img class="brandlogo" src="{{R}}img/logo-lizard.webp" alt="Lizard" loading="lazy">
      <h2 class="stretch" data-stretch="80">Pedana Lizard</h2>
      <p class="lead" style="margin-top:24px">La pedana stabilometrica mostra la strategia e i compensi che metti in atto per stare in equilibrio in piedi, e se ti costano troppa energia.</p>
      <p class="small" style="margin-top:16px">Misura anche la proiezione al suolo dei carichi posturali (posturometria). Evidenzia i problemi e dimostra l'efficacia del trattamento nelle verifiche successive.</p>
      <div class="stats"><div><b>51,2″</b><span>per una sola acquisizione</span></div><div><b>80+</b><span>dati elaborati dal software</span></div></div>
    </div>
    <div class="lizard-stage" data-tilt data-cursor="Muovi"><img src="{{R}}img/pedana-1.webp" alt="Pedana stabilometrica Lizard con l'appoggio dei piedi" loading="lazy"></div>
  </div>
  <div class="wrap photos" style="margin-top:80px">
    <figure class="c"><img src="{{R}}img/lizard-2.webp" alt="Valutazione posturale sulla pedana Lizard" loading="lazy"></figure>
    <figure class="d"><img src="{{R}}img/lizard-1.webp" alt="Test stabilometrico in piedi" loading="lazy"></figure>
    <figure class="e"><img src="{{R}}img/session.webp" alt="Esercizio guidato con aeLASTIC" loading="lazy"></figure>
  </div>
</section>

<section class="hgal" aria-label="Reformer Pilates">
  <div class="pin">
    <div class="wrap head"><div><span class="kicker">In studio</span><h2 class="stretch" data-stretch="80">Reformer Pilates</h2></div>
    <p class="lead" style="max-width:520px">Carrello scorrevole e molle a resistenza variabile: tanti esercizi per postura, flessibilità, forza ed equilibrio. Ideale per potenziare l'allenamento, recuperare da un infortunio o stare meglio.</p></div>
    <div class="track">
      <figure><img src="{{R}}img/reformer-1.webp" alt="Esercizio di gambe al Reformer" loading="lazy"><figcaption>Forza</figcaption></figure>
      <figure class="t"><img src="{{R}}img/reformer-6.webp" alt="Allungamento in piedi sul Reformer" loading="lazy"><figcaption>Equilibrio</figcaption></figure>
      <figure class="b"><img src="{{R}}img/reformer-3.webp" alt="Esercizio in posizione supina sul Reformer" loading="lazy"><figcaption>Postura</figcaption></figure>
      <figure><img src="{{R}}img/reformer-5.webp" alt="Affondo sul carrello del Reformer" loading="lazy"><figcaption>Controllo</figcaption></figure>
      <figure class="t"><img src="{{R}}img/reformer-2.webp" alt="Lavoro sulle gambe al Reformer" loading="lazy"><figcaption>Flessibilità</figcaption></figure>
      <figure class="b"><img src="{{R}}img/reformer-4.webp" alt="Preparazione all'esercizio sul Reformer" loading="lazy"><figcaption>Su misura</figcaption></figure>
    </div>
  </div>
</section>

<section class="sec dark" aria-label="BioHarness">
  <div class="wrap split">
    <img class="round" src="{{R}}img/zephyr.webp" alt="Fascia BioHarness Zephyr indossata da un atleta" loading="lazy" width="1600" height="1067">
    <div>
      <img class="brandlogo" src="{{R}}img/logo-zephyr.webp" alt="Zephyr Technology" loading="lazy">
      <h2 class="stretch" data-stretch="80">BioHarness</h2>
      <p class="lead" style="margin-top:24px">Ideato da Zephyr Technology, monitora in tempo reale molti parametri in modo non invasivo, anche con sistemi indossabili.</p>
      <p class="small" style="margin-top:16px">Misura le performance, il trend degli allenamenti e i progressi ottenuti nel tempo.</p>
    </div>
  </div>
</section>

<section class="cta" aria-label="Contatti">
  <div class="wrap">
    <a href="{{R}}contact/" data-label="Contatti" data-cursor="Scrivimi"><span class="huge stretch" data-pull="100">Parliamone</span></a>
    <div class="row"><p>Vuoi sapere se il tuo problema può essere risolto con aeLASTIC?</p><a class="btn light" href="{{R}}contact/" data-label="Contatti">Contattami</a></div>
  </div>
</section>
'''
page('services/index.html', 'Servizi – Valutazioni, Reformer Pilates e programmi | aeLASTIC',
     'Valutazione chinesiologica, posturometrica e stabilometrica con pedana Lizard, Reformer Pilates, BioHarness Zephyr e programmi su misura a Perugia.',
     services, 'services', og='img/session.webp')

# ---------------- CONTATTI ----------------
contact = f'''
<section class="fhero portrait" aria-label="Contatti">
  <div class="bg"><img src="{{R}}img/silvia.webp" alt="Silvia Porzi" fetchpriority="high" width="933" height="1400"></div>
  <div class="wrap">
    <span class="kicker">Contatti</span>
    <h1 class="stretch">Parliamone</h1>
    <div class="row"><p>Vuoi sapere se il tuo problema può essere risolto con aeLASTIC? Scrivimi, chiamami o passa in studio a Perugia. Valutazioni e trattamenti anche online.</p><a class="btn red" href="#recapiti">Recapiti</a></div>
  </div>
</section>
<section class="sec" id="recapiti" aria-label="Recapiti">
  <div class="wrap">
    <ul class="clist">
      <li><a href="mailto:{EMAIL}"><span class="t">Email</span><b>{EMAIL}</b><span class="s">Scrivimi</span></a></li>
      <li><a href="tel:{PHONE_RAW}"><span class="t">Telefono e WhatsApp</span><b>{PHONE}</b><span class="s">Chiamami</span></a></li>
      <li><a href="{MAPS}" target="_blank" rel="noopener"><span class="t">Studio</span><b>{ADDR}</b><span class="s">Apri la mappa</span></a></li>
      <li><a href="tel:{PHONE_RAW}"><span class="t">Online</span><b>Valutazioni e trattamenti online</b><span class="s">Info al {PHONE}</span></a></li>
      <li><a href="{REVIEW}" target="_blank" rel="noopener"><span class="t">Recensioni</span><b>Lascia una recensione su Google</b><span class="s">Ci aiuta tantissimo</span></a></li>
      <li><div class="row"><span class="t">Social</span>{soc()}<span></span></div></li>
    </ul>
    <div class="cmore">
      <div class="map"><iframe title="Mappa dello studio in Via del Giaggiolo 150, Perugia" src="https://maps.google.com/maps?q=Via%20del%20Giaggiolo%20150%2C%20Perugia&t=m&z=14&output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
      <div class="card redc" style="justify-content:flex-end"><span class="t">Anche a distanza</span><b style="white-space:normal">Valutazioni e trattamenti si fanno anche online.</b><span class="s" style="opacity:.9">Per informazioni chiama il {PHONE}.</span></div>
    </div>
  </div>
</section>
'''
page('contact/index.html', 'Contatti – aeLASTIC Perugia', 'Contatta Silvia Porzi e aeLASTIC: email, telefono e studio in Via del Giaggiolo 150 a Perugia.', contact, 'contact')

nf = '''
<section class="phero" style="min-height:80vh" aria-label="Pagina non trovata">
  <div class="wrap"><span class="kicker">Errore 404</span><h1 class="stretch" data-stretch="100">Elastico rotto</h1>
  <div class="row"><div></div><div><p class="lead">Questa pagina non esiste più.</p><p style="margin-top:24px"><a class="btn red" href="/" data-label="Home">Torna alla home</a></p></div></div></div>
</section>
'''
page('404.html', 'Pagina non trovata – aeLASTIC', 'Pagina non trovata.', nf, '')
