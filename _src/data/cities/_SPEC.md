# City page spec (packers and movers)

One file per locality: `_src/data/cities/{slug}.json` becomes `/packers-and-movers-in-{slug}/`.
`kalyan.json` is the reference. Copy its structure, never its sentences.

Check a file (nothing is written to the site):

    python _src/tools/check_city.py {slug}

Target: 0 errors, every warning looked at, 2,400 to 2,800 content words (aim for 2,600 to 2,780).

## Positioning (changed on 19 Nov 2026)

Neha Logistics is a **packers and movers** company first: home shifting, office and shop relocation, packing and unpacking, car and bike transport, storage. Goods transport (tempo and truck hire, part load, full truck load) is a second line of work and gets a card and a few sentences, not the lead.

Until 19 Nov the site said "transport only, we do not pack". That is reversed. Any sentence saying the customer must pack, or that we only bring a vehicle, has to go. The checker flags these as "left over from the transport-only version".

## Who reads the page

Someone searching "packers and movers in {locality}", "movers and packers in {locality}", "home shifting in {locality}", "house shifting {locality}" or "tempo for shifting in {locality}". Usually a family or a tenant with a moving date, sometimes an office manager. They want to know: what it costs for my home size, how soon, what you pack and how, which vehicle reaches my building, what my society and the traffic police allow, and how to book. Answer those first and in plain words. A paragraph that would read the same with another locality's name swapped in does not belong on the page.

## What makes a page unique

1. Real geography: named roads, junctions, bridges, housing pockets, societies and towers by area, markets, office districts, station sides. Only name what you are sure exists there. Verify anything you are unsure of with a web search before writing it.
2. The road-distance data in `_src/data/distances.json` for that slug (`localities` = other areas, `hubs` = our office, freight points and highway gateways, `far` = Pune and Nashik). Quote real numbers from it. The chart and the table are drawn from the same file.
3. The traffic zone rules in `_src/data/region.json` (`zones[zone].summary`, `tolls.summary`, `other_facts`). State the rule exactly as written there. If you verify a newer or more local rule, add its source to `"sources"` as `["label", "url"]`.
4. Local judgement: which vehicle reaches which pocket, which hours work, what the societies there usually require (goods-lift booking, shifting hours, move-in forms), which crossing to avoid.

## Facts you may state about Neha Logistics (nothing else)

- Office: Shop No. 2, Jai Malhar Darshan, Malangad Road, Dwarli Gaon, Kalyan East 421306. Phones 92032 09423 and 88287 85358. WhatsApp on the first number. Crews and vehicles start from this base. The road distance from it is in `distances.json` under `hubs.office`.
- Services: home shifting (1 RK to 3 BHK and bigger), office and shop relocation, packing and unpacking, loading and unloading, car transport (carrier or closed container), bike transport (upright, strapped), storage for days or months, intercity moves. Also goods transport: tempo and truck hire with driver, part load, full truck load.
- Packing: the crew brings cartons, bubble wrap, stretch film and blankets. Packing is room by room with a label on every carton. Fragile items are packed separately. Material for a normal household is included in the quote. Wooden crating is quoted separately on request. Unpacking is done on request.
- Dismantling and refitting of standard beds and wardrobes is included in the quote when the customer asks at booking. We do not do electrical or plumbing work (AC, geyser, water purifier, gas): the customer's own technician does that.
- The customer keeps cash, jewellery, documents and medicines. Gas cylinders, fuel and flammable items do not go in the truck.
- Vehicles: mini tempo (Tata Ace), pickup (Bolero / Dost), 14 ft truck, 19 to 20 ft truck, closed containers up to 32 ft.
- Quote: written, from an item list, photos or a video call, before booking. A lorry receipt (LR) and an item list travel with the goods. Goods-in-transit insurance is optional. Payment by cash, UPI or bank transfer. Booking 7 days a week.
- Short-notice moves are possible when a crew and vehicle are free. Three or four days of notice is comfortable, a week at month end.
- Prices: only the bands in `places.json`. `shift_prices.rows` for moves by home size (1 RK, 1 BHK, 2 BHK, 3 BHK; column 1 = local move in the same belt, column 2 = across the Mumbai region, column 3 = Pune / Nashik) and `prices.rows` for vehicle-only hire. Never invent a figure. Always call them indicative.

