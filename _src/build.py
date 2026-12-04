#!/usr/bin/env python3
"""Builds every page of handymattlondon.com from _src/content.py.
Run from the repo root:  python3 _src/build.py
Folders starting with _ are not published by GitHub Pages."""
import os, sys, json, html, re, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import *

SITE = 'https://www.handymattlondon.com'
TODAY = datetime.date.today().isoformat()
import hashlib
def _h(f): return hashlib.md5(open(os.path.join(ROOT, 'assets', f), 'rb').read()).hexdigest()[:8]
CSSV, JSV = _h('site.css'), _h('site.js')
E = html.escape
SVC = {s['slug']: s for s in SERVICES}
SEC = {s['slug']: s for s in SECTORS}
CASE = {c['slug']: c for c in CASES}
PAGES = []  # (url, priority) for the sitemap

IG_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.2c3.2 0 3.6 0 4.8.1 1.2.1 1.8.2 2.2.4.6.2 1 .5 1.4.9.4.4.7.8.9 1.4.2.4.4 1.1.4 2.2.1 1.3.1 1.6.1 4.8s0 3.6-.1 4.8c-.1 1.2-.2 1.8-.4 2.2-.2.6-.5 1-.9 1.4-.4.4-.8.7-1.4.9-.4.2-1.1.4-2.2.4-1.3.1-1.6.1-4.8.1s-3.6 0-4.8-.1c-1.2-.1-1.8-.2-2.2-.4-.6-.2-1-.5-1.4-.9-.4-.4-.7-.8-.9-1.4-.2-.4-.4-1.1-.4-2.2C2.2 15.6 2.2 15.2 2.2 12s0-3.6.1-4.8c.1-1.2.2-1.8.4-2.2.2-.6.5-1 .9-1.4.4-.4.8-.7 1.4-.9.4-.2 1.1-.4 2.2-.4C8.4 2.2 8.8 2.2 12 2.2zm0 1.8c-3.1 0-3.5 0-4.7.1-1 0-1.6.2-1.9.3-.5.2-.8.4-1.2.8-.4.4-.6.7-.8 1.2-.1.4-.3.9-.3 1.9C3 9.5 3 9.9 3 12s0 3.5.1 4.7c0 1 .2 1.6.3 1.9.2.5.4.8.8 1.2.4.4.7.6 1.2.8.4.1.9.3 1.9.3 1.2.1 1.6.1 4.7.1s3.5 0 4.7-.1c1 0 1.6-.2 1.9-.3.5-.2.8-.4 1.2-.8.4-.4.6-.7.8-1.2.1-.4.3-.9.3-1.9.1-1.2.1-1.6.1-4.7s0-3.5-.1-4.7c0-1-.2-1.6-.3-1.9-.2-.5-.4-.8-.8-1.2-.4-.4-.7-.6-1.2-.8-.4-.1-.9-.3-1.9-.3C15.5 4 15.1 4 12 4zm0 3.1a4.9 4.9 0 110 9.8 4.9 4.9 0 010-9.8zm0 8a3.1 3.1 0 100-6.2 3.1 3.1 0 000 6.2zm6.2-8.2a1.1 1.1 0 11-2.3 0 1.1 1.1 0 012.3 0z"/></svg>'
WA_SVG = '<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M16 3C8.8 3 3 8.7 3 15.8c0 2.5.7 4.9 2 7L3 29l6.4-2c2 1.1 4.3 1.7 6.6 1.7 7.2 0 13-5.7 13-12.8S23.2 3 16 3zm0 23.4c-2.1 0-4.1-.6-5.8-1.6l-.4-.2-3.8 1.2 1.2-3.7-.3-.4c-1.1-1.7-1.7-3.8-1.7-5.9C5.2 9.9 10 5.2 16 5.2s10.8 4.7 10.8 10.6S22 26.4 16 26.4zm5.9-7.9c-.3-.2-1.9-.9-2.2-1-.3-.1-.5-.2-.7.2-.2.3-.8 1-1 1.2-.2.2-.4.2-.7.1-.3-.2-1.4-.5-2.6-1.6-1-.9-1.6-1.9-1.8-2.2-.2-.3 0-.5.1-.7l.5-.6c.2-.2.2-.4.3-.6.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4-.3.3-1.2 1.1-1.2 2.7s1.2 3.1 1.4 3.4c.2.2 2.3 3.5 5.6 4.9 2.8 1.1 3.3.9 3.9.8.6-.1 1.9-.8 2.2-1.5.3-.7.3-1.4.2-1.5-.1-.2-.3-.3-.6-.4z"/></svg>'
CHEV = '<svg class="chev" viewBox="0 0 10 10" aria-hidden="true"><path d="M1 3l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>'

BUSINESS = {
  "@context": "https://schema.org", "@type": "HomeAndConstructionBusiness", "@id": SITE + "/#business",
  "name": "HandyMatt London", "legalName": "Handymatt Ltd", "url": SITE + "/",
  "logo": SITE + "/assets/icon-512.png", "image": SITE + "/assets/og-image.jpg",
  "telephone": PHONE_INT, "email": EMAIL, "priceRange": "££", "foundingDate": "2020-02-03",
  "address": {"@type": "PostalAddress", "addressLocality": "London", "addressRegion": "London", "addressCountry": "GB"},
  "areaServed": ["London"] + AREAS,
  "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday"], "opens": "09:00", "closes": "17:00"}],
  "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Services", "itemListElement": [
      {"@type": "Offer", "itemOffered": {"@type": "Service", "name": s['name'], "url": f"{SITE}/services/{s['slug']}/"}} for s in SERVICES]},
  "sameAs": [IG],
}

def ld(obj): return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + '</script>'

def crumbs_ld(items):
    return ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(items)]})

def faq_ld(faqs):
    return ld({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]})

def head(title, meta, url, img=None, extra='', noindex=False):
    img = img or '/assets/og-image.jpg'
    return f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(meta)}">
