#!/usr/bin/env python3
"""Builds every page of toplehighvalleyhomes.com from _src/.
Edit content in _src/data.py or page code below, then run:  python3 build.py
"""
import html, json, os, sys
from datetime import date

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "_src"))
from data import *  # noqa

A = AGENT
e = html.escape
TODAY = date.today().isoformat()
PAGES = []  # for sitemap
import hashlib
VERSION = hashlib.md5((open(os.path.join(ROOT, "assets/css/site.css"), "rb").read() + open(os.path.join(ROOT, "assets/js/site.js"), "rb").read())).hexdigest()[:8]

def img_exists(rel):
    return os.path.isfile(os.path.join(ROOT, rel.lstrip("/")))

# ---------------------------------------------------------------- icons
ICONS = {
 "key": '<path d="M15 7a4 4 0 1 1-3.5 6l-7.5 7.5H2v-2.5L9.5 10.5A4 4 0 0 1 15 7z"/><circle cx="16" cy="8" r="1"/>',
 "home": '<path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>',
 "balance": '<path d="M12 3v18M5 21h14M4 7h16"/><path d="M7 7l-3 7h6zM17 7l-3 7h6z"/>',
 "star": '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>',
 "map": '<path d="M9 4 3 6v14l6-2 6 2 6-2V4l-6 2z"/><path d="M9 4v14M15 6v14"/>',
 "door": '<path d="M6 21V4h12v17"/><path d="M3 21h18"/><circle cx="14.5" cy="12.5" r=".8"/>',
 "compass": '<circle cx="12" cy="12" r="9"/><path d="m15.5 8.5-2 5-5 2 2-5z"/>',
 "gem": '<path d="M6 3h12l4 6-10 12L2 9z"/><path d="M2 9h20M9 3l3 18M15 3l-3 18"/>',
 "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
}
def icon(name, cls="icon"):
    return (f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>')

EHO = ('<svg class="eho" viewBox="0 0 64 64" role="img" aria-label="Equal Housing Opportunity">'
       '<path d="M32 6 4 26h7v30h42V26h7z" fill="none" stroke="currentColor" stroke-width="3"/>'
       '<rect x="21" y="32" width="22" height="4" fill="currentColor"/><rect x="21" y="41" width="22" height="4" fill="currentColor"/></svg>')

def phones_inline(sep=" · "):
    return (f'<a href="tel:+1{A["cell"].replace("-","")}">Cell {A["cell"]}</a>{sep}'
            f'<a href="tel:+1{A["office"].replace("-","")}">Office {A["office"]}</a>')

# ---------------------------------------------------------------- layout
NAV = [("About", "/about.html"), ("Buy", "/buy.html"), ("Sell", "/sell.html"),
       ("Specialties", "/specialties.html"), ("Properties", "/properties.html"),
       ("Communities", "/communities.html"), ("Resources", "/resources.html")]

def lockup():
    return ('<a class="brand lockup" href="/" aria-label="Shahla Davies, eXp Realty, The Eric T. Neith Team, home">'
            '<span class="agent"><span class="brand-name">Shahla Davies</span><span class="brand-sub">MBA, REALTOR®</span></span>'
            '<span class="sep" aria-hidden="true"></span>'
            '<img class="exp" src="/assets/img/logos/exp-eric-t-neith-team.png" alt="eXp Realty and The Eric T. Neith Team" width="415" height="112"></a>')

def header(active, transparent):
    links = "".join(
        f'<a href="{u}"{" aria-current=\"page\"" if u == active else ""}>{t}</a>' for t, u in NAV)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header light">
  <div class="wrap">
    {lockup()}
    <button class="menu-toggle" aria-expanded="false" aria-controls="site-nav">Menu</button>
    <nav class="nav" id="site-nav" aria-label="Main">
      {links}
      <a class="nav-phone" href="tel:+1{A["cell"].replace("-","")}">{A["cell"]}</a>
      <a class="btn btn-gold" href="/contact.html">Contact</a>
    </nav>
  </div>
</header>'''

def footer():
    comm = "".join(f'<li><a href="/communities/{c["slug"]}.html">{c["name"]}</a></li>' for c in COMMUNITIES)
    spec = "".join(f'<li><a href="/specialties.html#{s["slug"]}">{s["title"]}</a></li>' for s in SPECIALTIES[:5])
    return f'''<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div class="foot-brand">
        <a class="brand" href="/"><span class="brand-name">Shahla Davies</span><span class="brand-sub">{A["title"]} · eXp Realty · {A["team"]}</span></a>
        <p>Lehigh Valley native, MBA, and REALTOR® helping buyers and sellers across Nazareth, Easton, Allentown, Bethlehem and beyond.</p>
      </div>
      <div><h4>Communities</h4><ul>{comm}<li><a href="/communities.html">All areas</a></li></ul></div>
      <div><h4>Specialties</h4><ul>{spec}</ul></div>
      <div><h4>Contact</h4><ul class="foot-contact">
        <li><a href="tel:+1{A["cell"].replace("-","")}">Cell: {A["cell"]}</a></li>
        <li><a href="tel:+1{A["office"].replace("-","")}">Office: {A["office"]}</a></li>
        <li><a href="mailto:{A["email"]}">{A["email"]}</a></li>
        <li>{A["street"]}<br>{A["city"]}, {A["state"]} {A["zip"]}</li>
        <li><a href="{A["zillow"]}" target="_blank" rel="noopener">Reviews on Zillow</a></li>
        <li><a href="{A["google_review"]}" target="_blank" rel="noopener">Leave a Google review</a></li>
      </ul></div>
    </div>
    <div class="legal">
      {EHO}
      <div>
        <p><strong>{A["name"]}, {A["title"]}</strong> · {A["team"]} · <strong>{A["brokerage"]}</strong> · Brokerage office {A["office"]}. {A["street"]}, {A["city"]}, {A["state"]} {A["zip"]}.</p>
        <p>Equal Housing Opportunity. REALTOR® is a registered collective membership mark of the National Association of REALTORS®. Information on this website is deemed reliable but not guaranteed and should be independently verified. Listing photos and details shown for marketing of homes Shahla represented; sales data from public records and Zillow.</p>
        <p>© <span data-year>{date.today().year}</span> {A["name"]} · <a href="/privacy.html">Privacy</a> · <a href="/sitemap.xml">Sitemap</a></p>
      </div>
    </div>
  </div>
</footer>'''

def schema_agent():
    return {
        "@context": "https://schema.org", "@type": "RealEstateAgent",
        "name": f'{A["name"]}, {A["title"]} - {A["brokerage"]}',
        "alternateName": SITE_NAME, "url": SITE_URL + "/",
        "image": SITE_URL + "/assets/img/shahla-davies-realtor-portrait.webp",
        "telephone": "+1-" + A["cell"], "email": A["email"],
        "address": {"@type": "PostalAddress", "streetAddress": A["street"], "addressLocality": A["city"],
                    "addressRegion": A["state"], "postalCode": A["zip"], "addressCountry": "US"},
        "areaServed": [{"@type": "City", "name": f"{c['name']}, PA"} for c in COMMUNITIES] +
                      [{"@type": "Place", "name": "Lehigh Valley, PA"}],
        "parentOrganization": {"@type": "RealEstateAgent", "name": A["brokerage"], "telephone": "+1-" + A["office"]},
        "sameAs": [A["exp_site"], A["google_profile"], A["zillow"]],
        "knowsAbout": [s["title"] for s in SPECIALTIES],
    }

def page(path, title, desc, body, active="", transparent=False, schema=None, img="/assets/img/og-shahla-davies.jpg", noindex=False):
    url = SITE_URL + ("/" if path == "index.html" else "/" + path)
    depth_css = "/assets/css/site.css"
    ga = ""
    if GA4_ID:
        ga = (f'<script async src="https://www.googletagmanager.com/gtag/js?id={GA4_ID}"></script>'
              f'<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag("js",new Date());gtag("config","{GA4_ID}");</script>')
    gsc = f'<meta name="google-site-verification" content="{e(SEARCH_CONSOLE)}">' if SEARCH_CONSOLE else ""
    schemas = [schema_agent()] + (schema or [])
    ld = "".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schemas)
    doc = f'''<!DOCTYPE html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
{'<meta name="robots" content="noindex">' if noindex else ''}
<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE_URL}{img}"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0C0F24">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope:wght@300;400;600;700;800&family=Roboto:wght@300;400;500&display=swap">
<link rel="stylesheet" href="{depth_css}?v={VERSION}">
{gsc}{ga}{ld}
</head>
<body>
{header("/" + path, transparent)}
<main id="main">
{body}
</main>
{footer()}
<script src="/assets/js/site.js?v={VERSION}" defer></script>
</body>
</html>
'''
    out = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(doc)
    if not noindex:
        PAGES.append(url)

# ---------------------------------------------------------------- shared blocks
def page_hero(crumb, title, sub, bg=None):
    bgdiv = f'<img class="bg" src="{bg}" alt="" onerror="this.remove()">' if bg else ""
    return f'''<section class="page-hero{' has-img' if bg else ''}">{bgdiv}<div class="wrap">
