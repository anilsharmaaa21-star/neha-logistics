# Neha Logistics Website – Project Memory

Single source of truth for this project: business facts, SEO plan, page plan, design system, how to build, and status. **Read this first in every new session and update the status table when work is done.**

_Last updated: 19 December 2026_

> **19 Dec 2026 – moving from Vercel to Hostinger (user request).** Hostinger's "import Git repository" (Node.js apps) refused the repo for having no `package.json`, so one was added. Nothing about the site changed: `python _src/build.py` still writes the pages at the repo root. `npm run build` (`_src/deploy/build-dist.js`) copies only the public files into `dist/` (gitignored): page folders, `assets/`, `404.html`, sitemap, robots, llms files, `.htaccess`; it leaves out `_src`, `_archive`, `.claude`, `memory.md`, the client PDF, the logo source PNG and the design reference. `npm start` runs `server.js`, a dependency-free static server for `dist/` (builds it if missing) that copies the `.htaccess` rules: trailing slash on folder pages, `404.html` with status 404, www to bare domain, UTF-8 charset, gzip, the same cache and security headers. Hostinger settings: framework Other/Express, Node 22, build `npm run build`, output `dist`, entry `server.js`. Local test: `.claude/launch.json` "neha-node" serves it on port 5521. If the site goes on a plain (non-Node) Hostinger website instead, the static Git deploy needs none of this: the repo root plus `.htaccess` works as it is.

> **24 Nov 2026 – blog started (user request).** First post: `/blog/no-entry-timing-heavy-vehicles-mumbai/` (source `_src/pages/blog-no-entry-timing-heavy-vehicles-mumbai.html`), hub `/blog/` (`_src/pages/blog.html`), footer Company column links to Blog, FAQ truck-hours answer links to the post. Keyword: "no entry timing for heavy vehicles in Mumbai" (Google autocomplete shows demand for it, "... in thane", "truck no entry time in mumbai"; SERP was news reports, no mover guide). 1,798 words of article prose (target 1,600 to 1,800, tables and charts not counted), 4 tables/charts of original data from `distances.json` + `region.json` (300 locality pairs: 195 touch Mumbai limits, 47 South Mumbai, 36 Navi-only), 5 credited Commons photos in `_src/data/images/blog-no-entry-timing.json`, FAQ schema, new BlogPosting schema (meta `"article": {headline, published, section, keywords}` in build.py; also sets og:type article). Posts have a sticky right-side quote form: put `{{sidebar_quote}}` after `</article>` inside `<div class="container post-grid">` (kit.sidebar_quote, id="quote", emails arrive tagged "Blog sidebar form" via `data-form-name`; stacks under the article below 1080px). Blog CSS = "BLOG" block at the end of style.css (`.post-body`, `.post-answer`, `.post-toc`, `.post-note`, `.post-cards`). Checker: `python _src/tools/check_root.py /blog/{slug}/` (kind "blog" counts article prose only). New posts: add a page file with `sitemap_group: "Blog"`, a card on blog.html, and the path to `PAGES` in check_root.py. Owner should confirm the planning rules stated as ours (19 ft+ treated as heavy, RC in cabin, doubling clear-road time).

