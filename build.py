"""Builds index.html and work.html from one list of photos.

Run:  python3 build.py

To add a photo: compress it into images/ (webp, ~1400px long side), add a line
to PHOTOS below, then run the script again.
  span: "" (square tile), "h2" (tall tile), "w2" (wide tile)
  cats: any of tile bath pool (space separated), used by the Work page filters
"""
import html

SITE = "https://bryan1bermudez.github.io/Millennium-Flooring-Remodeling/"
PHONE = "786-873-8233"
TEL = "tel:+17868738233"
EMAIL = "Jacintobermudez@yahoo.es"

# file, span, cats, short caption, alt text, width, height, on_home
PHOTOS = [
    ("marble-shower-glass-enclosure", "h2", "bath", "Marble walk-in shower",
     "Walk-in shower with large marble-look porcelain slabs, frameless glass and a tall recessed niche", 630, 1400, True),
    ("linear-drain-shower-floor", "w2", "bath tile", "Stone shower floor, linear drain",
     "Gray stone shower floor with a linear drain set flush into large polished porcelain floor tile", 1400, 631, True),
    ("geometric-tile-powder-room", "", "bath", "Geometric glass tile, gold inlay",
     "Powder room covered floor to ceiling in geometric diamond tile with gold lines, floating vanity and brass fixtures", 1050, 1400, True),
    ("wood-look-shower-vaulted", "h2", "bath", "Wood-look shower, vaulted ceiling",
     "Shower with textured wood-look wall tile up a vaulted gable wall, recessed niche and large-format floor", 1050, 1400, True),
    ("master-bath-gray-stone-shower", "h2", "bath tile", "Master bath, gray stone shower",
     "Master bathroom with a gray stone shower wall, sliding glass door, freestanding tub and large-format polished floor tile", 1050, 1400, True),
    ("marble-bath-freestanding-tub", "h2", "bath tile", "Slab walls & freestanding tub",
     "Bathroom with marble-look porcelain slab walls, freestanding tub and large white floor tile", 630, 1400, True),
    ("striped-tile-shower-long-niche", "", "bath", "Ribbed tile, wall-to-wall niche",
     "Shower in ribbed white wall tile with a long wall-to-wall recessed niche and large-format floor", 1050, 1400, True),
    ("curbless-shower-toilet-wall", "w2", "bath", "Curbless shower",
     "Curbless shower with a gray stone wall and floor, linear drain and white marble-look wall tile", 1400, 630, True),
    ("marble-shower-tall-niche", "h2 phone-wide", "bath", "Full-height niche",
     "Marble-look shower wall with a tall recessed niche, brushed gold rain head and hand shower", 630, 1400, True),
    ("marble-bath-double-vanity", "h2", "bath tile", "Double vanity, large-format floor",
     "Double vanity set against a marble-look slab wall, with large-format white floor tile", 630, 1400, False),
]

# Work page order: chosen so the tall, wide and square tiles lock together
# on a 6-column wall with no holes. Photos not listed go at the end.
WORK_ORDER = ["marble-shower-glass-enclosure", "linear-drain-shower-floor",
              "striped-tile-shower-long-niche", "master-bath-gray-stone-shower",
              "wood-look-shower-vaulted", "marble-bath-freestanding-tub",
              "marble-bath-double-vanity", "marble-shower-tall-niche",
              "geometric-tile-powder-room", "curbless-shower-toilet-wall"]

LABEL = {"tile": "Floor tile", "bath": "Bathroom", "pool": "Pool"}


def esc(s):
    return html.escape(s, quote=True)


def shot(p):
    f, span, cats, cap, alt, w, h, _ = p
    cat = LABEL[cats.split()[0]]
    cls = ("t shot " + span).strip()
    return f'''      <figure class="{cls}" data-cat="{cats}">
        <a href="images/{f}.webp" class="shot-link"><img src="images/{f}.webp" alt="{esc(alt)}" width="{w}" height="{h}" loading="lazy" decoding="async"></a>
        <figcaption><span class="shot-cat">{cat}</span><span class="cap">{esc(cap)}</span></figcaption>
      </figure>
'''