<link rel="canonical" href="{SITE}{url}">
<meta name="robots" content="{'noindex, follow' if noindex else 'index, follow'}">
<meta name="geo.region" content="GB-LND"><meta name="geo.placename" content="London">
<meta property="og:type" content="website"><meta property="og:site_name" content="HandyMatt London">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(meta)}">
<meta property="og:url" content="{SITE}{url}"><meta property="og:image" content="{SITE}{img}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0d0d0d">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/playfair-display-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css?v={CSSV}">
{extra}
</head>
'''

def nav(active=''):
    def drop(label, key, items, all_url, all_label):
        links = ''.join(f'<a href="{u}">{E(n)}</a>' for n, u in items)
        cur = ' aria-current="page"' if active == key else ''
        return f'<li><button type="button" aria-expanded="false" aria-haspopup="true"{cur}>{label}{CHEV}</button><div class="drop">{links}<a class="all" href="{all_url}">{all_label} →</a></div></li>'
    def item(label, url, key):
        cur = ' aria-current="page"' if active == key else ''
        return f'<li><a href="{url}"{cur}>{label}</a></li>'
    svc = [('Design your kitchen', '/kitchen-design/')] + [(s['name'], f"/services/{s['slug']}/") for s in SERVICES]
    sec = [(s['name'], f"/sectors/{s['slug']}/") for s in SECTORS]
    brand = '<a href="/" class="brand" aria-label="HandyMatt London home"><img class="b" src="/assets/logo-mark.png" alt="" width="30" height="41"><img class="w" src="/assets/logo-mark-white.png" alt="" width="30" height="41"><span><b>HANDYMATT LONDON</b><small>Design · Build · Joinery</small></span></a>'
    panel_svc = ''.join(f'<a href="{u}">{E(n)}</a>' for n, u in svc)
    panel_sec = ''.join(f'<a href="{u}">{E(n)}</a>' for n, u in sec)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
  <nav class="wrap nav" aria-label="Main">
    {brand}
    <ul class="menu">
      {item('Home','/','home')}
      {item('About','/about/','about')}
      {drop('Services','services',svc,'/services/','All services')}
      {drop('Sectors','sectors',sec,'/sectors/','All sectors')}
      {item('Projects','/projects/','projects')}
      {item('Contact','/contact/','contact')}
    </ul>
    <div class="head-cta">
      <a class="tel" href="tel:{PHONE_INT}">{PHONE}</a>
      <a class="btn btn-gold" href="/contact/#quote">Get a quote</a>
      <button class="burger" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="panel"><span></span><span></span><span></span></button>
    </div>
  </nav>
</header>
<div class="panel" id="panel" aria-label="Menu">
  <button class="x" type="button" aria-label="Close menu">×</button>
  <ul>
    <li><a href="/">Home</a></li>
    <li><a href="/about/">About</a></li>
    <li><details><summary>Services</summary>{panel_svc}<a href="/services/">All services →</a></details></li>
    <li><details><summary>Sectors</summary>{panel_sec}<a href="/sectors/">All sectors →</a></details></li>
    <li><a href="/projects/">Projects</a></li>
    <li><a href="/contact/">Contact</a></li>
  </ul>
  <a class="btn btn-gold" href="/contact/#quote">Get a free quote</a>
  <p class="contact"><a href="tel:{PHONE_INT}">{PHONE}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
</div>
'''

def footer():
    svc = ''.join(f'<li><a href="/services/{s["slug"]}/">{E(s["name"])}</a></li>' for s in SERVICES)
    sec = ''.join(f'<li><a href="/sectors/{s["slug"]}/">{E(s["name"])}</a></li>' for s in SECTORS)
    return f'''<footer class="site-foot">
  <div class="wrap top">
    <div>
      <a href="/" class="brand"><img class="w" src="/assets/logo-mark-white.png" alt="" width="30" height="41"><img class="b" src="/assets/logo-mark.png" alt="" width="30" height="41"><span><b>HANDYMATT LONDON</b><small>Design · Build · Joinery</small></span></a>
      <p>Design, build and bespoke joinery for homes and businesses across London. Our own joinery workshop, our own team, one point of contact.</p>
      <div class="social"><a href="{IG}" target="_blank" rel="noopener" aria-label="Instagram">{IG_SVG}</a><a href="{WA}" target="_blank" rel="noopener" aria-label="WhatsApp">{WA_SVG}</a></div>
    </div>
    <div><h4>Services</h4><ul>{svc}</ul></div>
    <div><h4>Sectors</h4><ul>{sec}</ul></div>
    <div><h4>Company</h4><ul><li><a href="/about/">About us</a></li><li><a href="/projects/">Projects</a></li><li><a href="/projects/alley-cats-pizza/">Alley Cats Pizza</a></li><li><a href="https://www.titanstructural.co.uk" target="_blank" rel="noopener">Titan Structural (insurance)</a></li><li><a href="/contact/">Contact</a></li><li><a href="/terms.html">Terms & Conditions</a></li><li><a href="/privacy.html">Privacy Policy</a></li><li><a href="/privacy.html#cookies">Cookies</a></li></ul></div>
    <div><h4>Get in touch</h4><ul><li><a href="tel:{PHONE_INT}">{PHONE}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li>Mon–Fri · 9am–5pm</li><li>Central, West & South West London</li></ul><a class="btn btn-gold" style="margin-top:14px" href="/contact/#quote">Get a quote</a></div>
  </div>
  <div class="wrap bottom">
    <span>© <span id="y">2026</span> Handymatt Ltd, trading as HandyMatt London. Registered in England & Wales, company no. 12439597. VAT no. GB462187876.</span>
    <span><a href="/terms.html">Terms</a> · <a href="/privacy.html">Privacy</a> · <a href="/privacy.html#cookies">Cookies: this site uses no cookies</a></span>
  </div>
</footer>
<a class="wa" href="{WA}?text=Hi%20Matt%2C%20I%27d%20like%20a%20quote" target="_blank" rel="noopener" aria-label="Message HandyMatt London on WhatsApp">{WA_SVG}</a>
<div class="mobilebar"><a href="tel:{PHONE_INT}">Call us</a><a href="/contact/#quote">Free quote</a></div>
<script src="/assets/site.js?v={JSV}" defer></script>
'''

def page(path, title, meta, body, active='', img=None, extra='', hero=True, prio='0.8', noindex=False):
    url = '/' + path.replace('index.html', '')
    cls = '' if hero else ' class="no-hero"'
    out = head(title, meta, url, img, extra, noindex) + f'<body{cls}>\n' + nav(active) + '<main id="main">\n' + body + '\n</main>\n' + footer() + '</body>\n</html>\n'
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w').write(out)
    if not noindex: PAGES.append((url, prio))

# ---------------------------------------------------------------- blocks
def banner(h1, intro, img, crumbs, label=None):
    cr = ''.join(f'<li><a href="{u}">{E(n)}</a></li>' if u else f'<li>{E(n)}</li>' for n, u in crumbs)
    lab = f'<p class="label">{E(label)}</p>' if label else ''
    return f'''<section class="banner">
  <img src="{img}" alt="" fetchpriority="high">
  <div class="wrap inner"><ol class="crumbs" aria-label="Breadcrumb">{cr}</ol>{lab}<h1>{E(h1)}</h1><p>{E(intro)}</p></div>
</section>'''