<div class="crumbs"><a href="/">Home</a> / {crumb}</div>
<h1>{title}</h1><p>{sub}</p></div></section>'''

def listing_card(l):
    badge = {"sold": ("Sold", "sold"), "under-contract": ("Under Contract", ""), "active": ("For Sale", "")}[l["status"]]
    return f'''<article class="listing reveal">
  <div class="listing-img"><span class="badge {badge[1]}">{badge[0]}</span>
  <img src="/assets/img/{l["img"]}" alt="{e(l["alt"])}" loading="lazy" width="900" height="600"{' style="object-position:'+l["pos"]+'"' if l.get("pos") else ''}></div>
  <div class="listing-body"><div class="listing-price">{l["price"]}</div>
  <div class="listing-addr">{e(l["street"])}</div><div class="listing-city">{e(l["city"])}</div>{('<div class="listing-city" style="margin-top:.35rem">' + e(l["details"]) + '</div>') if l.get("details") else ''}
  <div class="listing-note">{l.get("side","Represented by Shahla Davies")}</div></div></article>'''

def spec_cards(items, link=True):
    out = []
    for s in items:
        out.append(f'''<a class="card reveal" href="/specialties.html#{s["slug"]}">{icon(s["icon"])}
<h3>{s["title"]}</h3><p>{s["short"]}</p><span class="textlink">Learn more</span></a>''')
    return "".join(out)

def comm_photo(c):
    rel = f"/assets/img/communities/{c['slug']}.webp"
    if img_exists(rel):
        return rel, f"{c['name']}, Pennsylvania"
    if c.get("photo"):
        return c["photo"]["url"], c["photo"]["alt"]
    return None, None

def photo_credit(c):
    p = c.get("photo")
    if not p or img_exists(f"/assets/img/communities/{c['slug']}.webp"):
        return ""
    return f'{c["name"]} photo: <a href="{p["link"]}" target="_blank" rel="noopener">{e(p["author"])}, via Wikimedia Commons</a> ({e(p["license"])})'

def credits_block():
    items = [photo_credit(c) for c in COMMUNITIES if photo_credit(c)]
    return ('<p class="photo-credit">' + " · ".join(items) + '</p>') if items else ""

def comm_card(c):
    im = f'<span class="comm-mono" aria-hidden="true">{c["name"][0]}</span>'
    src, alt = comm_photo(c)
    if src:
        im += f'<img src="{src}" alt="{e(alt)}" loading="lazy" onerror="this.remove()">'
    return f'''<a class="comm reveal" href="/communities/{c["slug"]}.html">{im}<span class="comm-frame"></span>
<div class="comm-body"><span>{c["county"]}</span><h3>{c["name"]}</h3><hr class="rule"><span>Explore</span></div></a>'''

def stats_bar():
    tiles = []
    for s in STATS:
        if s["value"] is None:
            continue
        d = s.get("decimals", 0)
        start = f'{s["prefix"]}0{s["suffix"]}'
        tiles.append(f'<div class="stat"><span class="stat-num" data-count="{s["value"]}" data-prefix="{s["prefix"]}" data-suffix="{s["suffix"]}" data-decimals="{d}">{s["prefix"]}{s["value"]}{s["suffix"]}</span><span class="stat-label">{s["label"]}</span></div>')
    return f'<section class="stats" aria-label="Results"><div class="wrap"><div class="stats-grid">{"".join(tiles)}</div></div></section>'

def video_block(dark=False):
    cards = []
    for v in VIDEOS:
        if v["id"]:
            media = f'<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/{e(v["id"])}" title="{e(v["title"])}" loading="lazy" allow="accelerometer; encrypted-media; picture-in-picture" allowfullscreen></iframe></div>'
        else:
            media = '<div class="video"><span class="play"><svg viewBox="0 0 24 24"><path d="M6 4l14 8-14 8z"/></svg></span><span class="soon">Coming soon</span></div>'
        cards.append(f'<div class="reveal">{media}<div class="video-cap"><h3>{v["title"]}</h3><p>{v["text"]}</p></div></div>')
    return f'<div class="grid g3">{"".join(cards)}</div>'

def reviews_block():
    cards = []
    for r in REVIEWS:
        quote = f'<blockquote>“{e(r["text"])}”</blockquote>' if r.get("text") else f'<p class="rv-head">{e(r["where"])}.</p>'
        cards.append(f'''<figure class="review reveal"><div class="stars" aria-label="5 out of 5 stars">★★★★★</div>{quote}
