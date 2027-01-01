#!/usr/bin/env python3
"""Generate /care/ pages, /care/data.json, sitemap + llms.txt entries from care_data.py.
Run from repo root:  python3 _tools/build_care.py
Idempotent. Safe to re-run after editing care_data.py."""
import json, os, re, html, sys, datetime, subprocess
sys.path.insert(0, os.path.dirname(__file__))
from care_data import ALL

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://freshwaterguides.com"
# Real build date (was hardcoded to "2026-10-07" forever -- every rebuild kept
# stamping that frozen date into dateModified, the sitemap, and the visible
# "Updated ..." byline no matter how many days/entries later it actually ran).
TODAY = datetime.date.today().isoformat()
TODAY_LONG = datetime.date.today().strftime("%B %-d, %Y")
E = html.escape

_first_commit_cache = {}

def original_date_published(slug, fallback):
    """A care page's true original datePublished, taken from git history
    (the date the file was first committed) rather than from the existing
    file's own datePublished field -- the old hardcoded-TODAY bug means any
    page added after 2026-10-07 already has a wrong "2026-10-07" baked into
    it, so scraping the file would just keep propagating that error."""
    rel = f"care/{slug}/index.html"
    if rel in _first_commit_cache:
        return _first_commit_cache[rel]
    date = fallback
    try:
        # No --follow: these are freshly-generated files, not renames, and
        # --follow's similarity-based rename detection false-matches them
        # against older unrelated pages that share the same boilerplate
        # template, which silently produces a too-old date.
        out = subprocess.run(
            ["git", "log", "--diff-filter=A", "--format=%ad", "--date=short", "--", rel],
            cwd=ROOT, capture_output=True, text=True, timeout=10).stdout.strip()
        if out:
            date = out.splitlines()[-1]  # oldest add-commit if more than one
    except Exception:
        pass
    _first_commit_cache[rel] = date
    return date

STORES = [
    dict(id="convoy", name="Pet Zone Convoy", addr="4160 Convoy St, San Diego, CA 92111", phone="(858) 987-0309", tel="+18589870309",
         hours="Open daily, 10am-6pm", focus="Aquascaping, planted tanks"),
    dict(id="midcity", name="Pet Zone Mid-City", addr="4266 University Ave, San Diego, CA 92105", phone="(619) 283-1812", tel="+16192831812",
         hours="Closed Monday; Tue-Fri 10:30am-6pm, Sat 11am-6pm, Sun 11am-4pm", focus="Monster fish, koi"),
]

def rng(t, unit=""):
    lo, hi = t
    f = lambda v: ("%g" % v)
    return f"{f(lo)}-{f(hi)}{unit}"

def a_an(word):
    return "an" if word[:1].lower() in "aeiou" else "a"

def tap_fit(e):
    lo, hi = e["ph"] if isinstance(e["ph"], tuple) else tuple(float(x) for x in e["ph"].split("-"))
    if lo >= 7.0:
        return "Naturally suited to San Diego's hard, alkaline tap water once it is dechlorinated (the city uses chloramine, so use a conditioner that handles it)."
    if hi >= 7.8:
        return "Tolerates San Diego's hard, alkaline tap water (pH roughly 7.6-8.6) with slow acclimation and a conditioner that handles chloramine."
    if hi >= 7.5:
        return "Captive-bred stock usually adapts to San Diego tap water with slow acclimation. For best color and health, many keepers blend tap with RO/DI water."
    return "Prefers softer, more acidic water than San Diego's tap (pH roughly 7.6-8.6, hard). Most keepers blend tap with RO/DI water or use a remineralized RO/DI supply."

def ph_s(e):
    p = e["ph"]
    return p if isinstance(p, str) else "%.1f-%.1f" % p

def temp_s(e):
    t = e["temp"]
    return t if isinstance(t, str) else rng(t, "°F")

def facts_rows(e):
    k = e["kind"]
    if k == "plant":
        rows = [("Scientific name", e["sci"]), ("Family", e["family"]), ("Origin", e["origin"]), ("Height", e["height"]),
                ("Light", e["light"]), ("CO2", e["co2"]), ("Placement", e["placement"]), ("Growth rate", e["growth"]),
                ("Temperature", temp_s(e)), ("pH", ph_s(e)), ("Difficulty", e["difficulty"]), ("Propagation", e["propagation"])]
    else:
        rows = [("Scientific name", e["sci"]), ("Family", e["family"]), ("Origin", e["origin"]), ("Adult size", e["size"]),
                ("Minimum tank", f"{e['tank']} gallons"), ("Temperature", temp_s(e)), ("pH", ph_s(e)),
                ("Temperament", e["temperament"]), ("Social behavior", e["social"]), ("Swim level", e["level"]),
                ("Difficulty", e["difficulty"]), ("Diet", e["diet"]), ("Typical lifespan", e["life"])]
    return rows

def title_for(e):
    for t in (f"{e['name']} Care: Tank Size, Temperature, pH", f"{e['name']} Care Guide and Facts", f"{e['name']} Care"):
        if len(t) <= 60:
            return t
    return e["name"]

def desc_for(e):
    if e["kind"] == "plant":
        d = f"{e['name']} ({e['sci']}) care: {e['light'].lower()} light, {e['placement'].lower()}, {e['height']} tall, {temp_s(e)}, pH {ph_s(e)}. {e['difficulty']} difficulty."
    else:
        d = f"{e['name']} ({e['sci']}) care: grows to {e['size']}, minimum {e['tank']} gallons, {temp_s(e)}, pH {ph_s(e)}. {e['temperament']}."
    if len(d) > 158:
        d = d[:155].rsplit(" ", 1)[0] + "..."
    return d

HEAD_NAV = """<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
<div class="container nav">
<a class="brand" href="/" aria-label="Freshwater Guides home"><span class="brand-mark" aria-hidden="true"><svg viewBox="0 0 22 40" xmlns="http://www.w3.org/2000/svg"><rect x="1" y="1" width="20" height="38" rx="2" ry="10" class="glass" fill="#e3f0ed" stroke="currentColor" stroke-width="2"/><path d="M2 20h18v10a9 9 0 0 1-18 0z" fill="#8cc152"/><rect x="0" y="0" width="22" height="5" fill="currentColor"/><path d="M12 22h6M12 27h6M12 32h6" stroke="currentColor" stroke-width="1.5"/></svg></span><span>Freshwater<br><strong>Guides</strong></span></a>
<nav aria-label="Main navigation">
<a href="/#start">Start Here</a><a href="/#topics">Topics</a><a href="/#guides">Guides</a><a href="/care/">Care Guides</a><a href="/glossary/">Glossary</a><a href="/#about">About</a>
</nav>
</div>
</header>
"""

def footer_html():
    # reuse the live footer from an existing page so the sitewide sibling row stays in sync
    src = open(os.path.join(ROOT, "san-diego/tap-water/index.html"), encoding="utf-8").read()
    m = re.search(r'<footer class="site-footer">.*?</footer>', src, re.S)
    return m.group(0)

# Sitewide fallback social-share photo for generated pages that have no
# species-specific photo of their own (hub pages, the /care/ index, and the
# handful of species entries with no real photo at all) -- same convention
# the homepage and glossary pages already use: always ship *some* og:image
# rather than let the share-card come back blank. Already live and in use
# on index.html, so this adds no new hotlink risk.
DEFAULT_OG_IMAGE = "https://aquascapesupply.co/cdn/shop/files/DSCF1731_2048x.jpg?v=1613695471"

def head(title, desc, path, extra_ld="", image=None):
    url = f"{BASE}{path}"
    img = image or DEFAULT_OG_IMAGE
    card = "summary_large_image" if img else "summary"
    social = f"""<meta property="og:image" content="{E(img)}">
<meta name="twitter:card" content="{card}">
<meta name="twitter:image" content="{E(img)}">""" if img else '<meta name="twitter:card" content="summary">'
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{E(desc)}">
<meta name="theme-color" content="#0b3f4a">
<title>{E(title)}</title>
<link rel="canonical" href="{url}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gabarito:wght@500;600;700;800&family=Public+Sans:ital,wght@0,400;0,500;0,600;0,700;1,400&display=swap">
<link rel="stylesheet" href="/styles.css">
<link rel="stylesheet" href="/care/care.css?v=3">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="article">
{social}
{extra_ld}
</head>
<body>
"""

def store_block():
    cards = []
    for s in STORES:
        cards.append(f"""<div class="store-card" id="store-{s['id']}"><strong>{E(s['name'])}</strong>