def svc_card(s):
    return f'<a class="card rv" href="/services/{s["slug"]}/"><img src="{s["card"]}" alt="{E(s["name"])}" loading="lazy"><div class="txt"><h3>{E(s["name"])}</h3><p>{E(s["blurb"])}</p><span class="more">Read more</span></div></a>'

def sec_card(s):
    return f'<a class="sector rv" href="/sectors/{s["slug"]}/"><img src="{s["card"]}" alt="" loading="lazy"><small>{E(s["small"])}</small><h3>{E(s["name"])}</h3><p>{E(s["blurb"])}</p><span class="more" style="margin-top:14px">Explore</span></a>'

def cap_of(fname):
    for f, t, c, _ in PROJECTS:
        if f == fname: return t, c
    return '', ''

def gallery(files, cols='', label_from_projects=True):
    items = []
    for f in files:
        t, c = cap_of(f) if label_from_projects else ('', '')
        if isinstance(f, tuple): f, t = f; c = ''
        src = W + f
        if f.endswith('.mp4'):
            poster = W + f.replace('.mp4', '.jpg')
            media = f'<video src="{src}" poster="{poster}" muted loop playsinline preload="none" data-auto aria-label="{E(t)}"></video>'
        else:
            media = f'<img src="{src}" alt="{E(t or "HandyMatt London project")}" loading="lazy">'
        cap = f'<span class="cap">{"<span>"+E(c)+"</span>" if c else ""}<b>{E(t)}</b></span>' if t else ''
        items.append(f'<button type="button" class="pitem rv" data-full="{src}" data-cap="{E(t)}">{media}{cap}</button>')
    if not cols and len(items) <= 2: cols = 'c2'
    if not cols and len(items) % 3 == 0 and len(items) % 4 != 0: cols = 'c3'
    return f'<div class="pgrid {cols}">' + ''.join(items) + '</div>'

def quote_form(heading='Request a quote', h='h2', pre=None):
    opts = '<option' + (' selected' if pre == 'kitchen' else '') + '>Kitchen design</option>' + ''.join(f'<option>{E(s["name"])}</option>' for s in SERVICES)
    return f'''<form class="form quote-form" id="quote" action="https://formspree.io/f/mblylvzr" method="POST">
  <input type="hidden" name="_subject" value="New quote request - handymattlondon.com">
  <input type="text" name="_gotcha" style="display:none" tabindex="-1" autocomplete="off">
  <{h}>{heading}</{h}>
  <p>Free, no-obligation quotes. We usually reply the same day.</p>
  <div class="row"><div><label for="f-name">Name</label><input id="f-name" name="name" required autocomplete="name"></div>
  <div><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" required autocomplete="tel"></div></div>
  <div class="row"><div><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email"></div>
  <div><label for="f-pc">Postcode</label><input id="f-pc" name="postcode" required></div></div>
  <label for="f-type">What do you need?</label>
  <select id="f-type" name="type" required><option value="">Select…</option>{opts}<option>Opening a new café or restaurant</option><option>Insurance repair</option><option>Something else</option></select>
  <label for="f-job">Project details</label>
  <textarea id="f-job" name="job" rows="4"></textarea>
  <button class="btn btn-gold" type="submit">Send request</button>
  <div class="form-status" role="status" aria-live="polite"></div>
  <small>By sending this form you agree that we may use your details to respond to your enquiry, as explained in our <a href="/privacy.html">Privacy & Cookies Policy</a>. We never sell your data or send marketing without your consent.</small>
</form>'''

def cta_band(title="Don’t know where to start?", text='Tell us about your project and we’ll guide you through it. Free quotes, usually the same day.'):
    return f'''<section class="cta-band"><div class="wrap">
  <div><h2>{E(title)}</h2><p>{E(text)}</p></div>
  <div class="acts"><a class="btn solid" href="/contact/#quote">Get a free quote</a><a class="btn" href="tel:{PHONE_INT}">Call {PHONE}</a></div>
</div></section>'''

def faq_block(faqs, title='Common questions'):
    qs = ''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in faqs)
    return f'''<section class="sec"><div class="wrap faq-grid">
  <div><p class="label">FAQ</p><h2>{E(title)}</h2><p class="lead" style="margin-top:16px">Can’t find what you’re looking for? <a href="/contact/" style="color:var(--gold)">Get in touch</a>.</p></div>
  <div class="faq">{qs}</div>
</div></section>'''

def steps_block(steps, label='How it works', title='From first call to handover', dark=False):
    s = ''.join(f'<div class="rv"><b>{i+1:02d}</b><h3>{E(t)}</h3><p>{E(p)}</p></div>' for i, (t, p) in enumerate(steps))
    return f'<section class="sec{" dark" if dark else ""}"><div class="wrap"><p class="label">{label}</p><h2>{E(title)}</h2><div class="steps">{s}</div></div></section>'

KITCHEN_LINK = '<p class="note"><b>Planning a new kitchen?</b> See how we design and build kitchens, with photos of our work: <a href="/kitchen-design/" style="color:var(--gold)">Design your kitchen with us →</a></p>'

PROCESS = [('Consultation','Tell us about the project by phone, WhatsApp or the quote form. We visit and measure.'),
           ('Clear quote','A written, itemised price with no hidden extras, and a realistic programme.'),
           ('Scheduled works','Agreed dates and times, including evenings and weekends for businesses.'),
           ('Handover','Site left clean and the work checked with you before sign-off.')]

def aside(title='Get a free quote', text='Tell us what you need and we’ll come back to you, usually the same day.'):
    return f'''<aside class="aside">
  <h3>{E(title)}</h3><p>{E(text)}</p>
  <a class="btn btn-gold" href="/contact/#quote">Request a quote</a>
  <hr>
  <a class="line" href="tel:{PHONE_INT}"><small>Call</small>{PHONE}</a>
  <a class="line" href="{WA}" target="_blank" rel="noopener"><small>WhatsApp</small>Send photos of the job</a>
  <a class="line" href="mailto:{EMAIL}"><small>Email</small>{EMAIL}</a>
</aside>'''

def includes_list(items):
    return '<ul class="ticks two">' + ''.join(f'<li><b>{E(t)}</b><br><span style="color:var(--muted);font-size:.95rem">{E(d)}</span></li>' for t, d in items) + '</ul>'