<figcaption><cite>{e(r["name"])}</cite><span class="src">{(e(r["where"]) + " · ") if r.get("text") else ""}{e(r["date"])}</span>
<span class="src">Verified review on <a href="{A["zillow"]}" target="_blank" rel="noopener">Zillow</a></span></figcaption></figure>''')
    cta = f'''<div class="review-cta reveal" style="margin-top:28px"><p class="big"><strong>{RATING["score"]} ★</strong> on Zillow from {RATING["count"]} reviews</p>
<div class="btns" style="justify-content:center"><a class="btn btn-dark" href="{A["zillow"]}" target="_blank" rel="noopener">Read the full reviews</a>
<a class="btn btn-outline" href="{A["google_review"]}" target="_blank" rel="noopener">Leave a Google review</a></div></div>'''
    return f'<div class="grid g2">{"".join(cards)}</div>{cta}'

def market_block():
    M = MARKET
    return f'''<div class="market-grid reveal">
<div class="market-cell"><span class="stat-num">{M["median"]}</span><span class="stat-label">Median sale price</span><small>{M["median_note"]}</small></div>
<div class="market-cell"><span class="stat-num">{M["dom"]}</span><span class="stat-label">Median days on market</span></div>
<div class="market-cell"><span class="stat-num">{M["list_pct"]}</span><span class="stat-label">Of list price received</span></div>
<div class="market-cell"><span class="stat-num">{M["new_listings"]}</span><span class="stat-label">New listings</span></div>
</div><p class="source">Source: {M["source"]}. Figures are region-wide; ask Shahla for numbers on your neighborhood.</p>'''

def faq_block(items):
    rows = "".join(f'<details><summary>{e(q)}</summary><div class="ans"><p>{e(a)}</p></div></details>' for q, a in items)
    return f'<div class="faq">{rows}</div>'

def faq_schema(items):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}

def contact_form(kind="contact", heading="Send a message", button="Send message"):
    interest = ""
    if kind == "contact":
        opts = "".join(f"<option>{o}</option>" for o in ["Buying a home", "Selling a home", "Buying and selling", "Probate or estate sale", "Downsizing / 55+", "Divorce real estate", "VA / military purchase", "Land or building lot", "Relocation", "Something else"])
        interest = f'<div class="full"><label for="f-int">I\'m interested in</label><select id="f-int" name="interest"><option value="">Choose one</option>{opts}</select></div>'
    extra = ""
    if kind == "valuation":
        extra = '''<div class="full"><label for="f-street">Property address</label><input id="f-street" name="street" required autocomplete="street-address"></div>
<div><label for="f-city">City / Township</label><input id="f-city" name="city" autocomplete="address-level2"></div>
<div><label for="f-zip">ZIP</label><input id="f-zip" name="zip" inputmode="numeric" autocomplete="postal-code"></div>
<div><label for="f-beds">Bedrooms</label><input id="f-beds" name="beds" inputmode="numeric"></div>
<div><label for="f-baths">Bathrooms</label><input id="f-baths" name="baths" inputmode="decimal"></div>
<div class="full"><label for="f-time">When might you sell?</label><select id="f-time" name="timeline"><option value="">Choose one</option><option>As soon as possible</option><option>1–3 months</option><option>3–6 months</option><option>6–12 months</option><option>Just curious</option></select></div>'''
    return f'''<form class="form" action="/forms/submit.php" method="post" data-lead-form>
<h3 class="full" style="margin:0 0 .3rem">{heading}</h3>
<input type="hidden" name="form_type" value="{kind}"><input type="hidden" name="page" value="">
<div class="hp" aria-hidden="true"><label for="f-hp-{kind}">Leave blank</label><input id="f-hp-{kind}" name="company_website" tabindex="-1" autocomplete="off"></div>
<div><label for="f-first-{kind}">First name</label><input id="f-first-{kind}" name="first_name" required autocomplete="given-name"></div>
<div><label for="f-last-{kind}">Last name</label><input id="f-last-{kind}" name="last_name" autocomplete="family-name"></div>
<div><label for="f-email-{kind}">Email</label><input id="f-email-{kind}" type="email" name="email" required autocomplete="email"></div>
<div><label for="f-phone-{kind}">Phone</label><input id="f-phone-{kind}" type="tel" name="phone" autocomplete="tel"></div>
{extra}{interest}
<div class="full"><label for="f-msg-{kind}">{'Anything else I should know?' if kind=='valuation' else 'Message'}</label><textarea id="f-msg-{kind}" name="message"></textarea></div>
<p class="full consent">By sending, you agree that Shahla Davies may contact you by phone, text or email about your request. No spam, ever. See the <a href="/privacy.html">privacy policy</a>.</p>
<div class="full"><button class="btn btn-gold" type="submit">{button}</button></div>
<p class="form-status" role="status" aria-live="polite"></p>
</form><script>document.querySelectorAll('input[name="page"]').forEach(function(i){{i.value=location.pathname}})</script>'''

def contact_section(dark=True):
    return f'''<section class="{'sec-navy' if dark else 'sec-cream'}" id="contact"><div class="wrap"><div class="split wide-left">
<div class="contact-box reveal">{contact_form()}</div>
<div class="reveal"><p class="eyebrow">Let's talk</p><h2>Ready when you are.</h2>
<p class="lead">Whether you're months away or ready this week, a quick conversation is the best place to start.</p>
<ul class="contact-list">
<li><span>Cell</span><a href="tel:+1{A["cell"].replace("-","")}">{A["cell"]}</a></li>
<li><span>Office</span><a href="tel:+1{A["office"].replace("-","")}">{A["office"]}</a></li>
<li><span>Email</span><a href="mailto:{A["email"]}">{A["email"]}</a></li>
<li><span>Office address</span>{A["street"]}, {A["city"]}, {A["state"]} {A["zip"]}</li>
</ul></div></div></div></section>'''

def cta_band(title="Thinking about a move?", text="Get a clear plan for your next step, with no pressure and no obligation.", primary=("What's My Home Worth?", "/sell.html#valuation"), secondary=("Search Homes", "/buy.html#search")):
    return f'''<section class="cta-band"><div class="wrap"><p class="eyebrow" style="justify-content:center">Shahla Davies · eXp Realty</p>
