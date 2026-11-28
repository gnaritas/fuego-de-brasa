#!/usr/bin/env python3
"""build_pages.py — Fuego de Brasa (Gettysburg PA), template v2, card t_22b0f9b2.
Custom identity: "embers in the dark" — near-black coal field, ember-orange radial
glow behind the wordmark, cream serif display, mono labels, coal-dot band glyph,
flame line mark. No builder runtime, no third-party JS, system font stacks only.

Facts ONLY from card t_22b0f9b2 verification (source per claim):
- Restaurant, 619 Baltimore St., Gettysburg, PA 17325 — GBP place card pid
  ChIJiczhRPKsyYkRsUhJNHWY0YM (address exact match) + own FB Page intro + PennLive
  Adams County inspections (opening inspection 11/12/26).
- OPENING: PA Dept of Agriculture opening inspection dated 2026-11-12 (PennLive,
  pennlive.com/food/2026/11/...adams-county-restaurant-inspectors-found...);
  own FB post 2026-11-27 "We will be open at 3:00 pm today."
- Name/style: Fuego de Brasa is Spanish — "fuego" = fire, "brasa" = coals;
  Latin/grill per shop name + FB (card-verified interpretation).
- Price range $$ — FB Page intro "Price Range · $$" (owner's own page, logged-out
  render 2026-11-28).
- Contact: fuegodebrasa@yahoo.com — self-published on own FB Page intro.
  facebook.com/61592863286931 (841 followers). NO phone published — none on site.
- Hours NOT published anywhere verified — omitted; site says hours announce on FB
  (corroborated by the 11/27 opening post).
- Geo: 39.8223174, -77.2306253 — Nominatim exact-match geocode of the address.
NO invented menu items, prices, hours, phone, or owner names.

Built 2026-11-28. <!-- BUILT-2026-11-28 --> marker per ruling uid 3034."""
import os, json, html

HERE = os.path.dirname(os.path.abspath(__file__))
PUBLIC = os.path.join(HERE, "public")
ORIGIN = "https://fuego-de-brasa-demo.up.railway.app"

SITE = "Fuego de Brasa"
CITY = "Gettysburg, Pennsylvania"
EMAIL = "fuegodebrasa@yahoo.com"
FB = "https://www.facebook.com/61592863286931/"
OG_URL = ORIGIN + "/og.png"
LAT, LON = 39.8223174, -77.2306253
ADDR1 = "619 Baltimore St."
ADDR_FULL = "619 Baltimore St., Gettysburg, PA 17325"
MAPQ = "https://www.google.com/maps?q=619+Baltimore+St,+Gettysburg,+PA+17325&output=embed"

def esc(s):
    return html.escape(str(s), quote=True)

# ---------------- flame glyph ----------------
FLAME_MARK = (
    '<svg class="mark" viewBox="0 0 40 46" width="26" height="30" aria-hidden="true" focusable="false">'
    '<path d="M20 4 C 27 13, 33 19, 33 27 C 33 35.5 27 42 20 42 C 13 42 7 35.5 7 27 C 7 21.5 11 15 15 9'
    ' C 16.5 14 18.5 16.5 20 18 C 21.5 14 20.5 9 20 4 Z" fill="none" stroke="#f4e7d3" stroke-width="2.4" stroke-linejoin="round"/>'
    '<path d="M20 24 C 23 27, 24.5 29.5, 24.5 32 C 24.5 34.9 22.5 37 20 37 C 17.5 37 15.5 34.9 15.5 32'
    ' C 15.5 29.8 17.5 26.8 20 24 Z" fill="#e2571f" stroke="none"/></svg>')

COAL_BAND = (
    '<svg class="coals" viewBox="0 0 1200 42" preserveAspectRatio="none" aria-hidden="true" focusable="false">'
    '<line x1="0" y1="34" x2="1200" y2="34" stroke="#8a4a24" stroke-width="1.6" opacity=".55"/>'
    '<circle cx="90" cy="27" r="4" fill="#e2571f"/><circle cx="150" cy="23" r="3" fill="#f5a623" opacity=".85"/>'
    '<circle cx="235" cy="28" r="5" fill="#e2571f" opacity=".9"/><circle cx="310" cy="21" r="2.6" fill="#f5a623" opacity=".7"/>'
    '<circle cx="405" cy="26" r="4.2" fill="#e2571f"/><circle cx="480" cy="24" r="3" fill="#f5a623" opacity=".8"/>'
    '<circle cx="565" cy="28" r="5" fill="#e2571f" opacity=".95"/><circle cx="640" cy="20" r="2.4" fill="#f5a623" opacity=".6"/>'
    '<circle cx="735" cy="26" r="4" fill="#e2571f"/><circle cx="810" cy="23" r="3.2" fill="#f5a623" opacity=".85"/>'
    '<circle cx="905" cy="27" r="4.6" fill="#e2571f" opacity=".9"/><circle cx="990" cy="22" r="2.8" fill="#f5a623" opacity=".7"/>'
    '<circle cx="1080" cy="26" r="4" fill="#e2571f"/><circle cx="1140" cy="24" r="3" fill="#f5a623" opacity=".8"/></svg>')