MARK = '''<svg class="brand-mark" viewBox="0 0 28 28" aria-hidden="true"><rect x="0" y="0" width="13" height="13" fill="#b5452a"/><rect x="15" y="0" width="13" height="13" fill="#16324f"/><rect x="0" y="15" width="13" height="13" fill="#e2d3bb"/><rect x="15" y="15" width="13" height="13" fill="#5fd0e0"/></svg>'''


def head(title, desc, path, ld=True):
    url = SITE + path
    jsonld = f'''
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "HomeAndConstructionBusiness",
    "name": "Millennium Flooring Remodeling",
    "url": "{SITE}",
    "image": "{SITE}images/share.jpg",
    "telephone": "+1-786-873-8233",
    "email": "{EMAIL}",
    "foundingDate": "2007",
    "founder": {{ "@type": "Person", "name": "Jacinto Bermudez" }},
    "areaServed": "South Florida",
    "knowsLanguage": ["en", "es"],
    "description": "Floor tile installation, bathroom remodeling and custom pools built from scratch. 20+ years experience. Free estimates.",
    "makesOffer": [
      {{ "@type": "Offer", "itemOffered": {{ "@type": "Service", "name": "Floor tile installation" }} }},
      {{ "@type": "Offer", "itemOffered": {{ "@type": "Service", "name": "Bathroom remodeling" }} }},
      {{ "@type": "Offer", "itemOffered": {{ "@type": "Service", "name": "Custom pool and spa construction" }} }}
    ]
  }}
  </script>
''' if ld else ""
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{esc(desc)}">
  <link rel="canonical" href="{url}">
  <meta name="theme-color" content="#b5452a">
  <link rel="icon" href="images/favicon.svg" type="image/svg+xml">

  <!-- How the link looks when shared (WhatsApp, Facebook, texts) -->
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Millennium Flooring Remodeling">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{esc(desc)}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{SITE}images/share.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
{jsonld}
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Rozha+One&family=Work+Sans:wght@400;600&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="css/styles.css">
</head>
<body>
  <a class="skip-link" href="#main">Skip to content</a>
'''


def topbar(active, home):
    h = "" if home else "index.html"
    cur = ' aria-current="page"'
    return f'''  <header class="topbar">
    <a class="brand" href="index.html" aria-label="Millennium Flooring Remodeling, home">{MARK}<span class="brand-name">Millennium Flooring Remodeling</span></a>
    <nav class="topnav" aria-label="Main">
      <a class="keep" href="work.html"{cur if active == "work" else ""}>Our work</a>
      <a href="{h}#services">Services</a>
      <a href="{h}#about">About</a>
      <a href="{h}#contact">Free estimate</a>
      <a class="call" href="{TEL}">Call<span class="num"> {PHONE}</span></a>
    </nav>
  </header>
'''


FOOT = f'''  <footer class="site-footer">
    <p><strong>Millennium Flooring Remodeling</strong> · Floor tile · Bathrooms · Pools · South Florida · <a href="{TEL}">{PHONE}</a></p>
    <p>&copy; <span data-year></span> Millennium Flooring Remodeling · OSHA 30 certified · Se habla español</p>
  </footer>

  <script src="js/main.js"></script>
