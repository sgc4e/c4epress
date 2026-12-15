#!/usr/bin/env python3
"""Wrap each pages/*.html body in the shared head, nav and footer.

A page file starts with header lines until a blank line:
  path: /about/
  title: About | C4E Press
  description: ...
  image: /img/x.jpg        (optional)
  class: dir-b             (optional body class)
  noindex: 1               (optional)
  schema: {...json...}     (optional, repeatable)
Output goes to _site/ (pages, sitemap and the static files below).
Run: python3 build.py   Preview: python3 -m http.server -d _site 8000
GitHub Actions runs this on every push to master and publishes _site.
"""
import hashlib, html, pathlib, shutil

ROOT = pathlib.Path(__file__).parent
OUT = ROOT / "_site"
# Copied as they are. Add a file or folder here to publish it.
STATIC = ["img", "fonts", "style.css", "CNAME", "robots.txt", "BingSiteAuth.xml", "1178cf888815c26910a3aeb4092f2708.txt"]
SITE = "https://c4epress.com"
# Stylesheet version from its contents, so browsers fetch a new one on every change.
CSSV = hashlib.md5((pathlib.Path(__file__).parent / "style.css").read_bytes()).hexdigest()[:8]
NAV = [("/books/the-dhandha-manual/", "Books"), ("/what-we-publish/", "Publish with us"),
       ("/how-it-works/", "How it works"), ("/about/", "About"), ("/contact/", "Contact")]

def nav(path):
    links = "".join(f'<a href="{h}"{" aria-current=\"page\"" if path.startswith(h) else ""}>{t}</a>' for h, t in NAV)
    return (f'<header class="site"><a class="lockup" href="/"><img src="/img/c4e-logo.jpg" alt="C4E" width="30" height="30"><span>PRESS</span></a>'
            f'<nav aria-label="Main">{links}</nav></header>')

FOOT = ('<footer class="site"><div class="mission"><p>A life gets told at dinner tables, in speeches and in interviews. '
        'Then the person retires, or dies, and the story goes with them. C4E Press publishes the ones that deserve a book.</p></div>'
        '<div class="cols">'
        '<div><h2>Books</h2><p><a href="/books/the-dhandha-manual/">No. 001 The Dhandha Manual</a></p></div>'
        '<div><h2>Publish with us</h2><p><a href="/what-we-publish/biographies-and-memoirs/">Biographies and memoirs</a></p>'
        '<p><a href="/what-we-publish/founder-and-business-books/">Founder and business books</a></p>'
        '<p><a href="/what-we-publish/corporate-histories/">Corporate histories</a></p><p><a href="/how-it-works/">How it works</a></p></div>'
        '<div><h2>Also from C4E</h2><p><a href="https://sgwashere.com/">sgwashere.com</a></p><p><a href="https://c4etalent.com/writers">C4E Talent writers</a></p><p><a href="https://c4e.in/">c4e.in</a></p></div>'
        '<div><h2>C4E Press</h2><p><a href="mailto:hello@c4epress.com">hello@c4epress.com</a></p><p><a href="/about/">About</a></p>'
        '<p><a href="/terms.html">Terms</a> · <a href="/privacy.html">Privacy</a></p><p>An imprint of <a href="https://c4e.in/">C4E</a></p></div>'
        '</div></footer>')

def build(src, override=None):
    head, body = src.read_text().split("\n\n", 1)
    meta, schemas = {}, []
    for line in head.splitlines():
        k, v = line.split(": ", 1)
        (schemas.append(v) if k == "schema" else meta.__setitem__(k, v))
    meta.update(override or {})
    path = meta["path"]
    img = SITE + meta.get("image", "/img/og.jpg")
    e = html.escape
    out = f"""<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(meta['title'])}</title>
<meta name="description" content="{e(meta['description'])}">
<link rel="canonical" href="{SITE}{path}">
{'<meta name="robots" content="noindex">' if meta.get('noindex') else ''}
<meta property="og:title" content="{e(meta['title'])}">
<meta property="og:description" content="{e(meta['description'])}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:type" content="website">
<meta property="og:image" content="{img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/img/c4e-logo.jpg">
<link rel="preload" href="/fonts/instrument-serif.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/instrument-sans.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css?v={CSSV}">
{''.join(f'<script type="application/ld+json">{s}</script>' for s in schemas)}
</head>
<body class="{meta.get('class', '')}">
<a class="skip" href="#main">Skip to content</a>
{nav(path)}
<main id="main">
{body.strip()}
</main>
{FOOT}
</body>
</html>
"""
    dest = OUT / (path.strip("/") + ("" if path.endswith(".html") else "/index.html")).lstrip("/")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(out)
    return path, meta.get("noindex")

if __name__ == "__main__":
    shutil.rmtree(OUT, ignore_errors=True)
    OUT.mkdir()
    for name in STATIC:
        src = ROOT / name
        (shutil.copytree if src.is_dir() else shutil.copy2)(src, OUT / name)
    built = [build(p) for p in sorted((ROOT / "pages").glob("*.html"))]
    urls = [p for p, n in built if not n]
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"<url><loc>{SITE}{u}</loc></url>\n" for u in sorted(urls)) + "</urlset>\n")
    assert all("—" not in (ROOT / "pages" / p.name).read_text() for p in (ROOT / "pages").glob("*.html")), "em dash in copy"
    print("built", len(built), "pages")
