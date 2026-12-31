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

def google_review_link(text, cls=""):
    """Render the review link only when google_review is set."""
    url = (A.get("google_review") or "").strip()
    if not url:
        return ""
    class_attr = f' class="{cls}"' if cls else ""
    return f'<a{class_attr} href="{e(url)}" target="_blank" rel="noopener">{text}</a>'

def link_districts(text):
    """Link school-district names whose official URL is set. Other text stays plain."""
    if not text:
        return ""
    names = [(name, url.strip()) for name, url in SCHOOL_DISTRICTS if name and (url or "").strip()]
    names.sort(key=lambda item: len(item[0]), reverse=True)
    occupied = [False] * len(text)
    matches = []
    for name, url in names:
        start = 0
        while True:
            i = text.find(name, start)
            if i < 0:
                break
            end = i + len(name)
            before = text[i - 1] if i else ""
            after = text[end] if end < len(text) else ""
            bounded = (not before or not before.isalnum()) and (not after or not after.isalnum())
            if bounded and not any(occupied[i:end]):
                for j in range(i, end):
                    occupied[j] = True
                matches.append((i, end, name, url))
            start = i + 1
    matches.sort()
    out = []
    pos = 0
    for i, j, name, url in matches:
        out.append(e(text[pos:i]))
        out.append(f'<a href="{e(url)}" target="_blank" rel="noopener">{e(name)}</a>')
        pos = j
    out.append(e(text[pos:]))
    return "".join(out)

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

SOCIAL_ICONS = {
 "facebook": '<path d="M14 8h3V4h-3c-2.8 0-4 1.8-4 4.2V10H7v4h3v7h4v-7h3l1-4h-4V8.6c0-.4.2-.6.6-.6z"/>',
 "instagram": '<rect x="3.5" y="3.5" width="17" height="17" rx="5" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="17.2" cy="6.8" r="1.2"/>',
 "linkedin": '<rect x="4" y="9" width="3.4" height="11"/><circle cx="5.7" cy="5.6" r="2"/><path d="M10 9h3.3v1.6c.6-1 1.8-1.9 3.6-1.9 3 0 3.6 2 3.6 4.6V20h-3.4v-5.9c0-1.4-.1-2.9-1.9-2.9s-2.1 1.3-2.1 2.8v6H10z"/>',
 "youtube": '<path d="M21.6 7.2a2.7 2.7 0 0 0-1.9-1.9C18 4.8 12 4.8 12 4.8s-6 0-7.7.5a2.7 2.7 0 0 0-1.9 1.9C2 8.9 2 12 2 12s0 3.1.4 4.8a2.7 2.7 0 0 0 1.9 1.9c1.7.5 7.7.5 7.7.5s6 0 7.7-.5a2.7 2.7 0 0 0 1.9-1.9c.4-1.7.4-4.8.4-4.8s0-3.1-.4-4.8zM10 15.1V8.9l5.2 3.1z"/>',
}

def social_links(cls="social"):
    items = "".join(
        f'<a href="{x["url"]}" target="_blank" rel="noopener" aria-label="{x["name"]}" title="{x["name"]}">'
        f'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">{SOCIAL_ICONS[x["icon"]]}</svg></a>' for x in SOCIAL)
    return f'<div class="{cls}">{items}</div>'

def tel_href(num):
    return "tel:+1" + num.replace("-", "")

def phones_inline(sep=" · "):
    return (f'<a href="{tel_href(A["cell"])}">Cell {A["cell"]}</a>{sep}'
            f'<a href="{tel_href(A["office"])}">Office {A["office"]}</a>')

def header_call():
    """Visible call control. Cell and office stay together."""
    return f'''<div class="header-call" role="group" aria-label="Call Shahla Davies">
  <span class="hc-icon" aria-hidden="true">{icon("phone", "hc-svg")}</span>
  <a href="{tel_href(A["cell"])}" aria-label="Call cell {A["cell"]}"><span class="hc-word">Cell </span>{A["cell"]}</a>
  <a href="{tel_href(A["office"])}" aria-label="Call office {A["office"]}"><span class="hc-word">Office </span>{A["office"]}</a>
</div>'''

# ---------------------------------------------------------------- layout
NAV = [("About", "/about.html"), ("Buy", "/buy.html"), ("Sell", "/sell.html"),
       ("Specialties", "/specialties.html"), ("Properties", "/properties.html"),
       ("Communities", "/communities.html"), ("Blog", "/blog/"), ("Resources", "/resources.html")]

YOUTUBE = [x["url"] for x in SOCIAL if x["icon"] == "youtube"][0]

def lockup():
    return ('<a class="brand lockup" href="/" aria-label="Shahla Davies, eXp Realty, The Eric T. Neith Team, home">'
            '<span class="agent"><span class="brand-name">Shahla Davies</span><span class="brand-sub">MBA, REALTOR®</span></span>'
            '<span class="sep" aria-hidden="true"></span>'
            '<img class="exp" src="/assets/img/logos/exp-eric-t-neith-team.png" alt="eXp Realty and The Eric T. Neith Team" width="415" height="112"></a>')

PRIMARY_NAV = [("Buy", "/buy.html"), ("Sell", "/sell.html"), ("Communities", "/communities.html"), ("Blog", "/blog/"), ("Rockin Rescues", "/rockin-rescues.html")]

def nav_item_label(text, url):
    """Rockin Rescues gets a small paw. The SVG is hidden from screen readers."""
    if url == "/rockin-rescues.html":
        return f'{paw_mark("paw paw-nav")}{text}'
    return text

def drawer():
    def col(title, items):
        links = []
        for t, u in items:
            cls = ' class="nav-rr"' if u == "/rockin-rescues.html" else ""
            links.append(f'<li><a href="{u}"{cls}>{nav_item_label(t, u)}</a></li>')
        return f'<div class="dr-col"><h4>{title}</h4><ul>' + "".join(links) + '</ul></div>'
    explore = [("Home", "/"), ("About Shahla", "/about.html"), ("Properties", "/properties.html"), ("Blog", "/blog/"), ("Rockin Rescues", "/rockin-rescues.html"), ("Resource library", "/resources.html"), ("Contact", "/contact.html")]
    buysell = [("Buy a home", "/buy.html"), ("Search homes", "/buy.html#search"), ("Sell your home", "/sell.html"), ("What's my home worth?", "/sell.html#valuation"), ("Mortgage calculator", "/resources.html#calculator")]
    specs = [(x["title"], f'/specialties.html#{x["slug"]}') for x in SPECIALTIES]
    comms = [(c["name"], f'/communities/{c["slug"]}.html') for c in COMMUNITIES[:6]] + [("All communities", "/communities.html")]
    return f'''<div class="drawer" id="site-drawer" aria-hidden="true">
  <div class="dr-backdrop" data-close></div>
  <aside class="dr-panel" role="dialog" aria-modal="true" aria-label="Site menu">
    <div class="dr-top"><span class="dr-label">Menu</span><button class="dr-close" type="button" aria-label="Close menu" data-close><span></span><span></span></button></div>
    <div class="dr-grid">{col("Explore", explore)}{col("Buy &amp; sell", buysell)}{col("Specialties", specs)}{col("Communities", comms)}</div>
    <div class="dr-foot"><div><span class="dr-label">Call or text</span>
      <a class="dr-phone" href="{tel_href(A["cell"])}">Cell {A["cell"]}</a>
      <a class="dr-phone" href="{tel_href(A["office"])}">Office {A["office"]}</a>
      <a href="mailto:{A["email"]}">{A["email"]}</a></div>{social_links()}</div>
  </aside>
</div>'''

def header(active, transparent):
    def nav_link(t, u):
        current = ' aria-current="page"' if u == active else ""
        cls = ' class="nav-rr"' if u == "/rockin-rescues.html" else ""
        return f'<a href="{u}"{cls}{current}>{nav_item_label(t, u)}</a>'
    links = "".join(nav_link(t, u) for t, u in PRIMARY_NAV)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header light">
  <div class="wrap">
    {lockup()}
    <nav class="nav" id="site-nav" aria-label="Main">
      {links}
      <a class="btn btn-gold" href="/contact.html">Contact</a>
    </nav>
    {header_call()}
    <button class="burger" type="button" aria-expanded="false" aria-controls="site-drawer" aria-label="Open menu"><span></span><span></span><span></span></button>
  </div>
</header>
{drawer()}'''

def footer():
    comm = "".join(f'<li><a href="/communities/{c["slug"]}.html">{c["name"]}</a></li>' for c in COMMUNITIES[:5])
    spec = "".join(f'<li><a href="/specialties.html#{s["slug"]}">{s["title"]}</a></li>' for s in SPECIALTIES[:5])
    review = google_review_link("Leave a Google review")
    review_li = f"<li>{review}</li>" if review else ""
    return f'''<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div class="foot-brand">
        <a class="brand" href="/"><span class="brand-name">Shahla Davies</span><span class="brand-sub">{A["title"]} · eXp Realty · {A["team"]}</span></a>
        <p>Lehigh Valley native, MBA, and REALTOR® helping buyers and sellers across Nazareth, Easton, Allentown, Bethlehem and beyond.</p>
        {social_links()}
      </div>
      <div><h4>Communities</h4><ul>{comm}<li><a href="/communities.html">All areas</a></li></ul></div>
      <div><h4>Specialties</h4><ul>{spec}</ul></div>
      <div><h4>Contact</h4><ul class="foot-contact">
        <li><a href="{tel_href(A["cell"])}">Cell: {A["cell"]}</a></li>
        <li><a href="{tel_href(A["office"])}">Office: {A["office"]}</a></li>
        <li><a href="mailto:{A["email"]}">{A["email"]}</a></li>
        <li>{A["street"]}<br>{A["city"]}, {A["state"]} {A["zip"]}</li>
        <li><a href="{A["zillow"]}" target="_blank" rel="noopener">Reviews on Zillow</a></li>
        {review_li}
      </ul></div>
    </div>
    <div class="legal">
      {EHO}
      <div>
        <p><strong>{A["name"]}, {A["title"]}</strong> · {A["team"]} · <strong>{A["brokerage"]}</strong> · Brokerage office {A["office"]}. {A["street"]}, {A["city"]}, {A["state"]} {A["zip"]}.</p>
        <p>Equal Housing Opportunity. REALTOR® is a registered collective membership mark of the National Association of REALTORS®. Information on this website is deemed reliable but not guaranteed and should be independently verified. Listing photos and details shown for marketing of homes Shahla represented; sales data from public records and Zillow.</p>
        <p>© <span data-year>{date.today().year}</span> {A["name"]} · <a href="/privacy-policy">Privacy Policy</a> · <a href="/terms">Terms</a> · <a href="/sitemap.xml">Sitemap</a></p>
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
        "telephone": ["+1-" + A["cell"], "+1-" + A["office"]], "email": A["email"],
        "address": {"@type": "PostalAddress", "streetAddress": A["street"], "addressLocality": A["city"],
                    "addressRegion": A["state"], "postalCode": A["zip"], "addressCountry": "US"},
        "areaServed": [{"@type": "City", "name": f"{c['name']}, PA"} for c in COMMUNITIES] +
                      [{"@type": "Place", "name": "Lehigh Valley, PA"}],
        "parentOrganization": {"@type": "RealEstateAgent", "name": A["brokerage"], "telephone": "+1-" + A["office"]},
        "sameAs": [A["exp_site"], A["google_profile"], A["zillow"]] + [x["url"] for x in SOCIAL],
        "knowsAbout": [s["title"] for s in SPECIALTIES],
    }