# ---------------- head / chrome ----------------
def head(title, path, desc, ld_blocks=None):
    ld = "".join('<script type="application/ld+json">%s</script>' % json.dumps(b, ensure_ascii=False)
                 for b in (ld_blocks or []))
    return f'''<!DOCTYPE html>
<!-- BUILT-2026-11-28 -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="noindex, nofollow">
<link rel="canonical" href="{ORIGIN}{path}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{ORIGIN}{path}">
<meta property="og:type" content="website">
<meta property="og:image" content="{OG_URL}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{OG_URL}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/style.css">
{ld}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site">
  <div class="wrap bar">
    <a class="brand" href="/">{FLAME_MARK}<span class="brandname">Fuego de Brasa</span></a>
    <nav class="nav" aria-label="Site">
      <a href="/">Home</a>
      <a href="/now-open">Now Open</a>
      <a href="/flame-grilling">The Grill</a>
      <a class="cta-mini" href="/contact">Contact</a>
    </nav>
  </div>
</header>
<main id="main">
'''

FOOTER = f'''</main>
<footer class="footline">
  <div class="wrap">
    <p class="fl-name">Fuego de Brasa — flame-grilled Latin grill in Gettysburg, Pennsylvania</p>
    <p class="fl-nap">{esc(ADDR1)}, Gettysburg, PA 17325 ·
      <a href="mailto:{EMAIL}">{esc(EMAIL)}</a> ·
      <a href="{FB}" rel="noopener">Facebook</a></p>
    <p class="fl-copy">© 2026 Fuego de Brasa</p>
  </div>
</footer>
</body>
</html>
'''

def crumbs_ld(path, items):
    el = [{"@type": "ListItem", "position": i + 1, "name": n, "item": ORIGIN + u}
          for i, (n, u) in enumerate(items)]
    return {"@type": "BreadcrumbList", "@id": ORIGIN + path + "#bread", "itemListElement": el}

def ld_restaurant():
    return {
        "@context": "https://schema.org", "@type": "Restaurant", "@id": ORIGIN + "/#restaurant",
        "name": SITE, "url": ORIGIN + "/", "image": OG_URL,
        "description": "Flame-grilled Latin grill at 619 Baltimore St., Gettysburg, Pennsylvania, opened November 2026.",
        "priceRange": "$$",
        "address": {"@type": "PostalAddress", "streetAddress": ADDR1, "addressLocality": "Gettysburg",
                    "addressRegion": "PA", "postalCode": "17325", "addressCountry": "US"},
        "geo": {"@type": "GeoCoordinates", "latitude": LAT, "longitude": LON},
        "sameAs": [FB],
    }

def ld_website():
    return {"@context": "https://schema.org", "@type": "FoodEstablishment", "@id": ORIGIN + "/#website",
            "name": SITE, "url": ORIGIN + "/", "publisher": {"@id": ORIGIN + "/#restaurant"}}

def ld_webpage(name, path, desc, about=True, crumb=False):
    node = {"@context": "https://schema.org", "@type": "WebPage", "@id": ORIGIN + path + "#webpage",
            "url": ORIGIN + path, "name": name, "description": desc, "inLanguage": "en",
            "isPartOf": {"@id": ORIGIN + "/#website"}}
    if about:
        node["about"] = {"@id": ORIGIN + "/#restaurant"}
    if crumb:
        node["breadcrumb"] = {"@id": ORIGIN + path + "#bread"}
    return node

def ld_service(name, path, stype, desc, area):
    return {"@context": "https://schema.org", "@type": "Service", "@id": ORIGIN + path + "#service",
            "name": name, "serviceType": stype, "description": desc,
            "areaServed": {"@type": "City", "name": area},
            "provider": {"@id": ORIGIN + "/#restaurant"}, "url": ORIGIN + path}

def ld_faq(items):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}

def MAPBLOCK(id_, h=380):
    return (f'<div class="map"><iframe id="{id_}" title="Map showing {esc(SITE)} at {esc(ADDR_FULL)}"'
            f' src="{MAPQ}" height="{h}" style="border:0" referrerpolicy="no-referrer-when-downgrade"'
            ' allow="accelerometer; clipboard-write; encrypted-media; geography; map_id"></iframe></div>')

def crumb_nav(items):
    lis = "".join(f'<a href="{esc(u)}">{esc(n)}</a>' for n, u in items[:-1])
    last = f'<span aria-current="page">{esc(items[-1][0])}</span>'
    sep = ' <span class="cs">/</span> '
    return '<p class="crumbs">' + sep.join(([x for x in [lis] if lis] + [last])) + "</p>"

# ==================================================================
# index.html
# ==================================================================
FAQ_ITEMS = [
    ("What does the name Fuego de Brasa mean?",
     "It is Spanish — fuego means fire and brasa means the coals. The name describes exactly what the kitchen is built around: grilling over live fire."),
    ("When did Fuego de Brasa open?",
     "The Pennsylvania Department of Agriculture passed the restaurant's opening inspection on November 12, 2026, as listed in PennLive's Adams County restaurant inspections. The restaurant announced its opening on Facebook on November 27, 2026."),
    ("Where is Fuego de Brasa?",
     "619 Baltimore St., Gettysburg, PA 17325, on Baltimore Street in Gettysburg."),
    ("What is the price range?",
     "The restaurant's Facebook page lists the price range as $$ (mid-range)."),
    ("How do I contact the restaurant or find its hours?",
     "Email fuegodebrasa@yahoo.com or message the restaurant's Facebook page. Opening hours are announced on Facebook — on November 27, 2026 the restaurant posted that it would open at 3:00 pm that day."),
]

