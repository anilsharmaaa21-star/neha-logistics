# Root page spec (services, hubs, company pages, policies)

The 19 "root" pages are every page that is not the home page, a city page, the HTML sitemap or the 404. This file is the brief for rewriting them. Read it fully, then read `memory.md` sections 1 and 2 and `_src/data/cities/_SPEC.md` sections "Positioning", "Facts you may state about Neha Logistics" and "Voice". Those three sections apply here word for word.

Reference page, already done: `/home-shifting-services/` (data in `_src/data/services/home-shifting-services.json`, photos in `_src/data/images/home-shifting-services.json`). Copy its structure, never its sentences.

## The goal

Each page answers what the person who searched for it needs, with information they cannot get from the page next to it. Search intent first, then depth: prices, timing, rules, documents, what to prepare, what can go wrong and how to avoid it. Tables, charts and photos are there to make an answer clearer, never as decoration. Nothing is added just to reach the word count: if a page runs short, add a real answer to a real question (a cost driver, a document, a rule, a local detail), not a restatement.

## Done means

    python _src/tools/check_root.py {slug} --sections

- **0 errors.** Every warning read and either fixed or deliberately left (say which in your report).
- **1,400 to 1,600 words** inside `<main>` (the checker counts everything visible except the quote form: headings, paragraphs, cards, FAQs, tables, chart labels, captions, credits). Aim for 1,480 to 1,580. The shared blocks on service pages (steps, quote panel, "Other services" cards, credits) already take about 300 words, so plan the unique content around that. `--sections` prints the words per section.
- At least **one table** and, except on policy pages, **one chart**. At least **two credited photos** as figures in the content (one on policy pages). The checker counts these.
- **10 or more different internal pages** linked from the content (6 on policy pages), each with descriptive anchor text.
- Then `python _src/build.py` and look at your page at `http://127.0.0.1:5520/{slug}/` (a server is already running; if not, `python -m http.server 5520 --bind 127.0.0.1` from the project root). Screenshot tool: `python "C:/Users/SHIVALIKA RUGS/AppData/Local/Temp/claude/fd8ac39aca0a20e0/64b8155f-59a9-4b42-8a69-41c8387b33c4/scratchpad/shot.py" URL OUT.png [css-selector]`. Open the PNG and check that charts, tables and photos look right on desktop, and on a phone (add a 4th argument `390` for the viewport width).

Git Bash turns `/faq/` into a Windows path, so pass slugs without slashes: `check_root.py faq`.

## What each page targets

Keyword = the phrase for the title, the H1 (except company pages), the first 120 words, one H2 and the meta description, used 4 to 10 times in total and never stuffed. The home page owns "packers and movers in Mumbai" and "packers and movers in Navi Mumbai": no other root page targets those two phrases. Each page has its own angle so that no two pages compete.

