"""Build the static David Buchan portfolio into ./site (or --out DIR).

Usage: python build.py [--preview|--live] [--out DIR]
Reads data/live.json plus content_en.py, content_en_pages.py, content_de.py,
content_de_pages.py and writes the home, about and case-study pages in both
languages, plus llms.txt, robots.txt, sitemap.xml and the static assets.
"""
import html
import json
import re
import shutil
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ARGS = sys.argv[1:]
PREVIEW = "--live" not in ARGS
OUT = Path(ARGS[ARGS.index("--out") + 1]).resolve() if "--out" in ARGS else ROOT / "site"
DATA = json.loads((ROOT / "data" / "live.json").read_text(encoding="utf-8"))
STATS = DATA["stats"]
ROLES = DATA["roles"]

FEED_URL = "https://raw.githubusercontent.com/Reaver1000/job-market-dashboard/main/data/site_feed.json"
MAX_AGE_DAYS = 3
SHORTLIST_URL = "https://github.com/Reaver1000/remote-jobs-outside-the-us"
SITE_URL = "https://reaver1000.github.io"
CSS_VERSION = "2"

ROUTES = {
    "en": {
        "home": "/", "about": "/about/", "nodetrak": "/work/nodetrak/",
        "sweep": "/work/job-market-sweep/", "mcp": "/work/job-market-mcp/",
    },
    "de": {
        "home": "/de/", "about": "/de/ueber-mich/", "nodetrak": "/de/work/nodetrak/",
        "sweep": "/de/work/job-market-sweep/", "mcp": "/de/work/job-market-mcp/",
    },
}
PAGE_KIND = {"home": "home", "about": "about", "nodetrak": "case", "sweep": "case", "mcp": "case"}
SAME_AS = [
    "https://github.com/Reaver1000",
    "https://www.linkedin.com/in/david-a-buchan/",
    "https://dev.to/reaver1000",
    "https://remotenotamerica.substack.com",
    "https://news.ycombinator.com/user?id=reaver1000",
    "https://daily.dev/davidbuchan",
    "https://coderlegion.com/user/reaver1000",
    "https://ai.lounge.ai/@reaver1000",
]
MONTHS = {
    "en": ["January", "February", "March", "April", "May", "June", "July",
           "August", "September", "October", "November", "December"],
    "de": ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli",
           "August", "September", "Oktober", "November", "Dezember"],
}


def fmt_int(value, lang):
    return f"{int(value):,}".replace(",", ".") if lang == "de" else f"{int(value):,}"


def fmt_pct(value, lang):
    text = f"{float(value):.1f}"
    return text.replace(".", ",") + " %" if lang == "de" else text + "%"


def fmt_date(iso, lang):
    d = date.fromisoformat(iso)
    return (f"{d.day}. {MONTHS[lang][d.month - 1]} {d.year}" if lang == "de"
            else f"{d.day} {MONTHS[lang][d.month - 1]} {d.year}")


def context(lang):
    vals = {}
    for key, value in STATS.items():
        if isinstance(value, float):
            vals[key] = fmt_pct(value, lang)
        elif isinstance(value, int):
            vals[key] = fmt_int(value, lang)
        else:
            vals[key] = str(value)
    vals["snapshot_date"] = fmt_date(DATA["snapshot_date"], lang)
    for key, path in ROUTES[lang].items():
        vals["url_" + key] = path
    return vals


def fill(text, ctx):
    return re.sub(r"\{(\w+)\}", lambda m: ctx.get(m.group(1), m.group(0)), text)


def fill_walk(node, ctx):
    if isinstance(node, str):
        return fill(node, ctx)
    if isinstance(node, list):
        return [fill_walk(x, ctx) for x in node]
    if isinstance(node, dict):
        return {k: fill_walk(v, ctx) for k, v in node.items()}
    return node


def esc(text):
    return html.escape(str(text), quote=True)


def is_ext(url):
    return url.startswith("http://") or url.startswith("https://")


def link_attr(url):
    return f'href="{esc(url)}"' + (' target="_blank" rel="noopener noreferrer"' if is_ext(url) else "")


def arrow_links(links, cls="link-row"):
    parts = []
    for label, url in links:
        parts.append(f'<a class="{cls}-item link-arrow" {link_attr(url)}>{esc(label)} <span aria-hidden="true">↗</span></a>')
    return f'<div class="{cls}">' + "".join(parts) + "</div>"


def roles_markup(lang, cls=""):
    items = []
    for role in ROLES:
        items.append(
            f'<li><a href="{esc(role["url"])}" target="_blank" rel="noopener noreferrer">'
            f'<strong>{esc(role["title"])}</strong>'
            f'<span>{esc(role["company"])} · {esc(role["region"])}</span></a></li>'
        )
    return f'<ul class="{cls}">' + "".join(items) + "</ul>"


# ---------------------------------------------------------------- JSON-LD