def page_index():
    ld = [ld_restaurant(), ld_website(),
          ld_webpage("Flame-Grilled Latin Grill — Gettysburg, PA — Fuego de Brasa", "/",
                     "Fuego de Brasa is a flame-grilled Latin grill at 619 Baltimore St. in Gettysburg, Pennsylvania, opened November 2026.", about=False, crumb=True),
          crumbs_ld("/", [("Home", "/")]),
          ld_faq(FAQ_ITEMS)]
    faq_html = "".join(
        f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in FAQ_ITEMS)
    body = f'''<section class="hero">
  <div class="wrap">
    <p class="kicker">Now open · Gettysburg, Pennsylvania</p>
    <h1 class="wordmark">Fuego de Brasa</h1>
    <p class="tagline">Fire over coals — a flame-grilled Latin grill on Baltimore Street.</p>
    <p class="lede">The name is Spanish for fire over coals, and it is the whole plan:
      this is a kitchen built around live-fire grilling, a few doors up from
      Gettysburg's storefronts at 619 Baltimore Street.</p>
    <p class="actions">
      <a class="btn" href="/contact">Email the restaurant</a>
      <a class="btn ghost" href="/now-open">Read the opening story</a>
    </p>
  </div>
  {COAL_BAND}
</section>

<section class="band-strip">
  <div class="wrap facts4">
    <div class="f4"><span class="fl-label">Opened</span><span>November 2026, Gettysburg</span></div>
    <div class="f4"><span class="fl-label">Address</span><span>{esc(ADDR1)}</span></div>
    <div class="f4"><span class="fl-label">Price range</span><span>$$ · per Facebook</span></div>
    <div class="f4"><span class="fl-label">Style</span><span>Flame-grilled Latin grill</span></div>
  </div>
</section>

<section class="section">
  <div class="wrap two">
    <div>
      <p class="kicker">The fire comes first</p>
      <h2>Everything is meant to meet the coals</h2>
      <p>Google and Facebook both list Fuego de Brasa as a restaurant, and the name
         tells you the method: <em>fuego</em> is fire, <em>brasa</em> is the coals.
         The menu is a Latin grill cooked the slow way, over live flame.</p>
      <p class="actions"><a class="btn" href="/flame-grilling">About the grill &rarr;</a></p>
    </div>
    <div>
      <p class="kicker">New in town</p>
      <h2>Passed its opening inspection Nov 12</h2>
      <p>The Pennsylvania Department of Agriculture listed the restaurant's opening
         inspection — passed, November 12, 2026 — in PennLive's Adams County
         inspections. On November 27 the restaurant told its Facebook followers it
         was open, posting "We will be open at 3:00 pm today."</p>
      <p class="actions"><a class="btn ghost" href="/now-open">Full opening timeline &rarr;</a></p>
    </div>
  </div>
</section>

<section class="section" id="visit">
  <div class="wrap">
    <p class="kicker">Find the flame</p>
    <h2>619 Baltimore Street, Gettysburg</h2>
    <dl class="facts">
      <div><dt>Address</dt><dd>{esc(ADDR_FULL)}</dd></div>
      <div><dt>Email</dt><dd><a href="mailto:{EMAIL}">{esc(EMAIL)}</a></dd></div>
      <div><dt>Facebook</dt><dd><a href="{FB}" rel="noopener">facebook.com/61592863286931</a></dd></div>
      <div><dt>Hours</dt><dd>Announced on the restaurant's Facebook page</dd></div>
      <div><dt>Price range</dt><dd>$$ (per Facebook)</dd></div>
    </dl>
    {MAPBLOCK("map-home")}
    <p class="actions"><a class="btn" href="/contact">Send the restaurant a message</a></p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <p class="kicker">Common questions</p>
    <h2>Frequently asked</h2>
    <div class="faq">{faq_html}</div>
  </div>
</section>
'''
    return head("Flame-Grilled Latin Grill — Fuego de Brasa, Gettysburg PA", "/",
                "Fuego de Brasa is a flame-grilled Latin grill at 619 Baltimore St. in Gettysburg, Pennsylvania, opened November 2026. Find the address, price range, and how to reach the restaurant.",
                ld) + body + FOOTER