| Page | Keyword (checker) | Also cover | What only this page answers |
|---|---|---|---|
| `/services/` | packers and movers services | moving services in Mumbai | Which of the nine services fits which situation, side by side; what is included in each and where one ends and the next begins. A comparison table of all nine. |
| `/home-shifting-services/` | home shifting services | house shifting charges in Mumbai, household shifting | DONE (reference). |
| `/office-relocation-services/` | office relocation services | office shifting services in Mumbai | Planning an office or shop move with no lost working day: timeline, IT and files, labelling by desk, building permissions, weekend and night moves. |
| `/packing-and-unpacking-services/` | packing and unpacking services | packing services cost, packing material | Which material for which item, how fragile and heavy things are packed, packing only (without transport), unpacking. |
| `/car-transport-services/` | car transport services | car transport from Mumbai to Delhi / Bangalore cost | Carrier versus closed container, documents, pre-dispatch checks, inspection report, transit days by city, re-registration rules when the car stays in another state. |
| `/bike-transport-services/` | bike transport | bike transport Mumbai to Pune, bike transfer in Mumbai | How a bike is prepared, packed and secured, documents, fuel, transit days, by truck versus by train (state facts about railway parcel only if you verify them). |
| `/warehouse-and-storage/` | household storage | household storage in Mumbai, household items storage | When storage makes sense (gap between leases, renovation, transfer), what can and cannot be stored, how goods are packed and listed for storage, access and taking goods back. |
| `/tempo-service-in-mumbai/` | tempo service in mumbai | tempo on rent in Mumbai, mini tempo service | Which vehicle for which load (payload, body length), hire rates per trip, labour, light versus heavy vehicle timing rules. |
| `/part-load-transport/` | part load transport | part load transport meaning, part load from Mumbai | What part load is (and is not), how shared loads are priced (weight and volume), transit time compared with a dedicated truck, when to choose it. |
| `/full-truck-load-transport/` | full truck load | full truck load vs part load, FTL capacity | Truck sizes and capacity, when a full truck is cheaper per kg, heavy-vehicle hours and tolls in the Mumbai region, highways out of the region. |
| `/areas-we-serve/` | packers and movers | packers and movers in Thane, Navi Mumbai and Kalyan | How the region splits into Mumbai, Navi Mumbai and Thane-Kalyan for a move, distance from our base, what changes by zone, links to every city page. Do not use "packers and movers in Mumbai" as a heading. |
| `/intercity-transport/` | house shifting from mumbai | packers and movers from Mumbai to other cities | Long-distance home moves: dedicated truck versus shared load, transit days, what changes in packing for a long trip, documents, the 23 routes. Do not use the phrase "intercity packers and movers": it is a competitor's brand name. |
| `/about-us/` | neha logistics | Neha Logistics packers and movers Kalyan | Who we are, where we are, how we work and what we will and will not do. Another business called "Neha Logistics" exists in Jalgaon, so say plainly where this one is (Kalyan East) without naming any other company. |
| `/contact-us/` | neha logistics | Neha Logistics contact number, address | How to reach us, what to send for a quick quote, how to find the office, what happens after you call. |
| `/faq/` | packers and movers | packers and movers charges, questions before shifting | General questions that are not owned by one service page. Where a service page already answers a question, give a short answer here and link to it. No sentence may repeat a service page. |
| `/privacy-policy/` | none | | What data the quote form and WhatsApp collect, why, how long it is kept, who sees it, the visitor's rights. India's Digital Personal Data Protection Act, 2023 is the law to refer to (verify what you cite). |
| `/terms-and-conditions/` | none | | Booking, quotes, what the customer must declare, prohibited items, liability and claims, insurance, payment. Indian law to verify and cite where useful: the Carriage by Road Act, 2007 and its rules, the Consumer Protection Act, 2019. |
| `/cancellation-refund-policy/` | none | | Cancelling and rescheduling, what is refunded and when, how to ask. Keep the existing numbers (they are the owner's to confirm, flag them in your report); a timeline table helps. |
| `/disclaimer/` | none | | Indicative prices, third-party rules and data (traffic police orders, OpenStreetMap distances, photos), no professional advice, external links. |

Policy pages: the content must be real policy, written plainly, specific to this business. 1,400 words is reachable by covering what a customer actually needs (examples, a table of what data is used for what, a table of cancellation windows). If you find you can only reach the count with filler, stop at the honest length and say so in your report.

## Charts and tables

Every chart and table reads data that is true. Allowed sources:

1. The data files: `places.json` (price bands, routes, km, transit), `distances.json` (OSRM road km), `region.json` (truck hours, tolls, with sources), `points.json`.
2. Public facts you verified with a web search, with the source added to the page's `sources` list (`["label", "url"]`). Laws, rules and official figures only from official or reputable sources.
3. Planning figures (for example how many hours packing a 2 BHK takes). Allowed only when labelled in the chart source as a Neha Logistics planning guide, given as ranges, and conservative. List every planning figure you used in your report so the owner can confirm it.

Never invent prices outside `places.json`, customer numbers, ratings, years, crew sizes, guarantees or anything in the "Do not invent" list of the city spec.

**Named blocks** (drawn from the data files, each may be used on ONE root page only, as allocated):

| Token | What it draws | Page |
|---|---|---|
| `{{chart:shift_prices}}` | range chart, home shifting bands by home size | `/services/` |
| `{{chart:vehicle_prices}}` | range chart, vehicle hire bands | `/tempo-service-in-mumbai/` |
| `{{table:vehicles}}` | vehicles, payload, usual job | `/tempo-service-in-mumbai/` |
| `{{chart:truck_hours}}` | police truck hours, all four zones | `/full-truck-load-transport/` |
| `{{chart:routes_km}}` | bar chart, Mumbai to the 23 cities | `/intercity-transport/` |
| `{{table:routes}}` | route table with transit and highway | `/intercity-transport/` |
| `{{chart:areas_km}}` | bar chart, our office to every locality | `/areas-we-serve/` |
| `{{table:shift_prices}}`, `{{table:vehicle_prices}}` | the two price tables | service pages already show these; a hub may use one if it has none |

**Authored blocks**: write your own chart or table as JSON. In a service file they go in a section's `blocks` list; on a hand-written page write `<!--block {JSON}-->` where it should appear.

    {"type": "table", "caption": "...", "cols": ["...", "..."], "rows": [["row heading", "cell", "cell"]], "note": "...", "wrap": [2]}
    {"type": "bars", "title": "...", "sub": "...", "unit": "km", "groups": [{"name": "...", "rows": [["label", 150, "small note", "/link/"]]}], "highlight": ["label"], "source": "Source: ..."}
    {"type": "range", "title": "...", "sub": "...", "money": true, "groups": [{"name": "...", "rows": [["label", 4000, 7000]]}], "source": "..."}
    {"type": "clock", "title": "...", "sub": "...", "hours": [8, 20], "rows": [{"label": "...", "bands": [[9, 12.5, "best", "Packing"]]}], "source": "..."}

Clock band kinds: `ban` (red, not allowed), `watch` (amber), `slow` (grey), `ok` (light blue), `best` (blue). Text inside data strings may use `[label](/path/)` links and `{{updated}}` (today's date). Each chart needs a `source` line that says where the numbers come from. Tables need a `caption`; the first cell of each row is its heading.

## Photos

Every photo in the content is a figure with a caption and a visible credit, and every figure is a photo nobody else uses as a figure on another root page (the checker warns). Prefer real photos of the Mumbai region from Wikimedia Commons (roads, stations, housing, markets, highways) and topical stock photos from Pexels (packing, cartons, cars on carriers, offices).

    python _src/tools/photos.py pexels-search "office desks packed cartons"
    python _src/tools/photos.py pexels-fetch 1234567 office-desks-packed-for-move --crop 3:2
    python _src/tools/photos.py search "Kalyan railway station"          (Wikimedia Commons)
    python _src/tools/photos.py fetch "File:Title.jpg" kalyan-station-east-side --crop 3:2

Open the contact sheet the search saves, then open the saved `-800.webp` before writing alt text and a caption from what you actually see. Do not caption a stock photo as if it were our crew or a Mumbai street when it is not (a Pexels photo of movers is "movers carrying a sofa", not "our team in Thane").

Register each photo in **your own file** `_src/data/images/{page-slug}.json` (one file per page, never edit `images.json` or another page's file):

    {"key-name": {"alt": "8 to 28 words: what is in the picture", "caption": "one sentence that ties the photo to the reader's move, no claims the photo does not show",
                  "credit_label": "2 to 4 words", "width": 1400, "height": 933, "credit": { ...paste the credit block photos.py prints... }}}

Use it with `{"fig": "key-name"}` in a service section's `blocks`, or `{{fig:key-name}}` on a hand-written page (`{{fig:key-name|wide}}` for a 21:9 band, `|tall` for 4:5). The credits section (`{{credits}}`) lists every photo on the page automatically, including the hero. The hero photo of a hand-written page is set in its `.page-hero` style; it may stay, and if you change it, use a registered photo.

AI illustrations in `images.json` (credit `"ai": true`) are labelled "AI-made illustration". Do not use them as figures.

## How to build each kind of page

**Service pages** (`_src/data/services/{slug}.json`, rendered by `kit.service_page`). You own the whole file: rewrite `title`, `description`, `lead`, `facts`, `intro`, `points`, `features`, `options`, `faqs` and so on as needed, and add `sections` and `sources`. A section:

    {"after": "options", "style": "white", "layout": "split", "label": "Side label", "h2": "Heading",
     "lead": "one or two sentences beside the heading",
     "paras": ["paragraph with a [link](/path/)", {"h3": "Sub-heading"}, {"ul": ["item", "item"]}, {"ol": ["step", "step"]}],
     "blocks": [{"fig": "key"}, {"type": "table", ...}, {"chart": "truck_hours"}]}

`after`: intro, features, options (default), prices, how or faq. `style`: paper (default), white, dark; alternate so two sections of the same colour do not touch. `layout`: split (prose left, blocks right), stack (prose in two columns, blocks below in a row; use it for wide tables or two photos). 2 to 3 sections per page is the usual amount. FAQs: 5 to 7, phrased as people type them, answers 30 to 70 words, none repeated on another page.

**Hand-written pages** (`_src/pages/{name}.html`). Keep the `<!--meta-->` block format (`title`, `description`, `og_title` and the rest; add `"sources": [["label", "url"]]` if you cite anything). Build from the kit classes listed in `memory.md` section 5 and the existing page. Use `{{fig:..}}`, `{{chart:..}}`, `{{table:..}}`, `<!--block-->`, `{{quote_section}}`, `{{cta_band}}`, `{{steps}}` and so on. End the page with `{{credits}}` (before a closing `{{quote_section}}` + `<div class="page-end"></div>` if the page ends with the quote panel, otherwise last). For a section with prose and a chart side by side, copy the markup `kit.guide_section` produces (look at the built `home-shifting-services/index.html`, sections `g1-title` and `g2-title`). FAQ items must use `<details class="faq-item">` with `<summary>` and `<div class="faq-a">` exactly as on the existing pages (the FAQ schema is read from that markup).

## On-page and technical SEO checklist

- Title: unique, at most 60 characters, keyword first where natural, ends `| Neha Logistics` when it fits. Meta description: 120 to 160 characters, says what the page gives the reader, no hype, no phone-number stuffing.
- One H1. Headings in order (H2, then H3 inside it). No two H2s the same.
- First paragraph answers the main question directly in 40 to 70 words: AI search and featured snippets quote passages like this.
- Internal links: link the first natural mention of a service, locality (`/packers-and-movers-in-{slug}/`) or hub. Anchor text describes the target ("car transport from Mumbai", "packers and movers in Thane"), never "click here", "read more" or a bare URL. Vary anchors; do not use the exact same anchor to the same page more than twice. Never link a page to itself. Route pages (`/packers-and-movers-mumbai-to-{city}/`) do not exist yet: do not link them.
- External links only in `sources` or the chart source lines, to official or reputable sources. They get `rel="noopener nofollow"` automatically.
- Images: descriptive alt text, file names that describe the photo, width and height set (the tools do this), lazy loading (automatic).
- No hidden text, no keyword lists, no doorway paragraphs that change only a place name, no fake reviews or ratings, no "best", "No. 1", "cheapest", no guarantees.
- Do not touch: `index.html` (home), `kit.py`, `build.py`, `city.py`, the CSS and JS, the partials, `images.json`, city files, and pages that are not yours. If you need a template change, describe it in your report instead.

## Report back

For each page: final word count, errors (must be 0), the warnings you left and why, the keyword placement, the tables, charts and photos you added (with each photo's source), every planning figure and every legal or public fact you stated with its source, and anything the owner must confirm.