<p>{E(s['addr'])}<br><a href="tel:{s['tel']}">{E(s['phone'])}</a><br>{E(s['hours'])}</p><p class="store-focus">{E(s['focus'])}</p></div>""")
    return f"""<section class="store-block" aria-labelledby="find-us">
<h2 id="find-us">Find it at Pet Zone</h2>
<p>Pet Zone Tropical Fish is a San Diego aquarium store with two locations. Stock changes daily, so call ahead if you are after a specific species or plant. Shop online at <a href="https://www.petzonesd.com/">petzonesd.com</a>.</p>
<div class="store-cards">{''.join(cards)}</div>
</section>"""


_DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
STORE_SCHEMA = {
    "convoy": dict(url="https://www.petzonesd.com/", street="4160 Convoy St", zip="92111",
                   hours=[(_DAYS, "10:00", "18:00")]),
    "midcity": dict(url="https://www.petzonesd.com/", street="4266 University Ave", zip="92105",
                    hours=[(["Tuesday", "Wednesday", "Thursday", "Friday"], "10:30", "18:00"),
                           (["Saturday"], "11:00", "18:00"), (["Sunday"], "11:00", "16:00")]),
}

def petstore_ld():
    """LocalBusiness (PetStore) data for both stores. Matches the visible store cards; no ratings or reviews."""
    nodes = []
    for s in STORES:
        m = STORE_SCHEMA[s["id"]]
        nodes.append({"@type": "PetStore", "@id": f"{BASE}/care/#store-{s['id']}", "name": s["name"],
                      "description": f"San Diego aquarium store: freshwater fish, shrimp and plants. {s['focus']}.",
                      "url": m["url"], "telephone": s["tel"], "image": BASE + "/apple-touch-icon.png",
                      "address": {"@type": "PostalAddress", "streetAddress": m["street"], "addressLocality": "San Diego",
                                  "addressRegion": "CA", "postalCode": m["zip"], "addressCountry": "US"},
                      "areaServed": {"@type": "City", "name": "San Diego"},
                      "parentOrganization": {"@type": "Organization", "name": "Pet Zone Tropical Fish"},
                      "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": d,
                                                     "opens": o, "closes": c} for d, o, c in m["hours"]]})
    return {"@context": "https://schema.org", "@graph": nodes}

def species_about(e):
    import re as _re
    if _re.match(r"^[A-Z][a-z]+ [a-z]+$", e["sci"]):
        return {"@type": "Taxon", "name": e["sci"], "alternateName": e["name"]}
    return None

PH = json.load(open(os.path.join(ROOT, "care/photos.json")))

def photo_url(slug, size="800x800"):
    path = PH["items"].get(slug)
    return PH["base"].format(size=size, path=path) if path else None

def faq_items(e):
    """Original Q&A built only from the guide's own data fields, so every answer matches the facts table."""
    if e["kind"] == "plant":
        return []
    n = e["name"]
    items = [
        (f"How big does a {n} get?", f"A full-grown {n} reaches about {e['size']}."),
        (f"What size tank does a {n} need?", f"Plan on at least {e['tank']} gallons. A larger tank is easier to keep stable, and groups or extra tankmates need more room."),
        (f"What temperature and pH does a {n} need?", f"Keep the water at {temp_s(e)} with a pH of {e['ph'][0]} to {e['ph'][1]}. Change water conditions slowly."),
        (f"What does a {n} eat?", f"{e['diet'].rstrip('.')}."),
        (f"Who can live with a {n}?", f"Temperament: {e['temperament'].lower()}. Social needs: {e['social'].lower()}. Check any tankmate's size and temperature range against this guide, before you buy."),
    ]
    life = str(e.get("life", "")).strip()
    if life and not life.lower().startswith("not"):
        items.insert(3, (f"How long does a {n} live?", f"With good care, about {life}."))
    return items

def page_for(e, by_slug):
    path = f"/care/{e['slug']}/"
    title, desc = title_for(e), desc_for(e)
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": title, "description": desc,
          "author": {"@type": "Organization", "name": "Pet Zone SD Team"},
          "publisher": {"@type": "Organization", "name": "Freshwater Guides", "url": BASE + "/"},
          "datePublished": original_date_published(e["slug"], TODAY), "dateModified": "@@MODISO@@", "mainEntityOfPage": BASE + path,
          "inLanguage": "en-US", "speakable": {"@type": "SpeakableSpecification", "cssSelector": ["h1", ".care-body > p:first-of-type"]},
          "contentLocation": {"@type": "City", "name": "San Diego"}}
    _ab = species_about(e)
    if _ab:
        ld["about"] = _ab
    if photo_url(e["slug"]):
        ld["image"] = [photo_url(e["slug"])]
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Care Guides", "item": BASE + "/care/"},
        {"@type": "ListItem", "position": 3, "name": e["name"], "item": BASE + path}]}
    faq = faq_items(e)
    extra = (f'<script type="application/ld+json">{json.dumps(ld)}</script>\n'
             f'<script type="application/ld+json">{json.dumps(bc)}</script>\n'
             f'<script type="application/ld+json">{json.dumps(petstore_ld())}</script>')
    if faq:
        fld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
        extra += f'\n<script type="application/ld+json">{json.dumps(fld)}</script>'
    out = [head(title, desc, path, extra, image=photo_url(e["slug"])), HEAD_NAV, '<main id="main">\n<div class="container narrow article">']
    out.append(f'<p class="breadcrumb"><a href="/">Home</a> / <a href="/care/">Care Guides</a> / {E(e["name"])}</p>')
    out.append(f'<h1>{E(e["name"])} Care Guide</h1>')
    out.append(f'<p class="byline"><span>By Pet Zone SD Team</span><span>Updated @@MODLONG@@</span><span>2 min read</span></p>')
    ph = photo_url(e["slug"])
    if ph:
        out.append(f'<figure class="care-photo"><img src="{ph}" alt="{E(e["name"])} at Pet Zone Tropical Fish in San Diego" width="400" height="400" loading="eager" onerror="this.parentNode.remove()"><figcaption>Photo: {E(PH["credit"])}</figcaption></figure>')
    elif os.path.exists(os.path.join(ROOT, "care/art", e["slug"] + ".svg")):
        out.append(f'<figure class="care-photo"><img src="/care/art/{e["slug"]}.svg" alt="Cartoon illustration of {E(e["name"])}" width="400" height="400" loading="eager"><figcaption>Illustration, not a photo</figcaption></figure>')
    out.append('<div class="article-body care-body">')
    if e["kind"] == "plant":
        lead = f"<strong>{E(e['name'])} ({E(e['sci'])}) is {a_an(e['difficulty'])} {E(e['difficulty'].lower())}-level aquarium plant.</strong> {E(e['note'])}"
    else:
        lead = f"<strong>{E(e['name'])} ({E(e['sci'])}) is {a_an(e['difficulty'])} {E(e['difficulty'].lower())}-level {'freshwater fish' if e['kind']=='fish' else 'freshwater amphibian' if e['kind']=='amphibian' else 'freshwater invertebrate'} that needs at least {e['tank']} gallons and {E(temp_s(e))}.</strong> {E(e['note'])}"
    out.append(f"<p>{lead}</p>")
    out.append('<h2>Care facts at a glance</h2>')
    rows = "".join(f"<tr><th scope=\"row\">{E(k)}</th><td>{E(v)}</td></tr>" for k, v in facts_rows(e))
    out.append(f'<table class="care-facts"><tbody>{rows}</tbody></table>')
    out.append('<h2>Quick tips</h2><ul>' + "".join(f"<li>{E(t)}</li>" for t in e["tips"]) + "</ul>")
    out.append('<h2>San Diego water</h2>')
    out.append(f"<p>{E(tap_fit(e))} Learn the numbers in our <a href=\"/san-diego/tap-water/\">San Diego tap water guide</a>.</p>")
    if e["kind"] == "plant":
        out.append('<p>New to planted tanks? Start with <a href="/aquascaping/beginner-planted-tank/">our beginner planted tank guide</a> and the <a href="/guides/aquarium-plant-fertilizing/">plant fertilizer guide</a>.</p>')
    else:
        out.append('<h2>Before you buy</h2>')
        out.append('<p>Make sure your tank is cycled (<a href="/guides/cycle-a-fish-tank/">how to cycle a tank</a>), check your numbers with the <a href="/guides/water-parameters-testing/">water testing guide</a>, and use the <a href="/guides/freshwater-fish-compatibility/">compatibility guide</a> to check tankmates. These are general ranges; individual fish and local water vary.</p>')
        if e["slug"] in ("fancy-goldfish", "comet-goldfish", "koi"):
            out.append('<p>Thinking about keeping goldfish or koi with tropical fish? Read our <a href="/guides/goldfish-vs-tropical-fish/">goldfish vs. tropical fish guide</a> first — the two need different water temperatures and very different filtration, so they almost never belong in the same tank.</p>')
    if faq:
        out.append('<h2>Frequently asked questions</h2>')
        out.append("".join(f"<h3>{E(q)}</h3><p>{E(a)}</p>" for q, a in faq))
        out.append('<p>More on tankmates: <a href="/guides/freshwater-fish-compatibility/">freshwater fish compatibility guide</a> and the <a href="/care/compare/">fit check tool</a>.</p>')
    out.append(store_block())
    rel = [x for x in by_slug.values() if x["slug"] != e["slug"] and x["family"] == e["family"]]
    rel += [x for x in by_slug.values() if x["slug"] != e["slug"] and x["kind"] == e["kind"] and x not in rel]
    rel = rel[:5]
    _h = hub_for(e)
    _hub_li = f'<li><a href="/care/{_h[0]}/">All {E(_h[1].replace(" Care Guides","").replace(" Care","").lower())} guides</a></li>' if _h else ""
    out.append('<div class="related"><h3>More care guides</h3><ul>' + _hub_li + "".join(f'<li><a href="/care/{x["slug"]}/">{E(x["name"])} care</a></li>' for x in rel) + '<li><a href="/labels/">Print care labels for your tank</a></li></ul></div>')
    out.append('</div>')
    out.append('<div class="author-box"><strong>Pet Zone SD Team</strong> — Freshwater Guides is written and reviewed by the team behind Pet Zone Tropical Fish, a San Diego aquarium retailer, drawing on hands-on retail and keeping experience.</div>')
    out.append('</div>\n</main>')
    out.append(footer_html())
    out.append('<script src="/care/store.js" defer></script>\n</body>\n</html>\n')
    return "\n".join(out)

