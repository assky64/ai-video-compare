# AI Video & Voice Compare

US-market long-tail SEO affiliate site comparing AI video & voice tools
(Fliki, VEED.io, Pictory, InVideo AI, HeyGen, Synthesia, Clipchamp, Kapwing).

- Live: https://ai-video-compare.pages.dev
- Repo: https://github.com/assky64/ai-video-compare

## Structure

```
ai-video-compare/
  build.py      # static site generator (stdlib only)
  data.py       # all copy, pricing facts, tables, pros/cons, FAQ
  links.json    # AFFILIATE_LINKS — the only place to change outbound/affiliate URLs
  static/styles.css
  site/         # build output = Cloudflare Pages output directory
    index.html
    <slug>/index.html   (12 pages)
    sitemap.xml, robots.txt, styles.css, favicon.svg, 404.html, _headers
```

## Rebuild

```bash
python3 /workspace/tools/ai-video-compare/build.py
```

Writes `site/` from scratch (13 HTML pages + sitemap + robots).

## Change affiliate links (one place, whole site updates)

Edit **`links.json`** (project root) and rebuild:

```json
{
  "fliki": "https://fliki.ai/?ref=YOUR_AFFILIATE_ID",
  "veed": "https://www.veed.io/?ref=YOUR_AFFILIATE_ID",
  "pictory": "...", "invideo": "...", "heygen": "...",
  "synthesia": "...", "clipchamp": "...", "kapwing": "..."
}
```

`build.py` loads `links.json` into `AFFILIATE_LINKS` (fallback defaults are at the
top of `build.py`). Every CTA button on all 13 pages is rendered from that
dictionary with `rel="sponsored noopener nofollow"` and `target="_blank"`.
Current values are the official home pages (`https://fliki.ai/`, `https://www.veed.io/`, …).

After editing, run `python3 build.py`, then commit and push — Cloudflare Pages
auto-deploys from `main` (output directory `site`).

## Pages

| # | Path | Focus |
|---|------|-------|
| 0 | `/` | Hub: 8-tool comparison table + links to all pages |
| 1 | `/fliki-pricing/` | Fliki Free / Standard / Premium plans |
| 2 | `/fliki-alternative/` | 7 Fliki alternatives |
| 3 | `/fliki-free-alternative/` | Free options incl. Clipchamp |
| 4 | `/fliki-vs-pictory/` | Fliki vs Pictory |
| 5 | `/fliki-vs-invideo-ai/` | Fliki vs InVideo AI |
| 6 | `/fliki-vs-heygen/` | Fliki vs HeyGen |
| 7 | `/fliki-vs-synthesia/` | Fliki vs Synthesia |
| 8 | `/fliki-vs-veed/` | Fliki vs VEED |
| 9 | `/fliki-review/` | Fliki review |
| 10 | `/veed-pricing/` | VEED Free / Creator / Pro plans |
| 11 | `/veed-alternative/` | 7 VEED alternatives |
| 12 | `/veed-free-alternative/` | Free options incl. Clipchamp |

Every page carries: TL;DR box, `Last updated: December 19, 2026`, at-a-glance
table (Monthly Price · Free Plan · Watermark on Free · Commercial Rights · Best For),
3–4 key differences, pros & cons, FAQ (pricing/review pages), CTA buttons,
related internal links, and the affiliate disclosure line. Unique `<title>`,
`<meta name="description">`, `<link rel="canonical">` on each page.

## Data rules

Only the verified December 2026 facts are used. Anything unconfirmed is shown
as **"Check official site"** — never invent prices or specs. To update a price
or plan detail, edit `TOOLS` / `PAGES` in `data.py` and rebuild.

## Deploy

Cloudflare Pages project `ai-video-compare` connected to GitHub
`assky64/ai-video-compare` (`main` branch, build command empty, output directory
`site`) — pushing to `main` triggers a deploy.