def jsonld(kind, page, common, lang, page_url, ctx):
    person = {
        "@type": "Person",
        "@id": SITE_URL + "/#person",
        "name": "David Buchan",
        "alternateName": "David A. Buchan",
        "jobTitle": "AI engineer",
        "description": (
            "AI engineer in Erfurt, Germany, building LLM tools, MCP servers, offline-first "
            "applications and daily data pipelines. 13+ years in operations and systems. "
            "Open to remote AI, data and automation roles in Germany and the UK."
        ),
        "email": "mailto:davidbuchan1000@googlemail.com",
        "url": SITE_URL + "/",
        "image": SITE_URL + "/assets/og-card.png",
        "address": {
            "@type": "PostalAddress", "addressLocality": "Erfurt",
            "addressRegion": "Thuringia", "addressCountry": "DE",
        },
        "knowsLanguage": ["en", "de"],
        "alumniOf": {"@type": "CollegeOrUniversity", "name": "The Open University"},
        "hasCredential": {
            "@type": "EducationalOccupationalCredential",
            "credentialCategory": "degree",
            "name": "BSc (Hons) Computing & IT, Upper Second-class Honours (2:1)",
            "dateCreated": "2026",
        },
        "knowsAbout": [
            "AI engineering", "LLM API integration", "Model Context Protocol (MCP)",
            "Claude skills", "structured extraction", "LLM evaluation harnesses",
            "Python", "SQL", "ETL pipelines", "data engineering", "n8n workflow automation",
            "Playwright test automation", "React", "TypeScript", "Node.js",
            "offline-first web applications", "Progressive Web Apps", "OAuth 2.0",
            "WCAG 2.2 accessibility", "fine-tuning computer vision models",
            "YOLO object detection", "vision model training and evaluation",
        ],
        "sameAs": SAME_AS,
    }
    website = {
        "@type": "WebSite", "@id": SITE_URL + "/#website", "url": SITE_URL + "/",
        "name": "David Buchan", "inLanguage": ["en", "de"],
    }
    graph = [website, person]
    home = ROUTES[lang]["home"]

    if kind == "home":
        graph.insert(1, {
            "@type": "ProfilePage", "@id": page_url + "#webpage", "url": page_url,
            "name": page["title"], "description": page["description"],
            "inLanguage": common["html_lang"], "isPartOf": {"@id": SITE_URL + "/#website"},
            "mainEntity": {"@id": SITE_URL + "/#person"}, "dateModified": DATA["snapshot_date"],
        })
        projects = [("NodeTrak", page["work"]["feature"]["subtitle"], ROUTES[lang]["nodetrak"]),
                    ("The Daily Sweep", "Daily job-market data pipeline", ROUTES[lang]["sweep"]),
                    ("Job Market MCP", "Claude skill and MCP server over the daily dataset", ROUTES[lang]["mcp"])]
        for item in page["work"]["more"]:
            if item["links"]:
                projects.append((item["title"], item["desc"], item["links"][0][1]))
        graph.append({
            "@type": "ItemList", "name": "Selected projects by David Buchan",
            "itemListElement": [
                {"@type": "ListItem", "position": i + 1,
                 "item": {"@type": "SoftwareSourceCode", "name": name, "description": desc,
                          "url": url, "author": {"@id": SITE_URL + "/#person"}}}
                for i, (name, desc, url) in enumerate(projects)
            ],
        })
        graph.append({
            "@type": "FAQPage", "inLanguage": common["html_lang"],
            "mainEntity": [
                {"@type": "Question", "name": q,
                 "acceptedAnswer": {"@type": "Answer", "text": a}}
                for q, a in page["faq"]["items"]
            ],
        })
    elif kind == "about":
        graph.insert(1, {
            "@type": "AboutPage", "@id": page_url + "#webpage", "url": page_url,
            "name": page["title"], "description": page["description"],
            "inLanguage": common["html_lang"], "isPartOf": {"@id": SITE_URL + "/#website"},
            "mainEntity": {"@id": SITE_URL + "/#person"}, "dateModified": DATA["snapshot_date"],
        })
        graph.append({
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE_URL + home},
                {"@type": "ListItem", "position": 2, "name": "About", "item": page_url},
            ],
        })
    else:
        graph.insert(1, {
            "@type": "Article", "@id": page_url + "#article", "url": page_url,
            "headline": page["h1"] + " case study", "description": page["description"],
            "inLanguage": common["html_lang"], "datePublished": "2026-12-29",
            "dateModified": DATA["snapshot_date"],
            "author": {"@id": SITE_URL + "/#person"},
            "publisher": {"@id": SITE_URL + "/#person"},
            "mainEntityOfPage": page_url,
        })
        graph.append({
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE_URL + home},
                {"@type": "ListItem", "position": 2, "name": "Work", "item": SITE_URL + home + "#work"},
                {"@type": "ListItem", "position": 3, "name": page["h1"], "item": page_url},
            ],
        })
    return json.dumps({"@context": "https://schema.org", "@graph": graph},
                      ensure_ascii=False, indent=2).replace("</", "<\\/")


# ---------------------------------------------------------------- shell