def page(path, title, desc, body, active="", transparent=False, schema=None, img="/assets/img/og-shahla-davies.jpg", noindex=False, canonical=None, body_attr=""):
    if len(title) > 60:
        raise SystemExit(f"Title is {len(title)} characters (keep it at 60 or under): {title}")
    if canonical:
        url = canonical if canonical.startswith("http") else SITE_URL + (canonical if canonical.startswith("/") else "/" + canonical)
    else:
        url = SITE_URL + ("/" if path == "index.html" else "/" + (path[:-10] if path.endswith("/index.html") else path))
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
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Manrope:wght@300;400;500;600;700;800&display=swap">
<link rel="stylesheet" href="{depth_css}?v={VERSION}">
{gsc}{ga}{ld}
</head>
<body{body_attr}>
<div class="progress" aria-hidden="true"><span></span></div>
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
def page_hero(crumb, title, sub="", bg=None):
    bgdiv = f'<img class="bg kb" src="{bg}" alt="" onerror="this.remove()">' if bg else ""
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
    im = f'<span class="comm-mono" aria-hidden="true">{c["name"].replace("The ","")[0]}</span>'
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
    google_btn = google_review_link("Leave a Google review", "btn btn-outline")
    cta = f'''<div class="review-cta reveal" style="margin-top:28px"><p class="big"><strong>{RATING["score"]} ★</strong> on Zillow from {RATING["count"]} reviews</p>
<div class="btns" style="justify-content:center"><a class="btn btn-dark" href="{A["zillow"]}" target="_blank" rel="noopener">Read the full reviews</a>
{google_btn}</div></div>'''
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
<div class="full"><label for="f-time">When might you sell?</label><select id="f-time" name="timeline"><option value="">Choose one</option><option>As soon as possible</option><option>1 to 3 months</option><option>3 to 6 months</option><option>6 to 12 months</option><option>Just curious</option></select></div>'''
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
<fieldset class="full consent">
<legend>Optional. Leave these unchecked if you do not want email or texts.</legend>
<label class="check" for="f-consent-email-{kind}"><input id="f-consent-email-{kind}" type="checkbox" name="consent_email" value="yes"> <span>Shahla Davies may email me about this request.</span></label>
<label class="check" for="f-consent-sms-{kind}"><input id="f-consent-sms-{kind}" type="checkbox" name="consent_sms" value="yes"> <span>Shahla Davies may text me about this request. Message frequency varies. Msg &amp; data rates may apply. Reply STOP to opt out. Reply HELP for help. Consent is not a condition of purchase. <a href="/privacy-policy">Privacy policy</a> and <a href="/terms">terms</a>.</span></label>
</fieldset>
<div class="full"><button class="btn btn-gold" type="submit">{button}</button></div>
<p class="form-status" role="status" aria-live="polite"></p>
</form><script>document.querySelectorAll('input[name="page"]').forEach(function(i){{i.value=location.pathname}})</script>'''

def contact_section(dark=True):
    return f'''<section class="{'sec-navy' if dark else 'sec-cream'}" id="contact"><div class="wrap"><div class="split wide-left">
<div class="contact-box reveal">{contact_form()}</div>
<div class="reveal"><p class="eyebrow">Let's talk</p><h2>Ready when you are.</h2>
<p class="lead">Whether you're months away or ready this week, a quick conversation is the best place to start.</p>
<ul class="contact-list">
<li><span>Cell</span><a href="{tel_href(A["cell"])}">{A["cell"]}</a></li>
<li><span>Office</span><a href="{tel_href(A["office"])}">{A["office"]}</a></li>
<li><span>Email</span><a href="mailto:{A["email"]}">{A["email"]}</a></li>
<li><span>Office address</span>{A["street"]}, {A["city"]}, {A["state"]} {A["zip"]}</li>
<li><span>Follow along</span>{social_links("social social-inline")}</li>
</ul></div></div></div></section>'''

def cta_band(title="Thinking about a move?", text="Get a clear plan for your next step, with no pressure and no obligation.", primary=("What's My Home Worth?", "/sell.html#valuation"), secondary=("Search Homes", "/buy.html#search")):
    return f'''<section class="cta-band"><img class="bg kb" src="/assets/img/garden-view-lane-living-room.webp" alt="" loading="lazy"><div class="wrap"><p class="eyebrow" style="justify-content:center">Shahla Davies · eXp Realty</p>
<h2>{title}</h2><p>{text}</p><div class="btns"><a class="btn btn-gold" href="{primary[1]}">{primary[0]}</a><a class="btn btn-line" href="{secondary[1]}">{secondary[0]}</a></div></div></section>'''

def marquee():
    names = [c["name"] for c in COMMUNITIES] + ["Berks County", "Bucks County"]
    row = "".join(f"<span>{e(n)}</span>" for n in names)
    return f'<div class="marquee" aria-hidden="true"><div class="marquee-track">{row}{row}</div></div>'

GALLERY = [
    ("garden-view-lane-sunroom.webp", "Sunroom with vaulted ceiling and arched window", "tall"),
    ("levee-run-kitchen.webp", "White kitchen with granite island", ""),
    ("sold-willow-street-coplay-pa.webp", "Brick ranch home in Coplay", ""),
    ("sold-5229-garden-view-lane-macungie-pa.webp", "Twin home with two-car garage in Macungie", ""),
    ("garden-view-lane-living-room.webp", "Open dining and living room with vaulted ceiling", "wide"),
    ("sold-435-levee-run-northampton-pa.webp", "Townhome in Northampton", ""),
]

def gallery():
    items = "".join(f'<figure class="g-item {cls} reveal"><img src="/assets/img/{f}" alt="{e(alt)}" loading="lazy"></figure>' for f, alt, cls in GALLERY)
    return f'''<section class="gallery-sec"><div class="wrap">
<div class="sec-head reveal" style="display:flex;justify-content:space-between;align-items:end;max-width:none;gap:2rem;flex-wrap:wrap">
<div><p class="eyebrow">Portfolio</p><h2>Inside homes I've <em>represented.</em></h2></div><a class="textlink" href="/properties.html">View properties</a></div>
<div class="gallery">{items}</div></div></section>'''