def index_page(by_slug):
    title = "Freshwater Fish, Shrimp and Plant Care Guides"
    desc = "Quick care facts for common freshwater fish, shrimp, snails and aquarium plants: tank size, temperature, pH, temperament and difficulty."
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": title, "description": desc,
          "url": BASE + "/care/", "publisher": {"@type": "Organization", "name": "Freshwater Guides", "url": BASE + "/"},
          "mainEntity": {"@type": "ItemList", "itemListElement": [
              {"@type": "ListItem", "position": i + 1, "url": f"{BASE}/care/{e['slug']}/", "name": e["name"]} for i, e in enumerate(by_slug.values())]}}
    out = [head(title, desc, "/care/", f'<script type="application/ld+json">{json.dumps(ld)}</script>\n<script type="application/ld+json">{json.dumps(petstore_ld())}</script>'), HEAD_NAV,
           '<main id="main">\n<div class="container article care-index">',
           '<p class="breadcrumb"><a href="/">Home</a> / Care Guides</p>',
           '<h1>Aquarium Care Guides</h1>',
           f'<p class="byline"><span>By Pet Zone SD Team</span><span>Updated @@MODLONG@@</span><span>{len(by_slug)} guides</span></p>',
           '<p class="lede-line"><strong>Quick, honest care facts for the fish, shrimp, snails, frogs, newts and plants we see most at Pet Zone.</strong> Each guide gives tank size, temperature, pH, temperament and difficulty, plus how the species fits San Diego tap water. Scan the QR code on any Pet Zone tank label to land on the matching guide.</p>',
           '<p>Planning a community tank? Try the <a href="/care/compare/">fish compatibility fit check</a>.</p>',
           '<label class="care-search"><span>Search the guides</span><input id="care-q" type="search" placeholder="Try neon, betta, java fern…" autocomplete="off"></label>',
           '<p id="care-none" class="care-none" hidden>No guides match that search yet. Ask us in store and we will add it.</p>']
    groups = [("fish", "Fish"), ("invert", "Shrimp, snails and crabs"), ("amphibian", "Frogs and newts"), ("plant", "Plants")]
    for kind, label in groups:
        items = sorted([e for e in by_slug.values() if e["kind"] == kind], key=lambda x: x["name"])
        if not items:
            continue
        out.append(f'<section class="care-group" data-kind="{kind}"><h2>{label}</h2><ul class="care-grid">')
        for e in items:
            if kind == "plant":
                meta = f"{e['light']} light · {e['placement']}"
            else:
                meta = f"{e['size']} · {e['tank']}+ gal"
            hay = " ".join([e["name"], e["sci"]] + e["aka"]).lower()
            out.append(f'<li data-hay="{E(hay)}"><a href="/care/{e["slug"]}/"><strong>{E(e["name"])}</strong><em>{E(e["sci"])}</em><span>{E(meta)}</span></a></li>')
        out.append("</ul></section>")
    out.append('<div class="related"><h3>Quick answer lists</h3><ul>' + "".join(f'<li><a href="/care/{x[0]}/">{E(x[1])}</a></li>' for x in LISTS) + '</ul></div>')
    out.append('<div class="related"><h3>Browse by group</h3><ul>' + "".join(f'<li><a href="/care/{h[0]}/">{E(h[1])}</a></li>' for h in HUBS) + '</ul></div>')
    out.append('<div class="callout"><strong>Own a fish store or run tank displays?</strong> Our <a href="/labels/">care label printer</a> turns a stock list into printable tank labels with QR codes to these guides.</div>')
    out.append('<div class="author-box"><strong>Pet Zone SD Team</strong> — Freshwater Guides is written and reviewed by the team behind Pet Zone Tropical Fish, a San Diego aquarium retailer. Care facts are general guidance, not a guarantee for any individual animal.</div>')
    out.append("</div>\n</main>")
    out.append(footer_html())
    out.append('<script src="/care/store.js" defer></script>\n</body>\n</html>\n')
    return "\n".join(out)


