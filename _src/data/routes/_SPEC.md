# Route page spec (packers and movers, Mumbai to a city)

One file per route: `_src/data/routes/{slug}.json` becomes `/packers-and-movers-mumbai-to-{slug}/`. The slug must be a route in `places.json` (`routes`). Photos go in `_src/data/images/route-{slug}.json`.

**Reference page, finished:** `pune.json` (built page: `packers-and-movers-mumbai-to-pune/index.html`, photos in `_src/data/images/route-pune.json`). Copy its structure, never its sentences.

Read first: this file, then `_src/pages/_ROOT_SPEC.md` (sections "Charts and tables", "Photos", "On-page and technical SEO checklist"), then `_src/data/cities/_SPEC.md` (sections "Positioning", "Facts you may state about Neha Logistics", "Voice"). Those rules apply here word for word.

## Steps for each route

1. Write `dest` (`["City (area)", lat, lon]`, a central point of the destination city) and 1 to 4 `waypoints` (`[["name", lat, lon], ...]`) on the usual highway from `places.json`, in driving order. Pick places a driver would name: the highway entry (Kalamboli for the Expressway, Padgha for the Nashik highway, Palaspe Phata for the Mumbai-Goa highway, Fountain Hotel junction for NH48 north; coordinates are in `points.json` hubs), then towns on the way. Check every coordinate with a web search or OpenStreetMap; a wrong point gives a wrong chart.
2. Run `python _src/tools/route_km.py {slug}`. It writes `_src/data/route_km/{slug}.json` (OSRM on OpenStreetMap): distance and drive time from six starting points, and the km between waypoints. Read the result: the total should be near the `places.json` km (it starts from Kalyan East, so it differs a little). If a leg looks wrong (a detour), fix the waypoint and run again.
3. Write the page fields, fetch and register the photos, then `python _src/tools/check_root.py {slug} --sections` until 0 errors, 1,400 to 1,600 words (aim 1,480 to 1,580).
4. `python _src/build.py`, then look at the page (screenshot tool in `_ROOT_SPEC.md`) at desktop and 390 px width.

Pass the bare slug to the checker (`check_root.py goa`). `check_root.py routes` checks every route page that exists.

## Who reads the page and what they want

Someone searching "packers and movers Mumbai to {City}", "packers and movers from Mumbai to {City}", "house shifting from Mumbai to {City}", "Mumbai to {City} packers and movers cost" or "... charges". They are moving a home (sometimes an office, a car or a bike) over a long distance and want: how it works, how long it takes, what decides the cost, how goods are protected on this road, what changes at the other end, and what papers they need.

## Prices (the owner's decision, 20 Nov 2026)