def render_head(page, common, kind, lang, page_url, page_key):
    alt_lang = "de" if lang == "en" else "en"
    en_url = SITE_URL + ROUTES["en"][page_key]
    de_url = SITE_URL + ROUTES["de"][page_key]
    ld = jsonld(kind, page, common, lang, page_url, context(lang))
    return f"""<!DOCTYPE html>
<html lang="{common['html_lang']}" data-feed-url="{FEED_URL}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(page['title'])}</title>
<meta name="description" content="{esc(page['description'])}">
<meta name="author" content="David Buchan">
<meta name="theme-color" content="#08111f">
<link rel="canonical" href="{page_url}">
<link rel="alternate" hreflang="en" href="{en_url}">
<link rel="alternate" hreflang="de" href="{de_url}">
<link rel="alternate" hreflang="x-default" href="{en_url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(page['og_title'])}">
<meta property="og:description" content="{esc(page['og_description'])}">
<meta property="og:url" content="{page_url}">
<meta property="og:image" content="{SITE_URL}/assets/og-card.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="{'en_GB' if lang == 'en' else 'de_DE'}">
<meta property="og:locale:alternate" content="{'de_DE' if lang == 'en' else 'en_GB'}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%2308111f'/%3E%3Ccircle cx='16' cy='16' r='6' fill='%23ff6a1a'/%3E%3C/svg%3E">
<link rel="preload" href="/assets/fonts/SpaceGrotesk.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/InstrumentSerif-Regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/style.css?v={CSS_VERSION}">
<script type="application/ld+json">
{ld}
</script>
</head>"""


def render_nav(common, lang, page_key):
    nav = common["nav"]
    home = ROUTES[lang]["home"]
    about = ROUTES[lang]["about"]
    other = "de" if lang == "en" else "en"
    return f"""<body class="lang-{lang}{' has-preview' if PREVIEW else ''}" data-max-age-days="{MAX_AGE_DAYS}" data-shortlist-url="{SHORTLIST_URL}" data-view-role="{esc(common['hero']['view_role'])}" data-role-closed="{esc(common['hero']['role_closed'])}" data-checked="{esc(common['hero']['checked'])}" data-listed="{esc(common['hero']['listed'])}" data-stale-cta="{esc(common['hero']['stale_cta'])}" data-stale-hint="{esc(common['hero']['stale_hint'])}" data-stale-link="{esc(common['hero']['stale_link'])}">
<a class="skip" href="#main">{esc(common['skip'])}</a>
{'<div class="preview-ribbon" role="status">' + esc(common['preview_label']) + '</div>' if PREVIEW else ''}
<nav class="nav" id="nav" aria-label="{'Hauptnavigation' if lang == 'de' else 'Main'}">
  <div class="nav-in container">
    <a class="brand" href="{home}" aria-label="David Buchan">
      <span class="brand-dot" aria-hidden="true"></span><span>David Buchan</span>
    </a>
    <div class="nav-links">
      <a href="{home}#work">{esc(nav['work'])}</a>
      <a href="{about}">{esc(nav['about'])}</a>
      <a href="{home}#live">{esc(nav['live'])}</a>
      <a href="{home}#faq">{esc(nav['faq'])}</a>
    </div>
    <div class="nav-right">
      <a class="lang-switch" href="{ROUTES[other][page_key]}" hreflang="{other}" lang="{other}" aria-label="{esc(nav['lang_aria'])}">{esc(nav['lang_label'])}</a>
      <a class="nav-cv" href="/assets/david-buchan-cv.pdf" download>{esc(nav['cv'])}</a>
      <a class="nav-cta" href="mailto:{MAIL}">{esc(nav['hire'])}</a>
    </div>
  </div>
</nav>
<main id="main">"""


def render_footer(common, lang, page_key, ctx):
    links = "".join(f'<a {link_attr(url)}>{esc(label)}</a>' for label, url in common["footer_links"])
    return f"""</main>
<footer class="footer">
  <div class="container footer-in">
    <p data-snapshot-label>{esc(common['footer'])}</p>
    <div class="footer-links">{links}<a href="/llms.txt">llms.txt</a></div>
    <p class="footer-small">{esc(common['footer_small'])}</p>
  </div>
</footer>
<script id="live-data" type="application/json">{json.dumps(DATA, ensure_ascii=False).replace("</", "<\\/")}</script>
<script src="/assets/app.js?v={CSS_VERSION}" defer></script>
</body>
</html>
"""


def contact_block(contact):
    links = "".join(
        f'<a {link_attr(url)}>{esc(label)} <span aria-hidden="true">↗</span></a>'
        for label, url in contact["links"]
    )
    return f"""<section class="s-contact" id="contact">
  <div class="container">
    <p class="sec-label" data-reveal>{esc(contact['label'])}</p>
    <h2 class="display" data-reveal>{esc(contact['h2'])}</h2>
    <p class="contact-lead" data-reveal style="--d:80ms">{esc(contact['p'])}</p>
    <div class="contact-actions" data-reveal style="--d:140ms">
      <a class="mail-big" href="mailto:{MAIL}"><span class="mail-label">{esc(contact['cta'])} <span class="mail-arrow" aria-hidden="true">↗</span></span><span class="mail-addr">{MAIL}</span></a>
      <a class="btn btn-outline" href="/assets/david-buchan-cv.pdf" download>{esc(contact['cv'])}</a>
    </div>
    <div class="contact-links" data-reveal style="--d:200ms">{links}</div>
  </div>
</section>"""