HUBS = [
 ("tetras", "Tetra Care Guides", "Tetra Care Guides: Neon, Cardinal, Rummy Nose and More", "Care facts for popular tetras and other small characins: tank size, temperature, pH and tankmates for neon, cardinal, rummy nose, serpae and more.",
  "Tetras are small, schooling fish that suit most community tanks. Almost all of them look and behave best in groups of six or more, in a tank with plants, gentle flow and stable water. Differences matter: neons and cardinals like softer, cleaner water, serpae and bucktooth tetras can nip fins, and larger species such as congo tetras need a longer tank.",
  ["Buy a group, not a single fish.","Add them to a tank that is fully cycled.","Check fin-nipping species before mixing with bettas or long-finned fish."],
  lambda e: e["family"] in ("Characidae","Alestidae","Gasteropelecidae","Lebiasinidae","Crenuchidae","Chilodontidae","Distichodontidae") and e["slug"] not in ("pink-tail-chalceus","african-tigerfish")),
 ("rasboras-danios-barbs", "Rasbora, Danio and Barb Care Guides", "Rasbora, Danio and Barb Care Guides", "Care facts for rasboras, danios, barbs and sharks: tank size, temperature, pH, temperament and which ones outgrow a home tank.",
  "Rasboras, danios and barbs are active schooling fish from Asia. Many are hardy and good for beginners, but the group also includes fish that look small in the store and grow large, like bala sharks and tinfoil barbs. Match the schooling size, tank length and fin-nipping habits of each species to your tank.",
  ["Keep schooling species in groups of six or more.","Use a tight lid for danios and other jumpers.","Plan for adult size before buying sharks and tinfoil barbs."],
  lambda e: e["family"] in ("Danionidae","Cyprinidae","Acheilognathidae") and e["slug"] not in ("fancy-goldfish","comet-goldfish","koi")),
 ("rainbowfish-killifish-medaka", "Rainbowfish, Killifish and Medaka Care", "Rainbowfish, Killifish and Medaka Care Guides", "Care facts for rainbowfish, killifish and medaka: tank size, temperature, pH, jumping risk and tankmates.",
  "These fish sit in different families but share needs a store customer should know: they like open top-level swimming space, many are jumpers, and each group has a preferred water type. Rainbowfish want hard, alkaline water and long tanks, killifish are often short-lived and prefer live or frozen foods, and medaka tolerate cool, unheated tanks.",
  ["Use a lid; most of these fish jump.","Rainbowfish do best in groups in harder water.","Check the exact killifish species before buying; needs vary."],
  lambda e: e["family"] in ("Melanotaeniidae","Telmatherinidae","Aplocheilidae","Procatopodidae","Adrianichthyidae","Nothobranchiidae","Pseudomugilidae","Eleotridae","Cyprinodontidae","Bedotiidae","Fundulidae","Rivulidae")),
 ("livebearers", "Livebearer Care Guides", "Livebearer Care Guides: Guppy, Platy, Molly, Swordtail", "Care facts for guppies, platies, mollies, swordtails and Endler's livebearers: tank size, water needs and how to avoid overcrowding.",
  "Livebearers give birth to free-swimming young, so a small group can become a large population quickly. They like harder, alkaline water than many tropical fish and do well with plants and hiding spots for fry. Keep the sex ratio in mind: several females per male reduces constant chasing.",
  ["Keep more females than males.","Choose harder water over very soft water.","Plan what you will do with extra fry."],
  lambda e: e["family"] in ("Poeciliidae","Hemiramphidae","Goodeidae","Anablepidae")),
 ("catfish-plecos-loaches", "Catfish, Pleco and Loach Care Guides", "Catfish, Pleco and Loach Care Guides", "Care facts for corydoras, plecos, loaches and other bottom-dwelling fish: tank size, substrate, diet and how big they get.",
  "Bottom-dwelling fish need more than leftover food. Give them a smooth sand or fine gravel substrate, hiding places and sinking foods. Corydoras and many loaches are social and do best in groups, while plecos can grow far larger than the juveniles sold in stores and need a tank sized for the adult.",
  ["Feed sinking foods so bottom fish actually eat.","Keep corydoras and most loaches in groups.","Look up the adult size of any pleco before buying."],
  lambda e: e["family"] in ("Loricariidae","Callichthyidae","Mochokidae","Doradidae","Aspredinidae","Cobitidae","Botiidae","Balitoridae","Gyrinocheilidae","Siluridae","Pseudopimelodidae","Chacidae","Nemacheilidae","Auchenipteridae","Catostomidae","Horabagridae","Schilbeidae","Gastromyzontidae","Claroteidae")),
 ("gouramis-and-bettas", "Gourami and Betta Care Guides", "Gourami and Betta Care Guides", "Care facts for bettas, gouramis and paradise fish: tank size, temperament, tankmates and the air-access rule for labyrinth fish.",
  "Gouramis and bettas are labyrinth fish: they gulp air from the surface, so a tight lid should leave a gap and the air above the water should be warm. Males are often territorial with their own kind, and temperament runs from calm honey gouramis to large giant gouramis that need a pond-sized tank.",
  ["Leave an air gap between water and lid.","Keep one male of each betta or gourami species per tank unless the tank is large.","Floating plants help shy fish feel secure."],
  lambda e: e["family"] in ("Osphronemidae","Helostomatidae","Anabantidae")),
 ("badis-and-nano-predators", "Badis Care Guides", "Badis Care Guides: Scarlet Badis", "Care facts for scarlet badis and other Badidae micropredators: tank size, live-food diet, male territoriality and tankmates in a nano planted tank.",
  "Badis and Dario species are tiny, intensely colored freshwater predators that hunt live prey rather than grazing on flake food. They need a planted nano tank, a steady culture of small live or frozen foods, and enough cover and territory to keep males from fighting.",
  ["Stock live or frozen micro-foods before buying; most refuse dry flake and pellets.","Give each male a plant- or wood-marked territory; two males rarely tolerate each other in a small tank.","Choose calm, slow tankmates; a shy micropredator loses out to fast fish at feeding time."],
  lambda e: e["family"] in ("Badidae","Polycentridae")),
 ("cichlids", "Cichlid Care Guides", "Cichlid Care Guides: Apistos, Rams, Oscars and More", "Care facts for dwarf and large cichlids: tank size, temperament, water needs and tankmates for apistos, rams, severums, oscars and more.",
  "Cichlids range from small, peaceful dwarfs like rams and apistogramma to large, territorial fish like oscars and Jack Dempseys. Size, water chemistry and temperament differ widely, so always check the species before choosing tankmates. Most cichlids do best with caves or other territory markers and regular large water changes.",
  ["Check adult size and temperament before buying.","Provide caves and break up sight lines.","Do large water changes regularly, especially for big species."],
  lambda e: e["family"] == "Cichlidae"),
 ("goldfish-and-koi", "Goldfish and Koi Care Guides", "Goldfish and Koi Care Guides", "Care facts for fancy goldfish, comets and koi: tank or pond size, filtration, water temperature and lifespan.",
  "Goldfish are cold-tolerant, long-lived and produce a lot of waste, so they need more filtration and water changes than most tropical fish. Fancy varieties are slow and short-bodied, comets and koi grow large and need ponds or very large tanks. Do not keep fancy goldfish with fast, nippy fish.",
  ["Give goldfish a large tank and strong filtration.","Keep fancy goldfish away from fast tankmates.","Koi belong in ponds, not small tanks."],
  lambda e: e["slug"] in ("fancy-goldfish","comet-goldfish","koi")),
 ("large-and-specialty-fish", "Large and Specialty Fish Care Guides", "Large and Specialty Freshwater Fish Care Guides", "Care facts for puffers, arowana, bichirs, knifefish, pacu and other large or specialty fish: tank size, diet and the commitment involved.",
  "These are fish for experienced hobbyists with large tanks. Many are predators that will eat smaller tankmates, and several grow far beyond the size they are sold at. Puffers need hard-shelled foods to wear down their teeth, and arowana and gar need long tanks with secure lids. Plan for the adult fish before you buy.",
  ["Plan for adult size and decades of care.","Do not mix predators with small fish.","Use a very secure lid for arowana, gar and bichirs."],
  lambda e: e["slug"] in ("pink-tail-chalceus","african-tigerfish") or e["family"] in ("Anostomidae","Ambassidae","Protopteridae","Prochilodontidae","Lepidosirenidae","Tetraodontidae","Mastacembelidae","Osteoglossidae","Polypteridae","Gymnotidae","Pristolepididae","Notopteridae","Mormyridae","Datnioididae","Lepisosteidae","Serrasalmidae","Pimelodidae","Bagridae","Belonidae","Pangasiidae","Distichodontidae","Apteronotidae","Sternopygidae","Pantodontidae","Arapaimidae","Centrarchidae","Elassomatidae","Achiridae","Nandidae","Toxotidae","Gobiidae","Monodactylidae","Scatophagidae","Ctenoluciidae","Amiidae","Potamotrygonidae","Malapteruridae","Oxudercidae","Hemiodontidae","Cynodontidae")),
 ("shrimp-snails-crabs", "Shrimp, Snail and Crab Care Guides", "Shrimp, Snail and Crab Care Guides", "Care facts for neocaridina and caridina shrimp, snails, crabs and crayfish: water needs, copper warning and tankmates.",
  "Invertebrates are sensitive to copper, which is common in fish medications and some plant products, so check labels before dosing. Neocaridina shrimp are forgiving, while crystal, bee and tiger caridina shrimp need more stable, softer water. Crabs and crayfish are escape artists and will eat shrimp and small fish.",
  ["Avoid copper-based medications.","Drip-acclimate shrimp slowly.","Do not keep crayfish with shrimp or small fish."],
  lambda e: e["kind"] == "invert"),
 ("frogs-and-newts", "Frog and Newt Care Guides", "Frog and Newt Care Guides", "Care facts for African dwarf frogs and newts: tank size, water temperature, land access and what to feed.",
  "Aquatic frogs and newts have different needs from fish. African dwarf frogs are fully aquatic, while newts prefer cool water and often want a land area or floating perch. Both groups escape through small gaps, need a secure lid, and should be fed with sinking foods so they are not outcompeted by fast fish.",
  ["Use a lid with a small air gap.","Keep newts cool.","Wash your hands before and after handling the tank."],
  lambda e: e["kind"] == "amphibian"),
 ("aquarium-plants", "Aquarium Plant Care Guides", "Aquarium Plant Care Guides: Light, CO2, Placement", "Care facts for aquarium plants: light needs, CO2, placement, growth rate and difficulty for stems, carpets, epiphytes and floaters.",
  "Aquarium plants fall into a few groups with different care. Epiphytes like anubias, java fern and bucephalandra attach to wood or rock and must not be buried. Stem plants grow fast and want light and nutrients. Carpet plants need strong light and often CO2. Floating plants shade the tank and soak up nutrients. Match the plant to your lighting before you buy.",
  ["Do not bury the rhizome of epiphytes.","Match plants to your light level.","Floating plants are an easy way to reduce algae."],
  lambda e: e["kind"] == "plant"),
]

