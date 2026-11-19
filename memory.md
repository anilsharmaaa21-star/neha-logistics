# Neha Logistics Website – Project Memory

Single source of truth for this project: business facts, SEO plan, page plan, design system, how to build, and status. **Read this first in every new session and update the status table when work is done.**

_Last updated: 19 November 2026_

> **19 Nov 2026 – new theme (v4).** The client sent a new reference (full-bleed truck photo hero, white display headline left, white "quote" button + text link, three big stats along the bottom, transparent nav with an outlined button). The whole site was re-themed to match and the home page sections were re-laid out. See section 4. Section images are now **stock photos** (Pexels, via the keys in `.env`), not ChatGPT renders.

> **18 Nov 2026 – repositioned.** The client is **not** a packers & movers company; they do the **logistics/transport part only** (vehicle + driver + delivery, no packing). The whole site was rewritten to "goods transport & logistics". Never show in-home packing, sofa wrapping, families unpacking, bubble-wrapping, or trucks lettered "Packers & Movers". Old images are in `_archive/img-packers-movers/`.

> **19 Nov 2026 – client WhatsApp changes.** (1) Quote-form dropdown "What are you sending?": the client asked to add **Local household** and **Domestic household** – done on the home and Contact forms (they replace the single "Household goods" option). (2) Under the "Your Goods Delivered" band the client wrote **"domestic packing"** – a "Domestic Packing" pill was added to the band (links to the quote form). This conflicts with the 18 Nov "no packing" rule and with the FAQ "Are you packers and movers? No…". The client said "kal bataunga" (will explain tomorrow), so **the packing scope is unconfirmed**: do not write packing service copy or change the FAQ until the client explains what "domestic packing" covers.

---

## 1. Business facts (from the client sheet)

| Item | Value |
|---|---|
| Business | Neha Logistics (brand used on site; sheet/email say "Neha Logistics Packers and Movers") |
| Domain | nehalogistics.com (canonical: `https://nehalogistics.com/`, non-www) |
| Address | Shop No. 2, Jai Malhar Darshan, Malangad Road, Dwarli Gaon, Kalyan, Maharashtra 421306 (Kalyan East) |
| Phones | +91 92032 09423 (main, also WhatsApp), +91 88287 85358 |
| Email | nehalogisticpackersandmovers@gmail.com |
| Services (site, since 18 Nov) | Full truck load (FTL), part load (PTL), tempo & truck on hire, car transport, bike transport, warehouse & storage, intercity goods transport from Mumbai. **No packing / unpacking.** |

**Still to confirm with the owner:** whether "Packers and Movers" is part of the registered name (site now says just "Neha Logistics"), vehicle types they run or arrange (site says mini tempo, pickup, 14/19 ft trucks, up to 32 ft containers), the vehicle-based price table on the home page (invented indicative ranges), whether they offer loading/unloading labour (site says "tell us while booking"), LR issued on every consignment (site says yes), WhatsApp number, "Kalyan East" locality, building spelling (sheet says "Dharshan", site uses "Darshan"), opening hours ("7 days"), payment modes (cash/UPI/bank transfer), real customer reviews, real price ranges, transit times, founding year/founder story, cancellation windows and refund %, claim window, social media links, Google Business Profile link (for an exact map pin).

---

## 2. SEO strategy

- **Home primary (Mumbai, rich long-tail):** **goods transport and logistics services in Mumbai** → title, H1, about/services/pricing/FAQ/guide headings. Covers the autocomplete heads "goods transport services in mumbai", "logistics services in mumbai", "transport services in mumbai".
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

### 3b. City pages (from the sheet's Mumbai + Navi Mumbai lists) – 23 + 2
Pattern: `/transport-services-in-{locality}/` (changed 18 Nov from `/packers-and-movers-in-…/`)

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
Pattern: `/mumbai-to-{city}-transport/` (changed 18 Nov from `/packers-and-movers-mumbai-to-…/`)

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
Each page must have genuinely unique content, ~900–1,300 words:
- **City:** local sub-areas, markets, MIDC/industrial areas and landmarks, access/traffic notes (narrow lanes, heavy-vehicle timings, which vehicle sizes fit), distance and route from our Kalyan East office, local vehicle price table, 4–6 unique FAQs, links to 4–6 nearby city pages and 3–4 popular routes.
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
  partials/           ← sprite.html, header.html, footer.html (shared on every page)
  pages/*.html        ← one file per page: <!--meta {JSON}-->, optional <!--head-->…<!--/head-->, then <main> content
assets/css/style.css  ← all styles (one file)
assets/js/main.js     ← all interactions/motion (one file)
assets/img/           ← all images (WebP, responsive sizes)
```
- The builder writes `/<path>/index.html` for every page, plus `sitemap.xml` (indexable pages only) and the `/sitemap/` page list.
- Tokens inside page content: `{{breadcrumb}}`, `{{sitemap_list}}`, `{{updated}}`.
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
| Theme v4 | Inner pages: redesign section layouts to match the new home (currently only re-skinned); replace the ChatGPT truck/staff cut-outs in the About and Contact heroes | ⬜ To do |
| Company | About Us | ✅ Done |
| Company | Contact Us (cards, WhatsApp quote form, map, booking FAQ) | ✅ Done |
| Policies | Privacy Policy | ✅ Done – owner/legal review needed |
| Policies | Terms & Conditions | ✅ Done – owner/legal review needed |
| Policies | Cancellation & Refund Policy | ✅ Done – confirm numbers |
| Policies | Disclaimer | ✅ Done |
| Company | HTML Sitemap, 404 page | ✅ Done |
| City pages | Data file + city template in builder | ⬜ To do |
| City pages | 24 city pages (Kalyan West/East + 22 localities) | ⬜ To do |
| City pages | `/areas-we-serve/` hub | ⬜ To do |
| Route pages | Data file + route template in builder | ⬜ To do |
| Route pages | 23 "Mumbai to …" pages | ⬜ To do |
| Route pages | `/intercity-transport/` hub | ⬜ To do |
| Linking | Point home/footer area chips & route cards to the real pages | ⬜ To do (after pages exist) |
| Optional | 6 service pages, FAQ page, reviews page, blog | ⬜ Later |
| Owner input | Items listed in section 1 "Still to confirm" | ⏳ Waiting on owner |
| Launch | Upload to hosting, HTTPS, Google Search Console + sitemap, Bing Webmaster, Google Business Profile link, PageSpeed check | ⬜ To do |