# ---------------------------------------------------------------- HOME
def build_home():
    slides = ['ac-banquette.jpg','bp-kitchen-island-marble.jpg','ac-restaurant-oven.jpg','bp-dressing-room.jpg','ac-dining-room.jpg','hero-5.jpg']
    sl = ''.join(f'<img src="{W}{f}" alt=""{" fetchpriority=\"high\"" if i == 0 else " loading=\"lazy\""}>' for i, f in enumerate(slides))
    clients = ''.join((f'<a href="{u}" target="_blank" rel="noopener">{E(n)}</a>' if u else f'<span>{E(n)}</span>') for n, u in CLIENTS)
    projects = ['ac-shopfront.jpg','bp-dressing-room.jpg','ac-pizza-oven.jpg','bp-kitchen-sage-full.jpg','ac-banquette.jpg','bp-eaves-wardrobes-panelled.jpg','bp-kitchen-island-marble.jpg','w-tv-unit.jpg']
    ig = ''.join(f'<img src="{W}{f}" alt="" loading="lazy">' for f in ['ac-dining-room.jpg','w-window-seat.jpg','ac-bar-station.jpg','w-green-kitchen.jpg'])
    body = f'''<section class="hero">
  <div class="slides" aria-hidden="true">{sl}</div>
  <div class="wrap inner">
    <p class="label">London · Est. 2020</p>
    <h1>Design, build &amp; <em>bespoke joinery</em> for London.</h1>
    <p class="intro">From restaurant fit-outs to fitted wardrobes made in our own workshop: design, surveying, joinery, plumbing, electrics and full refurbishments, delivered by one team.</p>
    <div class="cta"><a class="btn btn-gold" href="/services/">Our services</a><a class="btn btn-light" href="/contact/#quote">Get a free quote</a></div>
  </div>
  <span class="scroll-cue" aria-hidden="true">Scroll</span>
</section>
<div class="creds"><div class="wrap">
  <div><b>Est. 2020</b><span>Registered UK company</span></div>
  <div><b>Own joinery workshop</b><span>Bespoke pieces made in-house</span></div>
  <div><b>One team</b><span>Design, build, plumbing, electrics & gas</span></div>
  <div><b>Fully insured</b><span>Public liability cover</span></div>
</div></div>
<div class="clients"><div class="wrap"><p>Trusted by</p><div class="logos">{clients}</div></div></div>

<section class="sec"><div class="wrap">
  <div class="head-row"><div><p class="label">Services</p><h2>Everything under one roof</h2></div>
  <p class="lead">One team for design, surveying, joinery, building, plumbing, electrics and gas, from a single repair to a complete project.</p></div>
  <div class="cards">{''.join(svc_card(s) for s in SERVICES)}</div>
</div></section>

<section class="sec" style="padding-top:0"><div class="wrap">
  <div class="feature-client rv">
    <img src="{W}bp-kitchen-green-island.jpg" alt="Green painted kitchen with island made by HandyMatt London" loading="lazy">
    <div class="txt"><span class="badge">Kitchens</span><h3>Design your kitchen with us</h3>
    <p>From the first sketch to the last handle: we plan the layout with you, build the units in our own workshop and fit everything with our own team.</p>
    <div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:26px"><a class="btn btn-gold" href="/kitchen-design/">See our kitchens</a><a class="btn btn-light" href="/kitchen-design/#quote">Book a design visit</a></div></div>
  </div>
</div></section>

<section class="sec soft"><div class="wrap split">
  <div class="rv">
    <p class="label">What we do</p>
    <h2>Design &amp; build specialists, with our own workshop</h2>
    <p class="big-p" style="margin-top:24px">HandyMatt London designs, builds and maintains homes, restaurants, shops and offices across London.</p>
    <p>We manage projects from the first site visit to handover: surveying the space, planning the layout and flow, making the joinery in our own workshop, and coordinating plumbing, electrics, gas and finishes with our own team.</p>
    <p>The result is a project that is safe, on time and on budget, with one point of contact and no chasing between trades.</p>
    <div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:32px"><a class="btn" href="/about/">About us</a><a class="btn btn-gold" href="/contact/#quote">Start a project</a></div>
  </div>
  <div class="media rv"><video src="{W}v-workshop.mp4" poster="{W}v-workshop.jpg" muted loop playsinline preload="none" data-auto aria-label="Bespoke joinery being made in our workshop"></video><span class="tag">Inside our workshop</span></div>
</div></section>

<section class="sec"><div class="wrap">
  <div class="head-row"><div><p class="label">Sectors</p><h2>Who we work with</h2></div>
  <p class="lead">Hospitality, homes, insurance, commercial spaces and landlords: different needs, the same standard.</p></div>
  <div class="sectors">{''.join(sec_card(s) for s in SECTORS)}</div>
</div></section>

<section class="sec" style="padding-top:0"><div class="wrap">
  <div class="feature-client rv">
    <img src="{W}ac-shopfront.jpg" alt="Alley Cats Pizza restaurant shopfront" loading="lazy">
    <div class="txt"><span class="badge">Featured client</span><h3>Alley Cats Pizza</h3>
    <p>Our longest-standing hospitality client. We look after their London restaurants with fit-out works, repairs and ongoing maintenance, planned around service so trading is never interrupted.</p>
    <a class="btn btn-gold" style="margin-top:26px" href="/projects/alley-cats-pizza/">View the project</a></div>
  </div>
</div></section>

<section class="sec soft"><div class="wrap">
  <div class="head-row"><div><p class="label">Projects</p><h2>Examples of our work</h2></div><a class="more" href="/projects/">View all projects</a></div>
  {gallery(projects)}
</div></section>

{steps_block(PROCESS, 'Our approach', 'A straightforward process, from first call to handover')}

<section class="sec soft quote-band"><div class="wrap"><blockquote>
  <span class="mark" aria-hidden="true">“</span>
  <p>I’m really pleased to hear that the reinstatement works and carpet replacement have now been completed and, most importantly, that you are happy with the quality of the work carried out.</p>
  <footer>Client feedback · Reinstatement works</footer>
</blockquote></div></section>

<section class="sec"><div class="wrap ig-band">
  <div><p class="label">Instagram</p><h2>Follow the work as it happens</h2><p class="lead" style="margin:16px 0 26px">Projects, before and afters and life in the workshop.</p><a class="btn" href="{IG}" target="_blank" rel="noopener">@handymatt.london</a></div>
  <a class="ig-strip" href="{IG}" target="_blank" rel="noopener" aria-label="HandyMatt London on Instagram">{ig}</a>
</div></section>

<section class="sec soft" id="contact"><div class="wrap contact-grid">
  <div>
    <p class="label">Contact</p><h2>Don’t know where to start?</h2>
    <p class="lead" style="margin-top:16px">Tell us about your project. We’ll visit, advise and give you a clear, written quote.</p>
    <ul class="contact-list">
      <li><small>Phone & WhatsApp</small><a href="tel:{PHONE_INT}">{PHONE}</a></li>
      <li><small>Email</small><a href="mailto:{EMAIL}">{EMAIL}</a></li>
      <li><small>Hours</small><span>Mon–Fri · 9am–5pm</span></li>
    </ul>
  </div>
  {quote_form()}
</div></section>'''
    extra = ld(BUSINESS) + faq_ld(FAQS)
    page('index.html', 'HandyMatt London | Design, Build & Bespoke Joinery in London',
         'Design, build and bespoke joinery in London: restaurant and café fit-outs, fitted furniture from our own workshop, surveying, plumbing, electrics, gas and full refurbishments. Trusted by Alley Cats Pizza. Free quotes.',
         body, 'home', extra=extra, prio='1.0')