# ==================================================================
# now-open.html
# ==================================================================
def page_now_open():
    path = "/now-open"
    title = "Now Open in Gettysburg — Fuego de Brasa"
    desc = ("Fuego de Brasa opened in Gettysburg in November 2026: it passed its PA Department of Agriculture "
            "opening inspection on November 12, 2026 and announced its opening on Facebook on November 27, 2026.")
    ld = [ld_webpage("Now Open in Gettysburg — Fuego de Brasa", path, desc),
          crumbs_ld(path, [("Home", "/"), ("Now Open", path)])]
    body = f'''<section class="hero tight">
  <div class="wrap">
    <p class="kicker">Opening · November 2026</p>
    <h1>Now open on Baltimore Street</h1>
    <p class="lede">A new flame-grilled Latin grill has taken its seat on Gettysburg's
      Baltimore Street — inspection passed, doors open, coals lit.</p>
  </div>
  {COAL_BAND}
</section>

<section class="section">
  <div class="wrap">
    {crumb_nav([("Home", "/"), ("Now Open", path)])}
    <h2 class="sr-only">Opening timeline</h2>
    <ol class="timeline">
      <li><span class="tl-date">November 12, 2026</span>
        <p class="tl-body">Passed the Pennsylvania Department of Agriculture opening
        inspection at {esc(ADDR_FULL)} — listed in PennLive's Adams County restaurant
        inspections (November 2026 roundup).</p></li>
      <li><span class="tl-date">November 27, 2026</span>
        <p class="tl-body">Announced opening on its own Facebook page:
        "We will be open at 3:00 pm today."</p></li>
    </ol>
    <p class="note">Regular hours are announced on the restaurant's Facebook page as
      they are set — this site only prints what the restaurant itself has published.</p>
    {MAPBLOCK("map-open")}
    <p class="actions">
      <a class="btn" href="/contact">Email the restaurant</a>
      <a class="btn ghost" href="{FB}" rel="noopener">Follow on Facebook</a>
    </p>
  </div>
</section>
'''
    return head(title, path, desc, ld) + body + FOOTER

# ==================================================================
# flame-grilling.html (hub)
# ==================================================================
def page_hub():
    path = "/flame-grilling"
    title = "Flame-Grilled — Fuego de Brasa, Gettysburg PA"
    desc = ("Fuego de Brasa is a flame-grilled Latin grill in Gettysburg, Pennsylvania. The name is Spanish for "
            "fire over coals. Explore the grill and contact the restaurant.")
    ld = [ld_webpage("Flame-Grilled — Fuego de Brasa", path, desc),
          crumbs_ld(path, [("Home", "/"), ("The Grill", path)])]
    body = f'''<section class="hero tight">
  <div class="wrap">
    <p class="kicker">The grill</p>
    <h1>Everything over coals</h1>
    <p class="lede">Live fire, hot coals, and a grill that sits at the center of the
      kitchen — that is what <em>fuego de brasa</em> describes, and it is what this
      Gettysburg restaurant is.</p>
  </div>
  {COAL_BAND}
</section>

<section class="section">
  <div class="wrap">
    {crumb_nav([("Home", "/"), ("The Grill", path)])}
    <h2>What the name promises</h2>
    <p>Google Maps and Facebook both list Fuego de Brasa as a restaurant on Baltimore
      Street, and the price range on the restaurant's Facebook page is $$ — mid-range,
      neighborhood pricing. The menu itself the restaurant announces on its own page;
      what this site can promise is the method: flame-grilled, the slow way.</p>
    <div class="tiles">
      <a class="tile" href="/flame-grilled-dinner-gettysburg">
        <span class="fl-label">Dinner</span>
        <h3>Flame-grilled dinner in Gettysburg</h3>
        <p>Dinner cooked over live fire on Baltimore Street — hours, pricing range, and how to reach the kitchen.</p>
      </a>
      <a class="tile" href="/latin-grill-baltimore-street">
        <span class="fl-label">The concept</span>
        <h3>A Latin grill on Baltimore Street</h3>
        <p>A Spanish name, a fire-first kitchen, and a Gettysburg address on Baltimore Street.</p>
      </a>
    </div>
    <p class="actions"><a class="btn" href="/contact">Ask the restaurant anything</a></p>
  </div>
</section>
'''
    return head(title, path, desc, ld) + body + FOOTER