</body>
</html>
'''

home_photos = [p for p in PHOTOS if p[7]]


def home():
    ph = [shot(p) for p in home_photos]
    out = head("Millennium Flooring Remodeling | Floor Tile, Bathrooms & Pools in South Florida",
               "Millennium Flooring Remodeling: floor tile, bathroom remodels and custom pools built from scratch by Jacinto Bermudez. 20+ years experience. Free estimates. Se habla español.",
               "")
    out += topbar("home", True)
    out += f'''
  <main id="main">
    <!-- ============ THE WALL: photos + business card ============ -->
    <section class="wall" aria-label="Our work and contact">
{ph[0]}{ph[1]}{ph[2]}{ph[3]}
      <div class="t terra pad card card-pos">
        <h1>Millennium<br>Flooring<br>Remodeling</h1>
        <p>Every tile on this wall was set by Jacinto Bermudez. Floors, bathrooms and pools built from scratch, since 2003.</p>
        <div>
          <a class="tel" href="{TEL}">{PHONE}</a>
          <small>Call or text · Free estimates · Se habla español</small>
          <div class="actions"><a class="btn btn-light" href="#contact">Get a free estimate</a><a class="btn" href="work.html">See all our work</a></div>
        </div>
      </div>
{ph[4]}      <div class="t solid navy fact"><b>20+</b><span>years setting tile</span></div>
{ph[5]}{ph[6]}      <div class="t solid pool"><span class="label">Pools built from scratch</span></div>
{ph[7]}{ph[8]}      <div class="t solid sand" lang="es">Hecho a mano</div>
      <a class="t solid white go" href="work.html">All our work &rarr;<span>{len(PHOTOS)} projects and counting</span></a>
    </section>

    <!-- ============ SERVICES ============ -->
    <section class="wall" id="services" aria-labelledby="svc-h">
      <div class="t white pad head w2">
        <p class="kicker">What we do</p>
        <h2 id="svc-h">Three trades, one pair of hands.</h2>
        <p>Jacinto does the work himself, from demolition to the last grout line.</p>
      </div>
      <article class="t sand pad svc w2 h2">
        <p class="kicker">01</p>
        <h3>Floor tile</h3>
        <p>Porcelain, ceramic, natural stone and large-format tile, laid flat and level over a properly prepared floor.</p>
        <ul><li>Kitchens, living areas &amp; entryways</li><li>Subfloor prep &amp; leveling</li><li>Old floor removal</li><li>Patterns, borders &amp; inlays</li></ul>
      </article>
      <article class="t navy pad svc w2 h2">
        <p class="kicker">02</p>
        <h3>Bathrooms</h3>
        <p>From a new shower to a full gut-and-rebuild, waterproofed before the first tile goes on.</p>
        <ul><li>Walk-in &amp; curbless showers</li><li>Linear drains &amp; slab walls</li><li>Niches, benches &amp; vanities</li><li>Tub-to-shower conversions</li></ul>
      </article>
      <div class="t solid terra fact w2"><b>Free</b><span>estimates, on site</span></div>
      <article class="t pool pad svc w6">
        <div class="inner">
          <span class="tag">Built from scratch</span>
          <h3>Pools &amp; spas</h3>
          <p>From the dig and the steel to the last mosaic tile, coping stone and deck.</p>
          <ul><li>New pools &amp; spas, start to finish</li><li>Forms, rebar &amp; concrete shell</li><li>Glass mosaic, waterline tile &amp; water walls</li><li>Coping, decks &amp; tile renovation</li></ul>
        </div>
      </article>
    </section>

    <!-- ============ ABOUT ============ -->
    <section class="wall" id="about" aria-labelledby="about-h">
      <div class="t white pad head w4 h2">
        <p class="kicker">About</p>
        <h2 id="about-h">Meet Jacinto Bermudez.</h2>
        <p style="max-width:62ch">Jacinto has set tile professionally since 2003 and founded Millennium Flooring Remodeling in 2007. Before construction he earned a degree in Mechanical Engineering, and it shows: careful plan reading, exact measurements and high standards on every job. He has supervised crews on residential and commercial projects and worked as a trusted subcontractor for local remodeling companies. Today he's on every job himself.</p>
      </div>
      <div class="t solid navy fact"><b>2007</b><span>founded</span></div>
      <div class="t solid sand fact"><b>OSHA 30</b><span>certified</span></div>
      <div class="t solid pool"><span class="label">Engineer by training</span></div>
      <div class="t solid terra fact" lang="es"><b>Español</b><span>&amp; English</span></div>
    </section>

    <!-- ============ HOW IT WORKS ============ -->
    <section class="wall" id="process" aria-labelledby="proc-h">
      <div class="t white pad head w2">
        <p class="kicker">How it works</p>
        <h2 id="proc-h">First call to final walkthrough.</h2>
      </div>
      <div class="t sand pad step"><span class="n">1</span><h3>Call or text</h3><p>Tell us about the project. We'll set a time to come see it.</p></div>
      <div class="t sand pad step"><span class="n">2</span><h3>Free estimate</h3><p>We measure, talk materials and give you a written quote.</p></div>
      <div class="t sand pad step"><span class="n">3</span><h3>The build</h3><p>We show up when we say and keep the site clean.</p></div>
      <div class="t sand pad step"><span class="n">4</span><h3>Walkthrough</h3><p>It's not done until every line and corner is right.</p></div>
    </section>

    <!-- ============ CONTACT ============ -->
    <section class="wall" id="contact" aria-labelledby="contact-h">
      <div class="t terra pad contact-info w2">
        <p class="kicker">Free estimate</p>
        <h2 id="contact-h">Tell us about the room.</h2>
        <dl>
          <div><dt>Phone (call or text)</dt><dd><a href="{TEL}">{PHONE}</a></dd></div>
          <div><dt>Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd></div>
          <div><dt>Service area</dt><dd>South Florida</dd></div>
          <div><dt>Languages</dt><dd>English · Español</dd></div>
        </dl>
      </div>
      <!-- TODO: connect to a form service (e.g. Formspree) by setting action="" -->
      <form class="t white pad contact-form w4" action="" method="post" novalidate>
        <div class="row">
          <div class="field"><label for="f-name">Name</label><input id="f-name" name="name" autocomplete="name" required></div>
          <div class="field"><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel" required></div>
        </div>
        <div class="row">
          <div class="field"><label for="f-email">Email (optional)</label><input id="f-email" name="email" type="email" autocomplete="email"></div>
          <div class="field"><label for="f-service">What do you need?</label>
            <select id="f-service" name="service"><option>Floor tile</option><option>Bathroom remodel</option><option>Pool or spa</option><option>Something else</option></select></div>
        </div>
        <div class="field"><label for="f-msg">Project details</label><textarea id="f-msg" name="message" rows="4" placeholder="Room size, timeline, anything we should know"></textarea></div>
        <button class="btn btn-block" type="submit">Request my free estimate</button>
        <p class="form-status" role="status" aria-live="polite"></p>
      </form>
    </section>
  </main>

