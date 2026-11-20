# City page spec

One file per locality: `_src/data/cities/{slug}.json` becomes `/transport-services-in-{slug}/`.
`kalyan.json` is the reference. Copy its structure, never its sentences.

Check a file (nothing is written to the site):

    python _src/tools/check_city.py {slug}

Target: 0 errors, every warning looked at, 2,400 to 2,800 content words (aim for 2,550 to 2,750).

## Who reads the page

Someone searching "transport services in {locality}", "goods transport in {locality}", "tempo service in {locality}" or "truck on hire {locality}". They want to know: can I get a vehicle here, which size, what it costs, how soon, what the rules and timings are, and how to book. Answer those first and in plain words. A paragraph that would read the same with another locality's name swapped in does not belong on the page.

## What makes a page unique

1. Real geography: named roads, junctions, bridges, markets, industrial estates, housing pockets, station sides. Only name what you are sure exists there. Verify anything you are unsure of with a web search before writing it.
2. The road-distance data in `_src/data/distances.json` for that slug (hubs, gateways, other localities, Pune and Nashik). Quote real numbers from it in the text. The chart and the trips table are drawn from the same file automatically.
3. The traffic zone rules in `_src/data/region.json` (`zones[zone].summary`, `tolls.summary`, `other_facts`). State the rule exactly as written there. If you find a newer or more local rule, add its source to `"sources"` as `["label", "url"]` and describe it accurately.
4. Local judgement: which vehicle fits which pocket, which hours work, which crossing to avoid.

## Facts you may state about Neha Logistics (nothing else)

- Office: Shop No. 2, Jai Malhar Darshan, Malangad Road, Dwarli Gaon, Kalyan East 421306. Phones 92032 09423 and 88287 85358. WhatsApp on the first number.
- Vehicles: mini tempo (Tata Ace), pickup (Bolero / Dost), 14 ft truck, 19 to 20 ft truck, closed containers up to 32 ft. Vehicle comes with a driver.
- Services: tempo and truck hire, part load, full truck load, car transport, bike transport, warehouse and storage, intercity transport from the Mumbai region.
- Transport only. We do not pack. Loading labour is added to the quote if the customer asks while booking.
- Written quote before booking. Lorry receipt (LR) with every consignment. Goods-in-transit insurance is optional. Payment by cash, UPI or bank transfer. Booking 7 days a week.
- Same-day vehicles are possible when one is free. A day or two of notice is better.
- Prices: only the bands in `places.json` (`prices.rows`). Never invent a new figure. Always call them indicative.

Do not invent: fleet size, years in business, number of customers, staff names, reviews, awards, GPS tracking, guarantees, delivery-time promises, discounts, tie-ups with named companies, or a local branch in the locality. Our vehicles come from the Kalyan East base. The distance from the base is in `distances.json` under `hubs.office`.

## Voice (the humanizer rules, applied while writing)

- Plain, specific, first person plural. Short and long sentences mixed. Use "is", "are", "has".
- No em dashes or en dashes anywhere. Write "6 to 11 am". Straight quotes only.
- No "not just X but Y", no "more than just", no contrast that knocks down a claim nobody made.
- No one-line closers that restate the paragraph. No rhetorical questions. No "Whether you need X or Y".
- No lists of three by reflex. Two items or four are fine when that is what there is.
- No sales or AI vocabulary (the checker has the list): seamless, hassle-free, bustling, vibrant, crucial, robust, comprehensive, tailored, ensure, and so on.
- No inflated significance ("plays a key role", "a major hub of"). Say what the place is and what moves there.
- Hedge only where the fact is uncertain ("often", "usually", "in recent orders").
- Every sentence adds something the reader did not have. If a section runs short, add a real local detail, not padding.

## Fields

Authored strings are plain text. The only markup is a link: `[label](/path/)`. Use 6 or more in-text links per page to service pages (`/tempo-service-in-mumbai/`, `/part-load-transport/`, `/full-truck-load-transport/`, `/car-transport-services/`, `/bike-transport-services/`, `/warehouse-and-storage/`), nearby city pages (`/transport-services-in-{slug}/`), `/intercity-transport/`, `/areas-we-serve/`, `/faq/`, `/contact-us/`.