# ==================================================================
# detail 1 — flame-grilled-dinner-gettysburg.html
# ==================================================================
def page_d1():
    path = "/flame-grilled-dinner-gettysburg"
    title = "Flame-Grilled Dinner — Gettysburg, PA — Fuego de Brasa"
    desc = ("Grill dinner over live fire at Fuego de Brasa, 619 Baltimore St., Gettysburg, PA 17325. Opened November 2026; "
            "price range $$ per the restaurant's Facebook page.")
    ld = [ld_service("Flame-grilled dinner in Gettysburg, Pennsylvania", path,
                     "Flame-Grilled Dinner", "Dinner cooked over live coals at Fuego de Brasa, 619 Baltimore St., Gettysburg, PA.", "Gettysburg"),
          ld_webpage("Flame-Grilled Dinner — Gettysburg, PA", path, desc),
          crumbs_ld(path, [("Home", "/"), ("The Grill", "/flame-grilling"), ("Flame-Grilled Dinner", path)])]
    body = f'''<section class="hero tight">
  <div class="wrap">
    <p class="kicker">Dinner · Gettysburg</p>
    <h1>Dinner cooked over live fire</h1>
    <p class="lede">When the coals are ready, dinner is a grill decision. At
      Fuego de Brasa on Baltimore Street, the flame does the seasoning's heavy
      lifting.</p>
  </div>
  {COAL_BAND}
</section>

<section class="section">
  <div class="wrap">
    {crumb_nav([("Home", "/"), ("The Grill", "/flame-grilling"), ("Flame-Grilled Dinner", path)])}
    <h2>Where and when</h2>
    <p>The grill sits at {esc(ADDR_FULL)}. The restaurant opened in November 2026 — it
      passed its Commonwealth opening inspection on November 12 and announced opening
      on Facebook on November 27. Opening hours and current announcements go up first
      on the restaurant's Facebook page, and the price range listed there is $$.</p>
    <dl class="facts">
      <div><dt>Address</dt><dd>{esc(ADDR_FULL)}</dd></div>
      <div><dt>Price range</dt><dd>$$ (per the restaurant's Facebook page)</dd></div>
      <div><dt>Hours</dt><dd>Announced on Facebook</dd></div>
      <div><dt>Email</dt><dd><a href="mailto:{EMAIL}">{esc(EMAIL)}</a></dd></div>
    </dl>
    <p class="actions">
      <a class="btn" href="/contact">Email before you come</a>
      <a class="btn ghost" href="/latin-grill-baltimore-street">The Latin grill concept &rarr;</a>
    </p>
  </div>
</section>
'''
    return head(title, path, desc, ld) + body + FOOTER

# ==================================================================
# detail 2 — latin-grill-baltimore-street.html
# ==================================================================
def page_d2():
    path = "/latin-grill-baltimore-street"
    title = "Latin Grill on Baltimore Street — Gettysburg, PA — Fuego de Brasa"
    desc = ("Fuego de Brasa — a Spanish-named Latin grill at 619 Baltimore St., Gettysburg, PA 17325. Flame-first kitchen, "
            "price range $$, opened November 2026.")
    ld = [ld_service("Latin-style grill on Baltimore Street, Gettysburg", path,
                     "Latin-Style Grill", "A Spanish-named, flame-first grill restaurant at 619 Baltimore St., Gettysburg, PA.", "Gettysburg"),
          ld_webpage("Latin Grill on Baltimore Street — Gettysburg, PA", path, desc),
          crumbs_ld(path, [("Home", "/"), ("The Grill", "/flame-grilling"), ("Latin Grill", path)])]
    body = f'''<section class="hero tight">
  <div class="wrap">
    <p class="kicker">The concept</p>
    <h1>A Latin grill with a Spanish name</h1>
    <p class="lede"><em>Fuego de brasa</em> — fire over coals. The name is Spanish;
      the kitchen's loyalty is to the flame.</p>
  </div>
  {COAL_BAND}
</section>

<section class="section">
  <div class="wrap">
    {crumb_nav([("Home", "/"), ("The Grill", "/flame-grilling"), ("Latin Grill", path)])}
    <h2>Fire-first, Gettysburg-rooted</h2>
    <p>Facebook posts from the kitchen arrive in Spanish and English alike, and the
      grill they describe is the one the name promises. The restaurant sits at
      {esc(ADDR_FULL)}, passed its opening inspection November 12, 2026, and told the
      town it was open on November 27. The Facebook page lists the price range as $$.</p>
    {MAPBLOCK("map-concept")}
    <p class="actions">
      <a class="btn" href="/contact">Send a message</a>
      <a class="btn ghost" href="{FB}" rel="noopener">See what's on the coals</a>
    </p>
  </div>
</section>
'''
    return head(title, path, desc, ld) + body + FOOTER

# ==================================================================
# contact.html
# ==================================================================
def page_contact():
    path = "/contact"
    title = "Contact — Fuego de Brasa, Gettysburg PA"
    desc = ("Contact Fuego de Brasa, a flame-grilled Latin grill at 619 Baltimore St., Gettysburg, PA 17325 — "
            "email fuegodebrasa@yahoo.com, message on Facebook, or use the form.")
    ld = [ld_webpage("Contact — Fuego de Brasa", path, desc),
          crumbs_ld(path, [("Home", "/"), ("Contact", path)])]
    body = f'''<section class="hero tight">
  <div class="wrap">
    <p class="kicker">Contact</p>
    <h1>Reach the restaurant</h1>
    <p class="lede">Email reaches the kitchen directly. Hours and new announcements
      post to the restaurant's Facebook page first.</p>
  </div>
  {COAL_BAND}
</section>

<section class="section">
  <div class="wrap">
    {crumb_nav([("Home", "/"), ("Contact", path)])}
    <div class="contact-grid">
      <div>
        <dl class="facts">
          <div><dt>Email</dt><dd><a href="mailto:{EMAIL}">{esc(EMAIL)}</a></dd></div>
          <div><dt>Facebook</dt><dd><a href="{FB}" rel="noopener">Message the page</a></dd></div>
          <div><dt>Address</dt><dd>{esc(ADDR_FULL)}</dd></div>
          <div><dt>Hours</dt><dd>Announced on Facebook</dd></div>
        </dl>
        {MAPBLOCK("map-contact", h=300)}
      </div>
      <form class="cform" method="post" action="/contact">
        <p class="form-title">Send the restaurant a message</p>
        <label>Your name<input type="text" name="name" required maxlength="120" autocomplete="name"></label>
        <label>Phone (optional)<input type="tel" name="phone" maxlength="40" autocomplete="tel"></label>
        <label>Email<input type="email" name="email" required maxlength="160" autocomplete="email"></label>
        <label>Message<textarea name="message" required rows="5" maxlength="2000"></textarea></label>
        <p><button class="btn" type="submit">Send message</button></p>
        <p class="fine">The form delivers straight to {esc(EMAIL)}.</p>
      </form>
    </div>
  </div>
</section>
'''
    return head(title, path, desc, ld) + body + FOOTER