MAIL = "davidbuchan1000@googlemail.com"


# ---------------------------------------------------------------- home page

def render_home(common, home, lang, ctx, page_url):
    hero = common["hero"]
    stats_html = []
    for key, label in hero["stats"]:
        raw = STATS[key]
        kind = "pct" if isinstance(raw, float) else "int"
        display = fill("{" + key + "}", ctx)
        stats_html.append(
            f'<div class="stat" role="listitem" data-stat-key="{key}">'
            f'<span class="stat-num" data-count="{raw}" data-kind="{kind}">{display}</span>'
            f'<span class="stat-label">{esc(label)}</span></div>'
        )

    work = home["work"]
    feature = work["feature"]
    proof_html = "".join(f"<li>{esc(p)}</li>" for p in feature["proofs"])
    tag_html = "".join(f'<span class="tag">{esc(t)}</span>' for t in feature["tags"])
    case_html = []
    for i, case in enumerate(work["cases"]):
        case_html.append(
            f'<article class="case-card" data-reveal data-spot style="--d:{i * 90}ms">'
            f'<div class="case-top"><span class="eyebrow">{esc(case["eyebrow"])}</span>'
            f'<span class="case-index">{i + 1:02d}</span></div>'
            f'<h3>{esc(case["title"])}</h3><p>{esc(case["desc"])}</p>'
            f'<p class="case-meta">{esc(case["meta"])}</p>'
            f'{arrow_links(case["links"], "case-links")}</article>'
        )
    more_html = []
    for i, proj in enumerate(work["more"]):
        tags = "".join(f'<span class="tag">{esc(t)}</span>' for t in proj["tags"])
        more_html.append(
            f'<article class="proj" data-reveal data-spot style="--d:{i * 70}ms">'
            f'<div class="proj-head"><span class="proj-index">{i + 1:02d}</span><div class="tags">{tags}</div></div>'
            f'<h3>{esc(proj["title"])}</h3><p>{esc(proj["desc"])}</p>'
            f'<div class="proj-links">{arrow_links(proj["links"], "more-links")}</div></article>'
        )

    about = home["about"]
    facts_html = "".join(f'<div class="fact"><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>' for k, v in about["facts"])
    skills = home["skills"]
    skill_html = "".join(
        f'<div class="skill-card" data-reveal style="--d:{i * 80}ms">'
        f'<span class="skill-index">{i + 1:02d}</span><h3>{esc(g["title"])}</h3><p>{esc(g["body"])}</p></div>'
        for i, g in enumerate(skills["groups"])
    )
    live = home["live"]
    live_receipts = []
    bar_keys = ["pct_pay_disclosed", "pct_junior_no_bar", "pct_60_plus", "pct_90_plus"]
    for i, item in enumerate(live["receipts"]):
        bar = STATS.get(bar_keys[i], 0)
        live_receipts.append(
            f'<div class="receipt" data-reveal style="--d:{i * 80}ms">'
            f'<div class="receipt-top"><span class="receipt-num">{esc(item["value"])}</span>'
            f'<span class="receipt-label">{esc(item["label"])}</span></div>'
            f'<div class="bar" aria-hidden="true"><span style="--w:{bar}%"></span></div>'
            f'<p class="receipt-note">{esc(item["note"])}</p></div>'
        )
    faq = home["faq"]
    faq_html = "".join(
        f'<details class="faq-item" data-reveal style="--d:{i * 40}ms">'
        f'<summary><span class="faq-num">{i + 1:02d}</span><span>{esc(q)}</span></summary>'
        f'<div class="faq-answer"><p>{esc(a)}</p></div></details>'
        for i, (q, a) in enumerate(faq["items"])
    )
    contact = home["contact"]

    body = f"""<header class="hero" id="top">
  <canvas id="field" aria-hidden="true"></canvas>
  <div class="hero-shade" aria-hidden="true"></div>
  <div class="hero-inner container">
    <p class="kicker" data-reveal>{esc(hero['kicker'])}</p>
    <h1 data-reveal style="--d:80ms">{hero['h1']}</h1>
    <p class="lead" data-reveal style="--d:160ms">{esc(hero['lead'])}</p>
    <div class="hero-cta" data-reveal style="--d:240ms">
      <a class="btn btn-primary" href="/assets/david-buchan-cv.pdf" download><span>{esc(hero['cta_cv'])}</span><span aria-hidden="true">↓</span></a>
      <a class="btn btn-ghost" href="mailto:{MAIL}"><span>{esc(hero['cta_mail'])}</span><span aria-hidden="true">↗</span></a>
    </div>
    <p class="hero-note" data-reveal style="--d:300ms"><span class="live-dot" aria-hidden="true"></span>{esc(hero['note'])}</p>
    <a class="hero-jump" href="#work" data-reveal style="--d:340ms">{esc(hero['cta_work'])} <span aria-hidden="true">↓</span></a>
  </div>
  <p class="hero-hint container" id="hero-hint" data-fresh-hint="{esc(hero['hint'])}"><span id="hero-hint-text">{esc(hero['hint'])}</span><a class="hero-stale-link" id="hero-stale-link" href="{SHORTLIST_URL}" target="_blank" rel="noopener noreferrer">{esc(hero['stale_link'])} <span aria-hidden="true">↗</span></a></p>
  <div class="hero-bottom">
    <div class="hero-stats container" role="list" aria-label="{esc(hero['stats_note'])}">{''.join(stats_html)}</div>
    <div class="hero-meta container"><span data-snapshot-label>{esc(hero['stats_note'])}</span></div>
  </div>
  <div id="signal-cards" class="signal-cards" aria-hidden="true"></div>
  <div class="hero-mobile container">
    <p class="mobile-label">{esc(hero['mobile_label'])}</p>
    {roles_markup(lang, 'mobile-roles')}
  </div>
  <div class="sr-only"><p>{esc(hero['sr_roles'])}</p>{roles_markup(lang, 'sr-roles')}</div>
</header>

<section class="s-work" id="work">
  <div class="container">
    <p class="sec-label" data-reveal>{esc(work['label'])}</p>
    <h2 class="display" data-reveal>{esc(work['h2'])}</h2>
    <article class="feature" data-reveal data-spot>
      <div class="feature-copy">
        <p class="eyebrow">{esc(feature['eyebrow'])}</p>
        <h3>{esc(feature['title'])}</h3>
        <p class="feature-sub">{esc(feature['subtitle'])}</p>
        <p>{esc(feature['body1'])}</p>
        <p>{esc(feature['body2'])}</p>
        <ul class="proofs">{proof_html}</ul>
        <div class="tags">{tag_html}</div>
        <div class="feature-links">{arrow_links(feature['links'], 'feature-links')}</div>
      </div>
      <figure class="feature-media">
        <div class="shot-main"><img src="/assets/img/nodetrak-dashboard.webp" width="1200" height="3547" loading="lazy" alt="{esc(feature['alt_main'])}"></div>
        <div class="shot-small"><img src="/assets/img/nodetrak-report-fault.webp" width="520" height="900" loading="lazy" alt="{esc(feature['alt_small'])}"></div>
        <figcaption>{esc(feature['shot_caption'])}</figcaption>
      </figure>
    </article>
    <div class="case-grid">{''.join(case_html)}</div>
    <p class="mini-label more-label">{esc(work['more_label'])}</p>
    <div class="work-grid">{''.join(more_html)}</div>
    <p class="work-foot" data-reveal><a class="link-arrow" {link_attr(work['github_cta'][1])}>{esc(work['github_cta'][0])} <span aria-hidden="true">↗</span></a></p>
  </div>
</section>

<section class="s-home-about" id="about">
  <div class="container">
    <p class="sec-label" data-reveal>{esc(about['label'])}</p>
    <div class="home-about-grid">
      <div class="home-about-copy" data-reveal>
        <h2 class="display">{esc(about['h2'])}</h2>
        <p>{esc(about['p1'])}</p>
        <p>{esc(about['p2'])}</p>
        <a class="btn btn-dark" href="{esc(about['cta_href'])}"><span>{esc(about['cta'])}</span><span aria-hidden="true">→</span></a>
      </div>
      <aside class="home-about-side" data-reveal style="--d:120ms">
        <figure class="portrait" data-spot>
          <img src="/assets/img/david-buchan.webp" width="560" height="560" loading="lazy" alt="David Buchan">
        </figure>
        <dl class="facts">{facts_html}</dl>
      </aside>
    </div>
  </div>
</section>

<section class="s-skills" id="skills">
  <div class="container">
    <p class="sec-label" data-reveal>{esc(skills['label'])}</p>
    <h2 class="display" data-reveal>{esc(skills['h2'])}</h2>
    <p class="section-intro dark-text" data-reveal>{esc(skills['intro'])}</p>
    <div class="skills-grid">{skill_html}</div>
  </div>
</section>

<section class="s-live" id="live">
  <div class="container">
    <p class="sec-label" data-reveal>{esc(live['label'])}</p>
    <h2 class="display" data-reveal>{esc(live['h2'])}</h2>
    <div class="live-grid">
      <div class="live-copy" data-reveal style="--d:80ms">
        <p>{esc(live['intro'])}</p>
        <div class="live-chain" aria-hidden="true">
          <span>01 Sweep</span><i>→</i><span>02 Prove</span><i>→</i><span>03 Snapshot</span><i>→</i><span>04 Read</span><i>→</i><span>05 Publish</span>
        </div>
        {arrow_links(live['links'], 'live-links')}
        <p class="live-foot">{esc(live['foot'])}</p>
      </div>
      <div class="live-receipts">{''.join(live_receipts)}</div>
    </div>
  </div>
</section>

<section class="s-faq" id="faq">
  <div class="container narrow">
    <p class="sec-label" data-reveal>{esc(faq['label'])}</p>
    <h2 class="display" data-reveal>{esc(faq['h2'])}</h2>
    <div class="faq-list">{faq_html}</div>
  </div>
</section>

{contact_block(contact)}
"""
    return render_head(home, common, "home", lang, page_url, "home") + render_nav(common, lang, "home") + body + render_footer(common, lang, "home", ctx)