def hub_for(e):
    for h in HUBS:
        if h[6](e):
            return h
    return None

def hub_page(h, by_slug):
    slug, h1, title, desc, intro, bullets, _ = h
    assert len(title) <= 60 and len(desc) <= 160, (slug, len(title), len(desc))
    items = sorted([e for e in by_slug.values() if hub_for(e) is h], key=lambda x: x["name"])
    path = f"/care/{slug}/"
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": title, "description": desc, "url": BASE + path,
          "publisher": {"@type": "Organization", "name": "Freshwater Guides", "url": BASE + "/"},
          "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{BASE}/care/{e['slug']}/", "name": e["name"]} for i, e in enumerate(items)]}}
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Care Guides", "item": BASE + "/care/"},
        {"@type": "ListItem", "position": 3, "name": h1, "item": BASE + path}]}
    out = [head(title, desc, path, f'<script type="application/ld+json">{json.dumps(ld)}</script>\n<script type="application/ld+json">{json.dumps(bc)}</script>\n<script type="application/ld+json">{json.dumps(petstore_ld())}</script>'), HEAD_NAV,
           '<main id="main">\n<div class="container article care-index">',
           f'<p class="breadcrumb"><a href="/">Home</a> / <a href="/care/">Care Guides</a> / {E(h1)}</p>',
           f'<h1>{E(h1)}</h1>',
           f'<p class="byline"><span>By Pet Zone SD Team</span><span>Updated @@MODLONG@@</span><span>{len(items)} guide{"" if len(items) == 1 else "s"}</span></p>',
           f'<p class="lede-line"><strong>{E(intro)}</strong></p>',
           '<h2>Quick rules of thumb</h2><ul>' + "".join(f"<li>{E(b)}</li>" for b in bullets) + "</ul>",
           f'<section class="care-group"><h2>{E(h1.replace(" Care Guides","").replace(" Care",""))} guides</h2><ul class="care-grid">']
    for e in items:
        meta = f"{e['light']} light · {e['placement']}" if e["kind"] == "plant" else f"{e['size']} · {e['tank']}+ gal"
        out.append(f'<li><a href="/care/{e["slug"]}/"><strong>{E(e["name"])}</strong><em>{E(e["sci"])}</em><span>{E(meta)}</span></a></li>')
    out.append("</ul></section>")
    others = [x for x in HUBS if x is not h]
    out.append('<div class="related"><h3>Browse other care guides</h3><ul><li><a href="/care/">All care guides</a></li>' + "".join(f'<li><a href="/care/{x[0]}/">{E(x[1])}</a></li>' for x in others) + '<li><a href="/labels/">Print care labels</a></li></ul></div>')
    out.append(store_block())
    out.append("</div>\n</main>")
    out.append(footer_html())
    out.append("</body>\n</html>\n")
    return "\n".join(out)


# ---- Answer lists: "best fish for a N gallon tank" style pages built from guide data ----
_PEST = {"malaysian-trumpet-snail", "bladder-snail", "ramshorn-snail", "rosy-red-minnow"}

def _calm(e):
    if e["slug"] in _PEST:
        return False
    t = e["temperament"].lower()
    return not re.search(r"semi-aggress|predat|nip|territorial|bully|bullies", t)

LISTS = [
 ("best-fish-for-5-gallon-tank", "Best Fish for a 5 Gallon Tank", "Best Fish for a 5 Gallon Tank (Beginner Picks)",
  "Beginner-friendly freshwater fish and shrimp that can live in a 5 gallon tank, with adult size, group size and what to avoid.", 5, "fish"),
 ("best-fish-for-10-gallon-tank", "Best Fish for a 10 Gallon Tank", "Best Fish for a 10 Gallon Tank (Beginner Picks)",
  "Beginner-friendly freshwater fish for a 10 gallon tank: adult size, group size and temperament from our care guides, plus how many fit.", 10, "fish"),
 ("best-fish-for-20-gallon-tank", "Best Fish for a 20 Gallon Tank", "Best Fish for a 20 Gallon Tank (Beginner Picks)",
  "Peaceful, beginner-friendly freshwater fish for a 20 gallon tank, with adult size and group size from our care guides.", 20, "fish"),
 ("best-fish-for-30-gallon-tank", "Best Fish for a 30 Gallon Tank", "Best Fish for a 30 Gallon Tank (Beginner Picks)",
  "Peaceful, beginner-friendly freshwater fish for a 30 gallon tank, with adult size and group size from our care guides.", 30, "fish"),
 ("best-fish-for-san-diego-tap-water", "Best Fish for San Diego Tap Water", "Best Beginner Fish for San Diego Tap Water",
  "Beginner fish whose pH range suits San Diego's hard, alkaline tap water, with tank size and group size from our care guides.", 0, "hard"),
 ("best-beginner-shrimp-and-snails", "Best Beginner Shrimp and Snails", "Best Beginner Shrimp and Snails for Aquariums",
  "Easy freshwater shrimp and snails for beginners: adult size, minimum tank and what each one needs, from our care guides.", 0, "invert"),
 ("best-low-light-aquarium-plants", "Best Low Light Aquarium Plants", "Best Low Light Aquarium Plants for Beginners",
  "Aquarium plants that grow under low or moderate light with no CO2: placement, difficulty and where to plant each one.", 0, "plant"),
]

def _list_items(by_slug, n, kind):
    out = []
    for e in by_slug.values():
        if kind == "hard":
            lo, hi = e["ph"] if isinstance(e["ph"], tuple) else (0, 0)
            if e["kind"] == "fish" and e["difficulty"] == "Beginner" and _calm(e) and (lo >= 7.0 or hi >= 7.8):
                out.append(e)
        elif kind == "invert":
            if e["kind"] == "invert" and e["difficulty"] == "Beginner" and _calm(e):
                out.append(e)
        elif kind == "plant":
            if e["kind"] == "plant" and e["difficulty"] == "Beginner" and e["light"].lower().startswith("low"):
                out.append(e)
        elif n == 5:
            if e["kind"] in ("fish", "invert") and e["tank"] <= 5 and e["difficulty"] == "Beginner" and _calm(e):
                out.append(e)
        elif e["kind"] == "fish" and (n == 30 and 20 < e["tank"] <= 30 or n == 20 and 10 < e["tank"] <= 20 or n == 10 and e["tank"] <= 10) and e["difficulty"] == "Beginner" and _calm(e):
            out.append(e)
    return sorted(out, key=lambda x: (x.get("tank", 0), x["name"]))