Do not invent: crew size or names, years in business, number of moves or customers, reviews, awards, "trained", "verified" or "background-checked" staff, GPS tracking, guarantees, damage-free or on-time promises, delivery-time promises, discounts, tie-ups, a branch in the locality, AC or carpentry services, pet or plant moving, international moving.

## Voice (the humanizer rules, applied while writing)

- Plain, specific, first person plural. Short and long sentences mixed. Use "is", "are", "has".
- No em dashes or en dashes anywhere. Write "6 to 11 am". Straight quotes only.
- No "not just X but Y", no "more than just", no contrast that knocks down a claim nobody made.
- No one-line closers that restate the paragraph. No rhetorical questions in body text. No "Whether you need X or Y".
- No lists of three by reflex. Two items or four are fine when that is what there is.
- No sales or AI vocabulary (the checker has the list): stress-free, seamless, hassle-free, bustling, vibrant, crucial, robust, comprehensive, tailored, ensure, trusted, like our own, and so on.
- No inflated significance ("plays a key role", "a major hub of"). Say what the place is and who moves there.
- Use the main phrase "packers and movers in {Name}" where it reads naturally: title, H1, the answer paragraph, one H2 or the FAQ heading, one FAQ. Nine uses at most on the page. Do not bold it and do not repeat it in consecutive sentences.
- Every sentence adds something the reader did not have. If a section runs short, add a real local detail, not padding.

## Fields

Authored strings are plain text. The only markup is a link: `[label](/path/)`. Use 6 or more in-text links per page to service pages (`/home-shifting-services/`, `/office-relocation-services/`, `/packing-and-unpacking-services/`, `/car-transport-services/`, `/bike-transport-services/`, `/warehouse-and-storage/`, `/tempo-service-in-mumbai/`, `/part-load-transport/`, `/full-truck-load-transport/`), nearby city pages (`/packers-and-movers-in-{slug}/`), `/intercity-transport/`, `/areas-we-serve/`, `/faq/`, `/contact-us/`.

