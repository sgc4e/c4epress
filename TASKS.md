# c4epress tasks

## Done
- [x] Build one-page site for C4E Press (books we publish), with terms and privacy (2026-12-12)
- [x] Repo sgc4e/c4epress, made public so GitHub Pages works on the free plan (2026-12-12)
- [x] GitHub Pages on, custom domain c4epress.com set (2026-12-12)

## Open
- [x] GoDaddy DNS pointed at GitHub Pages (2026-12-13)
- [x] HTTPS enforced (2026-12-13)
- [x] hello@c4epress.com forwards to sg@c4e.in via ImprovMX free plan, DNS checks green (2026-12-13)
- [ ] Run app-verify live https://c4epress.com after DNS
- [ ] Gap: GitHub Pages cannot set HSTS or security headers (checklist line 75); move to Cloudflare if it matters
- [x] C4E Press color logo, The Dhandha Manual as forthcoming title, author bio (2026-12-13)
- [x] IndexNow key added, 3 URLs pinged to Bing (202) (2026-12-13)
- [x] Google Search Console: domain property verified (TXT at GoDaddy, account septemberthe22nd@gmail.com), sitemap submitted (3 pages), homepage indexing requested (2026-12-13)
- [x] Bing Webmaster Tools: site verified via BingSiteAuth.xml, sitemap submitted (2026-12-13)

## Phase 1 redesign (from the website brief, 13 Dec 2026)
- [x] Multi-page site: homepage in 7 sections, 3 service pages, How it works, About, Dhandha Manual book page, Contact form, thanks page (2026-12-13)
- [x] Two homepage directions: A at / (Iowan + Avenir), B at /direction-b/ (Baskerville + Gill Sans, noindex) (2026-12-13)
- [x] Privacy updated for FormSubmit and ImprovMX; sitemap now 11 URLs (2026-12-13)
- [x] SG picked direction B; now sitewide, /direction-b/ removed (2026-12-13)
- [x] Footer and About link sgwashere.com and c4e.in (2026-12-13)
- [x] Link C4E Talent writers page (c4etalent.com/writers, built 13 Dec) from footer and About (2026-12-13)
- [ ] Activate FormSubmit: first form send triggers a confirm email to hello@ (SG clicks it)
- [ ] Analytics (Cloudflare Web Analytics or Plausible, cookieless) — needs an account
- [ ] Real photography: printed book, notebooks, author portraits
- [ ] Hareesh's OK for excerpts on the book page
- [ ] Phase 2: catalogue and CMS once there are 3+ books
- [ ] Self-host direction B fonts (Libre Baskerville + a Gill Sans substitute) so Windows/Android match Mac; SG said not now (2026-12-13)
- [x] Design polish pass (17-tip list): warm grey, nowrap buttons, selection colour, focus on dark, no sideways scroll, bigger small text, hanging quotes, balanced headings, 1200x630 share image (2026-12-13)
- [~] Homepage headline left-aligned (tip 1): reverted, SG wants the direction B centred hero (2026-12-13)
- [x] Tip 13 finished: labels 15px semibold, PRESS lockup 14.5px (2026-12-13)
- [x] Editing pipeline: GitHub Actions builds pages/ into _site and deploys on every push to master; generated pages no longer committed; README is the editing guide (2026-12-14)
- [x] Mailed vv@c4e.in asking for her GitHub username (2026-12-14)
- [ ] Add vv@c4e.in's GitHub account to sgc4e/c4epress with write access, once she replies

## Publisher-first positioning (friend feedback, 15 Dec 2026)
- [x] Reframe site as a publishing house; ghostwriting becomes an optional "if you want a writer" service; contact form asks if the book is written; CTA now "Publish with us" (2026-12-15)
- [x] Pushed to master, live (2026-12-15)

## Stripe Press-inspired redesign (15 Dec 2026)
- [x] Studied stripe.press home and book pages in full; wrote the design principles at the top of style.css (2026-12-15)
- [x] Self-hosted fonts: Instrument Serif, Instrument Sans, IBM Plex Mono (OFL, 76 KB) in fonts/ (2026-12-15)
- [x] New look sitewide: book pages in the Dhandha colour world (ink + marigold), press pages on paper, mono catalogue labels, ruled rows instead of cards (2026-12-15)
- [x] Homepage opens on The Dhandha Manual as a 3D book; shelf of spines (No. 001 + one in preparation); publish-with-us block (2026-12-15)
- [x] Book page rebuilt as a catalogue page: sticky 3D book, description, details, editorial note, author, quotes (2026-12-15)
- [x] New nav (Books, Publish with us, How it works, About, Contact) and footer with the mission line (2026-12-15)
- [x] SG approved; pushed live (2026-12-15)
- [~] Swap the drawn 3D spine for a photo — dropped, the 3D book was removed in the light redesign

## Light redesign from scratch (15 Dec 2026, SG: "make it light, fonts look AI-made")
- [x] Literata replaces Instrument Serif, Instrument Sans and Plex Mono (old font files deleted) (2026-12-15)
- [x] Light paper sitewide, one accent (C4E red), homepage and book page laid out as an open book spread, catalogue ledger, two paths to publish, colophon footer; 3D book and dark theme removed (2026-12-15)
- [x] SG approved; pushed live (2026-12-15)