<h2>{title}</h2><p>{text}</p><div class="btns"><a class="btn btn-gold" href="{primary[1]}">{primary[0]}</a><a class="btn btn-line" href="{secondary[1]}">{secondary[0]}</a></div></div></section>'''

# ---------------------------------------------------------------- pages
def build_home():
    sold = "".join(listing_card(l) for l in LISTINGS[:3])
    body = f'''
<section class="hero">
  <div class="hero-grid">
    <div class="reveal">
      <p class="eyebrow">Nazareth · Easton · Allentown · Bethlehem</p>
      <h1>Your Lehigh Valley home, <em>handled with strategy and heart.</em></h1>
      <div class="btns"><a class="btn btn-gold" href="/buy.html#search">Search Homes</a><a class="btn btn-line" href="/sell.html#valuation">What's My Home Worth?</a></div>
      <div class="hero-meta"><span>{A["title"]}</span><span>eXp Realty</span><span>{A["team"]}</span></div>
    </div>
    <div class="hero-photo reveal">
      <img src="/assets/img/shahla-davies-lehigh-valley-realtor.webp" alt="Shahla Davies, Lehigh Valley REALTOR, smiling with arms crossed" width="1066" height="1600" fetchpriority="high">
      <div class="hero-tag"><span>Call or text</span><strong>{A["cell"]}</strong><span>Office {A["office"]}</span></div>
    </div>
  </div>
</section>
{stats_bar()}

<section><div class="wrap">
  <div class="sec-head reveal"><p class="eyebrow">How can I help?</p><h2>Real estate for every chapter of life.</h2>
  <p class="lead">Some moves are simple. Many aren't. These are the situations where my experience makes the biggest difference.</p></div>
  <div class="grid g4">{spec_cards(SPECIALTIES[:8])}</div>
</div></section>

<section class="sec-cream"><div class="wrap">
  <div class="sec-head reveal" style="display:flex;justify-content:space-between;align-items:end;max-width:none;gap:2rem;flex-wrap:wrap">
    <div><p class="eyebrow">Recent results</p><h2>Recently <strong>sold.</strong></h2></div>
    <a class="textlink" href="/properties.html">View all properties</a></div>
  <div class="grid g3">{sold}</div>
</div></section>

<section class="sec-navy"><div class="wrap">
  <div class="sec-head reveal"><p class="eyebrow">Video spotlight</p><h2>Home tours &amp; market updates.</h2>
  <p class="lead">Short videos to help you understand the Lehigh Valley market and the homes I represent.</p></div>
  {video_block(True)}
</div></section>

<div class="creds"><div class="wrap"><div class="creds-row reveal">
  <div class="cred"><strong>eXp Realty</strong><span>Brokerage</span></div>
  <div class="cred"><strong>The Eric T. Neith Team</strong><span>Team member</span></div>
  <div class="cred"><strong>The College of William &amp; Mary</strong><span>MBA</span></div>
  <div class="cred"><strong>University of Pittsburgh</strong><span>Graduate</span></div>
  <div class="cred"><strong>22 Years</strong><span>Finance &amp; tech</span></div>
</div></div></div>

<section><div class="wrap"><div class="split">
  <div class="framed reveal"><img src="/assets/img/shahla-davies-stone-farmhouse-steps.webp" alt="Shahla Davies sitting on the stone steps of a historic Lehigh Valley farmhouse" loading="lazy" width="1066" height="1600" style="aspect-ratio:4/5"></div>
  <div class="reveal"><p class="eyebrow">My story</p><h2>A Lehigh Valley native who came home with a business mindset.</h2>
  <p>I grew up in the Lehigh Valley, graduated from the University of Pittsburgh, and earned my MBA at William &amp; Mary. I then spent 22 years in financial services and technology, including time in Silicon Valley.</p>
  <p>Today I bring that experience home. I use data to price and negotiate, plan every step so nothing is left to chance, and stay calm and patient when a move comes with complications, such as an estate, a divorce or a big downsize.</p>
  <hr class="rule"><a class="btn btn-dark" href="/about.html">Meet Shahla</a></div>
</div></div></section>

<section class="sec-cream"><div class="wrap">
  <div class="sec-head center reveal"><p class="eyebrow">Client reviews</p><h2>Trusted by Lehigh Valley families.</h2></div>
  {reviews_block()}
</div></section>

<section class="sec-navy"><div class="wrap">
  <div class="sec-head reveal"><p class="eyebrow">Market snapshot · {MARKET["month"]}</p><h2>The Lehigh Valley market at a glance.</h2></div>
  {market_block()}
</div></section>

<section><div class="wrap">
  <div class="sec-head reveal" style="display:flex;justify-content:space-between;align-items:end;max-width:none;gap:2rem;flex-wrap:wrap">
    <div><p class="eyebrow">Communities</p><h2>Explore where you'll live.</h2></div>
    <a class="textlink" href="/communities.html">All communities</a></div>
  <div class="grid g4">{"".join(comm_card(c) for c in COMMUNITIES)}</div>
  <p class="reveal" style="margin-top:28px;color:var(--muted)">Also serving {ALSO_SERVE}.</p>
  {credits_block()}
</div></section>

<section class="sec-cream"><div class="wrap narrow">
  <div class="sec-head center reveal"><p class="eyebrow">FAQ</p><h2>Questions I hear most.</h2></div>
  <div class="reveal">{faq_block(FAQ)}</div>
</div></section>

{contact_section()}
'''
    page("index.html", "Shahla Davies, REALTOR® | Lehigh Valley Homes for Sale | Nazareth, Easton, Bethlehem, Allentown",
         "Shahla Davies, MBA, REALTOR® with eXp Realty, helps buyers and sellers in Nazareth, Easton, Allentown, Bethlehem and the Lehigh Valley. Free home value, home search and expert guidance.",
         body, active="/", transparent=True, schema=[faq_schema(FAQ)])

def build_about():
    body = page_hero("About", "Meet Shahla Davies", "MBA, REALTOR® with eXp Realty and The Eric T. Neith Team, and a Lehigh Valley native.", "/assets/img/shahla-davies-red-barn.webp") + f'''