| Field | What goes in it |
|---|---|
| `slug`, `name`, `zone` | Must match `points.json` and `region.json` (`locality_zones`). The belapur slug's name is "CBD Belapur". |
| `updated` | `2026-11-19` |
| `title` | Max 60 characters. Starts "Packers and Movers in {Name}". |
| `description` | 120 to 160 characters. What you get and where, no hype. |
| `h1` | `["Packers and Movers", "in {Name}"]` |
| `lead` | 30 to 40 words under the H1. Include "home shifting in {Name}" here or in the intro. |
| `facts` | 3 short hero pills. One should be local (a distance or a road). |
| `quote_option` | `"Local household"` unless the locality is mainly offices (`"Office / shop shifting"`). |
| `intro_h2`, `answer`, `intro` | `intro_h2` can carry "movers and packers in {Name}". `answer` is a 50 to 70 word direct answer containing "packers and movers in {Name}": who, what we do, from where, a starting price for a 1 BHK. `intro` is 2 or 3 paragraphs about the place and who moves there. |
| `glance` | 4 or 5 `[label, value]` rows (services, a local price, vehicles, truck hours, a local fact). The base-distance row is added automatically. |
| `moves` | `h2`, `text`, 5 or 6 `[title, text]` cards: the kinds of move that really happen in this locality. Household first. One card may cover goods transport for the local market or industrial area. |
| `access` | `h2`, `lead`, 2 `paras`, 4 to 6 `areas` as `[sub-area name, note]`. Roads in and out, lanes, gates, society rules, bottlenecks. |
| `clock` | `h2`, `lead`, 1 to 3 `rows` of your own, 2 or 3 `paras`. The police row for the zone is added automatically. Band = `[from_hour, to_hour, kind, label]`, hours 0 to 24 (use .5 for half hours), kinds: `slow`, `ok`, `best`. Labels show only on bands 3 hours or longer. A row for typical society shifting hours is useful. |
| `fit` | `h2`, 2 `paras`, 3 or 4 `cols` (real local situations), 5 `rows` (mini tempo, pickup, 14 ft, 19 to 20 ft, 32 ft), each a list of codes: `y`, `t`, `n`, or with a note of at most 16 characters such as `t:after 9 pm`. Say which home size each vehicle suits in the paragraphs. |
| `distance` | `h2`, `lead`, 2 or 3 `paras` that read the chart for the reader: nearby areas first, then highways for intercity moves, then freight points in one short paragraph. Optional `hubs`: up to 5 hub keys for the freight group (default bhiwandi, apmc, jnpa, cargo, nmia). |
| `trips` | `rows`: 6 to 8 keys for moves people really make from here. Mostly locality slugs, then `pune` and `nashik`. The table shows shifting charges by home size. |
| `pricing` | `h2` (for example "Packers and Movers Charges in {Name}"), `lead`, 2 `paras`, exactly 4 `drivers` as `[title, text]`: what moves the price here (volume, floor and lift, date, access, tolls on this locality's routes). |
| `services` | `h2`, `text`, 6 `items` as `[service-slug, one local sentence]`, exactly these six: home-shifting-services, office-relocation-services, packing-and-unpacking-services, car-transport-services, bike-transport-services, warehouse-and-storage. A line linking the three goods-transport services is added automatically. |
| `outstation` | `h2`, 2 `paras`, 5 to 7 `routes` (slugs from `places.json`). Which highway a truck takes from here, how far the gateway is, dedicated truck versus shared load. |
| `checklist` | `h2`, `text`, 5 or 6 `items`: addresses with a local landmark, home size and big items, floor and lift, lane and stopping point, society hours and forms, dismantling, unpacking or insurance. |
| `faq_h2`, `faqs` | 7 or 8 `[question, answer]`. Questions as people type them. Cover: charges by home size, short notice, packing material, truck timing rules, no-lift or society rules, tempo-only hire, and one or two questions only this locality would raise. |
| `nearby`, `nearby_text` | 5 to 7 locality slugs, nearest first, and one or two sentences. These also form the first group of the distance chart. |
| `images` | `hero` plus at least two of `intro`, `access`, `check`. See below. |
| `sources` | Optional extra `[label, url]` pairs for facts you verified online. |

## Converting a page written before the change

Most pages were written for the transport-only site. The local research in them (roads, lanes, sub-areas, timing rules, vehicle fit, distances, photos) is still right and should be kept. Run the checker first: its errors list what must change.

Rewrite: `title`, `description`, `h1`, `lead`, `facts`, `quote_option`, `intro_h2`, `answer`, the parts of `intro` about the work, `glance`, `moves` (household first), `pricing` (all of it), `services` (the six slugs above), `checklist`, most of `faqs`, `trips.rows` (moves people make, not cargo runs), the `distance` paragraphs (nearby areas and highways first), `outstation` wording (moves, not consignments), `nearby_text`, and every link (`/transport-services-in-…/` is now `/packers-and-movers-in-…/`).

Keep and lightly adjust: `access`, `clock`, `fit`, photo captions. Change "load" or "consignment" to "move" or "home" where the sentence is about a household. Remove `distance.hide` if present.

Then read the whole page once as a family about to move from that locality. Anything that still talks only to a shipper of cartons should be turned around or cut.

## Photos

    python _src/tools/photos.py cat "Airoli"
    python _src/tools/photos.py search "Airoli bridge"
    python _src/tools/photos.py fetch "File:Title.jpg" airoli-thane-creek-bridge --crop 3:2

- Real photos of the locality from Wikimedia Commons (CC BY, CC BY-SA, CC0, public domain). Open the contact sheet, then open the saved `-800.webp`, and only then write the alt text and caption from what you see.
- Good subjects: residential streets and towers, roads, bridges, flyovers, stations, markets, skylines, landmarks at a junction. Skip portraits, maps, logos, architect renderings, photos with a large watermark, and photos under about 1400 px wide.
- Crops: `hero` 16:10 (it sits behind dark text, so pick a calm, wide scene), `intro` 21:9, `access` 3:2, `check` 4:5. Use `--box` to cut out a watermark or hoarding.
- File name: `{slug}-{what-it-shows}`, lower case with hyphens. Several pages already have photos saved in `assets/img/` under their slug but no `images` block in the JSON. For those, look at the saved files and fetch them again by title only if you need the credit data (the tool prints it).
- `alt`: 8 to 28 words, what is in the picture. `caption`: one or two sentences that tie the place to moving or to the roads, without claiming anything the photo does not show. `credit_label`: 2 to 4 words for the credits list.
- If Commons has nothing usable for a slot, leave the slot out (keep `hero` plus two).
- Paste the credit block the tool prints. Never edit author, licence or source. Wikimedia rate-limits bursts: if the tool reports HTTP 429, wait a minute and retry.