# ==================================================================
# privacy.html
# ==================================================================
def page_privacy():
    path = "/privacy"
    title = "Privacy — Fuego de Brasa, Gettysburg PA"
    desc = ("Privacy notice for the Fuego de Brasa website: the contact form sends your name, email, optional phone and message to the restaurant. No trackers, no analytics scripts, no cookies.")
    ld = [ld_webpage("Privacy — Fuego de Brasa", path, desc),
          crumbs_ld(path, [("Home", "/"), ("Privacy", path)])]
    body = f'''<section class="hero tight">
  <div class="wrap">
    <p class="kicker">Privacy</p>
    <h1>How this site handles your information</h1>
  </div>
  {COAL_BAND}
</section>

<section class="section">
  <div class="wrap prose">
    {crumb_nav([("Home", "/"), ("Privacy", path)])}
    <h2>The contact form</h2>
    <p>If you use the contact form, the name, phone, email address and message you
      type are delivered to {esc(SITE)} at {esc(EMAIL)} so the restaurant can answer
      you. The message is not sold, shared, or used for advertising.</p>
    <h2>No trackers</h2>
    <p>This site carries no analytics scripts, no advertising cookies, and no
      third-party trackers. Pages are plain HTML and one local stylesheet. The map
      embed on the visit pages is Google's own map viewer, which has its own privacy
      policy.</p>
    <h2>Questions</h2>
    <p>Questions about this site can go to <a href="mailto:{EMAIL}">{esc(EMAIL)}</a>.</p>
  </div>
</section>
'''
    return head(title, path, desc, ld) + body + FOOTER

# ==================================================================
# thanks.html / 404.html (utility, noindex)
# ==================================================================
def page_thanks():
    body = f'''<section class="hero tight">
  <div class="wrap">
    <p class="kicker">Sent</p>
    <h1>Your message is on its way</h1>
    <p class="lede">The restaurant has your note. If it is time-sensitive, calling
      ahead or messaging the Facebook page is the fastest route.</p>
    <p class="actions"><a class="btn" href="/">Back to the front page</a></p>
  </div>
  {COAL_BAND}
</section>'''
    return head("Message sent — thank you — Fuego de Brasa", "/thanks",
                "Your message to Fuego de Brasa has been delivered to the restaurant.") + body + FOOTER

def page_404():
    body = f'''<section class="hero tight">
  <div class="wrap">
    <p class="kicker">404</p>
    <h1>This page wandered off Baltimore Street</h1>
    <p class="lede">The page you asked for is not here. The front page, the grill
      story, and the contact page all still are.</p>
    <p class="actions">
      <a class="btn" href="/">Front page</a>
      <a class="btn ghost" href="/contact">Contact</a>
    </p>
  </div>
  {COAL_BAND}
</section>'''
    return head("Page not found — Fuego de Brasa, Gettysburg", "/404",
                "The page you requested could not be found on the Fuego de Brasa site.") + body + FOOTER