| Field | What goes in it |
|---|---|
| `slug`, `name`, `zone` | Must match `points.json` and `region.json` (`locality_zones`). |
| `updated` | `2026-11-19` |
| `title` | Max 60 characters. Starts "Transport Services in {Name}". |
| `description` | 120 to 160 characters. What you get and where, no hype. |
| `h1` | `["Transport Services", "in {Name}"]` |
| `lead` | 30 to 40 words under the H1. Include "goods transport in {Name}" here or in `intro_h2`. |
| `facts` | 3 short hero pills. One should be local (a distance or a road). |
| `quote_option` | One of kit.QUOTE_OPTIONS, the most likely load type here. |
| `intro_h2`, `answer`, `intro` | `answer` is a 50 to 70 word direct answer containing "transport services in {Name}": who, which vehicles, from where, starting price. `intro` is 2 or 3 paragraphs about the place and the work. |
| `glance` | 4 or 5 `[label, value]` rows. The base-distance row is added automatically. |
| `moves` | `h2`, `text`, 5 or 6 `[title, text]` cards: the kinds of load that really move in this locality. |
| `access` | `h2`, `lead`, 2 `paras`, 4 to 6 `areas` as `[sub-area name, note]`. Roads in and out, lanes, gates, bottlenecks. |
| `clock` | `h2`, `lead`, 1 to 3 `rows` of your own, 2 or 3 `paras`. The police row for the zone is added automatically. Band = `[from_hour, to_hour, kind, label]`, hours 0 to 24 (use .5 for half hours), kinds: `slow`, `ok`, `best`. Labels show only on bands 3 hours or longer. |
| `fit` | `h2`, 2 `paras`, 3 or 4 `cols` (real local situations), 5 `rows` (mini tempo, pickup, 14 ft, 19 to 20 ft, 32 ft), each a list of codes: `y`, `t`, `n`, or with a note of at most 16 characters such as `t:after 9 pm`. |
| `distance` | `h2`, `lead`, 2 or 3 `paras` that read the chart for the reader. Optional `hide`: hub keys to leave off the chart. |
| `trips` | `rows`: 6 to 8 keys. Locality slugs, hub keys from `points.json`, `pune`, `nashik`. Pick trips people really make from here. |
| `pricing` | `h2`, `lead`, 2 `paras`, exactly 4 `drivers` as `[title, text]`: what moves the price in this locality (tolls on its routes, access, timing). |
| `services` | `h2`, `text`, 6 `items` as `[service-slug, one local sentence]`, one per service. |
| `outstation` | `h2`, 2 `paras`, 5 to 7 `routes` (slugs from `places.json`). Say which highway a truck takes from here and how far the gateway is. |
| `checklist` | `h2`, `text`, 5 or 6 `items`, with local landmarks as examples. |
| `faq_h2`, `faqs` | 7 or 8 `[question, answer]`. Questions as people type them. Cover cost, same-day, timing rules, labour, household shifting without packing, part load to another city, and one or two questions only this locality would raise. |
| `nearby`, `nearby_text` | 5 to 7 locality slugs, nearest first, and one or two sentences. |
| `images` | `hero` plus at least two of `intro`, `access`, `check`. See below. |
| `sources` | Optional extra `[label, url]` pairs for facts you verified online. |

## Photos

    python _src/tools/photos.py cat "Airoli"
    python _src/tools/photos.py search "Airoli bridge"
    python _src/tools/photos.py fetch "File:Title.jpg" airoli-thane-creek-bridge --crop 3:2

- Real photos of the locality from Wikimedia Commons (CC BY, CC BY-SA, CC0, public domain). Open the contact sheet, then open the saved `-800.webp`, and only then write the alt text and caption from what you see.
- Good subjects: roads, bridges, flyovers, stations, markets, industrial areas, skylines, landmarks at a junction. Skip portraits, maps, logos, architect renderings, photos with a large watermark, and photos under about 1400 px wide.
- Crops: `hero` 16:10 (it sits behind dark text, so pick a calm, wide scene), `intro` 21:9, `access` 3:2, `check` 4:5. Use `--box` to cut out a watermark or hoarding.
- File name: `{slug}-{what-it-shows}`, lower case with hyphens.
- `alt`: 8 to 28 words, what is in the picture. `caption`: one or two sentences that tie the place to transport, without claiming anything the photo does not show. `credit_label`: 2 to 4 words for the credits list.
- If Commons has nothing usable for a slot, leave the slot out (keep `hero` plus two). As a last resort for `hero` or `check`, use `pexels-search` / `pexels-fetch` for a plain Indian truck or road photo, and do not caption it as the locality.
- Paste the credit block the tool prints. Never edit author, licence or source.