# ---------------------------------------------------------------- about page

def render_about(common, about_page, lang, ctx, page_url):
    facts_html = "".join(f'<div class="fact"><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>' for k, v in about_page["facts"])
    sections = []
    for sec in about_page["sections"]:
        sections.append(
            f'<section class="about-section" id="{esc(sec.get("id", ""))}">'
            f'<p class="sec-label" data-reveal>{esc(sec["label"])}</p>'
            f'<h2 class="display small" data-reveal>{esc(sec["h2"])}</h2>'
            f'<div class="prose" data-reveal>{sec["html"]}</div></section>'
        )
    cv = about_page["cv_cta"]
    contact = HOME_FOR_CONTACT[lang]["contact"]
    body = f"""<header class="page-head">
  <div class="container">
    <p class="kicker" data-reveal>{esc(about_page['eyebrow'])}</p>
    <h1 data-reveal style="--d:80ms">{esc(about_page['h1'])}</h1>
    <p class="lead" data-reveal style="--d:160ms">{esc(about_page['lead'])}</p>
    <div class="hero-cta" data-reveal style="--d:240ms">
      <a class="btn btn-primary" href="/assets/david-buchan-cv.pdf" download><span>{esc(common['hero']['cta_cv'])}</span><span aria-hidden="true">↓</span></a>
      <a class="btn btn-ghost" href="mailto:{MAIL}"><span>{esc(common['hero']['cta_mail'])}</span><span aria-hidden="true">↗</span></a>
    </div>
    <dl class="facts page-facts" data-reveal style="--d:300ms">{facts_html}</dl>
  </div>
</header>
<div class="about-body">
  <div class="container">
    {''.join(sections)}
    <div class="cv-band" data-reveal>
      <div><h2>{esc(cv['title'])}</h2><p>{esc(cv['body'])}</p></div>
      <a class="btn btn-primary" href="/assets/david-buchan-cv.pdf" download><span>{esc(cv['button'])}</span><span aria-hidden="true">↓</span></a>
    </div>
  </div>
</div>
<section class="s-quote" aria-label="Positioning">
  <div class="container"><blockquote data-reveal>“{esc(about_page['quote'])}”</blockquote></div>
</section>
{contact_block(contact)}"""
    return render_head(about_page, common, "about", lang, page_url, "about") + render_nav(common, lang, "about") + body + render_footer(common, lang, "about", ctx)