Only Pune and Nashik have owner price bands (`places.json` `shift_prices`, column 3). Those two pages use `{"route": "prices"}`. **Every other route states no rupee figure for the move.** Instead, explain honestly what makes up the cost on this route (distance and the truck's return, dedicated versus shared, packing for the distance, tolls on this highway, GST, optional transit insurance) and ask for a written quote. The bike row in `prices` (`Mumbai to Pune / Nashik` column) may not be stretched to other cities. Do not write "affordable", "best price" or similar.

## What makes each route page unique

A paragraph that would read the same with another city's name swapped in does not belong on the page. Each page needs things only true for that route:

- **The road**: the highway(s) by name, the ghats or difficult stretches, state borders crossed, the big towns on the way, where trucks usually halt overnight on long routes. Verify what you name.
- **Distances**: quote the numbers from `route_km/{slug}.json`; the charts draw from the same file.
- **Season and climate**: monsoon on the Konkan and ghat routes, heat on the northern plains in May and June, fog on north Indian highways in December and January. Say how that changes packing or timing.
- **The destination**: how housing there usually works for unloading (towers with service lifts, gated layouts, old city lanes), local heavy-vehicle entry limits if you can verify them with a reliable source (city traffic police notice or a news report), the language crews meet at the other end if it matters.
- **Papers**: for moves outside Maharashtra, vehicle re-registration after 12 months (Motor Vehicles Act section 47; PIB release https://pib.gov.in/PressReleasePage.aspx?PRID=1749764, already verified by us) and that used household goods are exempt from the e-way bill (CGST Rules, rule 138, Annexure entry for used personal and household effects; verify the wording on cbic-gst.gov.in and cite). Inside Maharashtra (Nashik, Alibaug, Pen, Mahad, Amravati, Nagpur) no re-registration is needed.
- **Who moves on this route**, in general terms you can stand behind (jobs, study, family, retirement), never a statistic you cannot source.

Add every outside fact's source to `"sources"` as `["label", "url"]`.

## Fields

| Field | What goes in it |
|---|---|
| `slug`, `name` | `name` is the city as people type it (for `gujarat` the name is "Gujarat" and the page covers Ahmedabad, Vadodara and the state; `dest` is Ahmedabad). |
| `updated` | `2026-11-20` |
| `dest`, `waypoints` | see step 1 |
| `title` | Max 60 characters. `Packers and Movers Mumbai to {City} \| Neha Logistics` where it fits. |
| `description` | 120 to 160 characters. Contains "packers and movers from Mumbai to {City}" or "Mumbai to {City}". |
| `h1` | `["Packers and Movers", "Mumbai to {City}"]` |
| `lead` | 25 to 40 words under the H1. |
| `facts` | 3 hero pills: a distance (from `route_km`), the transit time (`places.json`), one route-specific fact. |
| `hero` | a registered photo key (calm, wide scene of the destination or the road; it sits behind dark text). Fetched with `--crop 16:10`. |
| `quote_option` | `"Domestic household"` |
| `intro_h2` | e.g. "House Shifting From Mumbai to {City}" (carries the secondary phrase). |
| `answer` | 50 to 70 words that answer the search directly and contain "packers and movers" and "Mumbai to {City}": who we are, what we do, the truck, the transit time. No price except on Pune and Nashik. |
| `intro` | 1 or 2 short paragraphs: who moves on this route and what shapes the move. |
| `glance` | 1 to 3 extra `[label, value]` rows (the distance, transit, office distance and highway rows are added automatically). |
| `sections` | 3 or 4 sections, same format as service pages (see `_ROOT_SPEC.md`). Use the route blocks: `{"route": "legs"}` (km along the drive), `{"route": "origins"}` (distance from six starting points), `{"route": "modes"}` (dedicated versus shared table), and `{"route": "prices"}` only on Pune and Nashik. Use `legs` and `origins` and `modes` on every page, plus 2 credited photos as figures (`{"fig": "key"}`). Alternate `style` (white, paper) so two sections of the same colour do not touch. |
| `faq_h2`, `faqs` | 4 or 5 questions as people type them for this route (cost, days, a car or bike, papers, the road or the weather). Answers 30 to 70 words, unique to this page. |
| `related`, `related_text` | optional: 4 route slugs that make sense as "other moves" (default: the 4 of nearest length). |
| `sources` | `[["label", "url"]]` for every outside fact. |

## Linking

At least 10 different internal pages from the content: the city pages for starting areas you mention (`/packers-and-movers-in-{slug}/`), services (`/home-shifting-services/`, `/packing-and-unpacking-services/`, `/car-transport-services/`, `/bike-transport-services/`, `/warehouse-and-storage/`, `/part-load-transport/`, `/full-truck-load-transport/`), `/intercity-transport/`, `/faq/`, `/contact-us/`, and other route pages that exist (`/packers-and-movers-mumbai-to-{slug}/`, check `_src/data/routes/` and `_src/data/route_km/`; Pune is done, others appear as writers finish). Descriptive anchors, no self-links, no exact anchor to the same page more than twice.

## Do not

Invent prices, transit promises beyond `places.json`, tie-ups or branches in the destination city, tracking, guarantees, reviews or numbers of moves. Do not edit `kit.py`, `route.py`, `build.py`, the CSS, the JS, the partials, `images.json`, `places.json`, or another writer's route or photo files. If you need a template change, say so in your report.

## Report back

Per route: word count, errors (0), warnings left and why, the waypoints used and the total km, the photos (source, licence), every outside fact with its source, every planning figure, and anything the owner must confirm.