# ---------------------------------------------------------------- pages
def build_home():
    sold = "".join(listing_card(l) for l in LISTINGS[:3])
    body = f'''
<section class="hero">
  <img class="home-logo" src="/assets/img/logos/shahla-davies-logo.webp" alt="Shahla Davies logo, with a signature script, a roofline, and a paw print" width="800" height="800">
  <div class="hero-grid">
    <div class="hero-copy">
      <p class="eyebrow">Nazareth · Easton · Allentown · Bethlehem</p>
      <h1>Your Lehigh Valley home, <em>handled with strategy and heart.</em></h1>
      <div class="btns"><a class="btn btn-gold" href="/buy.html#search">Search Homes</a><a class="btn btn-line" href="/sell.html#valuation">What's My Home Worth?</a></div>
      <div class="hero-meta"><span>{A["title"]}</span><span>eXp Realty</span><span>{A["team"]}</span></div>
    </div>
    <div class="hero-photo">
      <img src="/assets/img/shahla-davies-lehigh-valley-realtor.webp" alt="Shahla Davies, Lehigh Valley REALTOR, smiling with arms crossed" width="1066" height="1600" fetchpriority="high">
      <div class="hero-tag"><span>Call or text</span><a href="{tel_href(A["cell"])}"><strong>Cell {A["cell"]}</strong></a><a href="{tel_href(A["office"])}"><span>Office {A["office"]}</span></a></div>
    </div>
  </div>
</section>
{stats_bar()}
{marquee()}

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
{gallery()}

<section class="sec-navy"><div class="wrap"><div class="split">
  <div class="reveal"><p class="eyebrow">Video</p><h2>Home tours &amp; market updates on <strong>YouTube.</strong></h2>
  <p class="lead">Short videos on Lehigh Valley homes, neighborhoods and the local market.</p>
  <div class="btns"><a class="btn btn-gold" href="{YOUTUBE}" target="_blank" rel="noopener">Watch on YouTube</a><a class="btn btn-line" href="{YOUTUBE}?sub_confirmation=1" target="_blank" rel="noopener">Subscribe</a></div></div>
  <div class="reveal"><a class="yt-card" href="{YOUTUBE}" target="_blank" rel="noopener" aria-label="Watch Shahla Davies on YouTube">
    <img src="/assets/img/shahla-davies-green-barn.webp" alt="Shahla Davies" loading="lazy"><span class="yt-play"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4.5v15l12-7.5z"/></svg></span>
    <span class="yt-cap">Watch on YouTube</span></a>{social_links("social")}</div>
</div></div></section>

<section class="sec-cream" id="home-value"><div class="wrap"><div class="split wide-left">
  <div class="contact-box reveal">{contact_form("valuation", "What's my home worth?", "Get my home value")}</div>
  <div class="reveal"><p class="eyebrow">Free home value</p><h2>Thinking of selling? Start with <strong>a real number.</strong></h2>
  <p class="lead">I'll prepare a personal market analysis using recent sales near you, competing listings and your home's updates. No obligation.</p>
  <ul class="checks"><li>Comparable sales on and around your street</li><li>A suggested list price and net proceeds estimate</li><li>Advice on which updates are worth doing</li></ul></div>
</div></div></section>

<div class="creds"><div class="wrap"><div class="creds-row reveal">
  <div class="cred"><strong>eXp Realty</strong><span>Brokerage</span></div>
  <div class="cred"><strong>The Eric T. Neith Team</strong><span>Team member</span></div>
  <div class="cred"><strong>The College of William &amp; Mary</strong><span>MBA</span></div>
  <div class="cred"><strong>University of Pittsburgh</strong><span>Graduate</span></div>
  <div class="cred"><strong>22 Years</strong><span>Finance &amp; tech</span></div>
</div></div></div>

<section><div class="wrap"><div class="split">
  <div class="layered reveal"><img class="l-main" src="/assets/img/shahla-davies-stone-farmhouse-steps.webp" alt="Shahla Davies sitting on the stone steps of a historic Lehigh Valley farmhouse" loading="lazy" width="1066" height="1600">
    <img class="l-sub" src="/assets/img/shahla-davies-red-barn.webp" alt="Shahla Davies leaning against a red barn wall" loading="lazy" width="1066" height="1600"></div>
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
  <div class="grid g4">{"".join(comm_card(c) for c in COMMUNITIES[:4])}</div>
  <p class="reveal" style="margin-top:28px;color:var(--muted)">Plus {", ".join(c["name"] for c in COMMUNITIES[4:])}, and Berks and Bucks counties. <a class="textlink" href="/communities.html">See all communities</a></p>
  {credits_block()}
</div></section>

<section class="sec-cream"><div class="wrap narrow">
  <div class="sec-head center reveal"><p class="eyebrow">FAQ</p><h2>Questions I hear most.</h2></div>
  <div class="reveal">{faq_block(FAQ)}</div>
</div></section>

{contact_section()}
'''
    page("index.html", "Lehigh Valley Homes for Sale | Shahla Davies, REALTOR®",
         "Shahla Davies, MBA, REALTOR® with eXp Realty, helps buyers and sellers in Nazareth, Easton, Allentown, Bethlehem and the Lehigh Valley. Free home value, home search and expert guidance.",
         body, active="/", transparent=True, schema=[faq_schema(FAQ)])

