#!/usr/bin/env python3
"""Genera le pagine HTML statiche del sito aeLASTIC in ../aelastic-site/."""
import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')

ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
IG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>'
FB = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M14 8h3V4h-3c-2.8 0-4.5 1.8-4.5 4.6V11H7v4h2.5v9h4v-9h3l.5-4h-3.5V8.8c0-.5.3-.8.5-.8z"/></svg>'
LI = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9.5h4V21H3zM9.5 9.5h3.8v1.6h.1c.5-1 1.8-2 3.7-2 4 0 4.7 2.6 4.7 6V21h-4v-5.2c0-1.2 0-2.9-1.8-2.9s-2 1.4-2 2.8V21h-4z"/></svg>'
YT = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M23 7.2a3 3 0 0 0-2.1-2.1C19 4.6 12 4.6 12 4.6s-7 0-8.9.5A3 3 0 0 0 1 7.2 31 31 0 0 0 .5 12a31 31 0 0 0 .5 4.8 3 3 0 0 0 2.1 2.1c1.9.5 8.9.5 8.9.5s7 0 8.9-.5a3 3 0 0 0 2.1-2.1 31 31 0 0 0 .5-4.8 31 31 0 0 0-.5-4.8zM9.7 15.1V8.9l5.8 3.1z"/></svg>'

SOC = {
  'fb': 'https://www.facebook.com/aelastic.it/',
  'ig': 'https://www.instagram.com/aelasticbysilviaporzi/',
  'li': 'https://www.linkedin.com/in/silvia-porzi-26b814130/',
  'yt': 'https://www.youtube.com/channel/UC-IYCJgsPMrljaD99DRi9sQ',
}
EMAIL = 'parcodelfitness@gmail.com'
PHONE = '+39 338 654 5537'
PHONE_RAW = '+393386545537'
ADDR = 'Via del Giaggiolo, 150 — 06131 Perugia (PG)'
REVIEW = 'https://g.page/r/CfL672tOtoFeEB0/review'
AMORINI = 'https://www.amorini.it/prodotto/aelastic-paddy-s/'
ADITECH = 'http://shop.aditechsrl.com/prodotto/1286/tutti-i-prodotti/aelastic-paddy'
RG = 'https://www.researchgate.net/profile/Silvia-Porzi/research'
SITE = 'https://www.aelastic.it'


def socials():
    return ('<div class="socials">'
            f'<a href="{SOC["ig"]}" target="_blank" rel="noopener" aria-label="Instagram">{IG}</a>'
            f'<a href="{SOC["fb"]}" target="_blank" rel="noopener" aria-label="Facebook">{FB}</a>'
            f'<a href="{SOC["li"]}" target="_blank" rel="noopener" aria-label="LinkedIn">{LI}</a>'
            f'<a href="{SOC["yt"]}" target="_blank" rel="noopener" aria-label="YouTube">{YT}</a>'
            '</div>')


def page(path, title, desc, body, active, header_light=False, og_img='img/hero.webp'):
    depth = path.count('/')
    R = '../' * depth
    canon = SITE + '/' + (path.rsplit('index.html', 1)[0])
    def cur(k):
        return ' aria-current="page"' if k == active else ''
    head_cls = 'site-header light' if header_light else 'site-header'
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
<meta property="og:image" content="{SITE}/{og_img}">
<meta property="og:locale" content="it_IT">
<meta name="theme-color" content="#141113">
<link rel="icon" href="{R}img/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="{R}img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:ital,wdth,wght@0,62..125,400..900;1,62..125,400..900&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{R}assets/css/style.css">
</head>
<body>
<a class="skip" href="#main">Vai al contenuto</a>
<header class="{head_cls}">
  <div class="container bar">
    <a class="logo" href="{R}" aria-label="aeLASTIC home">
      <img class="l-light" src="{R}img/logo-white.png" alt="aeLASTIC" width="520" height="168">
      <img class="l-dark" src="{R}img/logo.png" alt="aeLASTIC" width="520" height="168">
    </a>
    <nav class="nav" aria-label="Principale">
      <a href="{R}"{cur('home')}>Home</a>
      <a href="{R}services/"{cur('services')}>Servizi</a>
      <a href="{R}aelastic/"{cur('aelastic')}>PADDYs</a>
      <a href="{R}contact/"{cur('contact')}>Contatti</a>
      <a class="btn btn-red" href="{R}contact/">Prenota una valutazione</a>
    </nav>
    <button class="burger" aria-label="Menu" aria-expanded="false"><span></span><span></span><span></span></button>
  </div>
