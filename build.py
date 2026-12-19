#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Static site builder for AI Video & Voice Compare.

Run from anywhere:
    python3 /workspace/tools/ai-video-compare/build.py

It reads:
    links.json   -> AFFILIATE_LINKS (edit URLs here; rebuild = every CTA button updates)
    data.py      -> TOOLS, PAGES, HUB (all copy, pricing facts and tables)
    static/styles.css -> copied to site/styles.css

It writes:
    site/index.html, site/<slug>/index.html (x12), site/sitemap.xml,
    site/robots.txt, site/styles.css, site/favicon.svg, site/404.html, site/_headers
"""

import html
import json
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)

from data import (  # noqa: E402
    BASE_URL, HUB, LAST_UPDATED_HUMAN, LAST_UPDATED_ISO, PAGES, SITE_NAME, TOOLS,
)

SITE_DIR = os.path.join(ROOT, "site")

# --- AFFILIATE LINKS -------------------------------------------------------
# Single source of truth: links.json in this folder. After joining a provider's
# affiliate program, replace the value for that key (e.g. "fliki") and re-run
# build.py. Every CTA button on all pages reads from this dictionary.
DEFAULT_LINKS = {
    "fliki": "https://fliki.ai/",
    "veed": "https://www.veed.io/",
    "pictory": "https://pictory.ai/",
    "invideo": "https://invideo.io/",
    "heygen": "https://www.heygen.com/",
    "synthesia": "https://www.synthesia.io/",
    "clipchamp": "https://clipchamp.com/",
    "kapwing": "https://www.kapwing.com/",
}


def load_links():
    links = dict(DEFAULT_LINKS)
    path = os.path.join(ROOT, "links.json")
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            data = json.load(fh)
        for k, v in data.items():
            if isinstance(v, str) and v.strip():
                links[k] = v.strip()
    return links


AFFILIATE_LINKS = load_links()


def e(text):
    return html.escape(str(text), quote=True)


PAGE_BY_SLUG = {p["slug"]: p for p in PAGES}
COLUMNS = ["Tool", "Monthly Price", "Free Plan", "Watermark on Free", "Commercial Rights", "Best For"]


def page_url(slug):
    return f"{BASE_URL}/" if not slug else f"{BASE_URL}/{slug}/"


def page_path(slug):
    return "/" if not slug else f"/{slug}/"


# --- shared chrome ---------------------------------------------------------
def head(title, description, canonical, og_type="article", jsonld=None):
    blocks = [
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        f"<title>{e(title)}</title>",
        f'<meta name="description" content="{e(description)}">',
        f'<link rel="canonical" href="{e(canonical)}">',
        '<meta name="robots" content="index,follow">',
        '<link rel="icon" href="/favicon.svg" type="image/svg+xml">',
        '<link rel="stylesheet" href="/styles.css">',
        f'<meta property="og:type" content="{og_type}">',
        f'<meta property="og:site_name" content="{e(SITE_NAME)}">',
        f'<meta property="og:title" content="{e(title)}">',
        f'<meta property="og:description" content="{e(description)}">',
        f'<meta property="og:url" content="{e(canonical)}">',
        '<meta name="twitter:card" content="summary">',
        f'<meta name="twitter:title" content="{e(title)}">',
        f'<meta name="twitter:description" content="{e(description)}">',
    ]
    if jsonld is not None:
        blocks.append(
            '<script type="application/ld+json">'
            + json.dumps(jsonld, ensure_ascii=False).replace("</", "<\\/")
            + "</script>"
        )
    return "\n".join(blocks)


def header_html():
    return """<header class="site-header">
  <div class="container">
    <a class="brand" href="/"><span class="brand-mark" aria-hidden="true">AV</span>AI Video &amp; Voice Compare</a>
    <nav class="site-nav" aria-label="Primary">
      <a href="/#fliki">Fliki</a>
      <a href="/#comparisons">Comparisons</a>
      <a href="/#veed">VEED</a>
      <a href="/#free">Free alternatives</a>
    </nav>
  </div>