# ---------------------------------------------------------------- case page

def render_case(common, case, key, lang, ctx, page_url):
    facts = "".join(f'<div class="fact"><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>' for k, v in case["facts"])
    image_html = ""
    if case.get("image"):
        img = case["image"]
        image_html = (
            f'<figure class="case-figure" data-reveal><img src="{esc(img["src"])}" alt="{esc(img["alt"])}" loading="lazy">'
            f'<figcaption>{esc(img["caption"])}</figcaption></figure>'
        )
    links = arrow_links(case["links"], "case-link-row")
    next_info = case["next"]
    next_url = ROUTES[lang][next_info["key"]]
    contact = HOME_FOR_CONTACT[lang]["contact"]
    body = f"""<header class="page-head case-head">
  <div class="container">
    <p class="crumb-line"><a href="{ROUTES[lang]['home']}#work">← {esc(common['nav']['work'])}</a></p>
    <p class="kicker" data-reveal>{esc(case['eyebrow'])}</p>
    <h1 data-reveal style="--d:80ms">{esc(case['h1'])}</h1>
    <p class="role big" data-reveal style="--d:140ms">{esc(case['subtitle'])}</p>
    <p class="lead" data-reveal style="--d:200ms">{esc(case['lead'])}</p>
    <dl class="facts page-facts" data-reveal style="--d:280ms">{facts}</dl>
  </div>
</header>
<article class="case-body">
  <div class="container">
    {image_html}
    <div class="article-body">
      {case['body_html']}
      <div class="case-links-box">
        <p class="mini-label">Links and evidence</p>
        {links}
      </div>
    </div>
    <a class="next-case" href="{next_url}">
      <span class="mini-label">{esc(next_info['label'])}</span>
      <span class="next-title">{esc(next_info['title'])} <span aria-hidden="true">→</span></span>
    </a>
  </div>
</article>
{contact_block(contact)}"""
    return render_head(case, common, "case", lang, page_url, key) + render_nav(common, lang, key) + body + render_footer(common, lang, key, ctx)


# ---------------------------------------------------------------- text outputs