</header>
<main id="main">
{body.replace('{R}', R)}
</main>
<footer class="site-footer">
  <div class="container">
    <div class="f-top">
      <div>
        <img src="{R}img/logo-white.png" alt="aeLASTIC" width="520" height="168">
        <p>Active Energy Training. Metodo di stabilizzazione motoria per wellness, fitness e sport, ideato da Silvia Porzi.</p>
      </div>
      <div>
        <h4>Sito</h4>
        <ul><li><a href="{R}">Home</a></li><li><a href="{R}services/">Servizi</a></li><li><a href="{R}aelastic/">aeLASTIC &amp; PADDYs</a></li><li><a href="{R}contact/">Contatti</a></li></ul>
      </div>
      <div>
        <h4>Contatti</h4>
        <ul><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="tel:{PHONE_RAW}">{PHONE}</a></li><li>{ADDR}</li></ul>
      </div>
      <div>
        <h4>Seguici</h4>
        {socials()}
      </div>
    </div>
    <div class="f-big" aria-hidden="true">Through the movement</div>
    <div class="f-bottom"><span>© <span id="yr">2026</span> aeLASTIC. Tutti i diritti riservati.</span><span>Perugia, Italia</span></div>
  </div>
</footer>
<script src="{R}assets/js/main.js" defer></script>
</body>
</html>
'''
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w') as f:
        f.write(html)
    print('scritto', path)


ICON = {
  'size': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="6" width="18" height="12" rx="3"/><path d="M7 10v4M17 10v4"/></svg>',
  'wash': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 7h18l-2 12H5z"/><path d="M7 12c1.5 1 3 1 4.5 0s3-1 4.5 0"/><path d="M8 4h8"/></svg>',
  'hands': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 3v18M5 8l7-5 7 5"/><circle cx="12" cy="13" r="3"/></svg>',
  'plane': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M2 16l20-8-8 14-2-6z"/></svg>',
  'core': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="4"/></svg>',
  'heart': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 21s-8-5-8-11a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 10c0 6-8 11-8 11z"/></svg>',
  'people': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c0-3.6 2.9-6 6.5-6s6.5 2.4 6.5 6"/><circle cx="17" cy="9" r="2.5"/><path d="M17 14c2.7 0 4.5 1.9 4.5 4.5"/></svg>',
  'bag': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="8" width="18" height="10" rx="4"/><path d="M8 8V6a4 4 0 0 1 8 0v2"/></svg>',
}

def feat(icon, t, p, d=''):
    return f'<div class="feature reveal {d}"><div class="ico">{ICON[icon]}</div><h3>{t}</h3><p>{p}</p></div>'

# ---------------- HOME ----------------
home = f'''
<section class="hero">
  <div class="hero-media"><img src="{{R}}img/hero.webp" alt="Cintura PADDYs aeLASTIC indossata durante l'allenamento" fetchpriority="high"></div>
  <div class="scroll-cue">Scorri</div>
  <div class="container hero-inner">
    <h1 class="h-display"><span class="line"><span>Active</span></span><span class="line"><span>Energy</span></span><span class="line"><span class="red">Training</span></span></h1>
    <div class="hero-foot">
      <div>
        <p class="tag">through the movement.</p>
        <p>Il metodo di stabilizzazione motoria che migliora postura, coordinazione e gesto sportivo.</p>
      </div>
      <div class="hero-ctas on-dark">
        <a class="btn btn-red" href="{{R}}aelastic/">Scopri PADDYs {ARROW}</a>
        <a class="btn btn-ghost" href="{{R}}contact/">Contattami</a>
      </div>
    </div>
  </div>
</section>