# ---------------------------------------------------------------- SERVICES
def build_services():
    body = banner('Our services', 'Design, surveying, bespoke joinery, building and all the trades behind them, delivered by one team across London.', W + 'hero-5.jpg',
                  [('Home', '/'), ('Services', None)], 'Services')
    body += f'<section class="sec"><div class="wrap"><div class="cards c4">{"".join(svc_card(s) for s in SERVICES)}</div></div></section>'
    body += steps_block(PROCESS, 'Our approach', 'How every project works', dark=True) + cta_band()
    page('services/index.html', 'Services | HandyMatt London', 'Our services in London: design consultancy, surveying, bespoke joinery, full refurbishment, kitchens and bathrooms, flooring and decorating, plumbing, electrics, gas and maintenance.',
         body, 'services', extra=crumbs_ld([('Home', '/'), ('Services', '/services/')]), prio='0.9')
    for s in SERVICES:
        url = f"/services/{s['slug']}/"
        paras = ''.join(f'<p>{E(p)}</p>' for p in s['body'])
        note = f'<p class="note">{E(s["note"])}</p>' if s.get('note') else ''
        vid = ''
        if s.get('video'):
            v, p = s['video']
            vid = f'<div class="split" style="margin-top:56px"><div class="media"><video src="{W}{v}" poster="{W}{p}" muted loop playsinline preload="none" data-auto aria-label="Our joinery workshop"></video></div><div><p class="label">Made in-house</p><h2 style="font-size:2rem">Inside our workshop</h2><p style="margin-top:16px">Every piece is cut, built and finished in our own joinery workshop, then fitted by the same team. That is how we keep the quality, the sizes and the dates under control.</p></div></div>'
        secs = ''.join(f'<a href="/sectors/{k}/">{E(SEC[k]["name"])}</a>' for k in s['sectors'])
        related = [x for x in SERVICES if x['slug'] != s['slug']][:0]
        others = [SVC[k] for k in pick_related(s['slug'])]
        body = banner(s['h1'], s['intro'], s['hero'], [('Home', '/'), ('Services', '/services/'), (s['name'], None)], 'Services')
        body += f'''<section class="sec"><div class="wrap body-grid">
  <div class="prose">
    {paras}
    <h2>What’s included</h2>
    {includes_list(s['includes'])}
    {note}
    {KITCHEN_LINK if s['slug'] == 'kitchens-bathrooms' else ''}
    <h2>Sectors</h2>
    <div class="chips">{secs}</div>
  </div>
  {aside()}
</div>{('<div class="wrap">' + vid + '</div>') if vid else ''}</section>
<section class="sec soft"><div class="wrap"><div class="head-row"><div><p class="label">Our work</p><h2>Recent {E(s['name'].lower())} projects</h2></div><a class="more" href="/projects/">All projects</a></div>
{gallery(s['gallery'], 'c3' if len(s['gallery']) % 3 == 0 else '')}</div></section>
{faq_block(s['faqs'])}
<section class="sec soft"><div class="wrap"><div class="head-row"><div><p class="label">More services</p><h2>Related services</h2></div><a class="more" href="/services/">All services</a></div>
<div class="cards c4">{''.join(svc_card(o) for o in others)}</div></div></section>
{cta_band()}'''
        extra = crumbs_ld([('Home', '/'), ('Services', '/services/'), (s['name'], url)]) + faq_ld(s['faqs']) + ld({
            "@context": "https://schema.org", "@type": "Service", "name": s['name'], "serviceType": s['name'],
            "description": s['meta'], "url": SITE + url, "areaServed": {"@type": "City", "name": "London"},
            "provider": {"@id": SITE + "/#business"}})
        page(f"services/{s['slug']}/index.html", s['title'] + ' | HandyMatt', s['meta'], body, 'services', img=s['hero'], extra=extra, prio='0.8')

def pick_related(slug):
    order = [s['slug'] for s in SERVICES]
    groups = {
      'design-consultancy': ['surveying','bespoke-joinery','full-refurbishment','kitchens-bathrooms'],
      'surveying': ['design-consultancy','full-refurbishment','maintenance','plumbing'],
      'bespoke-joinery': ['design-consultancy','full-refurbishment','kitchens-bathrooms','flooring-decorating'],
      'full-refurbishment': ['kitchens-bathrooms','bespoke-joinery','plumbing','electrics'],
      'kitchens-bathrooms': ['plumbing','electrics','gas','bespoke-joinery'],
      'flooring-decorating': ['full-refurbishment','bespoke-joinery','maintenance','kitchens-bathrooms'],
      'plumbing': ['gas','electrics','kitchens-bathrooms','maintenance'],
      'electrics': ['plumbing','gas','full-refurbishment','maintenance'],
      'gas': ['plumbing','electrics','kitchens-bathrooms','maintenance'],
      'maintenance': ['plumbing','electrics','flooring-decorating','surveying'],
    }
    return groups.get(slug, [o for o in order if o != slug][:4])