def build_about():
    body = page_hero("About", "Meet Shahla Davies", "MBA, REALTOR® with eXp Realty and The Eric T. Neith Team, and a Lehigh Valley native.", "/assets/img/shahla-davies-red-barn.webp") + f'''
<section><div class="wrap"><div class="split wide-left">
<div class="reveal prose"><p class="eyebrow">My story</p><h2 style="margin-top:0">Business experience. Hometown heart.</h2>
<p>I was born and raised in the Lehigh Valley. After graduating from the University of Pittsburgh and earning my MBA at William &amp; Mary's business school, I spent 22 years in financial services and technology, including time in Silicon Valley.</p>
<p>That career taught me to analyze data, manage complex projects and communicate clearly under pressure. Real estate let me use those skills for something more personal: helping people through some of the biggest decisions of their lives, in the place I call home.</p>
<p>Today I live in Catasauqua and serve buyers and sellers throughout the Lehigh Valley, plus the Poconos and Berks and Bucks counties. I'm proud to be part of The Eric T. Neith Team at eXp Realty.</p>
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
<div class="reveal"><p class="eyebrow">Beyond real estate</p><h2>Life at home in Catasauqua.</h2>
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
    page("about.html", "About Shahla Davies, MBA, REALTOR® | eXp Realty",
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
{cta_band("Ready to start your search?", "Call or text <a href=\"" + tel_href(A["cell"]) + "\">" + A["cell"] + "</a> (cell) or <a href=\"" + tel_href(A["office"]) + "\">" + A["office"] + "</a> (office), or send a message and I'll be in touch.", ("Contact Shahla", "/contact.html"), ("View Communities", "/communities.html"))}'''
    page("buy.html", "Buy a Lehigh Valley Home | Shahla Davies, REALTOR®",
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
    page("sell.html", "Sell Your Home | Free Home Value | Shahla Davies",
         "Find out what your Lehigh Valley home is worth. Free home valuation and expert selling help in Nazareth, Easton, Bethlehem and Allentown from Shahla Davies, eXp Realty.", body, active="/sell.html")

def guide_link(slug):
    p = next((q for q in load_posts() if q.get("specialty") == slug), None)
    return f'<a class="btn btn-outline" href="/blog/{p["slug"]}.html">Read the guide</a>' if p else ""

DISCLAIMER = ('<div class="prose post-content"><p><em>This page is general information, not legal or financial advice. '
              'Please talk with an attorney, CPA, or lender as appropriate for your situation.</em></p></div>')

def build_specialties():
    secs = []
    for i, s in enumerate(SPECIALTIES):
        cls = "sec-cream" if i % 2 == 0 else ""
        body = "".join(f"<p>{p}</p>" for p in s["body"])
        pts = "".join(f"<li>{p}</li>" for p in s["points"])
        note = DISCLAIMER if s["slug"] in ("probate-estate", "divorce") else ""
        secs.append(f'''<section class="{cls}" id="{s["slug"]}"><div class="wrap">{note}<div class="split" style="align-items:start">
<div class="reveal">{icon(s["icon"], "icon")}<h2>{s["title"]}</h2>{body}</div>
<div class="reveal"><h4>How I help</h4><ul class="checks">{pts}</ul><div class="btns"><a class="btn btn-dark" href="/contact.html">Talk with Shahla</a>{guide_link(s["slug"])}</div></div>
</div></div></section>''')
    style = '<style>#main section .icon{width:44px;height:44px;color:var(--gold);margin-bottom:1rem}</style>'
    body = style + page_hero("Specialties", "Specialty real estate services", "Experience and a steady hand for the moves that need more than a sign in the yard.", "/assets/img/downsizing-estate-sales-realtor-lehigh-valley.webp") + "".join(secs) + cta_band()
    page("specialties.html", "Probate, Downsizing, Divorce and VA | Shahla Davies",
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
    body = page_hero("Properties", "Properties", bg="/assets/img/sold-5229-garden-view-lane-macungie-pa.webp", sub=f"Recent sales and homes I'm marketing. {RATING['sales']} homes sold to date, from {RATING["range"]}, including {RATING["last12"]} in the last 12 months.") + "".join(secs) + sold_history() + cta_band("Want results like these?", "Find out what your home could sell for in today's market.")
    page("properties.html", "Lehigh Valley Homes for Sale and Sold | Shahla Davies",
         "See Shahla Davies' active listings, homes under contract and recent sales across the Lehigh Valley, PA.", body, active="/properties.html")

def build_communities():
    body = page_hero("Communities", "Lehigh Valley communities", f"Get to know the towns I serve every day. Also serving {ALSO_SERVE}.", COMMUNITIES[3]["photo"]["url"]) + f'''
<section><div class="wrap"><div class="grid g4">{"".join(comm_card(c) for c in COMMUNITIES)}</div>{credits_block()}</div></section>
<section class="sec-cream"><div class="wrap narrow center reveal"><p class="eyebrow">Beyond the Lehigh Valley</p><h2>Also serving Berks and Bucks counties.</h2>
<p class="lead">Looking for more land or a commute-friendly spot closer to Philadelphia? I help buyers and sellers in Berks and Bucks counties too. Don't see your town? Just ask.</p>
<a class="btn btn-dark" href="/contact.html">Ask about an area</a></div></section>'''
    page("communities.html", "Lehigh Valley Communities | Shahla Davies, REALTOR®",
         "Explore Nazareth, Easton, Allentown and Bethlehem, PA: neighborhoods, lifestyle and homes for sale with Lehigh Valley REALTOR® Shahla Davies.", body, active="/communities.html")
    for c in COMMUNITIES:
        bg, _alt = comm_photo(c)
        secs = "".join(f"<h2>{h}</h2><p>{t}</p>" for h, t in c["sections"])
        facts = "".join(
            f"<div><strong>{link_districts(a) if b == 'School district' else a}</strong><span>{b}</span></div>"
            for a, b in c["facts"])
        others = "".join(f'<li><a href="/communities/{o["slug"]}.html">{o["name"]}</a></li>' for o in COMMUNITIES if o is not c)
        faq = [(f"Do you help buyers and sellers in {c['name']}?", f"Yes. {c['name']} is one of the core communities I serve, and I can share recent sales and neighborhood insight for any street."),
               (f"How do I find out what my {c['name']} home is worth?", "Request a free home value on this site, or call or text " + A["cell"] + " (cell) or " + A["office"] + " (office).")]
        body = page_hero(f'<a href="/communities.html">Communities</a> / {c["name"]}', f'Living in {c["name"]}{"" if c["slug"]=="poconos" else ", PA"}', c["intro"], bg) + f'''
<section><div class="wrap"><div class="split wide-left" style="align-items:start">
<div class="prose reveal"><p class="eyebrow">{c["tag"]}</p><div class="facts">{facts}</div>{secs}
<h2>Schools</h2><p>{link_districts(c.get("schools_text",""))}</p>
<h2>Map</h2><div class="map-wrap"><iframe title="Map of {e(c["name"])}" src="https://maps.google.com/maps?q={c.get("map", c["name"] + ", PA").replace(" ","+")}&z=12&output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
<h2>Buying or selling in {c["name"]}?</h2><p>I can send you recent sales, set up a search for new {c["name"]} listings, or prepare a free value for your home.</p>
<div class="btns"><a class="btn btn-dark" href="/buy.html#search">Search {c["name"]} homes</a><a class="btn btn-outline" href="/sell.html#valuation">What's my home worth?</a></div>
<h2>Common questions</h2>{faq_block(faq)}</div>
<aside class="reveal" style="position:sticky;top:110px"><div class="contact-box">{contact_form("contact", "Ask about " + c["name"], "Send")}</div>
<h4 style="margin-top:2.4rem">Other communities</h4><ul class="checks">{others}</ul></aside>
</div>{('<p class="photo-credit">' + photo_credit(c) + '</p>') if photo_credit(c) else ''}</div></section>{cta_band()}'''
        page(f"communities/{c['slug']}.html", f"{c['name']}, PA Homes for Sale | Shahla Davies",
             f"Thinking about {c['name']}, PA? Neighborhoods, lifestyle and homes for sale in {c['name']} with local REALTOR® Shahla Davies of eXp Realty.",
             body, active="/communities.html", schema=[faq_schema(faq)])

CHECKLISTS = [
    {"slug": "executor-home-sale-checklist", "title": "Executor's Home-Sale Checklist",
     "desc": "Every step to sell an inherited home in Pennsylvania, from Letters Testamentary to closing.", "specialty": "probate-estate",
     "groups": [
        ("Before you list", ["Obtain Letters Testamentary or Letters of Administration from the county Register of Wills",
                              "Notify the homeowner's insurance company that the home is vacant",
                              "Keep heat, water and electricity on", "Change the locks and track who has keys",
                              "Gather the deed, mortgage statements, tax bills and repair records",
                              "Talk with the estate attorney about inheritance tax timing"]),
        ("Prepare the house", ["Set aside family keepsakes and important papers", "Schedule an estate sale, donation pickups or a clean-out crew",
                                "Decide with the heirs: sell as-is or make light updates", "Get a market analysis from a local REALTOR®"]),
        ("List and sell", ["Agree on a list price with all decision-makers", "Ask your attorney which disclosure rules apply to the estate",
                            "Share updates with every heir after showings and offers", "Coordinate the closing with the attorney and title company",
                            "Make sure proceeds go to the estate account"]),
     ]},
    {"slug": "downsizing-planner", "title": "Downsizing Planner",
     "desc": "A step-by-step plan for right-sizing, from choosing your next home to moving day.", "specialty": "downsizing",
     "groups": [
        ("Decide what you want", ["List must-haves: one-floor living, garage, yard size, location", "Decide how close you want to be to family and doctors",
                                   "Compare 55+ communities, townhomes and ranch homes", "Ask about HOA fees, what they cover and the rules"]),
        ("Plan the money and timing", ["Get a home value for your current house", "Talk with a lender about sell-first, buy-first or bridge options",
                                        "Set a target move month", "Plan for moving, cleaning and any repairs before listing"]),
        ("Sort and move", ["Measure your new rooms and choose the furniture that fits", "Offer keepsakes to family",
                            "Book an estate sale, consignment or donation pickups", "Hire movers or a senior move manager",
                            "Forward mail and update accounts"]),
     ]},
]

def build_checklists():
    for c in CHECKLISTS:
        groups = "".join(f'<h2>{g}</h2><ul class="check-list">' + "".join(f'<li><label><input type="checkbox"> <span>{e(i)}</span></label></li>' for i in items) + "</ul>" for g, items in c["groups"])
        body = page_hero(f'<a href="/resources.html">Resources</a> / Checklist', c["title"], c["desc"]) + f'''
<section><div class="wrap narrow prose"><div class="btns no-print" style="margin-bottom:2rem"><button class="btn btn-dark" type="button" onclick="window.print()">Print this checklist</button><a class="btn btn-outline" href="/contact.html">Get help with your move</a></div>
{groups}
<p class="print-foot">{A["name"]}, {A["title"]} · {A["brokerage"]} · Cell <a href="{tel_href(A["cell"])}">{A["cell"]}</a> · Office <a href="{tel_href(A["office"])}">{A["office"]}</a> · <a href="mailto:{A["email"]}">{A["email"]}</a> · toplehighvalleyhomes.com</p>
<p><em>General information, not legal or financial advice.</em></p></div></section>{cta_band()}'''
        short = {"executor-home-sale-checklist": "Executor Home-Sale Checklist | Shahla Davies",
                 "downsizing-planner": "Downsizing Planner | Shahla Davies, REALTOR®"}
        page(f"resources/{c['slug']}.html", short.get(c["slug"], f"{c['title']} | Shahla Davies"), c["desc"], body, active="/resources.html", body_attr=' data-track="checklist"')

def build_resources():
    build_checklists()
    posts = load_posts()
    articles = "".join(f'<a class="lib-item reveal" href="/blog/{p["slug"]}.html"><span class="post-cat">Article · {e(p["category"])}</span><h4>{e(p["title"])}</h4><span class="textlink">Read</span></a>' for p in posts)
    lists = "".join(f'<a class="lib-item reveal" href="/resources/{c["slug"]}.html"><span class="post-cat">Printable checklist</span><h4>{c["title"]}</h4><p>{c["desc"]}</p><span class="textlink">Open</span></a>' for c in CHECKLISTS)
    body = page_hero("Resources", "Resource library", "Articles, checklists, tools and market updates for Lehigh Valley buyers and sellers, all in one place.", "/assets/img/garden-view-lane-sunroom.webp") + f'''
<section><div class="wrap">
<div class="lib-nav reveal"><a href="#articles">Articles</a><a href="#checklists">Checklists</a><a href="#calculator">Mortgage calculator</a><a href="#market">Market update</a><a href="#video">Video</a><a href="#newsletter">Newsletter</a></div>
<div id="articles" class="lib-group"><div class="sec-head reveal"><p class="eyebrow">Articles</p><h2>Guides for life's big moves.</h2></div><div class="grid g2">{articles}</div>
<p style="margin-top:24px"><a class="textlink" href="/blog/">All blog articles</a></p></div>
<div id="checklists" class="lib-group"><div class="sec-head reveal"><p class="eyebrow">Checklists</p><h2>Printable checklists.</h2></div><div class="grid g2">{lists}</div></div>
<div class="lib-group"><div class="sec-head reveal"><p class="eyebrow">Step-by-step</p><h2>Buying &amp; selling guides.</h2></div><div class="grid g3">
<a class="card reveal" href="/buy.html">{icon("door")}<h3>Buyer's guide</h3><p>Every step of buying a home in Pennsylvania, explained.</p><span class="textlink">Read</span></a>
<a class="card reveal" href="/sell.html">{icon("home")}<h3>Seller's guide</h3><p>How to price, prepare and market your home.</p><span class="textlink">Read</span></a>
<a class="card reveal" href="/communities.html">{icon("map")}<h3>Community guides</h3><p>{len(COMMUNITIES)} Lehigh Valley and Pocono communities with schools and maps.</p><span class="textlink">Explore</span></a>
</div></div>
</div></section>

<section class="sec-cream" id="calculator"><div class="wrap"><div class="split" style="align-items:start">
<div class="reveal"><p class="eyebrow">Tool</p><h2>Mortgage payment calculator.</h2>
<p class="lead">Estimate a monthly payment, including principal, interest, property taxes and insurance. Your lender will give you exact numbers.</p>
<p class="photo-credit">Estimates only. Does not include PMI, HOA fees or VA funding fees. Rates and taxes vary.</p></div>
<div class="contact-box reveal"><form class="form calc" id="mortgage-calc" onsubmit="return false">
<div><label for="c-price">Home price ($)</label><input id="c-price" type="number" value="389500" min="0" step="1000"></div>
<div><label for="c-down">Down payment (%)</label><input id="c-down" type="number" value="10" min="0" max="100" step="0.5"></div>
<div><label for="c-rate">Interest rate (%)</label><input id="c-rate" type="number" value="6.5" min="0" step="0.05"></div>
<div><label for="c-term">Loan term (years)</label><select id="c-term"><option>30</option><option>20</option><option>15</option></select></div>
<div><label for="c-tax">Property tax ($/year)</label><input id="c-tax" type="number" value="6000" min="0" step="100"></div>
<div><label for="c-ins">Home insurance ($/year)</label><input id="c-ins" type="number" value="1400" min="0" step="50"></div>
<div class="full calc-out" aria-live="polite"><span>Estimated monthly payment</span><strong id="c-total">$0</strong><small id="c-break"></small></div>
</form></div></div></div></section>
<script>
(function(){{var f=document.getElementById('mortgage-calc');if(!f)return;function n(id){{return parseFloat(document.getElementById(id).value)||0}}
function fmt(v){{return '$'+Math.round(v).toLocaleString('en-US')}}
function run(){{var P=n('c-price')*(1-n('c-down')/100),r=n('c-rate')/1200,m=n('c-term')*12;var pi=r>0?P*r/(1-Math.pow(1+r,-m)):P/m;var t=n('c-tax')/12,i=n('c-ins')/12;
document.getElementById('c-total').textContent=fmt(pi+t+i);document.getElementById('c-break').textContent='Principal & interest '+fmt(pi)+' · Taxes '+fmt(t)+' · Insurance '+fmt(i)+' · Loan amount '+fmt(P);}}
f.addEventListener('input',run);run();}})();
</script>

<section class="sec-navy" id="market"><div class="wrap"><div class="sec-head reveal"><p class="eyebrow">Market update · {MARKET["month"]}</p><h2>Lehigh Valley by the numbers.</h2></div>{market_block()}</div></section>

<section id="video"><div class="wrap"><div class="split">
<div class="reveal"><p class="eyebrow">Video</p><h2>Watch on YouTube.</h2><p class="lead">Home tours, market updates and neighborhood videos.</p>
<a class="btn btn-dark" href="{YOUTUBE}" target="_blank" rel="noopener">Visit my YouTube channel</a></div>
<div class="reveal">{social_links("social social-big social-light")}</div></div></div></section>

<section class="sec-cream" id="newsletter"><div class="wrap"><div class="split wide-left">
<div class="contact-box reveal"><form class="form" action="/forms/submit.php" method="post" data-lead-form>
<h3 class="full" style="margin:0 0 .3rem">Get my monthly newsletter</h3>
<input type="hidden" name="form_type" value="newsletter"><input type="hidden" name="page" value="/resources.html">
<div class="hp" aria-hidden="true"><label for="n-hp">Leave blank</label><input id="n-hp" name="company_website" tabindex="-1" autocomplete="off"></div>
<div><label for="n-first">First name</label><input id="n-first" name="first_name" required autocomplete="given-name"></div>
<div><label for="n-email">Email</label><input id="n-email" type="email" name="email" required autocomplete="email"></div>
<p class="full consent">One email a month about life and real estate in the Lehigh Valley. Unsubscribe anytime. See the <a href="/privacy-policy">privacy policy</a> and <a href="/terms">terms</a>.</p>
<div class="full"><button class="btn btn-gold" type="submit">Subscribe</button></div><p class="form-status" role="status" aria-live="polite"></p>
</form></div>
<div class="reveal"><p class="eyebrow">Newsletter</p><h2>Monthly musings on life &amp; Lehigh Valley real estate.</h2>
<p class="lead">Market numbers, new articles and local happenings, delivered once a month.</p></div>
</div></div></section>'''
    page("resources.html", "Lehigh Valley Real Estate Resources | Shahla Davies",
         "Free resources for Lehigh Valley buyers and sellers: articles, printable checklists for executors and downsizing, a mortgage calculator, market updates and video.", body, active="/resources.html")

def paw_mark(cls="paw"):
    return (f'<svg class="{cls}" viewBox="0 0 64 64" aria-hidden="true" focusable="false">'
            '<ellipse cx="18" cy="18" rx="7" ry="9"/>'
            '<ellipse cx="46" cy="18" rx="7" ry="9"/>'
            '<ellipse cx="10" cy="34" rx="6.2" ry="8"/>'
            '<ellipse cx="54" cy="34" rx="6.2" ry="8"/>'
            '<ellipse cx="32" cy="44" rx="14" ry="12"/></svg>')

def rr_photo(item):
    return f'/assets/img/rockin-rescues/{item["file"]}'

def rr_credits():
    items = [ROCKIN_RESCUES["hero_photo"], ROCKIN_RESCUES["irina_photo"]] + ROCKIN_RESCUES["examples"]
    bits = []
    for p in items:
        bits.append(f'<a href="{e(p["url"])}" target="_blank" rel="noopener">{e(p["credit"])} via {e(p["source"])}</a> ({e(p["license"])})')
    return ('<p class="photo-credit rr-credits">Stock photo credits: ' + " · ".join(bits) +
            ". These photos are free for commercial use and are placeholders until real photos are ready.</p>")

def rr_signup_button(cls="btn btn-gold"):
    return f'<button class="{cls}" type="button" data-rr-open>Get Rockin Rescues updates</button>'

def rr_signup_modal():
    hero = ROCKIN_RESCUES["hero_photo"]
    return f'''<div class="rr-modal" id="rr-signup" hidden>
  <div class="rr-modal-backdrop" data-rr-close tabindex="-1"></div>
  <div class="rr-modal-dialog" role="dialog" aria-modal="true" aria-labelledby="rr-signup-title" aria-describedby="rr-signup-desc">
    <button class="rr-modal-close" type="button" aria-label="Close signup" data-rr-close><span></span><span></span></button>
    <div class="rr-modal-form-wrap">
      <div class="rr-modal-photo">
        <img src="{rr_photo(hero)}" alt="" width="280" height="220">
        <span class="rr-modal-paw" aria-hidden="true">{paw_mark("paw")}</span>
      </div>
      <p class="eyebrow">{paw_mark()} Rockin Rescues</p>
      <h2 id="rr-signup-title">Want puppy and kitty updates?</h2>
      <p id="rr-signup-desc">Sign up for Rockin Rescues news and featured pets. Shahla will email you when new animals are featured.</p>
      <form class="form rr-signup-form" action="/forms/submit.php" method="post" id="rr-signup-form">
        <input type="hidden" name="form_type" value="rockin">
        <input type="hidden" name="page" value="/rockin-rescues.html">
        <div class="hp" aria-hidden="true"><label for="rr-hp">Leave blank</label><input id="rr-hp" name="company_website" tabindex="-1" autocomplete="off"></div>
        <div><label for="rr-first">First name</label><input id="rr-first" name="first_name" required autocomplete="given-name"></div>
        <div><label for="rr-last">Last name</label><input id="rr-last" name="last_name" required autocomplete="family-name"></div>
        <div class="full"><label for="rr-email">Email</label><input id="rr-email" type="email" name="email" required autocomplete="email"></div>
        <div class="full"><label for="rr-phone">Phone <span class="rr-optional">(optional)</span></label><input id="rr-phone" type="tel" name="phone" autocomplete="tel"></div>
        <div class="full"><label class="check" for="rr-adopt"><input id="rr-adopt" type="checkbox" name="interested_adopt" value="yes"> <span>I'm interested in adopting</span></label></div>
        <p class="full consent">Shahla Davies may email you Rockin Rescues updates and featured pets. You can ask to stop at any time. See the <a href="/privacy-policy">Privacy Policy</a>.</p>
        <div class="full"><button class="btn btn-gold" type="submit">Send me updates</button></div>
        <p class="form-status" role="status" aria-live="polite"></p>
      </form>
    </div>
    <div class="rr-modal-thanks" hidden>
      <span class="rr-modal-paw rr-modal-paw-thanks" aria-hidden="true">{paw_mark("paw")}</span>
      <h2 id="rr-thanks-title">Thank you!</h2>
      <p>You're on the Rockin Rescues list. Shahla will send updates and featured pets to the email you shared.</p>
      <button class="btn btn-dark" type="button" data-rr-close>Close</button>
    </div>
  </div>
</div>'''

def build_rockin_rescues():
    R = ROCKIN_RESCUES
    tagline = R["tagline"]
    hero = R["hero_photo"]
    cards = []
    for item in R["examples"]:
        cards.append(f'''<article class="rr-card reveal">
  <div class="rr-card-photo">
    <img src="{rr_photo(item)}" alt="{e(item["alt"])}" width="900" height="1350" loading="lazy">
    <span class="rr-badge">Coming soon</span>
  </div>
  <div class="rr-card-body">
    <p class="rr-kicker">Example photo, not an adoptable pet</p>
    <h3>{e(item["placeholder_name"])}</h3>
    <p class="rr-age">{e(item["placeholder_age"])}</p>
    <p>{e(item["placeholder_bio"])}</p>
  </div>
</article>''')
    irina = R["irina_photo"]
    steps = [
        ("Meet the featured pets", "Starting early January 2027, Rockin Rescues will feature two to four animals a month. Each one has a story and a personality of their own."),
        ("Watch on WZZO", "Shahla sponsors Rockin Rescues with Craig Stevens on WZZO. The segment schedule will be posted here when it is ready."),
        ("Contact Shahla", "If you heard about an animal and would like to learn more, email Shahla. She will point you to the rescue."),
        ("The rescue handles adoption", "Adoptions are handled by the rescue. This page shares the animals' stories and helps families find the right next step."),
    ]
    step_html = "".join(
        f'<div class="rr-step reveal"><span class="rr-step-num">{i:02d}</span><h3>{t}</h3><p>{d}</p></div>'
        for i, (t, d) in enumerate(steps, 1)
    )
    body = f'''<!-- Rockin Rescues edit notes:
  Tagline: change ROCKIN_RESCUES["tagline"] in _src/data.py, then run python3 build.py.
  Stock photos: replace files in assets/img/rockin-rescues/ (keep the same filenames) or update the file names in ROCKIN_RESCUES, then rebuild.
  Shahla's own dog photos are in ROCKIN_RESCUES["ruby"]. They are not adoptable pets and do not need photo credits.
  Example cards are placeholders. Do not present a stock animal as a real adoptable pet.
  Replace placeholder_name, placeholder_age, and placeholder_bio in ROCKIN_RESCUES["examples"] when real pets are ready.
  Replace ROCKIN_RESCUES["schedule_placeholder"] when the WZZO segment schedule is ready.
-->
<section class="page-hero has-img rr-hero">
  <img class="bg kb" src="{rr_photo(hero)}" alt="{e(hero["alt"])}" width="1400" height="1088">
  <div class="wrap rr-hero-wrap">
    <div class="crumbs"><a href="/">Home</a> / Rockin Rescues</div>
    <p class="eyebrow">{paw_mark("paw paw-hero")} Rockin Rescues</p>
    <h1>Rockin Rescues</h1>
    <p class="rr-tagline">{e(tagline)}</p>
    <div class="btns">
      <a class="btn btn-gold" href="#animals">Meet the animals</a>
      {rr_signup_button("btn btn-line")}
    </div>
  </div>
</section>

<section class="rr-facts" aria-label="Rockin Rescues at a glance"><div class="wrap">
  <div class="rr-facts-grid">
    <div class="rr-fact reveal"><span>On air</span><strong>WZZO with Craig Stevens</strong></div>
    <div class="rr-fact reveal"><span>Featured pets</span><strong>Two to four animals a month</strong></div>
    <div class="rr-fact reveal"><span>Starts</span><strong>Early January 2027</strong></div>
    <div class="rr-fact reveal"><span>Adoptions</span><strong>Handled by the rescue</strong></div>
  </div>
  <p class="rr-placeholder reveal" id="schedule"><strong>Placeholder:</strong> {e(R["schedule_placeholder"].replace("Placeholder: ", ""))}</p>
</div></section>

<section class="rr-welcome"><div class="wrap"><div class="split">
  <div class="reveal">
    <img class="rr-logo" src="/assets/img/logos/shahla-davies-logo.webp" alt="Shahla Davies logo" width="800" height="800">
  </div>
  <div class="reveal prose">
    <p class="eyebrow">{paw_mark()} Welcome</p>
    <h2>Welcome to Rockin Rescues</h2>
    <p>Hi, I'm Shahla Davies, and I'm proud to sponsor Rockin Rescues with Craig Stevens on WZZO. Animals have always been a big part of my life. I live with two Siberian huskies and a cat who is pretty sure he's a husky too, and I've volunteered with several rescues over the years.</p>
    <p>For Rockin Rescues, I spend time getting to know dogs and cats who are looking for homes. I share their stories and personalities through photos and short videos to help them find their furever homes.</p>
  </div>
</div></div></section>

<section class="sec-cream rr-ruby" id="meet-ruby"><div class="wrap">
  <div class="sec-head reveal">
    <p class="eyebrow">{paw_mark()} Meet Ruby</p>
    <h2>Meet Ruby</h2>
    <p class="lead">Ruby and Mason are my own Siberian huskies. They are family, and they are not looking for homes.</p>
  </div>
  <div class="rr-ruby-layout">
    <figure class="rr-ruby-feature reveal">
      <img src="{rr_photo(R["ruby"]["hero"])}" alt="{e(R["ruby"]["hero"]["alt"])}" width="1000" height="667" loading="lazy">
      <figcaption>{e(R["ruby"]["hero"]["caption"])}</figcaption>
    </figure>
    <div class="rr-ruby-gallery">
      {"".join(f'''<figure class="rr-ruby-card reveal">
        <img src="{rr_photo(item)}" alt="{e(item["alt"])}" loading="lazy">
        <figcaption>{e(item["caption"])}</figcaption>
      </figure>''' for item in R["ruby"]["gallery"])}
    </div>
  </div>
</div></section>

<section class="rr-animals" id="animals"><div class="wrap">
  <div class="sec-head reveal">
    <p class="eyebrow">{paw_mark()} Coming soon</p>
    <h2>Meet the animals looking for homes</h2>
    <p class="lead">Coming soon: meet our January pups and cats.</p>
  </div>
  <div class="prose reveal rr-copy">
    <p>I'll be featuring two to four animals a month. Each one has a story and a personality all their own, including the little habits that make them special.</p>
    <p>If you heard about an animal on WZZO and would like to learn more, email me at <a href="mailto:{A["email"]}">{A["email"]}</a> and I'll point you to the rescue. The rescue handles all adoptions.</p>
  </div>
  <div class="rr-grid">{"".join(cards)}</div>
  <p class="rr-note reveal">The photos above are free stock images used as examples. They are not photos of animals currently looking for homes. {e(R["photo_placeholder_note"])}</p>
  <div class="rr-inline-cta reveal">{rr_signup_button()}</div>
</div></section>

<section class="sec-cream rr-how" id="how-it-works"><div class="wrap">
  <div class="sec-head reveal">
    <p class="eyebrow">{paw_mark()} How it works</p>
    <h2>From a first hello to a furever home.</h2>
    <p class="lead">A simple path for anyone who hears about a featured pet and wants to learn more.</p>
  </div>
  <div class="rr-steps">{step_html}</div>
</div></section>

<section class="rr-help" id="ways-to-help"><div class="wrap">
  <div class="sec-head reveal">
    <p class="eyebrow">{paw_mark()} Ways to help</p>
    <h2>Small steps that help a pet find home.</h2>
  </div>
  <div class="rr-help-grid">
    <article class="rr-help-card reveal">
      {paw_mark("paw rr-help-paw")}
      <h3>Get updates</h3>
      <p>Sign up for Rockin Rescues news and featured pets, so you hear when new animals are ready to meet.</p>
      {rr_signup_button("btn btn-outline")}
    </article>
    <article class="rr-help-card reveal">
      {paw_mark("paw rr-help-paw")}
      <h3>Ask about a pet</h3>
      <p>Heard about an animal on WZZO? Email Shahla and she will point you to the rescue. The rescue handles all adoptions.</p>
      <a class="btn btn-outline" href="mailto:{A["email"]}">Email Shahla</a>
    </article>
    <article class="rr-help-card reveal">
      {paw_mark("paw rr-help-paw")}
      <h3>Support Irina's work</h3>
      <p>If you would like to donate to support Irina Androvnova in Kherson, Ukraine, contact Shahla first. She speaks with every donor before any introduction.</p>
      <a class="btn btn-outline" href="#donate">Read before you donate</a>
    </article>
  </div>
</div></section>

<section class="rr-irina" id="irina"><div class="wrap"><div class="split">
  <div class="reveal rr-irina-photo">
    <img src="{rr_photo(irina)}" alt="{e(irina["alt"])}" width="1000" height="1500" loading="lazy">
    <p class="photo-credit">Stock photo for illustration. Not a photo of Irina or the animals in her care.</p>
  </div>
  <div class="reveal prose">
    <p class="eyebrow">{paw_mark()} A wider circle of care</p>
    <h2>Supporting Irina Androvnova and the animals in Kherson, Ukraine</h2>
    <p>During the war, I've been helping support Irina Androvnova in Kherson, Ukraine. Irina feeds, spays, neuters, and vaccinates animals who were left behind because of the war. As of December 2026, she was caring for around 30 cats and dogs every day.</p>
  </div>
</div></div></section>

<section class="sec-cream rr-donate" id="donate"><div class="wrap narrow">
  <div class="reveal prose">
    <p class="eyebrow">{paw_mark()} Donations</p>
    <h2>If you'd like to donate to support Irina's work</h2>
    <p>Please contact me before sending any money. I speak with everyone who wants to donate first. If I can help, I'll introduce you to Irina personally. Before you donate, I'll ask you to confirm that you understand who you are giving to and what your donation supports.</p>
    <p>To reach me, email <a href="mailto:{A["email"]}">{A["email"]}</a>.</p>
  </div>
</div></section>

<section class="rr-signup-band" id="updates"><div class="wrap">
  <div class="rr-signup-band-inner reveal">
    <p class="eyebrow">{paw_mark()} Stay close</p>
    <h2>Get Rockin Rescues updates</h2>
    <p>Be first to hear about featured pets and Rockin Rescues news from Shahla.</p>
    {rr_signup_button()}
  </div>
</div></section>

<section class="rr-contact" id="contact"><div class="wrap">
  <div class="rr-contact-card reveal">
    <p class="eyebrow">{paw_mark()} Contact</p>
    <h2>Shahla Davies, MBA, REALTOR®</h2>
    <p class="rr-broker"><strong>eXp Realty</strong> | The Eric T. Neith Team</p>
    <p>eXp Realty, LLC is the brokerage.</p>
    <ul class="contact-list">
      <li><span>Cell</span><a href="{tel_href(A["cell"])}">{A["cell"]}</a></li>
      <li><span>Office</span><a href="{tel_href(A["office"])}">{A["office"]}</a></li>
      <li><span>Email</span><a href="mailto:{A["email"]}">{A["email"]}</a></li>
    </ul>
    <p class="rr-phones"><span>Cell {A["cell"]}</span> | <span>Office {A["office"]}</span></p>
    <div class="rr-eho">{EHO}<span>Equal Housing Opportunity</span></div>
    <p class="rr-sponsor">Shahla Davies sponsors Rockin Rescues with Craig Stevens on WZZO. Adoptions are handled by the rescue.</p>
  </div>
  {rr_credits()}
</div></section>
{rr_signup_modal()}
'''
    schema = {"@context": "https://schema.org", "@type": "WebPage",
              "name": "Rockin Rescues", "description": tagline,
              "url": SITE_URL + "/rockin-rescues.html",
              "isPartOf": {"@type": "WebSite", "name": SITE_NAME, "url": SITE_URL + "/"}}
    page("rockin-rescues.html", "Rockin Rescues | Shahla Davies, eXp Realty",
         "Rockin Rescues with Shahla Davies, eXp Realty, and Craig Stevens on WZZO. Finding furever homes for Lehigh Valley families and local shelter pets.",
         body, active="/rockin-rescues.html", schema=[schema],
         img="/assets/img/rockin-rescues/hero-husky-puppies.webp")

def build_contact():
    body = page_hero("Contact", "Let's talk about your move", "Call, text, email or send a message. I'll get back to you quickly.", "/assets/img/shahla-davies-red-barn.webp") + contact_section(dark=False)
    page("contact.html", "Contact Shahla Davies, REALTOR® | eXp Realty",
         f"Contact Shahla Davies: cell {A['cell']}, office {A['office']}, {A['email']}. Serving Nazareth, Easton, Allentown, Bethlehem and the Lehigh Valley.", body)

def build_misc():
    body = page_hero("Thank you", "Thank you!", "Your message is on its way. I'll be in touch soon.") + f'''
<section><div class="wrap narrow center"><p class="lead">Need me sooner? Call or text {phones_inline()}.</p>
<div class="btns" style="justify-content:center;margin-top:2rem"><a class="btn btn-dark" href="/">Back to home</a><a class="btn btn-outline" href="/communities.html">Explore communities</a></div></div></section>'''
    page("thank-you.html", "Thank You | Shahla Davies, REALTOR®", "Thanks for reaching out to Shahla Davies.", body, noindex=True)

    body = page_hero("Not found", "This page has moved.", "The page you're looking for isn't here, but your next home might be.") + '''
<section><div class="wrap narrow center"><div class="btns" style="justify-content:center"><a class="btn btn-dark" href="/">Go to home page</a><a class="btn btn-outline" href="/buy.html#search">Search homes</a></div></div></section>'''
    page("404.html", "Page Not Found | Shahla Davies, REALTOR®", "Page not found.", body, noindex=True)

def legal_card():
    """Name, brokerage, address, and both phone numbers, kept together."""
    L = LEGAL
    return f'''<p><strong>{L["entity"]}</strong><br>
{L["person"]}<br>
{L["street"]}<br>
Cell <a href="{tel_href(A["cell"])}">{A["cell"]}</a> · Office <a href="{tel_href(A["office"])}">{A["office"]}</a><br>
<a href="mailto:{A["email"]}">{A["email"]}</a></p>'''

def build_legal():
    """Public privacy policy and terms. Text is in the HTML, with no login."""
    L = LEGAL
    card = legal_card()
    phones = f'cell {A["cell"]} and office {A["office"]}'
    privacy = page_hero("Privacy policy", "Privacy policy",
        "How MRK 548 LLC d/b/a Shahla Davies, eXp Realty handles information you share.") + f'''
<section><div class="wrap narrow prose">
<p><strong>Effective date: {L["effective"]}</strong></p>
<p>This policy describes how {L["entity"]} handles information collected on toplehighvalleyhomes.com and through texts, email, and phone calls. {L["person"]}. eXp Realty, LLC is the brokerage. This page is public. You do not need an account to read it.</p>
<p>The description below is general information about this website. It is not legal advice. Please also read the <a href="/terms">terms and conditions</a>.</p>

<h2>Who this policy covers</h2>
<p>This policy covers the real estate website for Shahla Davies, including home search information, community pages, the blog, the resource library, contact and home-value forms, the monthly newsletter, and Rockin Rescues updates. It does not cover websites run by other companies, even if this site links to them.</p>

<h2>Information we collect</h2>
<p>We collect information you choose to give us:</p>
<ul>
<li>Your name</li>
<li>Your email address</li>
<li>Your phone number</li>
<li>Property information you submit on a form, such as an address, city, ZIP code, bedrooms, bathrooms, timing, and what you are interested in</li>
<li>Messages you send through a form, by text, by email, or by phone</li>
<li>The page address of the form you submitted, so we know where you wrote from</li>
<li>Whether you checked the optional email box or the optional text-message box</li>
<li>If you sign up for the monthly newsletter: your first name and email address</li>
<li>If you sign up for Rockin Rescues updates: your first name, last name, email address, optional phone number, and whether you checked that you are interested in adopting</li>
</ul>
<p>If you submit a form, the server may briefly keep the internet address (IP address) of that submission to slow down repeated spam. That address is not included in the message Shahla receives.</p>
<p>There is no account to create on this website. The mortgage calculator runs in your browser. The numbers you type there are not sent to us unless you also fill out a form.</p>

<h2>How we use information</h2>
<p>We use this information to:</p>
<ul>
<li>Respond to you</li>
<li>Provide real estate services, including help buying or selling a home</li>
<li>Send appointment and transaction updates</li>
<li>Send reminders about those appointments and transactions</li>
<li>Keep a record of the conversation so we can follow through</li>
<li>Send the monthly newsletter if you sign up for it</li>
<li>Send Rockin Rescues updates and featured pet news if you sign up for them</li>
</ul>
<p>We do not sell your information. We do not use form details to build advertising profiles.</p>

<h2>Service providers and other sharing</h2>
<p>Hostinger hosts this website and handles the email that forms send to Shahla. Hostinger is a service provider working for us.</p>
<p>Follow Up Boss is the customer relationship system. When that connection is turned on, real estate inquiries from this website are stored there so Shahla can keep track of your conversation. Follow Up Boss is a service provider working for us. Rockin Rescues signups are emailed to Shahla only. They are not sent to Follow Up Boss.</p>
<p>Twilio is the messaging provider for text messages. Messages in the program {L["sms_program"]} are sent and received with Twilio's help. Twilio is a service provider working for us.</p>
<p>We may also share information with a lender, title company, inspector, or other professional when you ask us to make that introduction, and we may share information when the law requires it. If a real estate transaction moves forward, information needed for that transaction may also be shared with eXp Realty, LLC as the brokerage.</p>
<p>{L["sms_no_share"]}</p>

<h2>Cookies, analytics, and other services on the pages</h2>
<p>This website uses Google Analytics to see which pages people visit and how the site is used. Google Analytics uses cookies and collects aggregated usage data, such as pages viewed, roughly where a visit comes from, and the type of device and browser. We use that information to see what is helpful and to improve the site. Analytics events from this site do not include your name, email address, or phone number.</p>
<p>You can block or delete cookies in your browser settings. You can also opt out of Google Analytics with Google's opt-out browser add-on: <a href="https://tools.google.com/dlpage/gaoptout" target="_blank" rel="noopener">tools.google.com/dlpage/gaoptout</a>.</p>
<p>Pages also load typefaces from Google Fonts, so your browser contacts Google to display the lettering. Community pages embed a Google Map, so your browser contacts Google to show that map. When a video is published on this site, it may load from YouTube's privacy-enhanced player.</p>

<h2>How long we keep information</h2>
<p>We keep information for as long as we need it to answer you, provide real estate services, complete a transaction, send updates you asked for, and keep ordinary business records. Real estate files may be kept longer when brokerage rules or the law require it. When we no longer need it, we delete it or remove details that identify you. You can ask us to delete information we are not required to keep.</p>

<h2>How we protect information</h2>
<p>Pages and forms on this website use an encrypted connection (HTTPS). Access to email and to Follow Up Boss is limited to Shahla and people who help her serve clients. No way of sending or storing information is perfect.</p>

<h2>Your choices</h2>
<p>You can ask us to correct or delete your information, or to stop contacting you, by email or by phone at {phones}. For text messages, reply STOP to opt out at any time, and reply HELP for help. To leave the monthly email newsletter, use the unsubscribe link in the email or write to us. To stop Rockin Rescues update emails, write to us or call. You can also choose not to fill out a form.</p>
<p>Text message terms are on the <a href="/terms#sms">terms page</a>.</p>

<h2>Children</h2>
<p>This website is for adults who are asking about buying or selling a home, or who want Rockin Rescues updates. We do not knowingly collect information from children under 13. If you believe a child has sent us information, contact us and we will delete it.</p>

<h2>Where this website is operated</h2>
<p>This website is operated from Pennsylvania, in the United States. If you contact us from another place, your information will be handled in the United States.</p>

<h2>Changes to this policy</h2>
<p>We may update this policy from time to time. When we do, the effective date at the top of the page will change.</p>

<h2>Contact us</h2>
{card}
<p>Questions about this policy are welcome by email at <a href="mailto:{A["email"]}">{A["email"]}</a>, or by phone at {phones}.</p>
<p>Please also read the <a href="/terms">terms and conditions</a>.</p>
</div></section>'''
    page("privacy-policy.html", "Privacy Policy | Shahla Davies, eXp Realty",
         "Privacy policy for toplehighvalleyhomes.com. How MRK 548 LLC d/b/a Shahla Davies, eXp Realty uses information from forms, texts, email, calls, the newsletter, and Rockin Rescues signups.",
         privacy, canonical="/privacy-policy")

    terms = page_hero("Terms", "Terms and conditions",
        "Website terms and text message terms for Shahla Davies, eXp Realty.") + f'''
<section><div class="wrap narrow prose">
<p><strong>Effective date: {L["effective"]}</strong></p>
<p>These terms cover your use of toplehighvalleyhomes.com and text messages from {L["entity"]}. {L["person"]}. eXp Realty, LLC is the brokerage, and its name appears throughout this website. This page is public. You do not need an account to read it.</p>
<p>These terms are general information about this website. They are not a listing agreement, a buyer agency agreement, or legal advice.</p>

<h2>Using this website</h2>
<p>You are welcome to use this website to learn about homes and neighborhoods and to contact Shahla about real estate. Please use it in good faith. Do not try to disrupt the site, break into it, copy it for a competing listing service, or use it to send spam or anything unlawful.</p>
<p>Pages may be added, updated, or removed, and the site may sometimes be unavailable.</p>
<p>Using this website, sending a form, or reading an article does not by itself create an agency relationship. A brokerage relationship starts only when you and the brokerage agree to it in writing, as Pennsylvania law requires.</p>

<h2>Fair housing</h2>
<p>Shahla Davies and eXp Realty, LLC support Equal Housing Opportunity. We do not discriminate in housing on the basis of race, color, religion, sex, disability, familial status, national origin, or any other characteristic protected by federal, Pennsylvania, or local law.</p>

<h2>Listing information</h2>
<p>Prices, photos, home details, sold prices, school notes, community notes, and market figures on this website are general information. They can contain errors, they can change, and they can be out of date. A home shown here may already be sold, under contract, or no longer available. Please verify anything that matters before you rely on it. Photos and notes about past sales are for marketing homes Shahla represented. Sales data comes from public records and Zillow.</p>
<p>If a live listing search is added later, those listings will come from a third-party feed and may be subject to that feed's rules. Until then, search buttons on this site are a starting point for a conversation with Shahla.</p>
<p>There is no warranty on listing information on this website.</p>

<h2>Not legal, tax, or financial advice</h2>
<p>Nothing on this website is legal advice, tax advice, or financial advice. Articles, checklists, the mortgage calculator, and market notes are general information. They are not a substitute for your own attorney, tax professional, lender, or financial advisor. A real estate decision depends on your own situation.</p>
<p>The mortgage calculator is an estimate only. It uses the numbers you type. It does not include every cost of buying or owning a home, and it is not a loan offer or a preapproval.</p>

<h2>Rockin Rescues</h2>
<p>Rockin Rescues is a community feature Shahla sponsors with Craig Stevens on WZZO. This website shares stories about animals looking for homes. Adoptions are handled by the rescue, not by this website. Signing up for Rockin Rescues updates is separate from hiring Shahla for real estate.</p>

<h2>Email updates</h2>
<p>If you ask Shahla to email you about a request, or if you subscribe to the monthly newsletter, she may send those emails. You can ask to stop at any time. Newsletter emails include a way to unsubscribe.</p>

<h2>Content on this website</h2>
<p>The text, photos, logos, and design on this website belong to Shahla Davies, eXp Realty, LLC, or the people who licensed them. You may view and share pages for personal, noncommercial use. Please do not copy the site, or large parts of it, for another business without permission.</p>

<h2>Other websites and maps</h2>
<p>This website links to other sites, including Zillow, social media, and Google Maps. Those companies have their own terms and privacy policies. We do not control their sites.</p>

<h2 id="sms">SMS / Text Messaging Terms</h2>
<p><strong>Program name:</strong> {L["sms_program"]}</p>
<p><strong>Description:</strong> The program sends real estate updates, appointment and transaction reminders, and alerts.</p>
<p><strong>How you opt in:</strong> You opt in to text messages by checking the text-message box on a form and including your mobile number. That box is optional and starts unchecked. You can also opt in by texting Shahla and asking for messages, or by telling her on a call or by email that you want text updates. Please read these terms and the <a href="/privacy-policy">privacy policy</a> before you opt in.</p>
<p>Message frequency varies.</p>
<p>Message and data rates may apply.</p>
<p>Reply STOP to opt out at any time; reply HELP for help.</p>
<p>After you reply STOP, no further text messages will be sent unless you opt in again. If you need help, reply HELP or contact us at {phones}, or email <a href="mailto:{A["email"]}">{A["email"]}</a>.</p>
<p>Carriers are not liable for delayed or undelivered messages.</p>
<p>Consent is not a condition of purchase. You can buy or sell a home with Shahla whether or not you agree to receive text messages.</p>
<p>{L["sms_no_share"]}</p>

<h2>Limitation of liability</h2>
<p>This website is provided as a convenience. To the extent the law allows, Shahla Davies, MRK 548 LLC, and eXp Realty, LLC are not liable for losses that come from using the site, relying on general information on the site, or being unable to use the site. This does not limit liability that the law does not allow to be limited.</p>

<h2>Pennsylvania law</h2>
<p>These terms are governed by the laws of the Commonwealth of Pennsylvania, without regard to conflict-of-law rules. If a court finds one part of these terms unenforceable, the rest still applies.</p>

<h2>Changes to these terms</h2>
<p>We may update these terms from time to time. When we do, the effective date at the top of the page will change.</p>

<h2>Contact</h2>
{card}
<p>Questions about these terms or about text messages: email <a href="mailto:{A["email"]}">{A["email"]}</a>, or call {phones}.</p>
<p>The <a href="/privacy-policy">privacy policy</a> explains how information is handled.</p>
</div></section>'''
    page("terms.html", "Terms and Conditions | Shahla Davies, eXp Realty",
         "Terms for toplehighvalleyhomes.com, including website use, real estate information, Rockin Rescues, and the Shahla Davies, eXp Realty Text Alerts program.",
         terms, canonical="/terms")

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
        f"- [Blog]({SITE_URL}/blog/): guides on inherited homes, downsizing, divorce and VA loans",
        f"- [Rockin Rescues]({SITE_URL}/rockin-rescues.html): {ROCKIN_RESCUES['tagline']}",
        f"- [Contact]({SITE_URL}/contact.html): phone, email and message form",
        f"- [Privacy policy]({SITE_URL}/privacy-policy): how information from forms, texts, email, calls, the newsletter, and Rockin Rescues signups is used",
        f"- [Terms and conditions]({SITE_URL}/terms): website terms for the real estate site, Rockin Rescues, and SMS / text messaging terms",
        "",
        "## Communities",
    ] + [f"- [{c['name']}, PA]({SITE_URL}/communities/{c['slug']}.html): {c['intro']}" for c in COMMUNITIES] + [
        "",
        "## Blog articles",
    ] + [f"- [{p['title']}]({SITE_URL}/blog/{p['slug']}.html): {p['description']}" for p in load_posts()] + [
        "",
        "## Resource library",
        f"- [Resource library]({SITE_URL}/resources.html): articles, printable checklists, mortgage calculator, market update, newsletter",
    ] + [f"- [{c['title']}]({SITE_URL}/resources/{c['slug']}.html): {c['desc']}" for c in CHECKLISTS] + [
        "",
        "## Optional",
        f"- [Lehigh Valley market snapshot]({SITE_URL}/resources.html): {MARKET['month']} figures from Greater Lehigh Valley REALTORS®",
        f"- [Zillow profile and reviews]({A['zillow']})",
    ] + [f"- [{x['name']}]({x['url']})" for x in SOCIAL] + [
        f"- [Sitemap]({SITE_URL}/sitemap.xml)",
        "",
    ]
    with open(os.path.join(ROOT, "llms.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

# ---------------------------------------------------------------- blog
def load_posts():
    import markdown, glob
    posts = []
    for path in sorted(glob.glob(os.path.join(ROOT, "_src", "posts", "*.md"))):
        raw = open(path, encoding="utf-8").read()
        _, fm, body = raw.split("---", 2)
        meta = {}
        for line in fm.strip().splitlines():
            stripped = line.strip()
            # Skip blanks, comments, and YAML list items so extra draft keys cannot crash the build.
            if not stripped or stripped.startswith("#") or stripped.startswith("-") or ":" not in stripped:
                continue
            k, v = stripped.split(":", 1)
            v = v.strip()
            if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
                v = v[1:-1]
            meta[k.strip()] = v
        meta["slug"] = os.path.splitext(os.path.basename(path))[0]
        meta["html"] = markdown.markdown(body.strip(), extensions=["sane_lists"])
        meta["words"] = len(body.split())
        posts.append(meta)
    posts.sort(key=lambda m: (m["date"], m["title"]), reverse=True)
    return posts

def nice_date(d):
    from datetime import date as _d
    y, m, dd = map(int, d.split("-"))
    return _d(y, m, dd).strftime("%B %-d, %Y")

def post_card(p):
    alt = e(p.get("image_alt") or "")
    return f'''<a class="post-card reveal" href="/blog/{p["slug"]}.html">
<div class="post-img"><img src="{p["image"]}" alt="{alt}" loading="lazy"></div>
<div class="post-body"><span class="post-cat">{e(p["category"])}</span><h3>{e(p["title"])}</h3><p>{e(p["description"])}</p>
<span class="textlink">Read the article</span></div></a>'''

def build_blog():
    posts = load_posts()
    cats = sorted({p["category"] for p in posts})
    chips = "".join(f'<span class="chip">{e(c)}</span>' for c in cats)
    body = page_hero("Blog", "The Lehigh Valley real estate blog", "Plain-English guides for buyers, sellers and families navigating life's big moves.", "/assets/img/shahla-davies-stone-farmhouse-steps.webp") + f'''
<section><div class="wrap"><div class="chips reveal">{chips}</div><div class="grid g2 posts">{"".join(post_card(p) for p in posts)}</div></div></section>
{cta_band("Have a question I haven't covered?", "Call or text <a href=\"" + tel_href(A["cell"]) + "\">" + A["cell"] + "</a> (cell) or <a href=\"" + tel_href(A["office"]) + "\">" + A["office"] + "</a> (office), or send me a message.", ("Ask Shahla", "/contact.html"), ("Resource library", "/resources.html"))}'''
    page("blog/index.html", "Lehigh Valley Real Estate Blog | Shahla Davies",
         "Guides on selling an inherited home, downsizing, divorce, VA loans and more for Lehigh Valley buyers and sellers, from REALTOR® Shahla Davies.",
         body, active="/blog/")
    for p in posts:
        spec = next((x for x in SPECIALTIES if x["slug"] == p.get("specialty")), None)
        related = [q for q in posts if q is not p][:2]
        spec_box = (f'<div class="side-box"><span class="post-cat">Related service</span><h4>{spec["title"]}</h4><p>{spec["short"]}</p>'
                    f'<a class="textlink" href="/specialties.html#{spec["slug"]}">How I help</a></div>') if spec else ""
        art = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"], "description": p["description"],
               "datePublished": p["date"], "dateModified": p["date"], "image": SITE_URL + p["image"],
               "author": {"@type": "Person", "name": A["name"], "url": SITE_URL + "/about.html"},
               "publisher": {"@type": "Organization", "name": SITE_NAME},
               "mainEntityOfPage": f"{SITE_URL}/blog/{p['slug']}.html"}
        img_alt = e(p.get("image_alt") or "")
        body = f'''<section class="page-hero post-hero"><div class="wrap">
<div class="crumbs"><a href="/">Home</a> / <a href="/blog/">Blog</a> / {e(p["category"])}</div>
<h1>{e(p["title"])}</h1>
<p class="post-meta">By {A["name"]}, {A["title"]} · {nice_date(p["date"])} · {max(1, round(p["words"]/220))} min read</p></div></section>
<section><div class="wrap"><div class="post-layout">
<article class="prose post-content reveal"><img class="post-hero-img" src="{p["image"]}" alt="{img_alt}">{p["html"]}
<div class="author-box"><img src="/assets/img/shahla-davies-realtor-portrait.webp" alt="Shahla Davies" loading="lazy">
<div><strong>{A["name"]}, {A["title"]}</strong><p>Lehigh Valley native, William &amp; Mary MBA and REALTOR® with {A["brokerage"]} and {A["team"]}. Call or text {phones_inline()}.</p>{social_links("social social-light")}</div></div>
</article>
<aside class="post-side"><div class="contact-box">{contact_form("contact", "Talk with Shahla", "Send")}</div>{spec_box}</aside>
</div></div></section>
<section class="sec-cream"><div class="wrap"><div class="sec-head reveal"><p class="eyebrow">Keep reading</p><h2>More from the blog.</h2></div>
<div class="grid g2 posts">{"".join(post_card(q) for q in related)}</div></div></section>'''
        blog_titles = {
            "buying-a-home-with-a-va-loan-lehigh-valley": "VA Home Loans in the Lehigh Valley | Shahla Davies",
            "buying-building-lot-land-lehigh-valley-poconos": "Buying Land or a Building Lot in the Lehigh Valley",
            "divorce-and-the-family-home-in-pennsylvania": "Divorce and the Family Home in PA | Shahla Davies",
            "downsizing-55-plus-communities-lehigh-valley": "Downsizing in the Lehigh Valley | Shahla Davies",
            "selling-an-inherited-home-in-pennsylvania": "Selling an Inherited Home in PA | Shahla Davies",
            "january-2027-lehigh-valley-events-winter-homebuying": "January 2027 Events and Winter Buying | Shahla Davies",
        }
        page(f"blog/{p['slug']}.html", blog_titles.get(p["slug"], f"{p['title']} | Shahla Davies"), p["description"], body,
             active="/blog/", schema=[art], img=p["image"] if p["image"].endswith(".jpg") else "/assets/img/og-shahla-davies.jpg")
    return posts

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
    build_communities(); build_blog(); build_resources(); build_rockin_rescues(); build_contact(); build_misc(); build_legal(); build_seo()
    print(f"Built {len(PAGES)} indexable pages.")