<div class="marquee" aria-hidden="true"><div class="marquee-track">
  <span>Wellness</span><span>Fitness</span><span>Sport</span><span>Core stability</span><span>Postura</span><span>Prevenzione</span>
  <span>Wellness</span><span>Fitness</span><span>Sport</span><span>Core stability</span><span>Postura</span><span>Prevenzione</span>
</div></div>

<section class="sec">
  <div class="container">
    <div class="sec-head">
      <div class="reveal"><span class="eyebrow">Il metodo</span><h2>Un attrezzo.<br>Tre mondi.</h2></div>
      <p class="lead reveal d1">aeLASTIC usa il corpo come sistema per generare spinta, attivare la core stability e guidarti nel movimento corretto. Dalla camminata quotidiana alla performance.</p>
    </div>
    <div class="pillars">
      <article class="pillar reveal"><img src="{{R}}img/walking.webp" alt="Camminata con aeLASTIC su tapis roulant" loading="lazy"><span class="num">01</span><div class="body"><h3>Wellness</h3><p>Camminare con aeLASTIC ti permette di attivare la spinta del passo, controllando la coordinazione, la simmetria ed il controllo posturale.</p></div></article>
      <article class="pillar reveal d1"><img src="{{R}}img/training.webp" alt="Allenamento guidato con aeLASTIC" loading="lazy"><span class="num">02</span><div class="body"><h3>Fitness</h3><p>Lo scopo di aeLASTIC è aiutare il soggetto a svolgere il miglior gesto sportivo.</p></div></article>
      <article class="pillar reveal d2"><img src="{{R}}img/race.webp" alt="Atleta all'arrivo di una gara con la cintura PADDYs" loading="lazy"><span class="num">03</span><div class="body"><h3>Sport</h3><p>Testato e sviluppato per gli sportivi, dalla riabilitazione post-infortunio al miglioramento del gesto tecnico sportivo.</p></div></article>
    </div>
  </div>
</section>

<section class="sec dark">
  <div class="container founder">
    <div class="founder-photo reveal">
      <img src="{{R}}img/silvia.webp" alt="Silvia Porzi, chinesiologa e ideatrice di aeLASTIC" loading="lazy">
      <div class="badge"><div><b>30</b><small>anni di<br>esperienza</small></div></div>
    </div>
    <div class="text">
      <span class="eyebrow reveal">Come nasce aeLASTIC</span>
      <h2 class="reveal d1">Silvia<br>Porzi</h2>
      <p class="lead reveal d1">Sono una chinesiologa diplomata I.S.E.F., allenatrice FIPAV e rappresentante dell'outdoor con 30 anni di esperienza in montagna.</p>
      <p class="muted reveal d2" style="margin-top:16px">Da anni mi impegno nello studio applicativo della tecnica e didattica sportiva per il miglioramento della performance e la prevenzione degli infortuni.</p>
      <ul class="creds reveal d2">
        <li><b>2021</b><span>Master Universitario di I livello in Management dello sport e delle attività motorie, Università di Perugia</span></li>
        <li><b>2015</b><span>Master Universitario di I livello, Tecnico Nazionale di Nordic Walking, Università di Verona</span></li>
        <li><b>ISEF</b><span>Diploma I.S.E.F. e allenatrice FIPAV</span></li>
      </ul>
      <div class="quote reveal d3" style="background:var(--ink-2)">Gran parte dei dolori che si manifestano a carico della colonna vertebrale e delle articolazioni sono dovuti a posture errate ed allenamenti in sovraccarico articolare.</div>
    </div>
  </div>
</section>

<section class="sec">
  <div class="container uni">
    <div class="big reveal">ADO</div>
    <div class="reveal d1">
      <span class="eyebrow">In università</span>
      <h3 style="font-size:clamp(28px,3.4vw,46px);margin:18px 0 16px">Straight Stability System nel metodo aeLASTIC</h3>
      <p class="lead">È un corso ADO presso l'Università degli Studi di Perugia, Dipartimento di Medicina, al corso di Laurea Magistrale in Scienze e tecniche dello sport e dell'attività fisica adattata e preventiva.</p>
    </div>
  </div>