# ---------------------------------------------------------------- SECTORS
def build_sectors():
    body = banner('Sectors', 'Different spaces, the same standard. See how we work with hospitality, homeowners, insurers, commercial clients and landlords.', W + 'ac-dining-room.jpg',
                  [('Home', '/'), ('Sectors', None)], 'Sectors')
    body += f'<section class="sec"><div class="wrap"><div class="sectors">{"".join(sec_card(s) for s in SECTORS)}</div></div></section>' + cta_band()
    page('sectors/index.html', 'Sectors | HandyMatt London', 'HandyMatt London works with hospitality venues, homeowners, insurers and loss adjusters, shops and offices, and landlords and letting agents across London.',
         body, 'sectors', extra=crumbs_ld([('Home', '/'), ('Sectors', '/sectors/')]), prio='0.8')
    for s in SECTORS:
        url = f"/sectors/{s['slug']}/"
        paras = ''.join(f'<p>{E(p)}</p>' for p in s['body'])
        body = banner(s['h1'], s['intro'], s['hero'], [('Home', '/'), ('Sectors', '/sectors/'), (s['name'], None)], s['small'])
        chips = ''.join(f'<a href="/services/{k}/">{E(SVC[k]["name"])}</a>' for k in s['services'])
        extra_block = ''
        if s['slug'] == 'hospitality':
            extra_block = f'''<section class="sec" style="padding-top:0"><div class="wrap"><div class="feature-client rv">
  <img src="{W}ac-shopfront.jpg" alt="Alley Cats Pizza shopfront" loading="lazy">
  <div class="txt"><span class="badge">Featured client</span><h3>Alley Cats Pizza</h3><p>Fit-out works, repairs and ongoing maintenance for their London restaurants, planned around service.</p>
  <a class="btn btn-gold" style="margin-top:26px" href="/projects/alley-cats-pizza/">View the project</a></div></div>
  <h2 style="margin-top:64px;font-size:clamp(1.7rem,3vw,2.3rem)">Also trusted by</h2>
  <div class="partners">
    <a href="https://chotto-matte.com/london/" target="_blank" rel="noopener"><h3>Chotto Matte</h3><p>Maintenance and repair work delivered to a premium standard, planned around service with minimal disruption to guests.</p><span class="more" style="margin-top:14px">chotto-matte.com</span></a>
    <div style="padding:30px;border:1px solid var(--line);border-radius:var(--radius);background:#fff"><h3 style="margin-bottom:8px">Noble Restaurant</h3><p style="color:var(--muted);font-size:.95rem">Maintenance and repair work carried out around opening hours, so the restaurant keeps running smoothly.</p></div>
  </div>
</div></section>''' + steps_block(s['steps'], 'Opening a venue', 'Want to open a café, bar or restaurant?', dark=True)
        quote = ''
        if s.get('quote'):
            q, f = s['quote']
            quote = f'<section class="sec soft quote-band"><div class="wrap"><blockquote><span class="mark" aria-hidden="true">“</span><p>{E(q)}</p><footer>{E(f)}</footer></blockquote></div></section>'
        partner = ''
        if s['slug'] == 'insurance':
            partner = '<p class="note">All claims and paperwork are handled by our partner <a href="https://www.titanstructural.co.uk" target="_blank" rel="noopener" style="color:var(--gold)">Titan Structural</a>.</p>'
            extra_block = '''<section class="sec" style="padding-top:0"><div class="wrap"><div class="feature-client rv" style="grid-template-columns:1fr">
  <div class="txt"><span class="badge">Insurance partner</span><h3>Titan Structural</h3>
  <p>Titan Structural manage insurance claims in full, including all paperwork and liaison with insurers and loss adjusters. Our team carries out the repair works, from strip-out through to final decoration.</p>
  <a class="btn btn-gold" style="margin-top:26px" href="https://www.titanstructural.co.uk" target="_blank" rel="noopener">Visit titanstructural.co.uk</a></div></div>
</div></section>'''
        body += f'''<section class="sec"><div class="wrap body-grid">
  <div class="prose">{paras}{partner}<h2>Services for {E(s['name'].lower())}</h2><div class="chips">{chips}</div></div>
  {aside()}
</div></section>
{extra_block}
<section class="sec soft"><div class="wrap"><div class="head-row"><div><p class="label">Our work</p><h2>{E(s['name'])} projects</h2></div><a class="more" href="/projects/">All projects</a></div>
{gallery(s['gallery'])}</div></section>
<section class="sec"><div class="wrap"><div class="head-row"><div><p class="label">Services</p><h2>How we can help</h2></div><a class="more" href="/services/">All services</a></div>
<div class="cards c4">{''.join(svc_card(SVC[k]) for k in s['services'][:4])}</div></div></section>
{related_cases(s['slug'])}
{quote}
{faq_block(s['faqs'])}
{cta_band()}'''
        extra = crumbs_ld([('Home', '/'), ('Sectors', '/sectors/'), (s['name'], url)]) + faq_ld(s['faqs'])
        page(f"sectors/{s['slug']}/index.html", s['title'] + ' | HandyMatt', s['meta'], body, 'sectors', img=s['hero'], extra=extra, prio='0.8')

# ---------------------------------------------------------------- PROJECTS
def build_projects():
    flt = ''.join(f'<button type="button" data-f="{k}" aria-pressed="{"true" if k == "all" else "false"}">{E(n)}</button>' for k, n in CATS)
    items = []
    for f, t, c, cat in PROJECTS:
        src = W + f
        media = (f'<video src="{src}" poster="{W}{f.replace(".mp4", ".jpg")}" muted loop playsinline preload="none" data-auto aria-label="{E(t)}"></video>'
                 if f.endswith('.mp4') else f'<img src="{src}" alt="{E(t)}" loading="lazy">')
        items.append(f'<button type="button" class="pitem" data-cat="{cat}" data-full="{src}" data-cap="{E(t)}">{media}<span class="cap"><span>{E(c)}</span><b>{E(t)}</b></span></button>')
    c0 = CASES[0]
    cases = f'''<div class="feature-client rv" style="margin-bottom:56px"><img src="{c0['hero']}" alt="{E(c0['name'])}" loading="lazy">
  <div class="txt"><span class="badge">Case study</span><h3>{E(c0['name'])}</h3><p>{E(c0['intro'])}</p><a class="btn btn-gold" style="margin-top:26px" href="/projects/{c0['slug']}/">View the project</a></div></div>
<div class="head-row"><div><p class="label">Case studies</p><h2>Featured projects</h2></div></div>
<div class="cards c3" style="margin-bottom:72px">{''.join(case_card(c) for c in CASES[1:])}</div>
<div class="head-row"><div><p class="label">Gallery</p><h2>All photos</h2></div></div>'''
    body = banner('Projects', 'Restaurants, homes and commercial spaces across London: designed, made and fitted by our own team.', W + 'ac-booth.jpg',
                  [('Home', '/'), ('Projects', None)], 'Our work')
    body += f'<section class="sec"><div class="wrap">{cases}<div class="filters" role="group" aria-label="Filter projects">{flt}</div><div class="pgrid">{"".join(items)}</div></div></section>' + cta_band('Have a project in mind?')
    page('projects/index.html', 'Projects | HandyMatt London', 'Our work across London: restaurant fit-outs for Alley Cats Pizza, bespoke joinery and fitted furniture, kitchens, bathrooms, flooring and refurbishments.',
         body, 'projects', img=W + 'ac-banquette.jpg', extra=crumbs_ld([('Home', '/'), ('Projects', '/projects/')]), prio='0.8')
    for c in CASES:
        url = f"/projects/{c['slug']}/"
        chips = ''.join(f'<a href="/services/{k}/">{E(SVC[k]["name"])}</a>' for k in c['services'])
        locs = f'<h2>Restaurants we look after</h2><div class="chips">{"".join(f"<span>{E(l)}</span>" for l in c["locations"])}</div>' if c.get('locations') else ''
        link = f'<p style="margin-top:28px"><a class="more" href="{c["link"]}" target="_blank" rel="noopener">Visit {E(c["name"])}</a></p>' if c.get('link') else ''
        at, atx = c.get('aside', ('Planning a venue?', 'From the floor plan to opening day, and the maintenance after. Tell us about your project.'))
        body = banner(c['name'], c['intro'], c['hero'], [('Home', '/'), ('Projects', '/projects/'), (c['name'], None)], f"{SEC[c['sector']]['name']} · {c['where']}")
        body += f'''<section class="sec"><div class="wrap body-grid">
  <div class="prose"><p class="big-p">{E(c['body'][0])}</p>{''.join(f'<p>{E(p)}</p>' for p in c['body'][1:])}
  {locs}<h2>Services</h2><div class="chips">{chips}</div>{link}</div>
  {aside(at, atx)}
</div></section>
<section class="sec soft"><div class="wrap"><div class="head-row"><div><p class="label">Gallery</p><h2>The project</h2></div></div>{gallery(c['photos'], label_from_projects=False)}</div></section>'''
        if c.get('build'):
            body += f'<section class="sec"><div class="wrap"><div class="head-row"><div><p class="label">Behind the scenes</p><h2>During the works</h2></div></div>{gallery(c["build"], label_from_projects=False)}</div></section>'
        if c['sector'] == 'hospitality':
            body += steps_block(SEC['hospitality']['steps'], 'Opening a venue', 'Want to open a café, bar or restaurant?', dark=True)
        others = [o for o in CASES if o['slug'] != c['slug']][:4]
        body += f'''<section class="sec"><div class="wrap"><div class="head-row"><div><p class="label">More projects</p><h2>Other projects</h2></div><a class="more" href="/projects/">All projects</a></div>
<div class="cards c4">{''.join(case_card(o) for o in others)}</div></div></section>'''
        body += cta_band('Let’s talk about your venue' if c['sector'] == 'hospitality' else 'Have a project in mind?')
        extra = crumbs_ld([('Home', '/'), ('Projects', '/projects/'), (c['name'], url)])
        page(f"projects/{c['slug']}/index.html", c['title'] + ' | HandyMatt', c['meta'], body, 'projects', img=c['hero'], extra=extra, prio='0.7')

