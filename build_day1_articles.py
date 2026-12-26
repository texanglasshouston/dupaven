#!/usr/bin/env python3
"""Build Day-1 articles from existing template page chrome. Research: hidden_files/day1-2026-12-25-article-research.md
Unverified prices are flagged on-page, never stated as fact."""
import re, json, urllib.parse, pathlib
ROOT=pathlib.Path(__file__).parent
tpl=(ROOT/'fragrance/best-marshmallow-perfume-dupes.html').read_text()
head=tpl[:tpl.find('<body')]
# strip template-specific title/meta/schema, keep gtag+assets
head=re.sub(r'<title>.*?</title>','{TITLE}',head,flags=re.S)
head=re.sub(r'<meta name="description"[^>]*>','',head)
head=re.sub(r'<link rel="canonical"[^>]*>','',head)
head=re.sub(r'<meta property="og:[^>]*>','',head)
head=re.sub(r'<meta name="twitter:[^>]*>','',head)
head=re.sub(r'<script type="application/ld\+json">.*?</script>','',head,flags=re.S)
body=tpl[tpl.find('<body'):]
header=body[:body.find('<main')]
footer=body[body.find('<footer'):]

def page(slug,section,section_name,title,desc,h1,eyebrow,verdict_title,verdict_html,lede,sections,faqs,related):
    url=f'https://dupaven.com/{section}/{slug}'
    faq_schema={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]}
    crumb={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":"https://dupaven.com/"},{"@type":"ListItem","position":2,"name":section_name,"item":f"https://dupaven.com/{section}/"},{"@type":"ListItem","position":3,"name":h1,"item":url}]}
    art={"@context":"https://schema.org","@type":"Article","headline":h1,"description":desc,"datePublished":"2026-12-25","dateModified":"2026-12-25","author":{"@type":"Organization","name":"DUPAVEN Research Team"},"publisher":{"@type":"Organization","name":"DUPAVEN"}}
    h=head.replace('{TITLE}',f'<title>{title} | DUPAVEN</title>')
    h+=f'<meta name="description" content="{desc}"><link rel="canonical" href="{url}">'
    h+=f'<meta property="og:title" content="{title} | DUPAVEN"><meta property="og:description" content="{desc}"><meta property="og:type" content="article"><meta property="og:url" content="{url}"><meta property="og:image" content="https://dupaven.com/assets/og-default.png"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="https://dupaven.com/assets/og-default.png">'
    for s in (faq_schema,crumb,art):
        h+=f'<script type="application/ld+json">{json.dumps(s)}</script>'
    h+='</head>'
    pin='https://www.pinterest.com/pin/create/button/?url='+urllib.parse.quote(url,safe='')+'&media='+urllib.parse.quote('https://dupaven.com/assets/og-default.png',safe='')+'&description='+urllib.parse.quote(title+' — '+desc)
    main=f'''<main id="main"><div class="wrap"><nav class="breadcrumb" aria-label="Breadcrumb"><a href="../">Home</a> <a href="./">{section_name}</a></nav>
<p class="eyebrow">{eyebrow}</p><h1>{h1}</h1><p class="share-row"><a class="pin-save" href="{pin}" target="_blank" rel="noopener" aria-label="Save this guide to Pinterest">📌 Save to Pinterest</a><a class="pin-follow" href="https://www.pinterest.com/dupavencom/" rel="me noopener" target="_blank">Follow @dupavencom</a></p><p class="meta-line">By the DUPAVEN Research Team · Prices checked 25 Dec 2026 · <a href="../methodology">Methodology</a> · Formula-compared, not wear-tested</p>
<section class="verdict" aria-label="Top pick verdict"><p class="eyebrow">Verdict first</p><h2>{verdict_title}</h2>{verdict_html}
<p class="disc">As an Amazon Associate, DUPAVEN earns from qualifying purchases. Retailer links may earn DUPAVEN a commission at no cost to you; scores are never sold. Verified list prices show a check date; rows flagged unverified had conflicting or secondary-only US prices on 25 Dec 2026 and must be re-checked at the retailer. Amazon prices change and are not shown beside Amazon links. <a href="../affiliate-disclosure">Disclosure</a></p></section>
<p class="lede">{lede}</p>
{sections}
<section><h2>Frequently asked questions</h2>{''.join(f'<h3>{q}</h3><p>{a}</p>' for q,a in faqs)}</section>
<aside><div><h2>How to read this guide</h2><p class="small">Independent comparison for US, UK, Canada and Australia shoppers. Formula- and descriptor-compared, not wear-tested. No identical claims are made. <a href="../methodology">Methodology</a> · <a href="../contact">Report a correction</a></p></div></aside>
<section class="related"><h2>Related guides</h2><div class="grid">{''.join(f'<div class="card"><h3><a href="{u}">{t}</a></h3></div>' for u,t in related)}</div></section>
</div></main>'''
    out=h+header+main+footer
    (ROOT/section/f'{slug}.html').write_text(out)
    print(slug,len(out))

def amz(q,label):
    return f'<a class="btn secondary" href="https://www.amazon.com/s?k={urllib.parse.quote_plus(q)}&amp;tag=dupaven-20" rel="sponsored nofollow noopener" target="_blank">{label} (paid link)</a>'

# ---- Article 1: Kayali Yum Pistachio Gelato 33 ----
rows1=[
 ("Paris Corner Khair Pistachio EDP","100 ml","Price unverified 25 Dec 2026 — secondary US listings ranged about $19–$40; check current price","Italian bergamot, pistachio gelato, hazelnut, sweet rum, cardamom → geranium, peony, muguet, jasmine, raspberry, white peach, pear → whipped cream, marshmallow, cotton candy, Turkish delight, cocoa, cedar, sandalwood, tonka","Closest published pyramid to the original; 94% of 570 community voters rated it alike (Scendira, Nov 2026). Give-ups: seller-dependent US pricing and authenticity, no brand retail support, some reports of a softer opening.","Paris Corner Khair Pistachio 100ml","Check Khair Pistachio on Amazon"),
 ("Lattafa Pride Affection EDP","100 ml","Price unverified — secondary US reports conflicted widely (about $18–$43); check current price","Pistachio, hazelnut, blackcurrant buds → lily-of-the-valley, jasmine, raspberry, lactonic notes → vanilla, tonka","Fruitier and more floral-lactonic; no rum, cardamom or cotton-candy layer. 92% of 330 voters rated it alike (Scendira). A minority of retailer pages publish a different pyramid — flagged, majority used here.","Lattafa Pride Affection 100ml","Check Lattafa Affection on Amazon"),
 ("Lattafa Eclaire Pistache EDP","100 ml","Price unverified — marketplace/discounter reports around $23–$30; check current price","Pistachio cream, toasted pistachio → whipped cream, cacao, coconut → vanilla, milk, musk","Richer dessert direction: coconut, cacao and milk replace the original's florals, fruit and cotton candy. Best if you want creamier, not closest.","Lattafa Eclaire Pistache 100ml","Check Eclaire Pistache on Amazon"),
 ("Sand + Fog Pistachio Dream Perfume Oil Rollerball","10 ml rollerball","$26.00 brand-direct, verified 25 Dec 2026","Pistachio, nut, almond → marshmallow, sugar, rhum → vanilla, brown sugar, cream","The brand itself positions it against Kayali Yum Pistachio Gelato 33. Format give-up: alcohol-free oil, 10 ml, closer to skin, high cost per ml versus 100 ml sprays; almond and brown-sugar lean, no florals.","Sand Fog Pistachio Dream perfume oil","Check Pistachio Dream on Amazon"),
 ("French Avenue Luscious EDP","100 ml","Price unverified — no primary US price found 25 Dec 2026; check current price","Bergamot, pistachio, cardamom → nut note (peanut vs hazelnut: sources conflict) and saffron → vanilla, honey, tonka, musk","Warmest, spiciest option: saffron and honey replace cotton-candy fluff. 80% of 127 voters rated it alike (Scendira) — treat as a warmer alternative, not the closest match.","French Avenue Luscious perfume","Check French Avenue Luscious on Amazon"),
]
sec1='<section><h2>The original, checked</h2><p>Kayali Yum Pistachio Gelato | 33 Eau de Parfum Intense, 50 ml, listed at $105.00 at Sephora US (checked 25 Dec 2026; 100 ml listed $150.00). Published key notes: pistachio gelato, cotton candy and whipped cream, with pistachio, hazelnut, rum and marshmallow in the brand description. That is $2.10 per ml at list — the number every alternative below has to beat on value, not just on sticker price. Travel-size pricing conflicted between sources and is not stated here.</p></section>'
sec1+='<section><h2>Five alternatives compared by published notes</h2>'
for name,size,price,notes,diff,q,label in rows1:
    sec1+=f'<article><h3>{name}</h3><p class="price">{size} · {price}</p><p><strong>Published notes:</strong> {notes}.</p><p><strong>What differs:</strong> {diff}</p><p>{amz(q,label)}</p></article>'
sec1+='</section><section><h2>Which one should you buy?</h2><p>Closest structure: Khair Pistachio, if you accept marketplace pricing. Fruitier and softer: Lattafa Pride Affection. Creamiest dessert: Eclaire Pistache. Only primary-verified US price here: Sand + Fog Pistachio Dream at $26, with the oil-format trade-off. Warm evening twist: French Avenue Luscious. None is claimed identical; DUPAVEN has not wear-tested these, and Arabian-brand US prices move by seller — check the seller, sealed box and returns before ordering.</p><p>More pistachio and gourmand context: <a href="best-marshmallow-perfume-dupes">marshmallow perfume dupes</a>, <a href="kayali-vanilla-28-dupes">Kayali Vanilla 28 dupes</a> and <a href="best-body-mist-dupes">body mist dupes by scent family</a>.</p></section>'
page('kayali-yum-pistachio-gelato-dupes','fragrance','Fragrance',
 'Kayali Yum Pistachio Gelato Dupes by Notes & Price/ml',
 'Pistachio gelato alternatives compared by published notes: Khair Pistachio, Lattafa Affection and Eclaire Pistache, Sand + Fog and French Avenue, with dated and flagged prices. Note-compared, not wear-tested.',
 'Kayali Yum Pistachio Gelato | 33 dupes','Fragrance guide',
 'Top pick: Paris Corner Khair Pistachio — closest notes, price to verify',
 f'<div class="visual-row"><span class="note-pill">Original $105 / 50 ml at Sephora US, checked 25 Dec 2026</span></div><div class="verdict-grid"><div><p>Khair Pistachio mirrors the original pyramid most closely and leads community alike-votes, but its US price could not be primary-verified on 25 Dec 2026, so no hard price is claimed. The only verified-price alternative is Sand + Fog Pistachio Dream oil at $26.</p></div><div>{amz("Paris Corner Khair Pistachio 100ml","Check Khair Pistachio on Amazon")}{amz("Sand Fog Pistachio Dream perfume oil","Check Pistachio Dream on Amazon")}</div></div>',
 'Pistachio gelato is a specific brief: nutty gelato sweetness over florals and fruit, finished with whipped cream and cotton candy. These five alternatives each keep a different part of that brief — and give up a different part. Prices verified on 25 Dec 2026 are dated; conflicting US prices are flagged unverified rather than guessed.',
 sec1,
 [('Which Yum Pistachio Gelato dupe is closest?','On published notes and attributed community votes, Paris Corner Khair Pistachio is closest; its US price was unverified on 25 Dec 2026, so check the current seller price.'),
  ('Do these smell identical to Kayali 33?','No identical claim is made. Comparisons use published note pyramids and attributed voter data; DUPAVEN has not wear-tested them.'),
  ('Why are some prices flagged unverified?','US prices for several Arabian-brand fragrances conflicted across sellers on 25 Dec 2026 with no primary brand price, so publishing one number would be guessing.'),
  ('Is the Sand + Fog oil good value?','At $26 for 10 ml verified brand-direct it is the priciest per ml here; you are paying for the oil format and a verified retail channel, not volume.')],
 [('kayali-vanilla-28-dupes','Kayali Vanilla 28 dupes'),('best-marshmallow-perfume-dupes','Best marshmallow perfume dupes'),('best-vanilla-perfume-dupes','Best vanilla perfume dupes'),('../methodology','How our Dupe Score works')])

# ---- Article 2: Pillow Talk ----
rows2=[
 ("Milani Color Fetish Matte Lipstick — 430 Secret","0.14 oz / 4 g (secondary)","Price unverified primary — secondary reports about $8–$12; check current price","Soft/velvety matte bullet; brand does not publish a shade descriptor for Secret; reported warm pink-nude family","Closest matte-formula story, but flatter than Charlotte Tilbury's light-catching soft matte, and unpublished shade words mean swatch variance risk.","Milani Color Fetish Matte Secret lipstick","Check Milani Secret on Amazon"),
 ("e.l.f. O Face Satin Lipstick — Dirty Talk","Net weight unverified (sources conflict 3.7–3.8 g)","$10.00 at e.l.f. US, verified 25 Dec 2026","Brand descriptor: beige pink. Satin bullet","Closest brand shade wording to Pillow Talk's nude-pink, with a finish give-up: satin sheen instead of soft matte. Kinder on dry lips, wrong if you want matte.","elf O Face Satin Lipstick Dirty Talk","Check e.l.f. Dirty Talk on Amazon"),
 ("Revlon Super Lustrous The Luscious Mattes — 003 Pick Me Up","4.25 g / 0.15 oz (secondary)","$9.99 at Revlon US per brand listing snippet, partially verified 25 Dec 2026","Velvety matte bullet; descriptors conflict (nude/mauve vs taupe brown); mauve-leaning","Cooler and mauvier than Pillow Talk Original, flatter matte. Potentially the cheapest per gram here if the $9.99 / 4.25 g figures hold — re-check on the brand page.","Revlon Luscious Mattes Pick Me Up lipstick","Check Revlon Pick Me Up on Amazon"),
 ("MAC M·A·Cximal Silky Matte Lipstick — Mehr","0.12 oz, verified","$25.00 at MAC US, verified 25 Dec 2026","Brand descriptors: medium blue pink / midtone mauve pink. Silky matte, full coverage bullet","A counter alternative, not a budget dupe: cooler, deeper mauve that reads pinker on warm skin, with fuller coverage. Only $12 under the original list price.","MAC Maximal Silky Matte Mehr lipstick","Check MAC Mehr on Amazon"),
 ("Maybelline SuperStay Ink Crayon — 15 Lead the Way","0.04 oz / 1.2 g, retailer-verified","$9.98 at Walmart, checked 25 Dec 2026","Pink beige matte crayon with built-in sharpener; longwear claim up to 8 hours","Format and value give-ups: crayon application and only 1.2 g, so the highest cost per gram here despite the low sticker. The longwear, transfer-resistant direction.","Maybelline SuperStay Ink Crayon Lead the Way","Check Maybelline Lead the Way on Amazon"),
]
sec2='<section><h2>The original, checked</h2><p>Charlotte Tilbury Matte Revolution Lipstick in Pillow Talk Original listed at $37.00 on the brand US site, checked 25 Dec 2026 (one secondary source claimed $35 — re-check before buying; size is secondary-corroborated at 3.5 g / 0.12 oz). The shade is a warm-leaning nude-pink in a soft, light-catching matte — and that finish is the part no alternative below copies exactly. Pillow Talk Medium and Intense are deeper, warmer shades; this guide is about Original only.</p></section>'
sec2+='<section><h2>Five alternatives compared by shade descriptor and finish</h2>'
for name,size,price,desc_,diff,q,label in rows2:
    sec2+=f'<article><h3>{name}</h3><p class="price">{size} · {price}</p><p><strong>Shade and finish:</strong> {desc_}.</p><p><strong>What differs:</strong> {diff}</p><p>{amz(q,label)}</p></article>'
sec2+='</section><section><h2>Choose by undertone first</h2><p>Warm skin: start with Milani Secret for matte or e.l.f. Dirty Talk for the closest beige-pink wording at a verified $10. Cool skin: Revlon Pick Me Up or MAC Mehr may suit you better than Pillow Talk Original itself, because both lean mauve. Want longevity over comfort: Maybelline Lead the Way, accepting crayon format and poor per-gram value. Descriptor-compared, not swatch-tested — sample where you can.</p><p>Related: <a href="best-cream-blush-dupes">cream blush dupes by format</a>, <a href="rhode-pocket-blush-dupes">Rhode Pocket Blush dupe</a> and the <a href="foundation-shade-match-chart">foundation shade match chart</a>.</p></section>'
page('charlotte-tilbury-pillow-talk-dupes','shade','Shade Match',
 'Charlotte Tilbury Pillow Talk Dupes by Shade & Finish',
 'Pillow Talk Original alternatives compared by shade descriptor, undertone and finish: Milani Secret, e.l.f. Dirty Talk, Revlon Pick Me Up, MAC Mehr and Maybelline Lead the Way, with dated and flagged prices. Not swatch-tested.',
 'Charlotte Tilbury Pillow Talk dupes','Lipstick shade guide',
 'Top pick: e.l.f. Dirty Talk — closest shade words, verified $10, satin trade-off',
 f'<div class="visual-row"><span class="note-pill">Original $37 at Charlotte Tilbury US, checked 25 Dec 2026</span></div><div class="verdict-grid"><div><p>No alternative copies the luminous soft-matte finish exactly. e.l.f. Dirty Talk has the closest brand descriptor (beige pink) at a verified $10, but it is satin. For matte, Milani Secret is the closest formula story with an unverified primary price.</p></div><div>{amz("elf O Face Satin Lipstick Dirty Talk","Check e.l.f. Dirty Talk on Amazon")}{amz("Milani Color Fetish Matte Secret lipstick","Check Milani Secret on Amazon")}</div></div>',
 'Pillow Talk Original is a warm nude-pink in a soft matte that still catches light. Every cheaper alternative trades something away — finish, undertone, format or grams — so this guide compares shade descriptors and finishes first and prices second, with unverified figures flagged.',
 sec2,
 [('Which Pillow Talk dupe is closest?','Milani Secret is closest on matte formula; e.l.f. Dirty Talk is closest on published shade descriptor (beige pink) at a verified $10, but satin rather than matte.'),
  ('Is Pillow Talk warm or cool?','Pillow Talk Original is warm-leaning nude-pink. Revlon Pick Me Up and MAC Mehr lean cooler and mauvier, which can suit cool skin better.'),
  ('Why is Milani Secret price flagged?','No primary US brand price could be verified on 25 Dec 2026 and secondary reports ranged about $8–$12, so no single price is claimed.'),
  ('Are these swatch-tested?','No. Comparisons use brand shade descriptors, finish and format; treat them as a shortlist and sample where possible.')],
 [('best-cream-blush-dupes','Best cream blush dupes'),('rhode-pocket-blush-dupes','Rhode Pocket Blush dupe'),('foundation-shade-match-chart','Foundation shade match chart'),('../methodology','How our Dupe Score works')])

# sitemap + hubs + search
sm=(ROOT/'sitemap.xml').read_text()
for u in ['fragrance/kayali-yum-pistachio-gelato-dupes','shade/charlotte-tilbury-pillow-talk-dupes']:
    if u not in sm:
        sm=sm.replace('</urlset>',f'<url><loc>https://dupaven.com/{u}</loc><lastmod>2026-12-25</lastmod></url></urlset>')
(ROOT/'sitemap.xml').write_text(sm)
print('sitemap urls',sm.count('<loc>'))