</section>

<section class="partners">
  <div class="container">
    <span class="eyebrow">I nostri partner</span>
    <img src="{{R}}img/partners.webp" alt="Partner: Aditech, Amorini, Basket Academy, Università degli Studi di Perugia" loading="lazy">
  </div>
</section>

<section class="sec" style="padding-top:0">
  <div class="container">
    <div class="cta reveal">
      <div><span class="eyebrow" style="color:#fff">Contattami</span><h2 style="margin-top:20px">Il tuo problema si può risolvere?</h2></div>
      <div><p>Scrivimi o chiamami: valutiamo insieme se aeLASTIC è la soluzione giusta per te.</p><a class="btn btn-white" href="{{R}}contact/">Scopri come {ARROW}</a></div>
    </div>
  </div>
</section>
'''
page('index.html', 'aeLASTIC – Active Energy Training · Through The Movement',
     'aeLASTIC è il metodo di stabilizzazione motoria ideato da Silvia Porzi a Perugia: postura, core stability e gesto sportivo per wellness, fitness e sport.',
     home, 'home')

# ---------------- SERVIZI ----------------
gallery = ''.join(f'<figure class="reveal"><img src="{{R}}img/reformer-{i}.webp" alt="Allenamento al Reformer Pilates" loading="lazy"></figure>' for i in [1,2,3,5,6])
services = f'''
<section class="page-hero">
  <div class="container">
    <span class="eyebrow">Servizi</span>
    <div class="row">
      <h1 class="h-display" style="margin-top:20px">Valuta.<br><span class="red">Allena.</span></h1>
      <p class="lead">Valutazioni strumentali e programmi su misura per postura, salute della donna, recupero post infortunio e performance.</p>
    </div>
  </div>
</section>

<section class="sec" style="padding-top:20px">
  <div class="container">
    <div class="split" style="align-items:start">
      <div class="reveal">
        <span class="eyebrow">Programmi e valutazioni</span>
        <h2>Su misura,<br>per te.</h2>
        <img class="round" src="{{R}}img/session.webp" alt="Sessione di valutazione e allenamento con aeLASTIC" loading="lazy" style="margin-top:30px;aspect-ratio:4/3">
      </div>
      <ol class="prog reveal d1">
        <li>Valutazione chinesiologica, posturometrica e stabilometrica</li>
        <li>Programmi per la salute della donna: gravidanza, post parto e pavimento pelvico</li>
        <li>Programmi posturali in correzione per piede piatto, piede cavo, alluce valgo, ginocchio valgo, iperlordosi lombare, ipercifosi dorsale e iperlordosi cervicale</li>
        <li>Rieducazione funzionale post infortunio per una ripresa in sicurezza dell'allenamento sportivo</li>
        <li>Programmi preparatori e post riabilitativi per alluce valgo, piede piatto, LCA, protesi di ginocchio e protesi d'anca</li>
        <li>Programma specifico per la gonartrosi</li>
      </ol>
    </div>
  </div>
</section>

<section class="sec dark">
  <div class="container split">
    <div class="reveal">
      <img class="brand-logo" src="{{R}}img/logo-lizard.webp" alt="Lizard" loading="lazy">
      <span class="eyebrow" style="display:flex">Pedana stabilometrica</span>
      <h2 style="margin-top:20px">Pedana Lizard</h2>
      <p class="lead">Uno strumento importantissimo per valutare la postura: mostra la strategia e i compensi che metti in atto per mantenere l'equilibrio in stazione eretta, e se questo è funzionale o comporta un eccessivo dispendio energetico.</p>
      <p class="muted">Misura anche la proiezione al suolo dei carichi posturali, cioè la posturometria. Evidenzia i problemi e dimostra l'efficacia del trattamento nelle verifiche successive.</p>
      <div class="stat-row">
        <div class="stat"><b>51,2″</b><span>Una sola acquisizione</span></div>
        <div class="stat"><b>80+</b><span>Dati elaborati</span></div>
      </div>
    </div>
    <div class="media-stack reveal d1">
      <img class="tall" src="{{R}}img/lizard-2.webp" alt="Valutazione posturale su pedana Lizard" loading="lazy">
      <img src="{{R}}img/pedana-1.webp" alt="Pedana stabilometrica Lizard" loading="lazy" style="background:#fff;object-fit:contain;padding:12px">
      <img src="{{R}}img/lizard-1.webp" alt="Test stabilometrico in piedi sulla pedana" loading="lazy">
    </div>
  </div>