</header>"""


def footer_html():
    return f"""<footer class="site-footer">
  <div class="container">
    <p><strong>Affiliate disclosure:</strong> Some links on this site are affiliate links. If you sign up through one, we may earn a commission at no extra cost to you — it never changes the price you pay.</p>
    <p>Prices, plan limits and features were checked in December 2026. Where a detail is not published officially, we say &ldquo;Check official site&rdquo; instead of guessing. Always confirm current terms on the provider&rsquo;s official page.</p>
    <p>&copy; 2026 {e(SITE_NAME)} &middot; Last updated: {e(LAST_UPDATED_HUMAN)} &middot; <a href="/sitemap.xml">Sitemap</a></p>
  </div>
</footer>"""


def document(title, description, canonical, body, og_type="article", jsonld=None):
    return (
        "<!doctype html>\n"
        '<html lang="en">\n<head>\n'
        + head(title, description, canonical, og_type=og_type, jsonld=jsonld)
        + "\n</head>\n<body>\n"
        + header_html()
        + "\n"
        + body
        + "\n"
        + footer_html()
        + "\n</body>\n</html>\n"
    )


# --- components ------------------------------------------------------------
def compare_table(tools, focus=None):
    """At-a-glance tool table: Monthly Price | Free Plan | Watermark on Free | Commercial Rights | Best For."""
    rows = []
    for key in tools:
        t = TOOLS[key]
        cls = ' class="is-focus"' if focus and key == focus else ""
        rows.append(
            f'<tr{cls}><td class="tool">{e(t["name"])}</td>'
            f"<td>{e(t['monthly'])}</td>"
            f"<td>{e(t['free_plan'])}</td>"
            f"<td>{e(t['watermark'])}</td>"
            f"<td>{e(t['rights'])}</td>"
            f"<td>{e(t['best'])}</td></tr>"
        )
    head_cells = "".join(f"<th>{e(c)}</th>" for c in COLUMNS)
    return (
        '<p class="table-scroll-hint">Swipe the table sideways to see every column.</p>'
        '<div class="table-wrap"><table class="compare">'
        f"<thead><tr>{head_cells}</tr></thead>"
        f"<tbody>{''.join(rows)}</tbody>"
        "</table></div>"
    )


def plan_table(pt):
    head_cells = "".join(f"<th>{e(c)}</th>" for c in pt["columns"])
    rows = []
    for r in pt["rows"]:
        cells = f'<td class="tool">{e(r[0])}</td>' + "".join(f"<td>{e(c)}</td>" for c in r[1:])
        rows.append(f"<tr>{cells}</tr>")
    out = (
        '<p class="table-scroll-hint">Swipe the table sideways to see every column.</p>'
        '<div class="table-wrap"><table class="compare plan">'
        f"<thead><tr>{head_cells}</tr></thead>"
        f"<tbody>{''.join(rows)}</tbody>"
        "</table></div>"
    )
    if pt.get("note"):
        out += f'\n<p class="table-note">{e(pt["note"])}</p>'
    return out


def differences_html(items):
    lis = []
    for i, item in enumerate(items, 1):
        lis.append(
            f'<li><h3><span class="diff-num">{i:02d}</span>{e(item["h"])}</h3>'
            f'<p>{e(item["p"])}</p></li>'
        )
    return f'<ol class="diff-list">{"".join(lis)}</ol>'


def pros_cons_html(items):
    cards = []
    for item in items:
        pros = "".join(f"<li>{e(x)}</li>" for x in item["pros"])
        cons = "".join(f"<li>{e(x)}</li>" for x in item["cons"])
        cards.append(
            '<div class="pc-card">'
            f'<span class="pc-label">Pros &amp; cons</span>'
            f'<h3 class="pc-heading">{e(item["label"])}</h3>'
            f'<p class="pc-sub" style="margin-top:0">Pros</p>'
            f'<ul class="pc-list pros">{pros}</ul>'
            f'<p class="pc-sub">Cons</p>'
            f'<ul class="pc-list cons">{cons}</ul>'
            "</div>"
        )
    return f'<div class="proscons">{"".join(cards)}</div>'


def faq_html(items):
    blocks = []
    for q in items:
        blocks.append(
            '<details class="faq">'
            f"<summary>{e(q['q'])}</summary>"
            f'<div class="faq-a">{e(q["a"])}</div>'
            "</details>"
        )
    return f'<div class="faq-list">{"".join(blocks)}</div>'


def cta_html(items, heading="Try it on the official site"):
    cards = []
    for i, item in enumerate(items):
        url = AFFILIATE_LINKS.get(item["tool"], "#")
        name = TOOLS[item["tool"]]["name"]
        btn = "btn-primary" if i == 0 else "btn-secondary"
        cards.append(
            '<div class="cta-item">'
            f'<p class="cta-name">{e(name)}</p>'
            f'<p class="cta-note">{e(item["note"])}</p>'
            f'<a class="btn {btn}" href="{e(url)}" target="_blank" rel="sponsored noopener nofollow">{e(item["label"])} &#8594;</a>'
            "</div>"
        )
    return (
        '<section class="cta" id="try">'
        f"<h2>{e(heading)}</h2>"
        '<p class="cta-lead">Buttons open each provider&rsquo;s official website in a new tab.</p>'
        f'<div class="cta-grid">{"".join(cards)}</div>'
        '<p class="affiliate-note"><strong>Affiliate disclosure:</strong> Some links on this page are affiliate links — if you sign up through them we may earn a commission at no extra cost to you.</p>'
        "</section>"
    )


def related_html(slugs):
    cards = []
    for slug in slugs:
        p = PAGE_BY_SLUG[slug]
        cards.append(
            f'<a class="card" href="{page_path(slug)}">'
            f'<span class="card-title">{e(p["card_title"])}</span>'
            f'<span class="card-desc">{e(p["blurb"])}</span></a>'
        )
    return f'<div class="card-grid">{"".join(cards)}</div>'


def breadcrumb_html(page):
    return (
        '<nav class="breadcrumb" aria-label="Breadcrumb">'
        '<a href="/">Home</a><span class="sep" aria-hidden="true">/</span>'
        f'<span>{e(page["card_title"])}</span></nav>'
    )


# --- pages -----------------------------------------------------------------
def render_article(p):
    slug = p["slug"]
    canonical = page_url(slug)
    url_path = page_path(slug)

    sections = []
    sections.append(
        "<article>"
        f'<p class="eyebrow">{e(p["eyebrow"])}</p>'
        f'<h1>{e(p["h1"])}</h1>'
        f'<p class="meta">Last updated: {e(LAST_UPDATED_HUMAN)}<span class="dot">&middot;</span>Pricing checked against official sites</p>'
        f'<div class="tldr"><span class="tldr-label">TL;DR</span><p>{e(p["tldr"])}</p></div>'
        f'<p class="intro">{e(p["intro"])}</p>'
    )

    # At a glance
    focus = p["table_tools"][0] if len(p["table_tools"]) > 1 else None
    sec = ['<section id="comparison">', "<h2>At a glance</h2>", compare_table(p["table_tools"], focus=focus)]
    sec.append('<p class="table-note">' + e(
        p.get("table_note") or "Prices are monthly unless stated. \u201cCheck official site\u201d marks details that were not confirmed for this page."
    ) + "</p>")
    sec.append("</section>")
    sections.append("\n".join(sec))

    # Plan table (pricing pages)
    if p.get("plan_table"):
        pt = p["plan_table"]
        sections.append(
            '<section id="plans">'
            f"<h2>{e(pt['heading'])}</h2>"
            + plan_table(pt)
            + "</section>"
        )

    # Key differences
    sections.append(
        '<section id="differences">'
        "<h2>Key differences</h2>"
        + differences_html(p["differences"])
        + "</section>"
    )

    # Pros and cons
    if p.get("pros_cons"):
        sections.append(
            '<section id="pros-cons">'
            "<h2>Pros and cons</h2>"
            + pros_cons_html(p["pros_cons"])
            + "</section>"
        )

    # FAQ
    if p.get("faq"):
        sections.append(
            '<section id="faq">'
            "<h2>Frequently asked questions</h2>"
            + faq_html(p["faq"])
            + "</section>"
        )

    # CTA
    sections.append(cta_html(p["cta"], heading="Try it on the official site"))

    # Related
    sections.append(
        '<section id="related">'
        "<h2>Related comparisons</h2>"
        + related_html(p["related"])
        + "</section>"
    )
    sections.append("</article>")

    jsonld = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": p["h1"],
        "description": p["description"],
        "datePublished": LAST_UPDATED_ISO,
        "dateModified": LAST_UPDATED_ISO,
        "inLanguage": "en",
        "mainEntityOfPage": {"@type": "WebPage", "@id": canonical},
        "author": {"@type": "Organization", "name": SITE_NAME, "url": BASE_URL + "/"},
        "publisher": {"@type": "Organization", "name": SITE_NAME, "url": BASE_URL + "/"},
    }

    body = (
        '<main><div class="container article-container">'
        + breadcrumb_html(p)
        + "\n".join(sections)
        + "</div></main>"
    )

    # validate that relative internal links point to known slugs
    return document(p["title"], p["description"], canonical, body, og_type="article", jsonld=jsonld)


def render_hub():
    canonical = page_url("")
    parts = []
    parts.append(
        '<main><div class="container">'
        '<div class="hub-hero">'
        f'<p class="eyebrow">{e(HUB["eyebrow"])}</p>'
        f'<h1>{e(HUB["h1"])}</h1>'
        f'<p class="meta">Last updated: {e(LAST_UPDATED_HUMAN)}<span class="dot">&middot;</span>{len(PAGES)} comparisons &amp; guides</p>'
        f'<p class="lead">{e(HUB["lead"])}</p>'
        f'<div class="tldr"><span class="tldr-label">TL;DR</span><p>{e(HUB["tldr"])}</p></div>'
        "</div>"
    )

    parts.append(
        '<section id="all-tools">'
        "<h2>At a glance: 8 AI video tools compared</h2>"
        + compare_table(HUB["table_tools"], focus=None)
        + '<p class="table-note">Prices are monthly unless stated. &ldquo;Check official site&rdquo; marks details that were not confirmed for this page. Last updated: '
        + e(LAST_UPDATED_HUMAN)
        + "</p></section>"
    )

    for anchor, heading, slugs in HUB["sections"]:
        cards = []
        for slug in slugs:
            p = PAGE_BY_SLUG[slug]
            cards.append(
                f'<a class="card" href="{page_path(slug)}">'
                f'<span class="card-title">{e(p["card_title"])}</span>'
                f'<span class="card-desc">{e(p["blurb"])}</span></a>'
            )
        parts.append(
            f'<section id="{e(anchor)}">'
            f"<h2>{e(heading)}</h2>"
            f'<div class="card-grid">{"".join(cards)}</div>'
            "</section>"
        )

    how = "".join(f"<p>{e(x)}</p>" for x in HUB["how_to_read"])
    parts.append('<section id="how-to-read"><h2>How to read these pages</h2>' + how + "</section>")
    parts.append("</div></main>")

    jsonld = [
        {
            "@context": "https://schema.org",
            "@type": "WebSite",
            "name": SITE_NAME,
            "url": BASE_URL + "/",
            "description": HUB["description"],
            "inLanguage": "en",
        },
        {
            "@context": "https://schema.org",
            "@type": "ItemList",
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": i + 1,
                    "url": page_url(p["slug"]),
                    "name": p["title"],
                }
                for i, p in enumerate(PAGES)
            ],
        },
    ]

    return document(
        HUB["title"], HUB["description"], canonical,
        "\n".join(parts), og_type="website", jsonld=jsonld,
    )


def render_404():
    canonical = f"{BASE_URL}/404.html"
    body = (
        '<main><div class="container article-container">'
        '<p class="eyebrow">404</p>'
        "<h1>Page not found</h1>"
        '<p class="intro">That address does not exist on this site. Head back to the <a href="/">home page</a> to see all comparisons.</p>'
        "</div></main>"
    )
    return document("Page not found — " + SITE_NAME, "Page not found.", canonical, body, og_type="website")


def build():
    if os.path.isdir(SITE_DIR):
        shutil.rmtree(SITE_DIR)
    os.makedirs(SITE_DIR, exist_ok=True)

    # stylesheet
    shutil.copyfile(os.path.join(ROOT, "static", "styles.css"), os.path.join(SITE_DIR, "styles.css"))

    # Google Search Console ownership verification file (HTML file method)
    shutil.copyfile(
        os.path.join(ROOT, "static", "google365f7649d2c8736d.html"),
        os.path.join(SITE_DIR, "google365f7649d2c8736d.html"),
    )

    # hub
    with open(os.path.join(SITE_DIR, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(render_hub())

    # articles
    for p in PAGES:
        out_dir = os.path.join(SITE_DIR, p["slug"])
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8") as fh:
            fh.write(render_article(p))

    # 404
    with open(os.path.join(SITE_DIR, "404.html"), "w", encoding="utf-8") as fh:
        fh.write(render_404())

    # favicon
    favicon = (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
        '<rect width="64" height="64" rx="14" fill="#0F172A"/>'
        '<text x="32" y="41" text-anchor="middle" font-family="Arial, Helvetica, sans-serif" '
        'font-size="26" font-weight="800" fill="#FFFFFF" letter-spacing="1">AV</text></svg>\n'
    )
    with open(os.path.join(SITE_DIR, "favicon.svg"), "w", encoding="utf-8") as fh:
        fh.write(favicon)

    # robots.txt
    robots = (
        "User-agent: *\n"
        "Allow: /\n"
        "\n"
        f"Sitemap: {BASE_URL}/sitemap.xml\n"
    )
    with open(os.path.join(SITE_DIR, "robots.txt"), "w", encoding="utf-8") as fh:
        fh.write(robots)

    # sitemap.xml
    urls = [("", "1.0"), ("fliki-pricing", "0.9")] + [(p["slug"], "0.8") for p in PAGES[1:]]
    url_blocks = []
    for slug, prio in urls:
        url_blocks.append(
            "  <url>\n"
            f"    <loc>{page_url(slug)}</loc>\n"
            f"    <lastmod>{LAST_UPDATED_ISO}</lastmod>\n"
            f"    <priority>{prio}</priority>\n"
            "  </url>"
        )
    sitemap = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(url_blocks)
        + "\n</urlset>\n"
    )
    with open(os.path.join(SITE_DIR, "sitemap.xml"), "w", encoding="utf-8") as fh:
        fh.write(sitemap)

    # _headers (Cloudflare Pages)
    headers = (
        "/styles.css\n"
        "  Cache-Control: public, max-age=86400\n"
        "\n"
        "/*\n"
        "  X-Content-Type-Options: nosniff\n"
        "  Referrer-Policy: strict-origin-when-cross-origin\n"
    )
    with open(os.path.join(SITE_DIR, "_headers"), "w", encoding="utf-8") as fh:
        fh.write(headers)

    print(f"Built {1 + len(PAGES)} HTML pages -> {SITE_DIR}")
    for p in PAGES:
        print(f"  {page_path(p['slug'])}")
    print(f"  sitemap.xml ({len(urls)} urls), robots.txt, styles.css, favicon.svg, 404.html, _headers, google365f7649d2c8736d.html")
    print("AFFILIATE_LINKS:")
    for k, v in AFFILIATE_LINKS.items():
        print(f"  {k}: {v}")


if __name__ == "__main__":
    build()