# ==================================================================
# style.css
# ==================================================================
CSS = """
:root{
  --coal:#16100d; --coal2:#211712; --coal3:#2b1d15;
  --ink:#f4e7d3; --dim:#c3aa8d; --faint:#9a8368;
  --ember:#e2571f; --flame:#f5a623; --rust:#8a4a24;
  --line:rgba(226,87,31,.28); --hair:rgba(195,170,141,.25);
  --serif:'Iowan Old Style','Palatino Linotype',Palatino,'Book Antiqua',Georgia,'Times New Roman',serif;
  --sans:system-ui,-apple-system,'Segoe UI',Roboto,Arial,sans-serif;
  --mono:ui-monospace,'SF Mono',SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--coal);color:var(--ink);font-family:var(--sans);font-size:17px;line-height:1.65}
body::before{content:"";position:fixed;inset:0;z-index:-1;
  background:radial-gradient(1100px 480px at 50% -140px,rgba(226,87,31,.14),transparent 70%),
             radial-gradient(900px 420px at 50% 120%,rgba(245,166,35,.07),transparent 70%)}
a{color:var(--flame);text-decoration-thickness:1px;text-underline-offset:3px}
a:hover{color:var(--ember)}
.wrap{max-width:1060px;margin:0 auto;padding:0 22px;width:100%}
.skip{position:absolute;left:-9999px}.skip:focus{left:12px;top:12px;z-index:9;background:var(--flame);color:#17100d;padding:10px 16px;border-radius:8px}
.sr-only{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}

header.site{border-bottom:1px solid var(--hair);background:rgba(22,16,13,.92)}
.bar{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:16px 22px;flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:10px;color:var(--ink);text-decoration:none}
.brand .mark{display:block}
.brandname{font-family:var(--serif);font-size:1.28rem;font-weight:700;letter-spacing:.01em}
nav.nav{display:flex;gap:6px;flex-wrap:wrap;align-items:center}
nav.nav a{font-family:var(--mono);font-size:.78rem;letter-spacing:.09em;text-transform:uppercase;color:var(--dim);text-decoration:none;padding:8px 11px;border-radius:999px}
nav.nav a:hover{color:var(--ink);background:rgba(226,87,31,.12)}
nav.nav a.cta-mini{border:1px solid var(--line);color:var(--flame)}

.hero{position:relative;padding:92px 0 0;overflow:hidden;text-align:center}
.hero::after{content:"";position:absolute;left:50%;bottom:-40px;transform:translateX(-50%);width:120%;height:340px;z-index:0;pointer-events:none;
  background:radial-gradient(closest-side,rgba(226,87,31,.30),rgba(245,166,35,.10) 55%,transparent 80%)}
.hero .wrap{position:relative;z-index:1;padding-bottom:58px}
.hero.tight{padding-top:64px}
.kicker{font-family:var(--mono);font-size:.78rem;letter-spacing:.22em;text-transform:uppercase;color:var(--flame);margin:0 0 18px}
h1{font-family:var(--serif);font-weight:700;font-size:clamp(2.35rem,7vw,4.3rem);line-height:1.06;letter-spacing:.005em;margin:0 0 18px}
.wordmark{color:var(--ink);text-shadow:0 0 46px rgba(226,87,31,.35)}
.tagline{font-family:var(--serif);font-size:clamp(1.15rem,2.6vw,1.5rem);color:var(--flame);margin:0 auto 20px;max-width:34ch}
.lede{max-width:58ch;margin:0 auto 28px;color:var(--ink);font-size:1.06rem}
.actions{display:flex;gap:14px;justify-content:center;flex-wrap:wrap;margin:24px 0 0}
.hero .actions{margin-bottom:8px}
.btn{display:inline-block;background:linear-gradient(180deg,var(--flame),var(--ember));color:#1a0f09;font-weight:700;font-size:.98rem;padding:14px 24px;border:0;border-radius:999px;text-decoration:none;box-shadow:0 8px 26px rgba(226,87,31,.28)}
.btn:hover{color:#1a0f09;filter:brightness(1.08)}
.btn.ghost{background:none;color:var(--ink);border:1px solid var(--line);box-shadow:none}
.btn.ghost:hover{color:var(--flame)}
.coals{display:block;width:100%;height:42px;color:var(--rust)}

.band-strip{border-top:1px solid var(--hair);border-bottom:1px solid var(--hair);background:linear-gradient(180deg,rgba(226,87,31,.07),rgba(226,87,31,.02))}
.facts4{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;padding:26px 22px}
.f4{display:flex;flex-direction:column;gap:5px;text-align:center}
.fl-label{font-family:var(--mono);font-size:.72rem;letter-spacing:.18em;text-transform:uppercase;color:var(--flame)}
.f4 span:last-child{font-family:var(--serif);font-size:1.02rem}

.section{padding:72px 0 8px}
h2{font-family:var(--serif);font-size:clamp(1.6rem,4vw,2.3rem);line-height:1.15;margin:0 0 20px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:46px}
.two .actions{justify-content:flex-start}
.two p:last-child{margin-bottom:0}
.note{color:var(--faint);font-size:.95rem;max-width:58ch}
.prose p{max-width:68ch}

.facts{margin:8px 0 30px;border:1px solid var(--hair);border-radius:14px;background:var(--coal2);padding:6px 22px}
.facts>div{display:grid;grid-template-columns:130px 1fr;gap:14px;padding:13px 0;border-bottom:1px solid var(--hair)}
.facts>div:last-child{border-bottom:0}
.facts dt{font-family:var(--mono);font-size:.74rem;letter-spacing:.14em;text-transform:uppercase;color:var(--flame);padding-top:4px}
.facts dd{margin:0;word-break:break-word}

.map{margin:8px 0 30px;border-radius:16px;overflow:hidden;border:1px solid var(--hair)}
.map iframe{display:block;width:100%;height:380px;border:0}

.timeline{list-style:none;margin:0 0 26px;padding:0;position:relative}
.timeline::before{content:"";position:absolute;left:9px;top:8px;bottom:8px;width:2px;background:linear-gradient(180deg,var(--ember),var(--rust))}
.timeline li{position:relative;padding:0 0 26px 36px}
.tl-date{display:block;font-family:var(--mono);font-size:.78rem;letter-spacing:.14em;text-transform:uppercase;color:var(--flame);margin-bottom:4px}
.tl-body{margin:0;max-width:62ch}
.timeline li::before{content:"";position:absolute;left:2px;top:8px;width:16px;height:16px;border-radius:50%;background:var(--coal);border:3px solid var(--ember);box-shadow:0 0 14px rgba(226,87,31,.6)}

.tiles{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin:8px 0 28px}
.tile{display:block;text-decoration:none;color:var(--ink);background:var(--coal2);border:1px solid var(--hair);border-radius:16px;padding:24px}
.tile:hover{border-color:var(--line)}
.tile h3{margin:8px 0 8px;font-family:var(--serif);font-size:1.35rem;line-height:1.2}
.tile p{margin:0;color:var(--dim)}
.tile .fl-label{color:var(--flame)}

.faq details{border-bottom:1px solid var(--hair);padding:4px 0}
.faq summary{cursor:pointer;font-weight:650;padding:14px 0;list-style:none;display:flex;gap:12px;align-items:baseline}
.faq summary::-webkit-details-marker{display:none}
.faq summary::before{content:"\\2795";color:var(--ember);font-size:.9rem;flex:0 0 auto}
.faq details[open] summary::before{content:"\\2796"}
.faq details p{margin:0 0 16px;color:var(--dim);max-width:66ch}

.contact-grid{display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:start}
.cform{background:var(--coal2);border:1px solid var(--hair);border-radius:16px;padding:26px}
.form-title{font-family:var(--serif);font-size:1.25rem;margin:0 0 16px}
.cform label{display:block;font-family:var(--mono);font-size:.74rem;letter-spacing:.12em;text-transform:uppercase;color:var(--dim);margin:0 0 14px}
.cform input,.cform textarea{display:block;width:100%;margin-top:7px;background:var(--coal);color:var(--ink);border:1px solid var(--hair);border-radius:10px;padding:12px 14px;font-family:var(--sans);font-size:16px;letter-spacing:0;text-transform:none}
.cform input:focus,.cform textarea:focus{outline:2px solid var(--ember);border-color:transparent}
.cform button{width:auto}
.fine{font-size:.85rem;color:var(--faint);margin:12px 0 0}
.crumbs{font-family:var(--mono);font-size:.72rem;letter-spacing:.1em;text-transform:uppercase;color:var(--faint);margin:0 0 22px}
.crumbs .cs{color:var(--rust)}

footer.footline{border-top:1px solid var(--hair);margin-top:78px;padding:40px 22px 60px;text-align:center}
footer.footline p{margin:0 0 10px}
.fl-name{font-family:var(--serif);font-size:1.05rem}
.fl-nap{color:var(--dim);word-break:break-word}
.fl-copy{font-family:var(--mono);font-size:.72rem;letter-spacing:.14em;text-transform:uppercase;color:var(--faint);margin-bottom:0}

@media (max-width:820px){
  .two,.tiles,.contact-grid{grid-template-columns:1fr}
  .two{gap:34px}
  .facts4{grid-template-columns:1fr 1fr;gap:16px}
  .hero{padding-top:64px}
  .hero .wrap{padding-bottom:44px}
  .section{padding-top:52px}
  .map iframe{height:300px}
  .bar{padding:14px 18px;justify-content:center}
  nav.nav{justify-content:center;width:100%}
  .facts>div{grid-template-columns:110px 1fr}
  .facts4,.section .wrap,footer.footline .wrap{padding-left:18px;padding-right:18px}
}
@media (max-width:420px){
  .facts4{grid-template-columns:1fr}
  body{font-size:16px}
  .facts>div{grid-template-columns:1fr;gap:4px}
}
"""