</section>

<section class="sec">
  <div class="container">
    <div class="sec-head">
      <div class="reveal"><span class="eyebrow">Studio</span><h2>Reformer<br>Pilates</h2></div>
      <div class="reveal d1">
        <p class="lead">Allenati in modo sicuro, efficace e personalizzato. Il carrello scorrevole e le molle a resistenza variabile permettono una vasta gamma di esercizi che migliorano postura, flessibilità, forza ed equilibrio.</p>
        <p class="muted" style="margin-top:14px">Ideale per potenziare l'allenamento, recuperare dopo un infortunio o semplicemente stare meglio. Il Reformer si adatta a tutte le esigenze e dà risultati concreti in tempi brevi.</p>
      </div>
    </div>
    <div class="gallery">{gallery}</div>
  </div>
</section>

<section class="sec dark">
  <div class="container split rev">
    <div class="reveal">
      <img class="brand-logo" src="{{R}}img/logo-zephyr.webp" alt="Zephyr Technology" loading="lazy">
      <span class="eyebrow" style="display:flex">Monitoraggio</span>
      <h2 style="margin-top:20px">BioHarness</h2>
      <p class="lead">Ideato da Zephyr Technology, monitora in tempo reale molti parametri in modo non invasivo, anche con sistemi indossabili.</p>
      <p class="muted">Misura le performance, il trend degli allenamenti e i progressi ottenuti, con una lettura estesa nel tempo.</p>
    </div>
    <img class="round reveal d1" src="{{R}}img/zephyr.webp" alt="Fascia BioHarness Zephyr indossata da un atleta" loading="lazy" style="aspect-ratio:4/3">
  </div>
</section>

<section class="sec">
  <div class="container">
    <div class="cta reveal">
      <div><span class="eyebrow" style="color:#fff">Contattami</span><h2 style="margin-top:20px">Vuoi sapere da dove partire?</h2></div>
      <div><p>Vuoi sapere se il tuo problema può essere risolto con aeLASTIC? Parliamone.</p><a class="btn btn-white" href="{{R}}contact/">Clicca qui {ARROW}</a></div>
    </div>
  </div>
</section>
'''
page('services/index.html', 'Servizi – Valutazioni, Reformer Pilates e programmi | aeLASTIC',
     'Valutazione chinesiologica, posturometrica e stabilometrica con pedana Lizard, Reformer Pilates, BioHarness Zephyr e programmi su misura a Perugia.',
     services, 'services', header_light=True, og_img='img/session.webp')

# ---------------- AELASTIC / PADDYs ----------------
paddy = f'''
<section class="product-hero">
  <div class="container">
    <p style="text-align:center"><span class="eyebrow">Il prodotto aeLASTIC</span></p>
    <h1 class="h-display" style="margin-top:22px">Paddy<em>s</em></h1>
    <p class="lead">La cintura ventrale con adattatore meccanico di movimento, concepita secondo il sistema aeLASTIC di stabilizzazione motoria.</p>
    <div class="ctas on-dark">
      <a class="btn btn-red" href="{AMORINI}" target="_blank" rel="noopener">Acquista aeLASTIC {ARROW}</a>
      <a class="btn btn-ghost" href="#caratteristiche">Caratteristiche</a>
    </div>
  </div>
  <img class="shot" src="{{R}}img/paddys-2.webp" alt="Cintura PADDYs con elastici e custodia" fetchpriority="high">
</section>