def related_cases(sec):
    cs = [c for c in CASES if c['sector'] == sec]
    if not cs: return ''
    return f'<section class="sec soft"><div class="wrap"><div class="head-row"><div><p class="label">Case studies</p><h2>Featured projects</h2></div><a class="more" href="/projects/">All projects</a></div><div class="cards c3">{"".join(case_card(c) for c in cs[:6])}</div></div></section>'

def case_card(c):
    return f'<a class="card rv" href="/projects/{c["slug"]}/"><img src="{c["hero"]}" alt="{E(c["name"])}" loading="lazy"><div class="txt"><h3>{E(c["name"])}</h3><p>{E(c["where"])}</p><span class="more">View project</span></div></a>'

# ---------------------------------------------------------------- ABOUT
def build_about():
    areas = ''.join(f'<li>{E(a)}</li>' for a in AREAS)
    body = banner('About HandyMatt London', 'A London design, build and joinery company with our own workshop, our own team and one point of contact for every project.', W + 'ac-dining-green.jpg',
                  [('Home', '/'), ('About', None)], 'About us')
    body += f'''<section class="sec"><div class="wrap split">
  <div class="rv"><p class="label">Our story</p><h2>Built on doing the job properly</h2>
  <p class="big-p" style="margin-top:24px">Handymatt Ltd was founded in London in 2020. Today we design, build and maintain restaurants, homes, shops and offices across the capital.</p>
  <p>What makes us different is that we do the work ourselves. We survey and plan the space, make the joinery in our own workshop, and coordinate building, plumbing, electrics and gas with our own team, so you deal with one company from the first visit to handover.</p>
  <p>Our hospitality clients trust us because we work around their service. Our homeowners come back because the furniture fits and the site is left clean. And insurers and loss adjusters use us because we put things back as they were.</p></div>
  <div class="media rv"><video src="{W}v-workshop.mp4" poster="{W}v-workshop.jpg" muted loop playsinline preload="none" data-auto aria-label="Our joinery workshop"></video><span class="tag">Our workshop</span></div>
</div></section>
<div class="creds"><div class="wrap">
  <div><b>Est. 2020</b><span>Company no. 12439597</span></div>
  <div><b>Own joinery workshop</b><span>Bespoke pieces made in-house</span></div>
  <div><b>Gas Safe registered</b><span>Engineers for all gas work</span></div>
  <div><b>Fully insured</b><span>Public liability cover</span></div>
</div></div>
{steps_block(PROCESS, 'Our approach', 'How we work')}
<section class="sec soft"><div class="wrap"><p class="label">In partnership</p><h2>Working with trusted partners</h2>
<p class="lead" style="margin-top:16px">We combine our teams and experience to deliver bespoke carpentry, insurance repair works, complete refurbishments and property maintenance across London and the South East.</p>
<div class="partners">
  <a href="https://saavedracarpenter.com" target="_blank" rel="noopener"><h3>Saavedra Carpentry Designs</h3><p>Bespoke carpentry and joinery design.</p><span class="more" style="margin-top:14px">saavedracarpenter.com</span></a>
  <a href="https://www.titanstructural.co.uk" target="_blank" rel="noopener"><h3>Titan Structural</h3><p>Handle all the paperwork and management of insurance claims. We do the repair work.</p><span class="more" style="margin-top:14px">titanstructural.co.uk</span></a>
</div></div></section>
<section class="sec"><div class="wrap"><p class="label">Areas covered</p><h2>Central, West and South West London</h2><p class="lead" style="margin-top:16px">Based in South West London and working across the capital. Not sure if we cover you? Just ask.</p><ul class="areas">{areas}</ul></div></section>
{cta_band()}'''
    page('about/index.html', 'About Us | HandyMatt London', 'About HandyMatt London: a London design, build and joinery company founded in 2020, with our own joinery workshop and team, working with hospitality, homeowners, insurers and landlords.',
         body, 'about', extra=crumbs_ld([('Home', '/'), ('About', '/about/')]), prio='0.7')