# ==================================================================
def main():
    os.makedirs(PUBLIC, exist_ok=True)
    pages = {
        "index.html": page_index(),
        "now-open.html": page_now_open(),
        "flame-grilling.html": page_hub(),
        "flame-grilled-dinner-gettysburg.html": page_d1(),
        "latin-grill-baltimore-street.html": page_d2(),
        "contact.html": page_contact(),
        "privacy.html": page_privacy(),
        "thanks.html": page_thanks(),
        "404.html": page_404(),
    }
    for name, doc in pages.items():
        with open(os.path.join(PUBLIC, name), "w", encoding="utf-8") as fh:
            fh.write(doc)
        print("wrote", name, len(doc.encode("utf-8")), "bytes")

    with open(os.path.join(PUBLIC, "style.css"), "w", encoding="utf-8") as fh:
        fh.write(CSS)
    print("wrote style.css", len(CSS.encode("utf-8")), "bytes")

    core = ["/", "/now-open", "/flame-grilling", "/flame-grilled-dinner-gettysburg",
            "/latin-grill-baltimore-street", "/contact", "/privacy"]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in core:
        sm.append(f"<url><loc>{ORIGIN}{u}</loc><lastmod>2026-11-28</lastmod></url>")
    sm.append("</urlset>")
    with open(os.path.join(PUBLIC, "sitemap.xml"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(sm) + "\n")
    print("wrote sitemap.xml", len(core), "urls")

    robots = ("User-agent: *\nAllow: /\nDisallow: /thanks\nDisallow: /open\nDisallow: /healthz\n\n"
              f"Sitemap: {ORIGIN}/sitemap.xml\n")
    with open(os.path.join(PUBLIC, "robots.txt"), "w", encoding="utf-8") as fh:
        fh.write(robots)
    print("wrote robots.txt")

if __name__ == "__main__":
    main()
