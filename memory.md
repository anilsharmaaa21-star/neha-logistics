# Neha Logistics Website – Project Memory

Single source of truth for this project: business facts, SEO plan, page plan, design system, how to build, and status. **Read this first in every new session and update the status table when work is done.**

_Last updated: 17 November 2026_

---

## 1. Business facts (from the client sheet)

| Item | Value |
|---|---|
| Business | Neha Logistics Packers and Movers |
| Domain | nehalogistics.com (canonical: `https://nehalogistics.com/`, non-www) |
| Address | Shop No. 2, Jai Malhar Darshan, Malangad Road, Dwarli Gaon, Kalyan, Maharashtra 421306 (Kalyan East) |
| Phones | +91 92032 09423 (main, also WhatsApp), +91 88287 85358 |
| Email | nehalogisticpackersandmovers@gmail.com |
| Services | Home shifting, office relocation, car transport, bike transport, warehouse & storage, packing & unpacking, intercity moving |

**Still to confirm with the owner:** WhatsApp number, "Kalyan East" locality, building spelling (sheet says "Dharshan", site uses "Darshan"), opening hours ("7 days"), payment modes (cash/UPI/bank transfer), real customer reviews, real price ranges, transit times, founding year/founder story, cancellation windows and refund %, claim window, social media links, Google Business Profile link (for an exact map pin).

---

## 2. SEO strategy

- **Primary keyword:** packers and movers in Kalyan → targeted by the **home page** (`/`).
- **Long-tail on home:** Kalyan West / Kalyan East, best packers and movers in Kalyan, house/home shifting in Kalyan, packers and movers Kalyan charges, bike transport services in Kalyan, Mumbai to [city].
- **City pages** target "packers and movers in [locality]".
- **Route pages** target "packers and movers Mumbai to [city]".
- Keyword source: Google autocomplete (Semrush had no API units on 17 Nov 2026).
- Every page: unique title (≤60 chars), meta description (≤160), one H1, breadcrumbs, JSON-LD (MovingCompany + WebPage type + BreadcrumbList + FAQPage built automatically from on-page FAQs).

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
Pattern: `/packers-and-movers-in-{locality}/`

| # | Locality (sheet) | URL slug | Group |
|---|---|---|---|
| – | Kalyan | **home page `/`** (no separate page, to avoid competing with the home page) | Mumbai |
| 1 | Kalyan West (sub-locality) | `packers-and-movers-in-kalyan-west` | Mumbai |
| 2 | Kalyan East (sub-locality) | `packers-and-movers-in-kalyan-east` | Mumbai |
| 3 | Dombivli | `packers-and-movers-in-dombivli` | Mumbai |
| 4 | Badlapur | `packers-and-movers-in-badlapur` | Mumbai |
| 5 | Thane | `packers-and-movers-in-thane` | Mumbai |
| 6 | Santa Cruz | `packers-and-movers-in-santacruz` | Mumbai |
| 7 | Bhandup | `packers-and-movers-in-bhandup` | Mumbai |
| 8 | Wadala | `packers-and-movers-in-wadala` | Mumbai |
| 9 | Goregaon | `packers-and-movers-in-goregaon` | Mumbai |
| 10 | Bandra | `packers-and-movers-in-bandra` | Mumbai |
| 11 | Andheri | `packers-and-movers-in-andheri` | Mumbai |
| 12 | Jogeshwari | `packers-and-movers-in-jogeshwari` | Mumbai |
| 13 | Byculla ("bhai khalla") | `packers-and-movers-in-byculla` | Mumbai |
| 14 | CSMT Mumbai | `packers-and-movers-in-csmt` | Mumbai |
| 15 | Chembur | `packers-and-movers-in-chembur` | Mumbai |
| 16 | Airoli ("aroli") | `packers-and-movers-in-airoli` | Navi Mumbai |
| 17 | Kopar Khairane | `packers-and-movers-in-kopar-khairane` | Navi Mumbai |
| 18 | Ghansoli ("ghansauli") | `packers-and-movers-in-ghansoli` | Navi Mumbai |
| 19 | Panvel | `packers-and-movers-in-panvel` | Navi Mumbai |
| 20 | Kharghar | `packers-and-movers-in-kharghar` | Navi Mumbai |
| 21 | Kamothe | `packers-and-movers-in-kamothe` | Navi Mumbai |
| 22 | Belapur (CBD Belapur) | `packers-and-movers-in-belapur` | Navi Mumbai |
| 23 | Nerul | `packers-and-movers-in-nerul` | Navi Mumbai |
| 24 | Ulwe | `packers-and-movers-in-ulwe` | Navi Mumbai |

Hub page: `/areas-we-serve/` (links to every city page).