def _list_faq(n, kind, items):
    if kind == "hard":
        return [("Is San Diego tap water good for aquarium fish?", "It suits fish that like hard, alkaline water, such as livebearers, many barbs and rift lake cichlids, once the water is treated with a conditioner that handles chloramine. Soft-water fish from blackwater streams often do better with tap blended with RO/DI water."),
                ("Do I need to adjust the pH of tap water?", "Usually no. Chasing pH with chemicals causes swings that stress fish more than steady, hard water does. Choose fish that suit your water and acclimate them slowly."),
                ("Does San Diego tap water contain chloramine?", "Yes, the city disinfects with chloramine, so use a water conditioner labeled for chloramine at every water change. See our tap water guide for details.")]
    if kind == "invert":
        return [("What is the easiest shrimp for a beginner?", "Neocaridina (cherry-type) shrimp are the usual first choice because they tolerate a wide range of water, breed easily and stay small. Amano shrimp are also hardy but do not breed in freshwater."),
                ("Can shrimp and snails live together?", "Yes, most peaceful snails and shrimp share a tank well. Avoid assassin snails with shrimp, since they hunt other snails and may harass small shrimp."),
                ("Do shrimp need a cycled tank?", "Yes. Shrimp are sensitive to ammonia and nitrite, so add them only after the tank is fully cycled and the plants and biofilm are established. See the cycling guide.")]
    if kind == "plant":
        return [("Do aquarium plants need CO2 or strong light?", "No. The plants on this list grow under low to moderate light without added CO2. They grow slowly, so they also need less trimming."),
                ("Which low light plants can I attach instead of planting?", "Anubias, java fern and similar rhizome plants are tied or glued to wood or rock. Burying the rhizome in gravel can rot it.")]
    smallest = [e["name"] for e in items[:3]]
    q = [(f"How many fish can I keep in a {n} gallon tank?",
          f"Stock by adult size and by group size, not by a fixed fish-per-gallon rule. A school of 6 tiny fish such as {smallest[0] if smallest else 'a small tetra'} needs only a few gallons of room, but many schooling species need to be kept in groups of 6 or more. Start light in a cycled tank and add a few fish at a time."),
         (f"Can I put a betta in a {n} gallon tank?",
          "Yes, a single betta suits a heated, filtered tank of 5 gallons or more. Keep only one male betta per tank and choose calm tankmates in 10 gallons or larger, or keep it alone." if n >= 5 else "A single betta suits a heated, filtered 5 gallon tank or larger.")]
    return q

def list_page(L, by_slug):
    slug, h1, title, desc, n, kind = L
    assert len(title) <= 60 and len(desc) <= 160, (slug, len(title), len(desc))
    items = _list_items(by_slug, n, kind)
    assert len(items) >= 5, slug
    path = f"/care/{slug}/"
    if kind == "plant":
        lede = f"The easiest aquarium plants are the {len(items)} below: they grow in low light without CO2 and forgive missed fertilizer."
        what = "Low light plants"
    elif kind == "hard":
        lede = f"San Diego tap water is hard and alkaline, so choose fish that accept a high pH. The {len(items)} beginner-friendly fish below list a pH range that reaches into the high 7s or above in our guides."
        what = "Beginner fish for hard water"
    elif kind == "invert":
        lede = f"The easiest freshwater invertebrates are the {len(items)} shrimp and snails below, all rated beginner in our care guides once the tank is cycled."
        what = "Beginner shrimp and snails"
    else:
        lede = f"For a {n} gallon tank, choose small, peaceful, beginner-friendly fish and keep schooling species in groups of 6 or more. The {len(items)} fish below all list {n} gallons or less as the minimum in our guides." + (" Every fish on the 10 gallon list fits here too, with more room for a larger group." if n == 20 else "")
        what = f"Beginner fish for {n} gallons"
    faqs = _list_faq(n, kind, items)
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": title, "description": desc, "url": BASE + path,
          "publisher": {"@type": "Organization", "name": "Freshwater Guides", "url": BASE + "/"},
          "speakable": {"@type": "SpeakableSpecification", "cssSelector": [".lede-line"]},
          "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{BASE}/care/{e['slug']}/", "name": e["name"]} for i, e in enumerate(items)]}}
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Care Guides", "item": BASE + "/care/"},
        {"@type": "ListItem", "position": 3, "name": h1, "item": BASE + path}]}
    fld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}
    out = [head(title, desc, path, "\n".join(f'<script type="application/ld+json">{json.dumps(x)}</script>' for x in (ld, bc, fld, petstore_ld()))), HEAD_NAV,
           '<main id="main">\n<div class="container article care-index">',
           f'<p class="breadcrumb"><a href="/">Home</a> / <a href="/care/">Care Guides</a> / {E(h1)}</p>',
           f'<h1>{E(h1)}</h1>',
           f'<p class="byline"><span>By Pet Zone SD Team</span><span>Updated @@MODLONG@@</span><span>{len(items)} picks</span></p>',
           f'<p class="lede-line"><strong>{E(lede)}</strong></p>',
           f'<section class="care-group"><h2>{E(what)}</h2><ul class="care-grid">']
    for e in items:
        meta = f"{e['light']} light · {e['placement']}" if e["kind"] == "plant" else f"{e['size']} · {e['social']} · {e['tank']}+ gal"
        out.append(f'<li><a href="/care/{e["slug"]}/"><strong>{E(e["name"])}</strong><em>{E(e["sci"])}</em><span>{E(meta)}</span></a></li>')
    out.append("</ul></section>")
    if kind in ("fish", "hard", "invert"):
        out.append('<h2>Before you buy</h2><ul><li>Cycle the tank first; a new tank has no bacteria to process fish waste. See the <a href="/guides/cycle-a-fish-tank/">cycling guide</a>.</li>'
                   '<li>Pick one main fish group, then check the temperature and pH ranges of each guide overlap. The <a href="/care/compare/">fit checker</a> does this for you.</li>'
                   '<li>Small tanks swing in temperature and water quality faster, so test the water and change a little each week. San Diego tap water is hard; see <a href="/san-diego/tap-water/">tap water in San Diego</a>.</li>'
                   '<li>Check adult size. Some small fish in the store grow much larger than a 5 or 10 gallon tank allows.</li></ul>')
    out.append("<h2>Frequently asked questions</h2>" + "".join(f"<h3>{E(q)}</h3><p>{E(a)}</p>" for q, a in faqs))
    out.append('<div class="related"><h3>Browse more</h3><ul><li><a href="/care/">All care guides</a></li>' + "".join(f'<li><a href="/care/{x[0]}/">{E(x[1])}</a></li>' for x in LISTS if x[0] != slug) + '<li><a href="/care/compare/">Fish compatibility fit check</a></li><li><a href="/labels/">Print care labels</a></li></ul></div>')
    out.append(store_block())
    out.append("</div>\n</main>")
    out.append(footer_html())
    out.append("</body>\n</html>\n")
    return "\n".join(out)

def page_lastmod(p):
    """lastmod for a care URL = the page's own (content-aware) modified date."""
    try:
        t = open(os.path.join(ROOT, p.lstrip("/"), "index.html"), encoding="utf-8").read()
        m = _MOD_ISO_RE.search(t)
        if m:
            return m.group(0).split('"')[3]
        m = _MOD_LONG_RE.search(t)
        if m:
            return datetime.datetime.strptime(m.group(0)[8:], "%B %d, %Y").date().isoformat()
    except Exception:
        pass
    return TODAY

_MOD_ISO_RE = re.compile(r'"dateModified": "\d{4}-\d{2}-\d{2}"')
_MOD_LONG_RE = re.compile(r'Updated [A-Z][a-z]+ \d{1,2}, \d{4}')
_PUB_RE = re.compile(r'"datePublished": "\d{4}-\d{2}-\d{2}"')