> **24 Nov 2026 – forms now email leads via Web3Forms (user request).** Every form on the site (the quote form on home, contact, service and city pages, and the footer "call back" box) posts to `https://api.web3forms.com/submit` from `assets/js/main.js` (`WEB3FORMS_KEY`, the user's access key tied to nehalogisticpackersandmovers@gmail.com). It sends FormData, not JSON: a JSON request triggers a CORS preflight that Web3Forms rejects. Each email carries the form name, page and all fields; a hidden `botcheck` checkbox is the honeypot. On success the visitor sees a thank-you line with an optional WhatsApp link; on failure a WhatsApp link with the same text and the phone number. The Web3Forms API is behind Cloudflare: curl and headless Chromium are blocked, so test with a real browser (Playwright `channel='msedge'`, headed). Privacy policy sections 2 and 4 were rewritten to say the form emails us through Web3Forms. Committed with the route-page work below. `_src/data/routes/nagpur.json` is left uncommitted on purpose: it references photo `samruddhi-expressway-gantry-overpass`, which has no `_src/data/images/route-nagpur.json`, and that stops `build.py`; move it aside to build until the Nagpur page is finished.

> **20 Nov 2026 – SEO / AI-discovery layer (user request).** `_src/seo.py`, called by build.py: (1) **lastmod by content hash**: `_src/data/lastmod.json` keeps a hash of each page's title, description, robots and main content; a page's date (sitemap `<lastmod>`, schema `dateModified`, the "updated" text) moves only when its own content changes; header/footer/CSS changes do not move it. (2) Every output file (pages, sitemap, llms files) is written only when its text changes. (3) `sitemap.xml` = loc + lastmod + image entries (Google image sitemap); no changefreq/priority (Google ignores them). (4) `llms.txt` (llmstxt.org index with key facts and every page) and `llms-full.txt` (every indexable page as Markdown), both generated. (5) Per-page OG/Twitter image: 1200x630 JPEG of the hero in `assets/og/`, with alt text. (6) Schema: business geo + map link + logo object + languages, hero as primaryImageOfPage, ItemList on CollectionPage hubs, mainEntity on About/Contact, a single FAQPage on /faq/. (7) robots.txt allows all search and AI crawlers by name (only /_src/ and /_archive/ blocked); .htaccess adds UTF-8 charset, compression for txt/xml, cache rules and security headers. `check_site.py` now also audits titles/descriptions (length, duplicates), canonicals, OG tags and sitemap entries. The geo point is the Dwarli area, not an exact pin: replace with the Google Business Profile pin when the owner sends it.

> **20 Nov 2026 – route pages (in progress).** Committed and pushed everything before this (`94bf5ec`). Route template `_src/route.py`, one JSON per route in `_src/data/routes/{slug}.json` (brief: `_SPEC.md` there), road data from `python _src/tools/route_km.py {slug}` into `_src/data/route_km/{slug}.json` (OSRM distance from six starting points + km between highway waypoints), photos in `_src/data/images/route-{slug}.json`. Owner decision (user, 20 Nov): **no prices on route pages** except Pune and Nashik (the only routes with owner bands); 1,400 to 1,600 words each. Reference page: Pune. Check with `python _src/tools/check_root.py {slug}` or `routes`. Route pages build before city pages, so city pages, the hub and the home route list link only routes that exist; incomplete route files are skipped with a printed reason.

> **20 Nov 2026 – root pages rewritten (done).** All 19 pass `check_root.py all` with 0 errors and 0 warnings at 1,480 to 1,587 words; `check_site.py` 0 problems. Owner must confirm the planning figures and process claims the writers flagged (carton counts per home size, packing hours, office weekend plan, cost per kg derived from the unconfirmed price bands, car handover sheet, bike fuel, storage charging), the policy terms carried over unchanged (15-day quote validity, 48-hour claims, cancellation windows, refunds in 7 working days), a named privacy contact (DPDP Rules) and GST registration. User asked for every root page (services, hubs, company, policies) to carry 1,400 to 1,600 words of original, search-intent content with tables, charts and credited photos, strong on-page SEO and internal links. Brief: `_src/pages/_ROOT_SPEC.md`. Checker: `python _src/tools/check_root.py {slug|all} [--sections]` (renders in memory, checks words, title/meta, keyword placement, headings, tables/charts/photos, alt text, links and anchors, banned wording, duplicate sentences against every page). New kit features: credited photo registry `_src/data/images.json` + one file per page in `_src/data/images/`; tokens `{{fig:key}}`, `{{chart:name}}`, `{{table:name}}`, `<!--block {JSON}-->` (bars, range, clock with `hours` window, table), `{{credits}}` (auto photo credits + page `sources`), ImageObject schema for every registered photo (AI images marked `trainedAlgorithmicMedia` and credited "AI-made illustration"). Service pages are now one file each in `_src/data/services/{slug}.json` (`services.json` holds the order) and take optional `sections` and `sources`. The home page was left as it is (about 2,970 words).

> **19 Nov 2026 (evening) – REPOSITIONED BACK TO PACKERS AND MOVERS (v5 positioning).** User instruction: "make all the whole website including home page focusing packers and movers primary focused content text." Packers and movers (home shifting, office relocation, packing and unpacking, car and bike transport, storage) is now the primary focus on every page. Goods transport (tempo and truck hire, part load, full truck load) is a secondary line. This supersedes the 18 Nov "not packers and movers" note below. The transport-only source is kept in `_archive/v4-transport-src-2026-11-19/`. What changed: 3 new service pages (`/home-shifting-services/`, `/office-relocation-services/`, `/packing-and-unpacking-services/`), city pages moved to `/packers-and-movers-in-{slug}/`, home targets "packers and movers in Mumbai" (secondary "packers and movers in Navi Mumbai"), schema type is MovingCompany, home-size price table (`places.json` → `shift_prices`, the bands from the 17 Nov version of the site, still unconfirmed by the owner), quote form options, steps, all page copy. The sample testimonials were removed from the home page because real reviews do not exist. The visual design (v4 photo theme) did not change.

> **19 Nov 2026 – city pages built.** All 25 location pages (`/transport-services-in-{slug}/`) are generated from one JSON file per locality in `_src/data/cities/`. Each has 2,400 to 2,800 words of content, three original charts, credited Wikimedia Commons photos and its own FAQs. See sections 3b, 3e and 5. Route pages are still to do.

> **19 Nov 2026 – new theme (v4).** The client sent a new reference (full-bleed truck photo hero, white display headline left, white "quote" button + text link, three big stats along the bottom, transparent nav with an outlined button). The whole site was re-themed to match and the home page sections were re-laid out. See section 4. Section images are now **stock photos** (Pexels, via the keys in `.env`), not ChatGPT renders.

> **18 Nov 2026 – repositioned (SUPERSEDED on 19 Nov evening, see the top note).** At that time the client was described as **not** a packers & movers company; they do the **logistics/transport part only** (vehicle + driver + delivery, no packing). The whole site was rewritten to "goods transport & logistics". Never show in-home packing, sofa wrapping, families unpacking, bubble-wrapping, or trucks lettered "Packers & Movers". Old images are in `_archive/img-packers-movers/`.

> **19 Nov 2026 – client WhatsApp changes (the packing question raised here was settled by the 19 Nov evening instruction: we pack).** (1) Quote-form dropdown "What are you sending?": the client asked to add **Local household** and **Domestic household** – done on the home and Contact forms (they replace the single "Household goods" option). (2) Under the "Your Goods Delivered" band the client wrote **"domestic packing"** – a "Domestic Packing" pill was added to the band (links to the quote form). This conflicts with the 18 Nov "no packing" rule and with the FAQ "Are you packers and movers? No…". The client said "kal bataunga" (will explain tomorrow), so **the packing scope is unconfirmed**: do not write packing service copy or change the FAQ until the client explains what "domestic packing" covers.

---

## 1. Business facts (from the client sheet)

| Item | Value |
|---|---|
| Business | Neha Logistics (brand used on site; sheet/email say "Neha Logistics Packers and Movers") |
| Domain | nehalogistics.com (canonical: `https://nehalogistics.com/`, non-www) |
| Address | Shop No. 2, Jai Malhar Darshan, Malangad Road, Dwarli Gaon, Kalyan, Maharashtra 421306 (Kalyan East) |
| Phones | +91 92032 09423 (main, also WhatsApp), +91 88287 85358 |
| Email | nehalogisticpackersandmovers@gmail.com |
| Services (site, since 19 Nov evening) | **Primary:** home shifting, office and shop relocation, packing and unpacking, car transport, bike transport, warehouse and storage, intercity moves. **Secondary:** tempo and truck on hire, part load, full truck load. |

**Still to confirm with the owner:** whether "Packers and Movers" is part of the registered name (site now says just "Neha Logistics"), vehicle types they run or arrange (site says mini tempo, pickup, 14/19 ft trucks, up to 32 ft containers), the vehicle-based price table on the home page (invented indicative ranges), whether they offer loading/unloading labour (site says "tell us while booking"), LR issued on every consignment (site says yes), WhatsApp number, "Kalyan East" locality, building spelling (sheet says "Dharshan", site uses "Darshan"), opening hours ("7 days"), payment modes (cash/UPI/bank transfer), real customer reviews, real price ranges, transit times, founding year/founder story, cancellation windows and refund %, claim window, social media links, Google Business Profile link (for an exact map pin).

---

## 2. SEO strategy

- **Home primary (since 19 Nov evening):** **packers and movers in Mumbai**; secondary **packers and movers in Navi Mumbai**; supporting: movers and packers, home shifting, house shifting, office relocation, packers and movers charges in Mumbai, packers and movers in Kalyan / Thane. City pages: "packers and movers in {locality}" + "movers and packers in {locality}" + "home shifting in {locality}". The transport keyword notes below describe the 18 Nov plan and now apply only to the three goods-transport service pages.
- _(18 Nov plan)_ **Home primary (Mumbai, rich long-tail):** **goods transport and logistics services in Mumbai** → title, H1, about/services/pricing/FAQ/guide headings. Covers the autocomplete heads "goods transport services in mumbai", "logistics services in mumbai", "transport services in mumbai".
- **Home secondary (Navi Mumbai):** **transport services in Navi Mumbai** → in the title ("… Mumbai & Navi Mumbai"), meta description, areas H2 + H3 card, an FAQ and a guide H3. Do **not** build a separate Navi Mumbai hub page targeting the same phrase (would cannibalise the home page); Navi Mumbai locality pages should link up to home.
- **Supporting long-tails on home:** goods transport charges in Mumbai, full truck load / part load transport, tempo service in Mumbai, car & bike transport, goods transport from Mumbai to [city], transport services in Kalyan/Thane.
- Avoid "logistics company in mumbai" / "transport company in mumbai" as primaries: their autocomplete is dominated by job-seeker intent (vacancy, jobs, freshers).
- **City pages (re-planned 18 Nov, not built):** `/transport-services-in-{locality}/` targeting "transport services in [locality]" + "goods transport in [locality]".
- **Route pages (re-planned 18 Nov, not built):** `/mumbai-to-{city}-transport/` targeting "mumbai to [city] transport" / "goods transport from mumbai to [city]" / "part load transport mumbai to [city]".
- Keyword source: Google autocomplete (Semrush had no API units on 17 or 18 Nov 2026).
- Every page: unique title (≤60 chars), meta description (≤160), one H1, breadcrumbs, JSON-LD (LocalBusiness + WebPage type + BreadcrumbList + FAQPage built automatically from on-page FAQs).

---

## 3. Page plan & URL structure

### 3a. Company / CMS pages ✅ built
| Page | URL |
|---|---|
| Home | `/` |
| About Us | `/about-us/` |
| Contact Us | `/contact-us/` |
| Privacy Policy | `/privacy-policy/` |
| Terms & Conditions | `/terms-and-conditions/` |
| Cancellation & Refund Policy | `/cancellation-refund-policy/` |
| Disclaimer | `/disclaimer/` |
| HTML Sitemap | `/sitemap/` |
| 404 | `/404.html` (noindex) |

### 3a-2. Service pages, hubs and FAQ ✅ built 19 Nov 2026
| Page | URL | Source |
|---|---|---|
| Services hub | `/services/` | `_src/pages/services.html` |
| Full Truck Load Transport | `/full-truck-load-transport/` | `_src/data/services.json` (generated) |
| Part Load Transport | `/part-load-transport/` | generated |
| Tempo & Truck on Hire | `/tempo-service-in-mumbai/` | generated |
| Car Transport Services | `/car-transport-services/` | generated |
| Bike Transport Services | `/bike-transport-services/` | generated |
| Warehouse & Storage | `/warehouse-and-storage/` | generated |
| Areas We Serve hub | `/areas-we-serve/` | `_src/pages/areas-we-serve.html` |
| Intercity Transport hub | `/intercity-transport/` | `_src/pages/intercity-transport.html` |
| FAQ (22 questions) | `/faq/` | `_src/pages/faq.html` |

Not built on purpose: **reviews page** (needs real customer reviews; the home testimonials are still samples) and **blog** (needs real articles over time).

### 3b. City pages (from the sheet's Mumbai + Navi Mumbai lists) – 25 ✅ built 19 Nov 2026
Pattern: `/packers-and-movers-in-{locality}/` (back to the original pattern on 19 Nov evening; the slug column below shows the 18 Nov names, read `transport-services-in-` as `packers-and-movers-in-`). Source: `_src/data/cities/{slug}.json`, one per page. Kalyan is the town-level page; Kalyan West and Kalyan East are lane-level pages so the three do not compete.

| # | Locality (sheet) | URL slug | Group |
|---|---|---|---|
| – | Kalyan | `transport-services-in-kalyan` (own page now that home targets Mumbai) | Mumbai |
| 1 | Kalyan West (sub-locality) | `transport-services-in-kalyan-west` | Mumbai |
| 2 | Kalyan East (sub-locality) | `transport-services-in-kalyan-east` | Mumbai |
| 3 | Dombivli | `transport-services-in-dombivli` | Mumbai |
| 4 | Badlapur | `transport-services-in-badlapur` | Mumbai |
| 5 | Thane | `transport-services-in-thane` | Mumbai |
| 6 | Santa Cruz | `transport-services-in-santacruz` | Mumbai |
| 7 | Bhandup | `transport-services-in-bhandup` | Mumbai |
| 8 | Wadala | `transport-services-in-wadala` | Mumbai |
| 9 | Goregaon | `transport-services-in-goregaon` | Mumbai |
| 10 | Bandra | `transport-services-in-bandra` | Mumbai |
| 11 | Andheri | `transport-services-in-andheri` | Mumbai |
| 12 | Jogeshwari | `transport-services-in-jogeshwari` | Mumbai |
| 13 | Byculla ("bhai khalla") | `transport-services-in-byculla` | Mumbai |
| 14 | CSMT Mumbai | `transport-services-in-csmt` | Mumbai |
| 15 | Chembur | `transport-services-in-chembur` | Mumbai |
| 16 | Airoli ("aroli") | `transport-services-in-airoli` | Navi Mumbai |
| 17 | Kopar Khairane | `transport-services-in-kopar-khairane` | Navi Mumbai |
| 18 | Ghansoli ("ghansauli") | `transport-services-in-ghansoli` | Navi Mumbai |
| 19 | Panvel | `transport-services-in-panvel` | Navi Mumbai |
| 20 | Kharghar | `transport-services-in-kharghar` | Navi Mumbai |
| 21 | Kamothe | `transport-services-in-kamothe` | Navi Mumbai |
| 22 | Belapur (CBD Belapur) | `transport-services-in-belapur` | Navi Mumbai |
| 23 | Nerul | `transport-services-in-nerul` | Navi Mumbai |
| 24 | Ulwe | `transport-services-in-ulwe` | Navi Mumbai |

Hub page: `/areas-we-serve/` (links to every city page).

### 3c. Route pages (only the sheet's "Mumbai to" list) – 23
Pattern: `/packers-and-movers-mumbai-to-{city}/` (set in `kit.route_path` on 19 Nov evening; the slug column below shows the 18 Nov names). Not built yet.

| # | City | URL slug | ≈ km | Transit |
|---|---|---|---|---|
| 1 | Pune | `mumbai-to-pune-transport` | 150 | 1 day |
| 2 | Nashik | `mumbai-to-nashik-transport` | 170 | 1 day |
| 3 | Alibaug | `mumbai-to-alibaug-transport` | 95 | same day |
| 4 | Pen ("pain") | `mumbai-to-pen-transport` | 75 | same day |
| 5 | Mahad | `mumbai-to-mahad-transport` | 170 | 1 day |
| 6 | Surat | `mumbai-to-surat-transport` | 285 | 1–2 days |
| 7 | Gujarat | `mumbai-to-gujarat-transport` | 525 (Ahmedabad) | 2 days |
| 8 | Goa | `mumbai-to-goa-transport` | 590 | 2–3 days |
| 9 | Indore | `mumbai-to-indore-transport` | 590 | 2–3 days |
| 10 | Amravati | `mumbai-to-amravati-transport` | 670 | 2–3 days |
| 11 | Hyderabad | `mumbai-to-hyderabad-transport` | 710 | 2–3 days |
| 12 | Bhopal | `mumbai-to-bhopal-transport` | 780 | 3 days |
| 13 | Nagpur | `mumbai-to-nagpur-transport` | 830 | 3 days |
| 14 | Bangalore | `mumbai-to-bangalore-transport` | 985 | 3–4 days |
| 15 | Jabalpur | `mumbai-to-jabalpur-transport` | 1,080 | 3–4 days |
| 16 | Rewa (MP) | `mumbai-to-rewa-transport` | 1,230 | 4–5 days |
| 17 | Chennai | `mumbai-to-chennai-transport` | 1,335 | 4–5 days |
| 18 | Kanpur | `mumbai-to-kanpur-transport` | 1,330 | 4–5 days |
| 19 | Prayagraj (UP) | `mumbai-to-prayagraj-transport` | 1,390 | 4–5 days |
| 20 | Lucknow | `mumbai-to-lucknow-transport` | 1,400 | 4–6 days |
| 21 | Delhi | `mumbai-to-delhi-transport` | 1,420 | 4–6 days |
| 22 | Gurgaon | `mumbai-to-gurgaon-transport` | 1,400 | 4–6 days |
| 23 | Kolkata | `mumbai-to-kolkata-transport` | 1,950 | 6–8 days |

Hub page: `/intercity-transport/` (links to every route page).

### 3d. Optional later
Service pages (`/full-truck-load-transport/`, `/part-load-transport/`, `/tempo-service-in-mumbai/`, `/car-transport-services/`, `/bike-transport-services/`, `/warehouse-and-storage/`), a dedicated FAQ page, reviews page, blog. No packing pages.

### 3e. Content rules for city & route pages (to avoid thin / doorway pages)
- **City (built, user brief of 19 Nov):** 2,400 to 2,800 words of content per page, written for the searcher ("can I get a vehicle here, which size, what does it cost, when can it load"), in the humanizer voice (no dashes, no sales words, no not-X-but-Y). The full rules are in `_src/data/cities/_SPEC.md`. Every page has: quick-facts box, what moves in the locality, access notes by sub-area, three original charts, a common-trips price table, cost drivers, services, outstation notes, a booking checklist, 7 to 8 FAQs, nearby areas with road km, photo credits and a source list.
- **The three charts** (built in `city.py` as plain HTML/CSS, no JS library): (1) road distance from the locality to freight hubs and highway gateways, from our own dataset `distances.json` (OSRM on OpenStreetMap, rebuilt with `python _src/tools/distances.py`); (2) a 24-hour loading clock, police row from `region.json` plus the page's own traffic and loading rows; (3) a vehicle-fit grid, which vehicle works in which pocket of the locality.
- **Photos:** real locality photos from Wikimedia Commons (CC BY / CC BY-SA / CC0), fetched with `_src/tools/photos.py`, with alt text written from the actual photo, a visible credit under each photo, a credits list at the foot of the page and ImageObject licence data in the schema. Never edit author or licence text.
- **Rules data:** heavy-vehicle hours and tolls live in `_src/data/region.json` with the news reports they come from (checked 19 Nov 2026). They change often. Re-check before quoting them elsewhere, and update that one file to refresh every page.
- **Prices on city pages** are the same indicative bands as the home table (`places.json`). No new figures were invented. Trips inside the Thane-Kalyan belt use the "within city" band, which the owner has not confirmed.
- **Route:** highway route (e.g. Mumbai–Pune Expressway, Samruddhi Mahamarg, NH48), distance & transit time, full-truck vs part-load, price table by vehicle type, car/bike transport on that route, what to expect at destination, 4–6 unique FAQs, links to related routes and city pages.
- Same design system, same header/footer; breadcrumbs: Home › Areas We Serve › [City] or Home › Intercity Transport › Mumbai to [City].

---

## 4. Design system (v4 – cinematic photo theme, 19 Nov 2026)

- Colours: near-black `#0B0D0C` (dark sections, header once scrolled, footer), warm white `#F4F4EF` (page), white cards, logo blue `#0A78D1` on light / `#3DB2FF` on dark as the only accent (eyebrow dots, numbers, links). No lime, no brand-blue hero any more.
- Fonts: **Clash Display** (headings, self-hosted variable woff2 in `assets/fonts/`, free Fontshare licence) and **Inter** (body, Google Fonts).
- Shapes: 12px buttons with a round arrow dot, 22px photo cards, dark/white sections are inset rounded panels (`.sec--dark`, `.why`, `.pricing`, `.quote`).
- Header: transparent over the hero, glass-dark after scroll; logo left, centred text nav, outlined phone button right; hamburger + full-screen circle menu below 1080px.
- Home layout, top to bottom: photo hero (H1, text, "Get a Free Quote" + "Our Services", 3 stats) → About (big H2, truck photo + small warehouse photo, lead text, 3 points) → outlined-text ticker → Services (dark panel, 6 photo cards in a 7/5 alternating grid) → Why (white panel, driver photo with LR note, numbered list) → photo band with link pills → scroll-lit statement → Routes (dark panel, sticky photo + 2-column line list, `id="intercity"`) → Areas (3 expanding photo panels, `#areaPanels`) → Pricing (table + dark "what decides your price" card) → Testimonials (side heading + white quote card, counter `#tCount`) → Quote (dark panel + form) → FAQ (numbered line accordion) → Guide → footer with CTA and giant wordmark.
- Removed from home: intro circle reveal, SVG ribbons, hero lead form (`#heroForm`), globe/pins section, crane image, 3D service icons (still used on the About page mini cards).
- Motion: hero photo zoom-settle + scroll parallax, split-word headings, scroll reveals, photo wipe-in, counters, marquees, expanding area panels, band photo parallax (`data-parallax`), scroll-lit statement, hover zooms. Respects `prefers-reduced-motion`.
- Stock photos (all Pexels, free licence, no attribution required; IDs kept so they can be re-downloaded): hero 8994766 · about truck 29057946 · about racks 27111449 · FTL 2199293 · part load 34221998 · tempo 38319788 · car carrier 29566910 · bike 18432410 · warehouse 4170172 · driver 32972333 · band/inner-page hero 8360517 · expressway tunnel 41028689 · sea link 33350001 · highway hills (captioned Navi Mumbai) 33898148 · suburbs aerial 35172558. They are generic stock, not the client's own trucks or staff; swap in real photos when the owner sends them.
- Inner pages (About, Contact, policies, sitemap, 404) share the new header/footer/colours/fonts automatically; their page hero uses the misty-highway photo. Their section layouts were not redesigned.

### Previous design (v3, replaced 19 Nov) – modelled on the client's reference video, "FoCargo"

- Brand blue `#0877D4` (deepened logo cyan `#00A5FB`) replaces the video's orange.
- Near-black `#1C1C1C`, light-grey cards `#F3F4F6`, lime accent `#C5F23C` (arrow dots, buttons), red highlight `#E8323C`.
- Fonts: **Inter Tight** (headings), **Poppins** (body). Square buttons (3px radius).
- Components: dark header (menu button left, centred logo, phone right) with full-screen circle-reveal menu; brand-blue hero with animated SVG ribbon; vertical "side labels" with a line; grey cards with lime "Learn more" arrows; dark ticker marquees; globe with pins; single testimonial slider; dark footer with giant wordmark.
- Motion: intro circle reveal (home only), split-word headings, scroll reveals, counters, marquees, floating 3D icons, swaying crane container, globe sway + pins, scroll-lit statement text, hover fills/lifts/rotations. Respects `prefers-reduced-motion`.
- Previous versions kept in `_archive/` (v2 = road/sky hero, v3-before-build = hand-written home).

---

## 5. How the site is built

```
_src/
  build.py            ← run: python _src/build.py
  kit.py              ← PAGE KIT: every shared block + the service page template (read its docstring first)
  data/services/*.json ← one file = one full service page (order in data/services.json); optional sections + sources
  data/images.json, data/images/*.json ← credited photo registry (root pages)
  data/places.json    ← localities (3 groups), the 23 routes (km, transit, usual road) and the price table
  data/cities/*.json  ← one file = one city page (+ _SPEC.md, the writing and field rules)
  data/points.json, distances.json, region.json  ← reference points, road-distance dataset, traffic rules and tolls
  city.py             ← city page template and its three charts
  tools/              ← check_city.py (lint), photos.py (licensed photos + credits), distances.py (rebuild distances)
  partials/           ← sprite.html, header.html, footer.html (shared on every page)
  pages/*.html        ← one file per page: <!--meta {JSON}-->, optional <!--head-->…<!--/head-->, then <main> content
assets/css/style.css  ← all styles (one file)
assets/js/main.js     ← all interactions/motion (one file)
assets/img/           ← all images (WebP, responsive sizes)
```
- The builder writes `/<path>/index.html` for every page, plus `sitemap.xml` (indexable pages only) and the `/sitemap/` page list.
- Tokens inside page content: `{{breadcrumb}}`, `{{sitemap_list}}`, `{{updated}}`, plus the kit blocks: `{{service_cards}}`, `{{steps}}`, `{{quote_section}}`, `{{quote_options}}`, `{{cta_band}}`, `{{area_groups}}`, `{{chips_mumbai}}` / `{{chips_navi}}` / `{{chips_thane}}`, `{{route_table}}`, `{{home_routes}}`, `{{price_table}}`. Header/footer also use `{{nav_services}}` and `{{footer_services}}`.
- **How to make a new page look right automatically:** start with a `.page-hero` that sets its photo with `style="--hero-img:url(assets/img/NAME.webp)"`, then stack sections from the kit classes in `style.css` ("PAGE KIT" block): `.sec` (paper), `.sec--dark` / `.sec--white` (inset rounded panels), `.sec--tight` (no top padding after another paper section), `.sec-head`, `.duo` + `.duo-side` (sticky heading left, list right), `.feat-grid`/`.feat-card`, `.why-list`, `.story-grid`, `.step-grid`, `.svc-grid` (`--3` for three equal cards), `.loc-list`, `.price-wrap`, `.faq-list`, `.chips`, `.hero-facts`. End a page that finishes on the dark quote panel with `<div class="page-end"></div>`.
- **City pages:** template and charts are in `_src/city.py`; content is one JSON per locality in `_src/data/cities/` (read `_SPEC.md` there first). Check a page with `python _src/tools/check_city.py {slug}` (word count, AI-wording lint, duplicate sentences across pages, links, images) before building. Shared data: `points.json` (reference coordinates), `distances.json` (generated), `region.json` (traffic rules, tolls, sources). CSS for these pages is the "CITY PAGES" block at the end of `style.css`; note the class names `cband` and `cprose` (plain `.band` and `.prose` are already used by the home band and the legal pages).
- **Route pages (next job):** do the same: a data file per route and a template module like `city.py`, returned from `kit.generated_pages()`. The hub route table, the home route list, and the route list and trips table on every city page link themselves as soon as a page exists at `/packers-and-movers-mumbai-to-{slug}/`.
- Any page that contains its own `id="quote"` form keeps the header/footer/mobile-bar quote buttons on that page; other pages send them to `/contact-us/#quote`.
- Quote-form options live in one place: `QUOTE_OPTIONS` in `kit.py`.
- Asset paths are made root-relative automatically (`assets/…` → `/assets/…`).
- CSS/JS links get a content-hash version (`style.css?v=…`, `main.js?v=…`) so browsers never use a stale stylesheet. **Re-run the build after every CSS or JS edit**, not only after page edits (added 18 Nov after a stale-CSS mix-up).
- **Never edit the generated `index.html` files directly**; edit `_src/` and rebuild.
- Do not upload `_src/`, `_archive/`, `.claude/`, the PDF, the reference image or the original logo PNG to hosting (robots.txt and .htaccess also block `_src` and `_archive`).
- Images were generated with ChatGPT (via Claude in Chrome) and converted to WebP with Pillow; transparent cut-outs need alpha ≥235 snapped to 255.

---

## 6. Status

| Area | Item | Status |
|---|---|---|
| Foundation | Logo cleaned, favicons, OG image | ✅ Done |
| Foundation | Shared header/footer + build script (`_src/build.py`) | ✅ Done |
| Foundation | `sitemap.xml` (auto), `robots.txt`, `.htaccess`, `site.webmanifest` | ✅ Done |
| Foundation | Structured data (MovingCompany, page type, breadcrumbs, FAQ auto) | ✅ Done |
| Home | Home page – v3 design, SEO content, FAQ, pricing, routes, areas | ✅ Done |
| Repositioning | Site rewritten from packers & movers to goods transport & logistics; home targets "goods transport and logistics services in Mumbai" + "transport services in Navi Mumbai"; 9 new ChatGPT images (re-lettered trucks, loading dock, forklift yard, pallet, 3 icons), new OG image and footer line art | ✅ Done 18 Nov |
| Home hero | Redesigned 18 Nov: header logo left + number/menu right; hero = left-aligned copy + WhatsApp lead form card (`#heroForm`, shared `data-quote-form` handler); forklift, truck, location label and scroll arrow removed; background photo `hero-bg-mumbai-expressway-trucks-{1536,960}.webp` at 26% opacity, luminosity blend | ✅ Done 18 Nov |
| Theme v4 | 19 Nov: whole-site re-theme to the new photo-hero reference; home page hero matched to the reference and every home section re-laid out with stock photos; header/footer rebuilt; `.env` added to `.gitignore` | ✅ Done 19 Nov (not yet committed) |
| Theme v4 | Inner pages redesigned to the home theme: photo page heroes, About and Contact rebuilt on the shared blocks, cut-out images removed | ✅ Done 19 Nov |
| Page kit | `_src/kit.py` + `_src/data/*.json`: shared blocks, tokens, auto-linking, data-driven pages | ✅ Done 19 Nov |
| Services | Services hub + 6 service pages (generated from `services.json`, Service schema, unique FAQs) | ✅ Done 19 Nov |
| Hubs | `/areas-we-serve/` and `/intercity-transport/` hubs (names link automatically once city/route pages exist) | ✅ Done 19 Nov |
| FAQ | `/faq/` with 22 questions in 7 groups | ✅ Done 19 Nov |
| Navigation | Header (Services dropdown, Routes, Areas), full-screen menu, footer and home links point to the new pages | ✅ Done 19 Nov |
| Company | About Us | ✅ Done |
| Company | Contact Us (cards, WhatsApp quote form, map, booking FAQ) | ✅ Done |
| Policies | Privacy Policy | ✅ Done – owner/legal review needed |
| Policies | Terms & Conditions | ✅ Done – owner/legal review needed |
| Policies | Cancellation & Refund Policy | ✅ Done – confirm numbers |
| Policies | Disclaimer | ✅ Done |
| Company | HTML Sitemap, 404 page | ✅ Done |
| City pages | City template (`city.py`), charts, distance dataset, rules data, lint and photo tools | ✅ Done 19 Nov |
| City pages | 25 city pages (Kalyan, Kalyan West/East + 22 localities), 2,400 to 2,800 words each, packers-and-movers version at `/packers-and-movers-in-{slug}/` | ✅ Done 19 Nov – owner should review local claims and the price bands |
| Repositioning v5 | Whole site back to packers and movers first: home, services (3 new pages), FAQ, About, Contact, hubs, policies, schema, quote form | ✅ Done 19 Nov evening |
| Root pages | 19 root pages to 1,400–1,600 words with tables, charts, credited photos (`_ROOT_SPEC.md`, `check_root.py`) | ✅ Done 20 Nov – owner to confirm flagged figures and policy terms |
| Route pages | Data file + route template in builder (`route.py`, `route_km.py`, `routes/_SPEC.md`) | ✅ Done 20 Nov |
| Route pages | 23 "Mumbai to …" pages | ⏳ In progress 20 Nov (Pune done) |
| Home band links | "Local Shifting" added after Home Shifting, links to /areas-we-serve/ (no local-shifting page yet); pushed as 6b0f7d1 | ✅ 21 Nov |
| Linking | Area chips, hub route table and home route cards link automatically when city/route pages are added | ✅ Automatic |
| Blog | `/blog/` hub + first post (no entry timing for heavy vehicles in Mumbai), BlogPosting schema | ✅ Done 24 Nov |
| Optional | Reviews page (needs real reviews) | ⬜ Later |
| Owner input | Items listed in section 1 "Still to confirm" | ⏳ Waiting on owner |
| Launch | Upload to hosting, HTTPS, Google Search Console + sitemap, Bing Webmaster, Google Business Profile link, PageSpeed check | ⬜ To do |