### 3c. Route pages (only the sheet's "Mumbai to" list) – 23
Pattern: `/packers-and-movers-mumbai-to-{city}/`

| # | City | URL slug | ≈ km | Transit |
|---|---|---|---|---|
| 1 | Pune | `packers-and-movers-mumbai-to-pune` | 150 | 1 day |
| 2 | Nashik | `packers-and-movers-mumbai-to-nashik` | 170 | 1 day |
| 3 | Alibaug | `packers-and-movers-mumbai-to-alibaug` | 95 | same day |
| 4 | Pen ("pain") | `packers-and-movers-mumbai-to-pen` | 75 | same day |
| 5 | Mahad | `packers-and-movers-mumbai-to-mahad` | 170 | 1 day |
| 6 | Surat | `packers-and-movers-mumbai-to-surat` | 285 | 1–2 days |
| 7 | Gujarat | `packers-and-movers-mumbai-to-gujarat` | 525 (Ahmedabad) | 2 days |
| 8 | Goa | `packers-and-movers-mumbai-to-goa` | 590 | 2–3 days |
| 9 | Indore | `packers-and-movers-mumbai-to-indore` | 590 | 2–3 days |
| 10 | Amravati | `packers-and-movers-mumbai-to-amravati` | 670 | 2–3 days |
| 11 | Hyderabad | `packers-and-movers-mumbai-to-hyderabad` | 710 | 2–3 days |
| 12 | Bhopal | `packers-and-movers-mumbai-to-bhopal` | 780 | 3 days |
| 13 | Nagpur | `packers-and-movers-mumbai-to-nagpur` | 830 | 3 days |
| 14 | Bangalore | `packers-and-movers-mumbai-to-bangalore` | 985 | 3–4 days |
| 15 | Jabalpur | `packers-and-movers-mumbai-to-jabalpur` | 1,080 | 3–4 days |
| 16 | Rewa (MP) | `packers-and-movers-mumbai-to-rewa` | 1,230 | 4–5 days |
| 17 | Chennai | `packers-and-movers-mumbai-to-chennai` | 1,335 | 4–5 days |
| 18 | Kanpur | `packers-and-movers-mumbai-to-kanpur` | 1,330 | 4–5 days |
| 19 | Prayagraj (UP) | `packers-and-movers-mumbai-to-prayagraj` | 1,390 | 4–5 days |
| 20 | Lucknow | `packers-and-movers-mumbai-to-lucknow` | 1,400 | 4–6 days |
| 21 | Delhi | `packers-and-movers-mumbai-to-delhi` | 1,420 | 4–6 days |
| 22 | Gurgaon | `packers-and-movers-mumbai-to-gurgaon` | 1,400 | 4–6 days |
| 23 | Kolkata | `packers-and-movers-mumbai-to-kolkata` | 1,950 | 6–8 days |

Hub page: `/intercity-moving/` (links to every route page).

### 3d. Optional later
Service pages (`/home-shifting-in-kalyan/`, `/office-relocation-in-kalyan/`, `/car-transport-in-kalyan/`, `/bike-transport-in-kalyan/`, `/warehouse-storage-in-kalyan/`, `/packing-and-unpacking-services/`), a dedicated FAQ page, reviews page, blog.

### 3e. Content rules for city & route pages (to avoid thin / doorway pages)
Each page must have genuinely unique content, ~900–1,300 words:
- **City:** local sub-areas and landmarks, typical housing (towers, chawls, societies), access/traffic notes (lifts, narrow lanes, heavy-vehicle timings), distance from our Kalyan East office, local price table, 4–6 unique FAQs, links to 4–6 nearby city pages and 3–4 popular routes.
- **Route:** highway route (e.g. Mumbai–Pune Expressway, Samruddhi Mahamarg, NH48), distance & transit time, full-truck vs part-load, price table by home size, car/bike transport on that route, what to expect at destination, 4–6 unique FAQs, links to related routes and city pages.
- Same design system, same header/footer; breadcrumbs: Home › Areas We Serve › [City] or Home › Intercity Moving › Mumbai to [City].

---

## 4. Design system (v3 – modelled on the client's reference video, "FoCargo")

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
| Route pages | `/intercity-moving/` hub | ⬜ To do |
| Linking | Point home/footer area chips & route cards to the real pages | ⬜ To do (after pages exist) |
| Optional | 6 service pages, FAQ page, reviews page, blog | ⬜ Later |
| Owner input | Items listed in section 1 "Still to confirm" | ⏳ Waiting on owner |
| Launch | Upload to hosting, HTTPS, Google Search Console + sitemap, Bing Webmaster, Google Business Profile link, PageSpeed check | ⬜ To do |