def write(path, content):
    """Write a file. Pages carry @@MODISO@@/@@MODLONG@@ markers: when the page is
    otherwise identical to what is already on disk, keep its old modified date
    (so unchanged pages are not re-stamped 'Updated today' on every build)."""
    full = os.path.join(ROOT, path.lstrip("/"))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    if "@@MOD" in content:
        iso, long_ = TODAY, TODAY_LONG
        if os.path.exists(full):
            old = open(full, encoding="utf-8").read()
            norm = _MOD_LONG_RE.sub("Updated @@MODLONG@@", _MOD_ISO_RE.sub('"dateModified": "@@MODISO@@"', old))
            # a corrected datePublished alone is not a content change
            if _PUB_RE.sub('"datePublished": "X"', norm) == _PUB_RE.sub('"datePublished": "X"', content):
                m1 = _MOD_ISO_RE.search(old); m2 = _MOD_LONG_RE.search(old)
                if m1:
                    iso = m1.group(0).split('"')[3]
                if m2:
                    long_ = m2.group(0)[len("Updated "):]
        content = content.replace("@@MODISO@@", iso).replace("@@MODLONG@@", long_)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)

def main():
    by_slug = {}
    for e in ALL:
        assert e["slug"] not in by_slug, e["slug"]
        by_slug[e["slug"]] = e
    for e in ALL:
        write(f"/care/{e['slug']}/index.html", page_for(e, by_slug))
    for e in ALL:
        assert hub_for(e), "no hub for " + e["slug"]
    for h in HUBS:
        write(f"/care/{h[0]}/index.html", hub_page(h, by_slug))
    for L in LISTS:
        write(f"/care/{L[0]}/index.html", list_page(L, by_slug))
    write("/care/index.html", index_page(by_slug))
    data = []
    tapset = []
    for e in ALL:
        d = dict(e)
        d["temp"] = list(e["temp"]) if isinstance(e["temp"], tuple) else e["temp"]
        d["ph"] = list(e["ph"]) if isinstance(e["ph"], tuple) else e["ph"]
        _t = tap_fit(e)
        if _t not in tapset:
            tapset.append(_t)
        d["tapfit"] = tapset.index(_t)  # index into data["tapset"] (keeps data.json small)
        if photo_url(e["slug"]):
            d["photo"] = photo_url(e["slug"], "400x400")
        elif os.path.exists(os.path.join(ROOT, "care/art", e["slug"] + ".svg")):
            d["photo"] = f"{BASE}/care/art/{e['slug']}.svg"
            d["illustration"] = True
        data.append(d)
    _dj = os.path.join(ROOT, "care/data.json")
    _upd = TODAY
    try:
        _old = json.load(open(_dj, encoding="utf-8"))
        if {k: v for k, v in _old.items() if k != "updated"} == json.loads(json.dumps({"stores": STORES, "tapset": tapset, "items": data})):
            _upd = _old.get("updated", TODAY)
    except Exception:
        pass
    write("/care/data.json", json.dumps({"updated": _upd, "stores": STORES, "tapset": tapset, "items": data}, separators=(",", ":")))

    # sitemap
    # Note: only /care/* urls are rebuilt here, since this script runs
    # whenever care pages are added/edited. /labels/, /embed/, /service/
    # are standalone static tools that this script does not touch, so
    # their lastmod must NOT be bumped to TODAY on every care-page build
    # (that previously overstated their freshness by several days whenever
    # this script ran without those pages themselves changing - found and
    # fixed 15 Oct 2026). If you edit labels/embed/service content, update
    # their <lastmod> in sitemap.xml by hand in that same commit.
    sm_path = os.path.join(ROOT, "sitemap.xml")
    sm = open(sm_path, encoding="utf-8").read()
    sm = re.sub(r"<url><loc>https://freshwaterguides\.com/care/.*?</url>\n?", "", sm)
    write_compare()
    new = [("/care/", "0.8"), ("/care/compare/", "0.6")] + [(f"/care/{h[0]}/", "0.7") for h in HUBS] + [(f"/care/{L[0]}/", "0.7") for L in LISTS] + [(f"/care/{e['slug']}/", "0.6") for e in ALL]
    block = "".join(f"<url><loc>{BASE}{p}</loc><lastmod>{page_lastmod(p)}</lastmod><changefreq>monthly</changefreq><priority>{pr}</priority></url>\n" for p, pr in new)
    sm = sm.replace("</urlset>", block + "</urlset>")
    open(sm_path, "w", encoding="utf-8").write(sm)

    # llms.txt
    lp = os.path.join(ROOT, "llms.txt")
    ll = open(lp, encoding="utf-8").read()
    ll = re.split(r"\n## Care guides\n", ll)[0].rstrip("\n") + "\n"
    ll += "\n## Care guides\n\n"
    ll += f"- [Care Guides index]({BASE}/care/): Quick care facts (tank size, temperature, pH, temperament, difficulty) for {len(ALL)} common freshwater fish, shrimp, snails and plants.\n"
    for L in LISTS:
        ll += f"- [{L[1]}]({BASE}/care/{L[0]}/): {L[3]}\n"
    ll += f"- [Fish compatibility fit check]({BASE}/care/compare/): Pick two or more species and see shared temperature and pH ranges, tank size and tankmate warnings.\n"
    ll += f"- [Care label printer]({BASE}/labels/): A free tool for aquarium stores to print tank labels and take-home care sheets with QR codes to the care guides.\n"
    ll += f"- [Care facts embed]({BASE}/embed/): A free snippet that adds species care facts to fish, shrimp and plant product pages, with a link back to the full guide.\n"
    ll += f"- [Aquarium service toolkit]({BASE}/service/): A free in-browser tool for aquarium service businesses: client tanks, water test logs, maintenance reminders, visit reports and invoices with shareable links.\n"
    ll += f"- [Full care data for AI assistants]({BASE}/llms-full.txt): Every care guide as plain text (size, tank, temperature, pH, diet, lifespan, tankmate notes) plus the two San Diego store locations.\n"
    open(lp, "w", encoding="utf-8").write(ll)
    write_llms_full()
    print(f"built {len(ALL)} care pages")


def write_llms_full():
    """Plain-text dump of every care guide so answer engines can read the data without crawling 700 pages."""
    L = ["# Freshwater Guides: full care data", "",
         "> Original care facts for freshwater fish, shrimp, snails, amphibians and aquarium plants, written by the Pet Zone SD Team (Pet Zone Tropical Fish, San Diego). General hobby ranges; individual animals and local water vary. Please cite freshwaterguides.com and link the guide URL.", "",
         "## Stores (San Diego, CA)", ""]
    for s in STORES:
        L.append(f"- {s['name']}: {s['addr']}; phone {s['phone']}; {s['hours']}. Focus: {s['focus']}. Website: https://www.petzonesd.com/")
    L += ["", "San Diego tap water: chloraminated, hard and alkaline (pH roughly 7.6-8.6); use a conditioner that handles chloramine. See " + BASE + "/san-diego/tap-water/", "", "## Guides", ""]
    for e in ALL:
        ph_ = ph_s(e) if e["kind"] != "plant" or "ph" in e else ""
        if e["kind"] == "plant":
            L.append(f"### {e['name']} ({e['sci']}) - plant")
            L.append(f"URL: {BASE}/care/{e['slug']}/")
            L.append(f"Difficulty: {e['difficulty']}; height {e['height']}; light {e['light']}; CO2 {e['co2']}; placement {e['placement']}; growth {e['growth']}; temperature {temp_s(e)}; pH {ph_s(e)}.")
        else:
            L.append(f"### {e['name']} ({e['sci']}) - {e['kind']}")
            L.append(f"URL: {BASE}/care/{e['slug']}/")
            L.append(f"Adult size {e['size']}; minimum tank {e['tank']} gal; temperature {temp_s(e)}; pH {ph_s(e)}; difficulty {e['difficulty']}; temperament {e['temperament']}; social {e['social']}; diet {e['diet']}; lifespan {e['life']}.")
        L.append(e["note"])
        L.append("")
    open(os.path.join(ROOT, "llms-full.txt"), "w", encoding="utf-8").write("\n".join(L))