<section class="sec">
  <div class="container split">
    <div class="reveal">
      <span class="eyebrow">Perché PADDYs</span>
      <h2>Leggera.<br>Compatta.<br><span class="red">Versatile.</span></h2>
    </div>
    <div class="reveal d1">
      <p class="lead">PADDY, termine cinese per indicare la risaia, è l'attrezzo di aeLASTIC che racchiude versatilità, compattezza e leggerezza.</p>
      <p class="muted" style="margin-top:16px">Progettata per gli atleti sempre alla ricerca della leggerezza e del miglioramento della performance: funzionale nel training con attrezzi, ideale nelle sessioni a corpo libero. PADDYs usa il sistema corpo per generare due punti di spinta, attiva la core stability, mantiene la posizione del baricentro e guida il movimento.</p>
      <p class="muted" style="margin-top:16px">Ideale nei percorsi di trekking, trail e walking cittadino per una migliore mobilità di tutto il corpo, e utilissima come strumento di stretching a riposo.</p>
      <div class="rating"><span class="stars">★★★★★</span><span><b>4.7/5</b> dai nostri clienti</span></div>
    </div>
  </div>
</section>

<section class="sec dark" id="caratteristiche">
  <div class="container">
    <div class="sec-head">
      <div class="reveal"><span class="eyebrow">Caratteristiche tecniche</span><h2>Fatta per<br>muoversi.</h2></div>
      <p class="lead reveal d1">Nell'essenza degli elastici trovi il comfort delle prese a manopola, che lasciano libere le mani: il vero punto di forza di questa tecnologia.</p>
    </div>
    <div class="features">
      {feat('hands','Mani libere','Prese a manopola che lasciano le mani libere durante il movimento.')}
      {feat('wash','Lavabile','Si lava facilmente in lavatrice ed è sanificabile dopo ogni utilizzo.','d1')}
      {feat('bag','Custodia marsupio','La custodia diventa un comodo marsupio da portare con te.','d2')}
      {feat('plane','14 × 10 cm','Dimensioni ridotte e nessuna parte metallica: passa nel bagaglio a mano.','d3')}
      {feat('core','Core stability','Due punti di spinta che attivano il core e stabilizzano il baricentro.')}
      {feat('heart','Salute','Numerosi vantaggi per postura, articolazioni e prevenzione.','d1')}
      {feat('people','Per tutti','Accessibile e disponibile per tutte le categorie di soggetti.','d2')}
      {feat('size','Ovunque','Trekking, trail, walking cittadino, palestra e stretching a riposo.','d3')}
    </div>
  </div>
</section>

<section style="background:#000"><img src="{{R}}img/paddys-1.webp" alt="Cintura aeLASTIC con dettagli tecnici" loading="lazy" style="width:100%;max-width:1400px;margin:0 auto"></section>

<section class="sec">
  <div class="container">
    <div class="sec-head">
      <div class="reveal"><span class="eyebrow">Dove trovarla</span><h2>Prendi la<br>tua PADDYs</h2></div>
      <p class="lead reveal d1">Acquista online dai nostri rivenditori ufficiali, oppure approfondisci la ricerca scientifica dietro il metodo.</p>
    </div>
    <div class="buy-grid">
      <a class="buy reveal" href="{AMORINI}" target="_blank" rel="noopener"><small>Privati</small><h3>Acquista aeLASTIC</h3><p>Disponibile online su Amorini.</p><span class="go">Vai allo shop {ARROW}</span></a>
      <a class="buy reveal d1" href="{ADITECH}" target="_blank" rel="noopener"><small>Professionisti</small><h3>Sei un professionista?</h3><p>Trovi PADDYs nello shop Aditech dedicato ai professionisti.</p><span class="go">Vai allo shop {ARROW}</span></a>
      <a class="buy reveal d2" href="{RG}" target="_blank" rel="noopener"><small>Ricerca</small><h3>Research Gate</h3><p>Le pubblicazioni di Silvia Porzi sul metodo aeLASTIC.</p><span class="go">Leggi {ARROW}</span></a>
    </div>
  </div>
</section>