<section><div class="wrap"><div class="split wide-left">
<div class="reveal prose"><p class="eyebrow">My story</p><h2 style="margin-top:0">Business experience. Hometown heart.</h2>
<p>I was born and raised in the Lehigh Valley. After graduating from the University of Pittsburgh and earning my MBA at William &amp; Mary's business school, I spent 22 years in financial services and technology, including time in Silicon Valley.</p>
<p>That career taught me to analyze data, manage complex projects and communicate clearly under pressure. Real estate let me use those skills for something more personal: helping people through some of the biggest decisions of their lives, in the place I call home.</p>
<p>Today I live in Upper Nazareth Township and serve buyers and sellers throughout the Lehigh Valley, plus the Poconos and Berks and Bucks counties. I'm proud to be part of The Eric T. Neith Team at eXp Realty.</p>
<h3>What working with me looks like</h3>
<ul class="checks"><li>A written plan for your sale or purchase, with timelines and costs up front</li>
<li>Pricing and offers backed by real market data</li><li>Fast, honest communication by phone, text or email</li>
<li>A trusted network of lenders, inspectors, attorneys, movers and contractors</li>
<li>Extra care for estate, downsizing, divorce and military moves</li></ul>
<div class="btns" style="margin-top:2rem"><a class="btn btn-dark" href="/contact.html">Start a conversation</a><a class="btn btn-outline" href="/specialties.html">See my specialties</a></div></div>
<div class="reveal"><div class="framed"><img src="/assets/img/shahla-davies-realtor-portrait.webp" alt="Portrait of Shahla Davies, MBA, REALTOR" width="1066" height="1600" style="aspect-ratio:4/5"></div></div>
</div></div></section>

<div class="creds"><div class="wrap"><div class="creds-row">
  <div class="cred"><strong>eXp Realty</strong><span>Brokerage</span></div>
  <div class="cred"><strong>The Eric T. Neith Team</strong><span>Team</span></div>
  <div class="cred"><strong>The College of William &amp; Mary</strong><span>MBA</span></div>
  <div class="cred"><strong>Pitt</strong><span>University of Pittsburgh</span></div>
</div></div></div>

<section class="sec-cream"><div class="wrap"><div class="split">
<div class="reveal"><img src="/assets/img/shahla-davies-with-huskies.webp" alt="Illustration of Shahla Davies at her desk with her two huskies" loading="lazy" width="1400" height="933"></div>
<div class="reveal"><p class="eyebrow">Beyond real estate</p><h2>Life at home in Nazareth.</h2>
<p>When I'm not with clients, you'll usually find me out with my two huskies, exploring the trails and small towns that make the Lehigh Valley such a great place to live. I love sharing local favorites with clients who are new to the area.</p></div>
</div></div></section>

<section><div class="wrap">
<div class="sec-head center reveal"><p class="eyebrow">Testimonials</p><h2>What clients say.</h2></div>
{reviews_block()}</div></section>

<section class="sec-navy" id="join"><div class="wrap"><div class="split">
<div class="reveal"><p class="eyebrow">Careers</p><h2>Join eXp Realty with Shahla.</h2>
<p>Are you a licensed agent, or thinking about getting your license? eXp Realty offers agents a cloud-based brokerage, training, and the support of a team. I'm happy to share my experience and introduce you to The Eric T. Neith Team.</p>
<a class="btn btn-gold" href="/contact.html">Ask about joining</a></div>
<div class="reveal"><ul class="checks" style="color:rgba(255,255,255,.85)"><li>Mentoring from an experienced local team</li><li>Training and tools from a national brokerage</li><li>Lead and marketing support</li><li>A collaborative, friendly culture</li></ul></div>
</div></div></section>
{contact_section(dark=False)}'''
    page("about.html", "About Shahla Davies, MBA, REALTOR® | eXp Realty | Lehigh Valley, PA",
         "Meet Shahla Davies: Lehigh Valley native, William & Mary MBA, 22 years in finance and tech, now a REALTOR® with eXp Realty and The Eric T. Neith Team.", body, active="/about.html")

BUY_STEPS = [
    ("Start with a conversation", "We'll talk about what you need, where you want to live, your timeline and your budget, and I'll explain how buying works in Pennsylvania."),
    ("Get pre-approved", "I'll introduce you to trusted local lenders so you know your price range and can make strong offers."),
    ("Tour homes", "I'll set up searches that alert you to new listings, then tour homes with you in person or by video."),
    ("Make a smart offer", "I'll pull recent sales and market data so we can decide on price and terms that win without overpaying."),
    ("Inspections and negotiation", "I'll help you schedule inspections and negotiate repairs or credits based on what we find."),
    ("Closing day", "I'll coordinate with your lender, title company and the seller's agent so closing day is smooth and you get your keys."),
]
SELL_STEPS = [
    ("Home value consultation", "I'll walk through your home and prepare a market analysis based on recent sales, competing listings and your home's updates."),
    ("Prepare to list", "I'll suggest the repairs, cleaning and staging that are worth doing, and connect you with trusted help."),
    ("Professional marketing", "Professional photos, a strong online listing, social media and the reach of eXp Realty put your home in front of buyers."),
    ("Showings and offers", "I'll manage showings, gather feedback and help you compare offers on price, terms and certainty."),
    ("Negotiate and close", "From inspection through appraisal and closing, I'll handle the details and keep you updated at every step."),
]

def steps(items):
    return '<div class="steps">' + "".join(f'<div class="step reveal"><div><h3>{t}</h3><p>{d}</p></div></div>' for t, d in items) + "</div>"

def build_buy():
    body = page_hero("Buy", "Buying a home in the Lehigh Valley", "A clear, data-driven path from your first showing to closing day.", "/assets/img/levee-run-kitchen.webp") + f'''
<section id="search" class="sec-cream"><div class="wrap">
<div class="sec-head reveal"><p class="eyebrow">Search homes</p><h2>Find your next home.</h2>
<p class="lead">Search every home for sale in the Lehigh Valley, updated from the MLS.</p></div>
<div class="idx-slot reveal" id="idx-search">
  <!-- IDX SEARCH: paste the IDX vendor's search widget here (replaces this block). -->
  <h3>Search all Lehigh Valley listings</h3>
  <p style="color:var(--muted);max-width:620px;margin:0 auto 1.6rem">Browse live listings on my eXp Realty home search, or tell me what you're looking for and I'll set up a personalized search that emails you new homes as soon as they hit the market.</p>
  <div class="btns" style="justify-content:center"><a class="btn btn-dark" href="{A["exp_site"]}" target="_blank" rel="noopener">Search homes now</a><a class="btn btn-outline" href="#buyer-form">Set up a custom search</a></div>