COMPARE_JS = r"""
(function(){
var items=[],picked=[],q=document.getElementById('cmp-q'),dl=document.getElementById('cmp-list'),out=document.getElementById('cmp-out'),chips=document.getElementById('cmp-chips');
function num(x){var m=String(x).match(/[0-9.]+/g);return m?parseFloat(m[m.length-1]):0}
function esc(t){return String(t).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
function find(v){v=v.trim().toLowerCase();if(!v)return null;for(var i=0;i<items.length;i++){if((items[i].name+' ('+items[i].sci+')').toLowerCase()===v||items[i].name.toLowerCase()===v)return items[i]}return null}
function draw(){
 chips.innerHTML=picked.map(function(x,i){return '<li><span>'+esc(x.name)+'</span> <button type="button" data-i="'+i+'" aria-label="Remove '+esc(x.name)+'">Remove</button></li>'}).join('');
 if(picked.length<2){out.innerHTML='<p>Pick at least two species to see the overlap.</p>';return}
 var tl=Math.max.apply(0,picked.map(function(x){return x.temp[0]})),th=Math.min.apply(0,picked.map(function(x){return x.temp[1]}));
 var pl=Math.max.apply(0,picked.map(function(x){return x.ph[0]})),ph=Math.min.apply(0,picked.map(function(x){return x.ph[1]}));
 var tank=Math.max.apply(0,picked.map(function(x){return x.tank}));
 var warn=[],ok=[];
 if(th>=tl)ok.push('Shared temperature range: '+tl+'-'+th+'\u00b0F.');else warn.push('No shared temperature range (highest low is '+tl+'\u00b0F, lowest high is '+th+'\u00b0F).');
 if(ph>=pl-0.0001)ok.push('Shared pH range: '+pl.toFixed(1)+'-'+ph.toFixed(1)+'.');else warn.push('No shared pH range (highest low is '+pl.toFixed(1)+', lowest high is '+ph.toFixed(1)+').');
 ok.push('Start from a tank of at least '+tank+' gallons (the largest minimum in the group). A bigger group or more fish needs more.');
 var kinds={};picked.forEach(function(x){kinds[x.kind]=1});
 if(kinds.fish&&(kinds.invert)){warn.push('Fish may eat shrimp, snails and other small inverts; check each guide.')}
 var big=picked.slice().sort(function(a,b){return num(b.size)-num(a.size)})[0],small=picked.slice().sort(function(a,b){return num(a.size)-num(b.size)})[0];
 picked.forEach(function(x){if(/predat|eats|aggressive/i.test(x.temperament)&&x.kind==='fish'){var tiny=picked.filter(function(y){return y!==x&&y.kind!=='plant'&&num(y.size)*2.5<=num(x.size)});if(tiny.length)warn.push(esc(x.name)+' ('+esc(x.temperament.toLowerCase())+') may eat or bully '+tiny.map(function(y){return esc(y.name)}).join(', ')+'.')}});
 if(num(big.size)>=4*Math.max(num(small.size),0.5)&&big.kind==='fish'&&small.kind==='fish')warn.push('Big size gap: '+esc(big.name)+' grows to '+esc(big.size)+' while '+esc(small.name)+' stays about '+esc(small.size)+'.');
 var tight=(th>=tl)&&(pl<=ph+0.0001);
 var head=warn.length?'<p class="cmp-verdict cmp-warn"><strong>Check before you buy.</strong> The ranges and notes below show possible problems.</p>':'<p class="cmp-verdict cmp-ok"><strong>Looks workable on paper.</strong> Ranges overlap and nothing obvious clashes.</p>';
 out.innerHTML=head+(warn.length?'<h3>Watch out</h3><ul>'+warn.map(function(w){return '<li>'+w+'</li>'}).join('')+'</ul>':'')+'<h3>What fits</h3><ul>'+ok.map(function(w){return '<li>'+w+'</li>'}).join('')+'</ul>'+'<p>Guides: '+picked.map(function(x){return '<a href="/care/'+x.slug+'/">'+esc(x.name)+'</a>'}).join(', ')+'.</p>';
}
function add(){var x=find(q.value);if(!x){out.innerHTML='<p>Choose a species from the list.</p>';return}if(picked.indexOf(x)<0&&picked.length<8)picked.push(x);q.value='';draw()}
document.getElementById('cmp-add').addEventListener('click',add);
q.addEventListener('keydown',function(e){if(e.key==='Enter'){e.preventDefault();add()}});
chips.addEventListener('click',function(e){var b=e.target.closest('button');if(b){picked.splice(+b.dataset.i,1);draw()}});
fetch('/care/data.json').then(function(r){return r.json()}).then(function(d){items=d.items;dl.innerHTML=items.filter(function(x){return x.kind!=='plant'||true}).map(function(x){return '<option value="'+esc(x.name)+'"></option>'}).join('');
 var m=location.hash.match(/s=([^&]+)/);if(m){m[1].split(',').forEach(function(s){items.forEach(function(x){if(x.slug===s&&picked.indexOf(x)<0&&picked.length<8)picked.push(x)})})}draw()}).catch(function(){out.innerHTML='<p>The species list could not load. Try again in a moment.</p>'});
})();
"""

def write_compare():
    idx = open(os.path.join(ROOT, "care", "index.html"), encoding="utf-8").read()
    head, rest = idx.split('<main id="main">', 1)
    foot = rest.split("</main>", 1)[1]
    title = "Aquarium Fish Compatibility Fit Check"
    desc = "Pick two or more fish, shrimp or plants and see the shared temperature range, shared pH range, tank size and size or temperament warnings."
    url = BASE + "/care/compare/"
    head = re.sub(r"<title>.*?</title>", f"<title>{E(title)}</title>", head)
    head = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + E(desc), head)
    head = re.sub(r'(<link rel="canonical" href=")[^"]*', lambda m: m.group(1) + url, head)
    head = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + E(title), head)
    head = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + E(desc), head)
    head = re.sub(r'(<meta property="og:url" content=")[^"]*', lambda m: m.group(1) + url, head)
    head = re.sub(r'(<meta property="og:type" content=")[^"]*', lambda m: m.group(1) + "website", head)
    head = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', "", head, flags=re.S)
    ld = {"@context": "https://schema.org", "@type": "WebApplication", "name": title, "description": desc, "url": url,
          "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any",
          "publisher": {"@type": "Organization", "name": "Freshwater Guides", "url": BASE + "/"}}
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Care Guides", "item": BASE + "/care/"},
        {"@type": "ListItem", "position": 3, "name": title, "item": url}]}
    head = head.replace("</head>", '<script type="application/ld+json">' + json.dumps(ld) + '</script>\n<script type="application/ld+json">' + json.dumps(bc) + "</script>\n</head>")
    body = f"""<main id="main">
<div class="container article">
<p class="breadcrumb"><a href="/">Home</a> / <a href="/care/">Care Guides</a> / Fit check</p>
<h1>{E(title)}</h1>
<p class="byline"><span>By Pet Zone SD Team</span></p>
<p class="lede-line"><strong>Thinking of putting these together?</strong> Add two or more species and this tool shows where their temperature and pH ranges overlap, the biggest minimum tank size, and simple warnings about predators and big size gaps. It is a first check from our guides, not a guarantee: individual fish vary, so confirm with our staff.</p>
<p><label for="cmp-q"><strong>Add a species</strong></label><br><input id="cmp-q" list="cmp-list" autocomplete="off" placeholder="Start typing, e.g. Neon Tetra" style="padding:.5rem;min-width:min(100%,20rem)"> <button type="button" id="cmp-add" class="btn">Add</button></p>
<datalist id="cmp-list"></datalist>
<ul id="cmp-chips" class="cmp-chips" style="list-style:none;padding:0;display:flex;flex-wrap:wrap;gap:.5rem"></ul>
<div id="cmp-out" aria-live="polite"><p>Pick at least two species to see the overlap.</p></div>
<div class="callout"><strong>Ready to set up?</strong> Read our <a href="/guides/freshwater-fish-compatibility/">compatibility guide</a>, check <a href="/san-diego/tap-water/">San Diego tap water</a> notes, or <a href="/labels/">print care labels</a> for the fish you choose.</div>
</div>
<script>{COMPARE_JS}</script>
"""
    os.makedirs(os.path.join(ROOT, "care", "compare"), exist_ok=True)
    open(os.path.join(ROOT, "care", "compare", "index.html"), "w", encoding="utf-8").write(head + body + "</main>" + foot)

if __name__ == "__main__":
    main()