def llms_txt(common, home):
    roles = "\n".join(
        f"- {r['title']} at {r['company']} ({r['region']}): {r['url']}" for r in ROLES
    )
    return f"""# David Buchan - AI engineer, LLM systems and data automation

> David Buchan is an AI engineer in Erfurt, Germany, open to fully remote roles in Germany and the UK. He builds LLM tools, MCP servers, offline-first applications and the daily data pipeline behind Remote, Not America. He holds a BSc (Hons) Computing & IT from the Open University (awarded 2026, Upper Second-class Honours, 2:1) and has 13+ years of operations and systems experience. English native, German C1 spoken, UK citizen with UK-remote eligibility.

## Key facts
- Role: AI engineer (LLM tooling, MCP servers, Python data pipelines, TypeScript/React apps).
- Location: Erfurt, Germany. Fully remote roles in Germany or the UK.
- Looking for: first professional AI, data or automation role, junior to mid-level.
- Degree: BSc (Hons) Computing & IT, The Open University, 2026, Upper Second-class Honours (2:1).
- Background: 13+ years in operations and systems (Lloyds Banking Group, Deutsche Post, Mindstretchers, Amazon).
- Contact: davidbuchan1000@googlemail.com. Serious enquiries answered within 24 hours.
- Languages: English native, German C1 spoken.
- CV (PDF): {SITE_URL}/assets/david-buchan-cv.pdf

## Pages
- Home (EN): {SITE_URL}/
- About (EN): {SITE_URL}/about/
- NodeTrak case study (EN): {SITE_URL}/work/nodetrak/
- The Daily Sweep case study (EN): {SITE_URL}/work/job-market-sweep/
- Job Market MCP case study (EN): {SITE_URL}/work/job-market-mcp/
- Startseite (DE): {SITE_URL}/de/
- Über mich (DE): {SITE_URL}/de/ueber-mich/
- Fallstudien (DE): {SITE_URL}/de/work/nodetrak/, {SITE_URL}/de/work/job-market-sweep/, {SITE_URL}/de/work/job-market-mcp/

## Live dataset snapshot ({fmt_date(DATA['snapshot_date'], 'en')})
- {fmt_int(STATS['live_postings'], 'en')} live job postings from {fmt_int(STATS['companies'], 'en')} companies across {STATS['sources']} sources.
- {fmt_pct(STATS['remote_share'], 'en')} advertise remote. {fmt_pct(STATS['pct_pay_disclosed'], 'en')} disclose pay.
- {fmt_pct(STATS['pct_60_plus'], 'en')} have been live 60+ days; {fmt_pct(STATS['pct_90_plus'], 'en')} at 90+ days.
- {fmt_int(STATS['tracked_urls'], 'en')} unique URLs tracked across {STATS['snapshots']} daily snapshots; {fmt_int(STATS['gone_urls'], 'en')} now closed.
- {STATS['active_non_us']} still-active roles outside the US in the latest weekly window.
- Newsletter: https://remotenotamerica.substack.com
- Free shortlist archive: {SHORTLIST_URL}

## Verified roles on the website
The home page loads the latest verified roles from the daily sweep and hides role links when the newest snapshot is more than three days old. Latest snapshot roles:
{roles}

## Featured project
- NodeTrak: offline-first PWA for anonymous fault reporting on factory floors, plus a stock tab for small shops. Report rows and stock counts carry no author, device or session column, so attribution is structurally impossible. Reports queue in IndexedDB and sync when the connection returns. Includes workplace setup templates for ten environments (workshop, warehouse, hospital ward, office, kitchen, data centre, lab, construction site, farm, small shop) that set hierarchy labels and issue types. The stock tab imports a shop catalogue from CSV with shelf locations, supports inline counts by staff, manager walk-rounds of one section, low-stock ordering and JSON/CSV export for order systems. React 19, TypeScript, Express, SQLite, Google OAuth. 46 Vitest tests, 5 Playwright specs, WCAG 2.2 AA, 100 Lighthouse accessibility. MIT licence. https://github.com/Reaver1000/nodetrak. Playable browser-only demo of a small shop: https://reaver1000.github.io/nodetrak/

## Other projects
- Job Market MCP (Claude skill and MCP server, eight query tools over the dataset): https://github.com/Reaver1000/job-market-mcp
- SQL Query Playground (55 tested SQL templates, in-browser DuckDB WASM demo): https://github.com/Reaver1000/sql-query-builder
- Remote Job Engine (14-step daily pipeline over nine job sources): https://github.com/Reaver1000/remote-job-engine
- LLM Contract (schema-first structured extraction with CI-safe eval harness): https://github.com/Reaver1000/llm-contract
- Trade State Classifier (fine-tuned YOLO26n-cls vision model trained with a Whisper and VLM labelling pipeline).

## Common questions
- Who is David Buchan? AI engineer in Erfurt, Germany, with a BSc (Hons) Computing & IT (Open University, 2026, 2:1) and 13+ years in operations and systems. Looking for a first professional AI, data or automation role, fully remote in Germany or the UK.
- What has he built with LLMs and MCP? Job Market MCP (eight tools over his daily dataset), LLM Contract (schema-first structured extraction with eval harness), LLM classification pipelines and production n8n workflow templates.
- What is NodeTrak? Offline-first PWA for anonymous fault reporting on factory floors, with structural anonymity at the database schema level, plus a stock counting tab for small shops with a product catalogue, walk-rounds and low-stock export; React 19, TypeScript, Express, SQLite; 46 Vitest tests and 5 Playwright specs.
- Is he available for remote roles in Germany and the UK? Yes. UK citizen, based in Erfurt, English native, German C1 spoken.

## Contact and profiles
- Email: davidbuchan1000@googlemail.com
- GitHub: https://github.com/Reaver1000
- LinkedIn: https://www.linkedin.com/in/david-a-buchan/
- Newsletter: https://remotenotamerica.substack.com
- Articles: https://dev.to/reaver1000
"""