</div></div></section>

<section><div class="wrap"><div class="split wide-left" style="align-items:start">
<div><div class="sec-head reveal"><p class="eyebrow">The process</p><h2>How buying works with me.</h2></div>{steps(BUY_STEPS)}</div>
<div class="reveal" style="position:sticky;top:110px"><div class="contact-box" id="buyer-form">{contact_form("buyer", "Tell me what you're looking for", "Start my search")}</div></div>
</div></div></section>

<section class="sec-cream"><div class="wrap">
<div class="sec-head reveal"><p class="eyebrow">Buyer specialties</p><h2>Help for your situation.</h2></div>
<div class="grid g3">{spec_cards([s for s in SPECIALTIES if s["slug"] in ("first-time-buyers","va-military","relocation")])}</div></div></section>
{cta_band("Ready to start your search?", "Call or text " + A["cell"] + " (cell) or " + A["office"] + " (office), or send a message and I'll be in touch.", ("Contact Shahla", "/contact.html"), ("View Communities", "/communities.html"))}'''
    page("buy.html", "Buy a Home in the Lehigh Valley, PA | Shahla Davies, REALTOR®",
         "Search Lehigh Valley homes for sale and buy with confidence. Shahla Davies helps first-time, VA and relocating buyers in Nazareth, Easton, Bethlehem and Allentown.", body, active="/buy.html")

def build_sell():
    body = page_hero("Sell", "Selling your Lehigh Valley home", "Smart pricing, strong marketing and steady guidance from listing to closing.", "/assets/img/garden-view-lane-living-room.webp") + f'''
<section id="valuation" class="sec-cream"><div class="wrap"><div class="split wide-left">
<div class="contact-box reveal">{contact_form("valuation", "What's my home worth?", "Get my home value")}</div>
<div class="reveal"><p class="eyebrow">Free home value</p><h2>Get a real number, not a guess.</h2>
<p class="lead">Online estimates can miss by tens of thousands of dollars. I'll prepare a personal market analysis based on recent sales near you and your home's features.</p>
<ul class="checks"><li>Recent comparable sales in your neighborhood</li><li>Competing active and pending listings</li><li>Updates and improvements that add value</li><li>A suggested list price and net proceeds estimate</li></ul></div>
</div></div></section>

<section><div class="wrap">
<div class="sec-head reveal"><p class="eyebrow">The process</p><h2>How selling works with me.</h2></div>{steps(SELL_STEPS)}</div></section>

<section class="sec-navy"><div class="wrap">
<div class="sec-head reveal"><p class="eyebrow">Market snapshot · {MARKET["month"]}</p><h2>Why now can be a good time to sell.</h2></div>{market_block()}</div></section>

<section><div class="wrap">
<div class="sec-head reveal"><p class="eyebrow">Seller specialties</p><h2>Experience with complex sales.</h2></div>
<div class="grid g4">{spec_cards([s for s in SPECIALTIES if s["slug"] in ("probate-estate","downsizing","divorce","luxury")])}</div></div></section>
{cta_band("Curious what your home would sell for?", "Get a free, no-obligation home value from a local expert.", ("Get My Home Value", "#valuation"), ("Contact Shahla", "/contact.html"))}'''
    page("sell.html", "Sell Your Home in the Lehigh Valley | Free Home Value | Shahla Davies",
         "Find out what your Lehigh Valley home is worth. Free home valuation and expert selling help in Nazareth, Easton, Bethlehem and Allentown from Shahla Davies, eXp Realty.", body, active="/sell.html")

def build_specialties():
    secs = []
    for i, s in enumerate(SPECIALTIES):
        cls = "sec-cream" if i % 2 == 0 else ""
        body = "".join(f"<p>{p}</p>" for p in s["body"])
        pts = "".join(f"<li>{p}</li>" for p in s["points"])
        secs.append(f'''<section class="{cls}" id="{s["slug"]}"><div class="wrap"><div class="split" style="align-items:start">
<div class="reveal">{icon(s["icon"], "icon")}<h2>{s["title"]}</h2>{body}</div>
<div class="reveal"><h4>How I help</h4><ul class="checks">{pts}</ul><a class="btn btn-dark" href="/contact.html">Talk with Shahla</a></div>
</div></div></section>''')
    style = '<style>#main section .icon{width:44px;height:44px;color:var(--gold);margin-bottom:1rem}</style>'
    body = style + page_hero("Specialties", "Specialty real estate services", "Experience and a steady hand for the moves that need more than a sign in the yard.", "/assets/img/downsizing-estate-sales-realtor-lehigh-valley.webp") + "".join(secs) + cta_band()
    page("specialties.html", "Probate, Downsizing, Divorce & VA Real Estate | Lehigh Valley | Shahla Davies",
         "Lehigh Valley REALTOR® for probate and estate sales, downsizing and 55+ moves, divorce real estate, VA buyers, land and building lots, first-time buyers and relocation.", body, active="/specialties.html")

def sold_history():
    import csv
    path = os.path.join(ROOT, "_src", "sold.csv")
    if not os.path.isfile(path):
        return ""
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        return ""
    trs = "".join(f"<tr><td>{e(r['address'])}</td><td>{e(r['city'])}</td><td>{e(r['price'])}</td><td>{e(r['details'])}</td><td>{e(r['side'])}</td></tr>" for r in rows)
    return f'''<section class="sec-cream" id="sales-history"><div class="wrap"><div class="sec-head reveal"><p class="eyebrow">Sales history</p>
<h2>{RATING["sales"]} homes sold.</h2><p class="lead">A record of homes I've helped buyers and sellers close across the Lehigh Valley.</p></div>
<div class="table-wrap reveal"><table class="sold-table"><thead><tr><th>Address</th><th>City</th><th>Price</th><th>Home</th><th>Represented</th></tr></thead><tbody>{trs}</tbody></table></div>
<p class="photo-credit">Showing {len(rows)} of {RATING["sales"]} sales. Source: Zillow and the Greater Lehigh Valley REALTORS® MLS. Information deemed reliable but not guaranteed.</p></div></section>'''

def build_properties():
    groups = [("active", "For sale"), ("under-contract", "Under contract"), ("sold", "Recently sold")]
    secs = []
    for key, title in groups:
        items = [l for l in LISTINGS if l["status"] == key]
        if key == "active" and not items:
            secs.append(f'''<section id="active"><div class="wrap"><div class="sec-head reveal"><p class="eyebrow">Active listings</p><h2>{title}</h2></div>
