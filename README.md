# DUPAVEN static site MVP

Prestige-to-drugstore dupe database. Plain HTML/CSS/JS, no build step, Cloudflare Pages ready. **Not deployed yet.**

## Structure
- `index.html` — homepage, pillars, scoring summary, latest-guide placeholders
- `methodology.html` — Dupe Score rubric, evidence tiers, price/correction policy
- `shade/index.html` — shade hub + shade matcher MVP (`assets/app.js`)
- `fragrance/index.html`, `skincare/index.html` — pillar hubs with planned guides
- `about.html`, `privacy.html` (draft), `affiliate-disclosure.html`, `404.html`
- `assets/styles.css`, `assets/app.js`, `robots.txt`, `sitemap.xml`

## Critical placeholder warning
Shade matcher dataset in `assets/app.js` is **clearly labelled starter/sample data** to prove UI and scoring structure. It is not factual shade-match data. Replace every entry from primary brand shade lists before publishing the tool as a real matcher. No prices are fabricated; price fields are null until verified with retailer + date.

## Deploy: GitHub → Cloudflare Pages
1. Create GitHub repository (suggested `dupaven-site`), push this folder contents to `main`.
2. Cloudflare dashboard → Workers & Pages → Create → Pages → Connect to Git → select repo.
3. Build settings: framework preset **None**, build command **empty**, output directory **`/`** (root).
4. Deploy, check `*.pages.dev` preview: all pages, mobile layout, shade matcher demo warning visible.
5. Add custom domain `dupaven.com` (and `www` redirect to apex) in Pages → Custom domains; update Spaceship nameservers/DNS as Cloudflare instructs. Wait for SSL active.
6. Verify canonical URLs, `robots.txt`, `sitemap.xml`, 404 page.
7. Add analytics + Google Search Console + Bing Webmaster; submit sitemap.
8. Only then replace placeholder content with verified guides and apply for affiliate/AdSense when eligible (AdSense at ~15 strong pages per plan).

## Content workflow (per guide)
1. Pick page from first-30 plan; confirm exact variant/product.
2. Record primary data manually: brand page first, authorised retailer second. Source URL + date per row.
3. Shade: full shade list code/name, depth, undertone, finish, coverage, size, dated price, price/ml, equivalents, no-close-match flag.
4. Fragrance: variant, concentration, published notes, size, dated price, price/ml, evidence tier, reported-not-tested labels.
5. Skincare: full INCI in label order, disclosed %, format/finish, size, dated price, price/ml, give-ups. No medical/efficacy claims.
6. Score with methodology rubric; state what differs; affiliate disclosure above first affiliate link.
7. QA: nominative trademark only, not-affiliated note, no copied swatches/packshots/datasets, internal links hub↔guide↔methodology, title/meta/canonical/OG, breadcrumb.
8. Publish, add to sitemap + hub, distribute Pinterest/short video, log price-check date for re-check.

## Data verification checklist before launch
- [ ] Replace all sample shade entries with primary-source verified data
- [ ] Verified contact + privacy email; finalise privacy policy for actual tools/cookies
- [ ] Affiliate programme disclosures verbatim (incl. Amazon if used); Pakistan eligibility confirmed
- [ ] Handle variant chosen (exact @dupaven taken on some platforms per prior check)
- [ ] Trademark final screen; no brand names in domain/logo
- [ ] Analytics/consent, Search Console, sitemap submitted
- [ ] Auto-renew decision recorded (month-6 gate)

## Local preview
`python3 -m http.server 8000` in this folder, open `http://localhost:8000`.