def robots_txt():
    return """# robots.txt for https://reaver1000.github.io/
# This site welcomes AI crawlers and search engines.

User-agent: *
Allow: /

User-agent: GPTBot
Allow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: ChatGPT-User
Allow: /

User-agent: Google-Extended
Allow: /

User-agent: Googlebot
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: anthropic-ai
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: CCBot
Allow: /

User-agent: Bytespider
Allow: /

User-agent: Amazonbot
Allow: /

User-agent: Applebot-Extended
Allow: /

User-agent: meta-externalagent
Allow: /

User-agent: Bingbot
Allow: /

Sitemap: https://reaver1000.github.io/sitemap.xml
"""


def sitemap_xml():
    lastmod = DATA["snapshot_date"]
    rows = []
    for key in ROUTES["en"]:
        rows.append(f"""  <url>
    <loc>{SITE_URL}{ROUTES['en'][key]}</loc>
    <xhtml:link rel="alternate" hreflang="en" href="{SITE_URL}{ROUTES['en'][key]}"/>
    <xhtml:link rel="alternate" hreflang="de" href="{SITE_URL}{ROUTES['de'][key]}"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE_URL}{ROUTES['en'][key]}"/>
    <lastmod>{lastmod}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>{'1.0' if key == 'home' else ('0.9' if key in ('about', 'nodetrak') else '0.8')}</priority>
  </url>""")
        rows.append(f"""  <url>
    <loc>{SITE_URL}{ROUTES['de'][key]}</loc>
    <xhtml:link rel="alternate" hreflang="en" href="{SITE_URL}{ROUTES['en'][key]}"/>
    <xhtml:link rel="alternate" hreflang="de" href="{SITE_URL}{ROUTES['de'][key]}"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE_URL}{ROUTES['en'][key]}"/>
    <lastmod>{lastmod}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.8</priority>
  </url>""")
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(rows) + "\n</urlset>\n")


HOME_FOR_CONTACT = {}


def main():
    import content_de
    import content_de_pages
    import content_en
    import content_en_pages

    HOME_FOR_CONTACT["en"] = content_en.HOME
    HOME_FOR_CONTACT["de"] = content_de.HOME
    content = {
        "en": {
            "common": content_en.COMMON,
            "home": content_en.HOME,
            "about": content_en_pages.ABOUT,
            "nodetrak": content_en_pages.CASE_NODETRAK,
            "sweep": content_en_pages.CASE_SWEEP,
            "mcp": content_en_pages.CASE_MCP,
        },
        "de": {
            "common": content_de.COMMON,
            "home": content_de.HOME,
            "about": content_de_pages.ABOUT,
            "nodetrak": content_de_pages.CASE_NODETRAK,
            "sweep": content_de_pages.CASE_SWEEP,
            "mcp": content_de_pages.CASE_MCP,
        },
    }

    OUT.mkdir(exist_ok=True, parents=True)
    shutil.copytree(ROOT / "assets", OUT / "assets", dirs_exist_ok=True)
    (OUT / "data").mkdir(exist_ok=True)
    shutil.copyfile(ROOT / "data" / "live.json", OUT / "data" / "live.json")

    for lang in ("en", "de"):
        ctx = context(lang)
        common = fill_walk(content[lang]["common"], ctx)
        for key in ROUTES[lang]:
            page = fill_walk(content[lang][key], ctx)
            page_url = SITE_URL + ROUTES[lang][key]
            if PAGE_KIND[key] == "home":
                html_text = render_home(common, page, lang, ctx, page_url)
            elif PAGE_KIND[key] == "about":
                html_text = render_about(common, page, lang, ctx, page_url)
            else:
                html_text = render_case(common, page, key, lang, ctx, page_url)
            path = ROUTES[lang][key].strip("/")
            dest = OUT / (path or "") / "index.html" if path else OUT / "index.html"
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(html_text, encoding="utf-8", newline="\n")
            print("wrote", dest.relative_to(OUT), len(html_text), "chars")

    (OUT / "llms.txt").write_text(llms_txt(content["en"]["common"], content["en"]["home"]), encoding="utf-8", newline="\n")
    (OUT / "robots.txt").write_text(robots_txt(), encoding="utf-8", newline="\n")
    (OUT / "sitemap.xml").write_text(sitemap_xml(), encoding="utf-8", newline="\n")
    (OUT / ".nojekyll").write_text("", encoding="utf-8")
    print("wrote llms.txt, robots.txt, sitemap.xml; preview =", PREVIEW, "out =", OUT)


if __name__ == "__main__":
    main()