<section class="sec" style="padding-top:0">
  <div class="container">
    <div class="pillars">
      <article class="pillar reveal"><img src="{{R}}img/walking.webp" alt="Camminata con aeLASTIC" loading="lazy"><span class="num">01</span><div class="body"><h3>Wellness</h3><p>Attiva la spinta del passo controllando coordinazione, simmetria e controllo posturale.</p></div></article>
      <article class="pillar reveal d1"><img src="{{R}}img/paddys-pack.webp" alt="Kit PADDYs con attrezzi da allenamento" loading="lazy"><span class="num">02</span><div class="body"><h3>Fitness</h3><p>Ti aiuta a svolgere il miglior gesto sportivo.</p></div></article>
      <article class="pillar reveal d2"><img src="{{R}}img/race.webp" alt="Atleta in gara con PADDYs" loading="lazy"><span class="num">03</span><div class="body"><h3>Sport</h3><p>Dalla riabilitazione post-infortunio al miglioramento del gesto tecnico.</p></div></article>
    </div>
  </div>
</section>
'''
page('aelastic/index.html', 'PADDYs – La cintura aeLASTIC per postura e core stability',
     'PADDYs è la cintura ventrale aeLASTIC con adattatore meccanico di movimento: leggera, lavabile, 14x10 cm. Per wellness, fitness, trekking e sport.',
     paddy, 'aelastic', og_img='img/paddys-2.webp')

# ---------------- CONTACT ----------------
contact = f'''
<section class="page-hero">
  <div class="container">
    <span class="eyebrow">Contatti</span>
    <div class="row">
      <h1 class="h-display" style="margin-top:20px">Parlia<br><span class="red">moci.</span></h1>
      <p class="lead">Vuoi sapere se il tuo problema può essere risolto con aeLASTIC? Scrivimi, chiamami o passa in studio a Perugia.</p>
    </div>
  </div>
</section>

<section class="sec" style="padding-top:10px">
  <div class="container split" style="align-items:stretch">
    <div class="contact-grid">
      <a class="c-card reveal" href="mailto:{EMAIL}"><small>Email</small><b>{EMAIL}</b><span>Rispondo il prima possibile</span></a>
      <a class="c-card reveal d1" href="tel:{PHONE_RAW}"><small>Telefono</small><b>{PHONE}</b><span>Chiama o scrivi su WhatsApp</span></a>
      <a class="c-card wide reveal d1" href="https://maps.google.com/?q=Via%20del%20Giaggiolo%20150%2C%20Perugia" target="_blank" rel="noopener"><small>Vieni a trovarci</small><b>Via del Giaggiolo, 150<br>06131 Perugia (PG)</b><span>Apri in Google Maps →</span></a>
      <div class="c-card reveal d2"><small>Segui i nostri social</small><div style="margin-top:10px">{socials()}</div></div>
      <a class="c-card reveal d3" href="{REVIEW}" target="_blank" rel="noopener" style="background:var(--red);color:#fff"><small style="color:#fff">Recensioni</small><b>Lascia una recensione ★</b><span style="color:rgba(255,255,255,.85)">Su Google, ci aiuta tantissimo</span></a>
    </div>
    <div class="map reveal d1"><iframe title="Mappa: Via del Giaggiolo 150, Perugia" src="https://maps.google.com/maps?q=Via%20del%20Giaggiolo%20150%2C%20Perugia&t=m&z=14&output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
  </div>
</section>
'''
page('contact/index.html', 'Contatti – aeLASTIC Perugia',
     'Contatta Silvia Porzi e aeLASTIC: email, telefono e studio in Via del Giaggiolo 150 a Perugia.',
     contact, 'contact', header_light=True)

# 404
nf = '''
<section class="page-hero" style="min-height:80vh;display:flex;align-items:center">
  <div class="container">
    <span class="eyebrow">Errore 404</span>
    <h1 class="h-display" style="margin-top:20px">Fuori<br><span class="red">traccia.</span></h1>
    <p class="lead">La pagina che cerchi non esiste più. Riprendi il passo dalla home.</p>
    <p style="margin-top:30px"><a class="btn btn-red" href="/">Torna alla home</a></p>
  </div>
</section>
'''
page('404.html', 'Pagina non trovata – aeLASTIC', 'Pagina non trovata.', nf, '', header_light=True)
