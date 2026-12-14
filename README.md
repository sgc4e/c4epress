# C4E Press

The website for [c4epress.com](https://c4epress.com/). Plain HTML and CSS, no framework. Every push to `master` builds the site and puts it live in about a minute.

## Edit the site

**On github.com (no setup):**
1. Open the file you want under `pages/` (or `style.css`).
2. Click the pencil icon, make the change, click **Commit changes** to `master`.
3. Watch the **Actions** tab. When the run is green, the change is live.

**On your computer:**
```
git clone https://github.com/sgc4e/c4epress.git
cd c4epress
python3 build.py                        # builds into _site/
python3 -m http.server -d _site 8000    # preview at http://localhost:8000
git add -A && git commit -m "What you changed" && git push
```
Python 3 is the only thing you need.

## Where things are

| You want to change | Edit |
|---|---|
| The words on a page | `pages/<page>.html` |
| Colours, fonts, spacing | `style.css` |
| The menu, footer or `<head>` on every page | `build.py` (`NAV`, `FOOT`, the template) |
| Images | `img/` |

| Page | File |
|---|---|
| Home | `pages/home.html` |
| What we publish | `pages/what-we-publish.html` |
| Biographies and memoirs | `pages/biographies.html` |
| Founder and business books | `pages/founder-books.html` |
| Corporate histories | `pages/corporate.html` |
| How it works | `pages/how-it-works.html` |
| About | `pages/about.html` |
| The Dhandha Manual | `pages/book-dhandha.html` |
| Contact form / thanks | `pages/contact.html`, `pages/thanks.html` |
| Privacy / terms | `pages/privacy.html`, `pages/terms.html` |

## How a page file works

The top lines, up to the first blank line, are settings. Everything after the blank line is the page's HTML.

```
path: /about/
title: About | C4E Press
description: One or two sentences for Google and link previews.

<section class="hero prose">
  ...
</section>
```

Optional settings: `image:` (share image, default `/img/og.jpg`), `class:` (body class), `noindex: 1` (keep out of Google), `schema:` (structured data JSON, one per line).

**To add a page:** copy an existing file in `pages/`, change `path`, `title`, `description` and the content. It goes into the sitemap on its own. Add it to `NAV` in `build.py` if it belongs in the menu.

**To add a book:** copy `pages/book-dhandha.html`, change the path to `/books/<slug>/`, put the cover in `img/`.

## Rules the build checks

- No em dashes in the copy. The build fails and nothing goes live until they are gone.
- If the Actions run goes red, the live site stays as it was. Open the run to see why.

## Do not delete

`CNAME` (the domain), `BingSiteAuth.xml` (Bing Webmaster), `1178cf…txt` (IndexNow key). Google Search Console is verified by a DNS record at GoDaddy.

## Hosting

GitHub Pages, deployed by `.github/workflows/deploy.yml`. Domain and DNS at GoDaddy. Mail to hello@c4epress.com forwards through ImprovMX. The contact form posts through FormSubmit.