<div class="idx-slot reveal" id="idx-featured"><!-- IDX FEATURED LISTINGS: paste the IDX vendor's featured-listings widget here. -->
<h3>New listings coming soon</h3><p style="color:var(--muted)">Want to see homes before they hit the market? Let me know what you're looking for.</p>
<div class="btns" style="justify-content:center"><a class="btn btn-dark" href="{A["exp_site"]}" target="_blank" rel="noopener">Search all homes</a><a class="btn btn-outline" href="/contact.html">Get early alerts</a></div></div></div></section>''')
            continue
        if not items:
            continue
        cls = "sec-cream" if key == "under-contract" else ""
        secs.append(f'<section class="{cls}" id="{key}"><div class="wrap"><div class="sec-head reveal"><p class="eyebrow">{title}</p><h2>{title}</h2></div><div class="grid g3">{"".join(listing_card(l) for l in items)}</div></div></section>')
    body = page_hero("Properties", "Properties", f"Recent sales and homes I'm marketing. {RATING['sales']} homes sold to date, from {RATING["range"]}, including {RATING["last12"]} in the last 12 months.") + "".join(secs) + sold_history() + cta_band("Want results like these?", "Find out what your home could sell for in today's market.")
    page("properties.html", "Lehigh Valley Homes for Sale & Recently Sold | Shahla Davies, eXp Realty",
         "See Shahla Davies' active listings, homes under contract and recent sales across the Lehigh Valley, PA.", body, active="/properties.html")

def build_communities():
    body = page_hero("Communities", "Lehigh Valley communities", f"Get to know the towns I serve every day. Also serving {ALSO_SERVE}.") + f'''
<section><div class="wrap"><div class="grid g4">{"".join(comm_card(c) for c in COMMUNITIES)}</div>{credits_block()}</div></section>
<section class="sec-cream"><div class="wrap narrow center reveal"><p class="eyebrow">Beyond the Lehigh Valley</p><h2>Also serving the Poconos, Berks and Bucks.</h2>
<p class="lead">Looking for a mountain getaway, more land, or a commute-friendly spot closer to Philadelphia? I help buyers and sellers in the Poconos and in Berks and Bucks counties too.</p>
<a class="btn btn-dark" href="/contact.html">Ask about an area</a></div></section>'''
    page("communities.html", "Lehigh Valley Communities | Nazareth, Easton, Allentown, Bethlehem | Shahla Davies",
         "Explore Nazareth, Easton, Allentown and Bethlehem, PA: neighborhoods, lifestyle and homes for sale with Lehigh Valley REALTOR® Shahla Davies.", body, active="/communities.html")
    for c in COMMUNITIES:
        bg, _alt = comm_photo(c)
        secs = "".join(f"<h2>{h}</h2><p>{t}</p>" for h, t in c["sections"])
        facts = "".join(f"<div><strong>{a}</strong><span>{b}</span></div>" for a, b in c["facts"])
        others = "".join(f'<li><a href="/communities/{o["slug"]}.html">{o["name"]}</a></li>' for o in COMMUNITIES if o is not c)
        faq = [(f"Do you help buyers and sellers in {c['name']}?", f"Yes. {c['name']} is one of the core communities I serve, and I can share recent sales and neighborhood insight for any street."),
               (f"How do I find out what my {c['name']} home is worth?", "Request a free home value on this site, or call or text " + A["cell"] + " (cell) or " + A["office"] + " (office).")]
        body = page_hero(f'<a href="/communities.html">Communities</a> / {c["name"]}', f'Living in {c["name"]}, PA', c["intro"], bg) + f'''
<section><div class="wrap"><div class="split wide-left" style="align-items:start">
<div class="prose reveal"><p class="eyebrow">{c["tag"]}</p><div class="facts">{facts}</div>{secs}
<h2>Buying or selling in {c["name"]}?</h2><p>I can send you recent sales, set up a search for new {c["name"]} listings, or prepare a free value for your home.</p>
<div class="btns"><a class="btn btn-dark" href="/buy.html#search">Search {c["name"]} homes</a><a class="btn btn-outline" href="/sell.html#valuation">What's my home worth?</a></div>
<h2>Common questions</h2>{faq_block(faq)}</div>
<aside class="reveal" style="position:sticky;top:110px"><div class="contact-box">{contact_form("contact", "Ask about " + c["name"], "Send")}</div>
<h4 style="margin-top:2.4rem">Other communities</h4><ul class="checks">{others}</ul></aside>
</div>{('<p class="photo-credit">' + photo_credit(c) + '</p>') if photo_credit(c) else ''}</div></section>{cta_band()}'''
        page(f"communities/{c['slug']}.html", f"{c['name']}, PA Real Estate & Homes for Sale | Shahla Davies, REALTOR®",
             f"Thinking about {c['name']}, PA? Neighborhoods, lifestyle and homes for sale in {c['name']} with local REALTOR® Shahla Davies of eXp Realty.",
             body, active="/communities.html", schema=[faq_schema(faq)])

def build_resources():
    body = page_hero("Resources", "Market updates & resources", "Local market numbers, video tours and practical guides for buyers and sellers.") + f'''
<section class="sec-navy"><div class="wrap"><div class="sec-head reveal"><p class="eyebrow">Market update · {MARKET["month"]}</p><h2>Lehigh Valley by the numbers.</h2></div>{market_block()}</div></section>
<section><div class="wrap"><div class="split">
<div class="reveal"><p class="eyebrow">Monthly market update</p><h2>Get the numbers every month.</h2>
<p>Each month I share the latest Lehigh Valley figures from Greater Lehigh Valley REALTORS® along with what they mean for buyers and sellers. Ask to join my monthly email newsletter.</p>
<a class="btn btn-dark" href="/contact.html">Subscribe to updates</a></div>
<div class="reveal"><img src="/assets/img/lehigh-valley-market-update-2026.webp" alt="Lehigh Valley real estate market update graphic for May through July 2026" loading="lazy" width="900" height="1600" style="max-height:640px;width:auto;margin:0 auto"></div>
</div></div></section>
<section class="sec-cream"><div class="wrap"><div class="sec-head reveal"><p class="eyebrow">Video tours</p><h2>Watch &amp; learn.</h2></div>{video_block()}</div></section>
<section><div class="wrap"><div class="sec-head reveal"><p class="eyebrow">Guides</p><h2>Helpful guides.</h2></div>
<div class="grid g3">
<a class="card reveal" href="/buy.html">{icon("door")}<h3>Buyer's guide</h3><p>Every step of buying a home in Pennsylvania, explained.</p><span class="textlink">Read</span></a>
<a class="card reveal" href="/sell.html">{icon("home")}<h3>Seller's guide</h3><p>How to price, prepare and market your home.</p><span class="textlink">Read</span></a>
<a class="card reveal" href="/specialties.html#probate-estate">{icon("key")}<h3>Selling an inherited home</h3><p>What executors and families should know.</p><span class="textlink">Read</span></a>
</div></div></section>
<!-- BLOG: new posts will be listed here. -->'''
    page("resources.html", "Lehigh Valley Real Estate Market Updates & Resources | Shahla Davies",
         "Monthly Lehigh Valley real estate market updates, video home tours, and guides for buyers and sellers from REALTOR® Shahla Davies.", body, active="/resources.html")

def build_contact():
    body = page_hero("Contact", "Let's talk about your move", "Call, text, email or send a message. I'll get back to you quickly.") + contact_section(dark=False)
    page("contact.html", "Contact Shahla Davies, REALTOR® | Lehigh Valley, PA | eXp Realty",
         f"Contact Shahla Davies: cell {A['cell']}, office {A['office']}, {A['email']}. Serving Nazareth, Easton, Allentown, Bethlehem and the Lehigh Valley.", body)

def build_misc():
    body = page_hero("Thank you", "Thank you!", "Your message is on its way. I'll be in touch soon.") + f'''