'''
    return out + FOOT


def work():
    out = head("Our Work | Millennium Flooring Remodeling",
               "Photos of finished floor tile, bathroom and pool projects by Millennium Flooring Remodeling, Jacinto Bermudez. Free estimates. Se habla español.",
               "work.html", ld=False)
    out += topbar("work", False)
    rank = {f: i for i, f in enumerate(WORK_ORDER)}
    tiles = "".join(shot(p) for p in sorted(PHOTOS, key=lambda p: rank.get(p[0], 99)))
    out += f'''
  <main id="main">
    <section class="wall" aria-labelledby="work-h">
      <div class="t white pad head w4">
        <p class="kicker">Our work</p>
        <h1 id="work-h" style="font-size:clamp(38px,5vw,76px)">Every tile on this wall, he set.</h1>
        <p>Floors, bathrooms and pools by Jacinto Bermudez. Tap any photo to see it large.</p>
      </div>
      <div class="t sand pad w2">
        <p class="kicker">Show me</p>
        <div class="filters" role="group" aria-label="Filter projects">
          <button class="filter is-active" data-filter="all">All</button>
          <button class="filter" data-filter="tile">Floor tile</button>
          <button class="filter" data-filter="bath">Bathrooms</button>
          <!-- Add back once there are pool photos:
          <button class="filter" data-filter="pool">Pools</button> -->
        </div>
      </div>
{tiles}      <div class="t solid pool w2"><span class="label">Pool photos coming soon</span></div>
      <div class="t terra pad w4 card">
        <h2 style="font-size:clamp(32px,3.6vw,56px)">Like what you see?</h2>
        <div>
          <a class="tel" href="{TEL}">{PHONE}</a>
          <small>Call or text · Free estimates · Se habla español</small>
          <div class="actions"><a class="btn btn-light" href="index.html#contact">Get a free estimate</a></div>
        </div>
      </div>
    </section>
  </main>

'''
    return out + FOOT


open("index.html", "w").write(home())
open("work.html", "w").write(work())
print("built index.html and work.html")