# ---------------------------------------------------------------- CONTACT
def build_contact():
    areas = ''.join(f'<li>{E(a)}</li>' for a in AREAS)
    body = f'''<section class="sec"><div class="wrap contact-grid">
  <div>
    <ol class="crumbs" style="color:var(--muted)"><li><a href="/">Home</a></li><li>Contact</li></ol>
    <p class="label">Contact</p><h1 style="font-size:clamp(2.4rem,5vw,3.8rem)">Tell us about your project</h1>
    <p class="lead" style="margin-top:18px">Free, no-obligation quotes for homes and businesses across London. Send photos by WhatsApp for the fastest answer.</p>
    <ul class="contact-list">
      <li><small>Phone & WhatsApp</small><a href="tel:{PHONE_INT}">{PHONE}</a></li>
      <li><small>Email</small><a href="mailto:{EMAIL}">{EMAIL}</a></li>
      <li><small>Instagram</small><a href="{IG}" target="_blank" rel="noopener">@handymatt.london</a></li>
      <li><small>Hours</small><span>Mon–Fri · 9am–5pm</span><br><span style="font-family:var(--body);font-size:.95rem;font-weight:400;color:var(--muted)">Out-of-hours work by arrangement</span></li>
    </ul>
  </div>
  {quote_form()}
</div></section>
<section class="sec soft"><div class="wrap"><p class="label">Areas covered</p><h2>Central, West and South West London</h2><ul class="areas">{areas}</ul></div></section>
{faq_block(FAQS)}'''
    page('contact/index.html', 'Contact & Free Quotes | HandyMatt London', 'Contact HandyMatt London for a free quote: call or WhatsApp 07346 818846, email info@handymattlondon.com, or send the quote form. Homes and businesses across London.',
         body, 'contact', hero=False, extra=crumbs_ld([('Home', '/'), ('Contact', '/contact/')]) + faq_ld(FAQS), prio='0.8')

# ---------------------------------------------------------------- LEGAL & THANKS (keep their text, new layout)
def build_kitchen():
    K = KITCHEN; url = '/kitchen-design/'
    body = banner('Design your kitchen with us', 'From the first sketch to the last handle: we design, build and install your kitchen, with bespoke units made in our own workshop.',
                  W + 'w-green-kitchen.jpg', [('Home', '/'), ('Kitchen design', None)], 'Kitchens')
    body += f'''<section class="sec"><div class="wrap body-grid">
  <div class="prose">
    <p>A good kitchen starts with how you use it. We visit, measure the room and listen to how you cook, entertain and live, then design a kitchen that fits the space, your style and your budget.</p>
    <p>Because we have our own joinery workshop and our own plumbers, electricians and gas engineers, one team takes your kitchen from design to the finished room, with no chasing between suppliers and trades.</p>
    <h2>What we design with you</h2>
    {includes_list(K['decide'])}
  </div>
  {aside('Book a design visit', 'Tell us about your kitchen. Photos of the room and any ideas you like are a great start.')}
</div></section>
<section class="sec soft"><div class="wrap"><div class="head-row"><div><p class="label">Our work</p><h2>Kitchens we have designed and built</h2></div><a class="more" href="/projects/">All projects</a></div>
{gallery(K['gallery'], 'c3')}</div></section>
{steps_block(K['steps'], 'How it works', 'Your kitchen, from design to handover', dark=True)}
{faq_block(K['faqs'], 'Kitchen questions')}
<section class="sec soft" id="contact"><div class="wrap contact-grid">
  <div>
    <p class="label">Start your design</p><h2>Let’s design your kitchen</h2>
    <p class="lead" style="margin-top:16px">Send us a few details and photos of the room. We’ll arrange a design visit and give you a clear, written quote.</p>
    <ul class="contact-list">
      <li><small>Phone & WhatsApp</small><a href="tel:{PHONE_INT}">{PHONE}</a></li>
      <li><small>Email</small><a href="mailto:{EMAIL}">{EMAIL}</a></li>
    </ul>
  </div>
  {quote_form('Book a design visit', pre='kitchen')}
</div></section>'''
    extra = crumbs_ld([('Home', '/'), ('Kitchen design', url)]) + faq_ld(K['faqs']) + ld({
        "@context": "https://schema.org", "@type": "Service", "name": "Kitchen design and installation", "serviceType": "Kitchen design",
        "description": "Bespoke kitchen design, manufacture and installation in London.", "url": SITE + url,
        "areaServed": {"@type": "City", "name": "London"}, "provider": {"@id": SITE + "/#business"}})
    page('kitchen-design/index.html', 'Design Your Kitchen With Us | Bespoke Kitchens London | HandyMatt',
         'Design your kitchen with HandyMatt London: layout, style, storage and finishes planned with you, bespoke units made in our own workshop and fitted by our own team. Book a design visit.',
         body, 'services', img=W + 'bp-kitchen-island-marble.jpg', extra=extra, prio='0.9')

def build_simple():
    for name, title, meta, act in [('privacy', 'Privacy & Cookies Policy | HandyMatt London', 'How HandyMatt London uses your personal data. No cookies or tracking used.', ''),
                                   ('terms', 'Terms & Conditions | HandyMatt London', 'Terms and conditions for work carried out by Handymatt Ltd, trading as HandyMatt London.', ''),
                                   ('thanks', 'Thank You | HandyMatt London', 'Thank you for your enquiry.', '')]:
        src = open(os.path.join(ROOT, '_src', 'legal', name + '.main.html')).read()
        body = f'<section class="sec"><div class="wrap prose legal" style="max-width:860px">{src}</div></section>'
        page(f'{name}.html', title, meta, body, act, hero=False, prio='0.3', noindex=(name == 'thanks'))

def build_sitemap():
    urls = ''.join(f'  <url>\n    <loc>{SITE}{u}</loc>\n    <lastmod>{TODAY}</lastmod>\n    <priority>{p}</priority>\n  </url>\n' for u, p in PAGES)
    open(os.path.join(ROOT, 'sitemap.xml'), 'w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')

def check_images():
    missing = set()
    for dirpath, _, files in os.walk(ROOT):
        if '/.git' in dirpath or '/_src' in dirpath or '/node_modules' in dirpath: continue
        for f in files:
            if f.endswith('.html'):
                for m in re.findall(r'(?:src|data-full|poster|href)="(/assets/[^"?#]+)', open(os.path.join(dirpath, f)).read()):
                    if not os.path.exists(os.path.join(ROOT, m.lstrip('/'))): missing.add(m)
    if missing: print('MISSING FILES:', *sorted(missing), sep='\n  ')
    else: print('All referenced assets exist.')

if __name__ == '__main__':
    build_home(); build_services(); build_sectors(); build_projects(); build_about(); build_contact(); build_kitchen(); build_simple(); build_sitemap()
    print(len(PAGES), 'pages built'); check_images()