<section><div class="wrap narrow center"><p class="lead">Need me sooner? Call or text {phones_inline()}.</p>
<div class="btns" style="justify-content:center;margin-top:2rem"><a class="btn btn-dark" href="/">Back to home</a><a class="btn btn-outline" href="/communities.html">Explore communities</a></div></div></section>'''
    page("thank-you.html", "Thank You | Shahla Davies, REALTOR®", "Thanks for reaching out to Shahla Davies.", body, noindex=True)

    body = page_hero("Privacy", "Privacy policy", "How information you share on this website is used.") + f'''
<section><div class="wrap narrow prose">
<p>When you submit a form on this website, the information you provide (such as your name, email, phone number, property address and message) is sent to {A["name"]} so she can respond to your request. It may be stored in her customer relationship management system to keep track of your conversation.</p>
<p>Your information is not sold. It may be shared only with service providers who help respond to your request (for example, a lender or title company you ask to be introduced to) or when required by law.</p>
<p>This website may use Google Analytics to understand how visitors use the site. Analytics collects general usage information, such as pages viewed, and does not identify you personally.</p>
<p>You can ask to have your information updated or removed at any time by emailing <a href="mailto:{A["email"]}">{A["email"]}</a> or calling {A["office"]}.</p>
<p>{A["name"]} is a licensed real estate salesperson with {A["brokerage"]}, {A["street"]}, {A["city"]}, {A["state"]} {A["zip"]}, office {A["office"]}.</p>
<p><em>Last updated {date.today().strftime("%B %Y")}.</em></p></div></section>'''
    page("privacy.html", "Privacy Policy | Shahla Davies, REALTOR®", "Privacy policy for toplehighvalleyhomes.com.", body)

    body = page_hero("Not found", "This page has moved.", "The page you're looking for isn't here, but your next home might be.") + '''
<section><div class="wrap narrow center"><div class="btns" style="justify-content:center"><a class="btn btn-dark" href="/">Go to home page</a><a class="btn btn-outline" href="/buy.html#search">Search homes</a></div></div></section>'''
    page("404.html", "Page Not Found | Shahla Davies, REALTOR®", "Page not found.", body, noindex=True)

def build_llms():
    lines = [
        f"# {A['name']}, {A['title']} | {SITE_NAME}",
        "",
        f"> {A['name']} is a REALTOR® with {A['brokerage']} and {A['team']}, helping buyers and sellers in Nazareth, Easton, "
        f"Allentown, Bethlehem and the wider Lehigh Valley, Pennsylvania, plus {ALSO_SERVE}. Lehigh Valley native, MBA from "
        f"The College of William & Mary, 22 years in finance and tech. {RATING['sales']} homes sold, {RATING['score']}-star rating on Zillow.",
        "",
        f"Contact: cell {A['cell']}, office {A['office']}, {A['email']}. Office: {A['street']}, {A['city']}, {A['state']} {A['zip']}.",
        "",
        "## Main pages",
        f"- [Home]({SITE_URL}/): overview, recent sales, reviews, market snapshot, FAQ",
        f"- [About Shahla]({SITE_URL}/about.html): background, credentials, team, joining eXp",
        f"- [Buy a home]({SITE_URL}/buy.html): buyer process and home search",
        f"- [Sell a home]({SITE_URL}/sell.html): seller process and free home value request",
        f"- [Specialties]({SITE_URL}/specialties.html): " + ", ".join(sp["title"] for sp in SPECIALTIES),
        f"- [Properties]({SITE_URL}/properties.html): recently sold homes and sales history",
        f"- [Resources]({SITE_URL}/resources.html): Lehigh Valley market updates and guides",
        f"- [Contact]({SITE_URL}/contact.html): phone, email and message form",
        "",
        "## Communities",
    ] + [f"- [{c['name']}, PA]({SITE_URL}/communities/{c['slug']}.html): {c['intro']}" for c in COMMUNITIES] + [
        "",
        "## Optional",
        f"- [Lehigh Valley market snapshot]({SITE_URL}/resources.html): {MARKET['month']} figures from Greater Lehigh Valley REALTORS®",
        f"- [Zillow profile and reviews]({A['zillow']})",
        f"- [Sitemap]({SITE_URL}/sitemap.xml)",
        "",
    ]
    with open(os.path.join(ROOT, "llms.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

def build_seo():
    urls = "".join(f"<url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in PAGES)
    with open(os.path.join(ROOT, "sitemap.xml"), "w") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    with open(os.path.join(ROOT, "robots.txt"), "w") as f:
        f.write("# Search engines and AI agents are welcome to read this site.\n"
                "# Content signals: allow search indexing and AI answers that cite this site; no AI model training.\n"
                "User-agent: *\n"
                "Content-Signal: search=yes, ai-input=yes, ai-train=no\n"
                "Allow: /\n"
                "Disallow: /forms/\n"
                "Disallow: /_src/\n\n"
                f"Sitemap: {SITE_URL}/sitemap.xml\n")
    build_llms()

if __name__ == "__main__":
    build_home(); build_about(); build_buy(); build_sell(); build_specialties(); build_properties()
    build_communities(); build_resources(); build_contact(); build_misc(); build_seo()
    print(f"Built {len(PAGES)} indexable pages.")
