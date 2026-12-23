# On-Page SEO Audit: https://onlineautopartscart.com/

**Target query:** luxury car spare parts online in India (assumed from the live title and tagline; not confirmed by the owner)
**Page role:** Commercial homepage
**Audit date:** 2026-12-23
**Auditor:** Claude

> **Update, 2026-12-23 (after the audit):** The H1, hero paragraph and section headings are now live. The two banner cards are H2, and footer and offer titles are no longer headings. The findings below describe the page before that work. A server-rendered block of eight featured parts is also live. All other fixes are still open, including the 36 vs 19 brand count.
>
> **Correction:** Critical fix 2 assumed product photos and prices were available. A full catalogue scan found 1 of 6,142 products with a photo and 3,890 with no price. The block therefore has no photos yet, and is headed "Featured" because the store has recorded no orders to support "Popular". Some prices also look wrong (BMW 320d G20 cabin filter at Rs 44,999, air filter at Rs 2,599) and need checking.

## Summary

The basics are in place: indexable, correct canonical, good title and meta description, and all 62 internal URLs linked from the page return 200. The weak spots are the H1, which never says what you sell, a homepage that shows no products, and links to 11 brand pages with nothing listed. Fix those first.

**Overall score:** Needs work

| Dimension | Score | Note |
|---|---|---|
| Title tag | Pass | Query leads. 63 characters, so the brand may be cut off |
| Meta description | Pass | 149 characters, specific, names brands |
| Header structure | Fail | H1 has no car, luxury or spare-part term; headings are vague |
| Body content | Needs work | Useful copy and FAQs, but no products and mixed positioning |
| Internal links | Needs work | None broken, but 11 lead to empty brand pages |
| Images and media | Needs work | Logos are fine; no product or part photos |
| URL slug | Pass | Root URL, self-canonical |
| On-page schema | Needs work | Valid types, but inconsistent names and a partial address |

## Critical fixes

### 1. The H1 does not state what the site sells
- **Current:** "The right part, delivered across India."
- **Problem:** It could belong to a washing-machine parts store. The strongest heading on the page omits "luxury", "car" and "spare parts".
- **Fix:** "Luxury Car Spare Parts, Delivered Across India". Move the current line into the small text above it.

### 2. The homepage shows no products
- **Current:** Brand tiles, category tiles and text. No product, price or product photo.
- **Problem:** The catalogue holds thousands of parts, yet buyers and crawlers see none here. Product pages get no direct link from your strongest page.
- **Fix:** Add a "Popular parts" block of 8 to 12 in-stock products with photo, price and part number, across Mercedes-Benz, BMW, Audi and Land Rover. Add it as server-rendered HTML, not JavaScript.

### 3. Eleven linked brand pages list no parts
- **Current:** Aston Martin, Bentley, Ferrari, Kia, Lamborghini, Lexus, Lotus, Maserati, McLaren, MINI and Rolls-Royce are indexable with zero products.
- **Problem:** A visitor who clicks through finds nothing to buy, and Google may treat these as thin pages.
- **Fix:** Add products or genuinely useful sourcing content to the ones you want to rank. Set the rest to noindex until then, and label their tiles "Sourced on request".

## Important fixes

### 1. The positioning contradicts itself
- **Current:** The hero says "European & Luxury Car Specialists" and "14 more marques" (19 total). The counter below says 36. The brand grid includes Maruti Suzuki, Tata, Datsun and Kia.
- **Problem:** The page claims luxury specialism, then dilutes it with 17 other brands.
- **Fix:** Lead with the 19 European and luxury brands. Put the other 17 under "Other makes we supply" and use one consistent number.

### 2. The buying process is unclear
- **Current:** The FAQ says you confirm price on WhatsApp, then send a payment link or bank details. The page also has a cart and a "₹500 off your first order, use it at checkout" offer.
- **Problem:** Buyers cannot tell whether they can simply order online.
- **Fix:** State both routes: buy listed parts at checkout; request a quote for unlisted parts.

### 3. /shop/ competes for the same query
- **Current:** Its title is "Buy Luxury Car Spare Parts Online | Online Auto Parts Cart".
- **Problem:** That is nearly the homepage's title, so the two may compete.
- **Fix:** Retitle it "Shop All Car Parts: Genuine, OEM & Aftermarket".

### 4. Headings are vague
- **Current:** "Pick your marque", "Part categories", "From request to delivery", "Before you order".
- **Problem:** They miss descriptive terms. The two banner cards (H3) also sit wrongly under "Cannot find the part?", and six H2s belong to the footer and the discount offer.
- **Fix:** Use the outline below. Change footer and offer headings to styled text.

### 5. Schema names and address are inconsistent
- **Current:** WebPage name is "Home - Online Auto Parts Cart". Organization and WebSite use "Onlineautopartscart"; the store entry uses "Online Auto Parts Cart". The address stops at "Delhi", though the page mentions Kashmere Gate.
- **Problem:** Mixed brand signals and a weak local signal.
- **Fix:** Set the SEO title in Yoast for page 543 (it is blank). Use "Online Auto Parts Cart" everywhere. Add street address and PIN code only if customers or couriers can use that address.

## Nice-to-have polish

- Replace the Gmail address with one on your own domain; it looks more credible.
- Brand logos appear only through JavaScript. Their blank alt text is fine because the brand name sits beside them.
- The social share image is 1080x1080 but the card type is large landscape. Use 1200x630.
- The ticker's three linked phrases all go to /shop/. Point them to specific pages or remove the links.
- Server response was about 0.63 seconds in three of four requests, with the page uncached at the CDN. Page caching should help.
- Beyond this page: 368 products sit in "Uncategorized", and pages such as About, Contact and FAQ have no meta description in Yoast.

## Drafted replacements

### Title tag
> **Current:** Luxury Car Spare Parts Online in India | Online Auto Parts Cart (63)
> **Proposed:** Keep the wording, but enter it in Yoast so the schema matches.

### Meta description
> **Current:** Buy luxury car spare parts online in India. Genuine, OEM & aftermarket parts for Mercedes-Benz, BMW, Audi, Land Rover & more, delivered across India. (149)
> **Proposed:** Keep.

### H1
> **Current:** The right part, delivered across India.
> **Proposed:** Luxury Car Spare Parts, Delivered Across India

### Hero paragraph
> **Proposed:** Buy genuine, OEM and aftermarket spare parts for Mercedes-Benz, BMW, Audi, Land Rover, Porsche and other European cars. Search by car or OEM number, or send us a photo on WhatsApp and we will confirm price and availability, usually the same working day.

### Header outline
```
H1: Luxury Car Spare Parts, Delivered Across India
  H2: Find Spare Parts for Your Car
  H2: Popular Luxury Car Parts            (new)
  H2: Shop Spare Parts by Car Brand
    H3: European and Luxury Brands
    H3: Other Makes We Supply
  H2: Shop Car Parts by Category
    H3: Engine Parts, Brakes, ... (existing ten)
  H2: Search by OEM Part Number
  H2: How Ordering Works
    H3: (existing four steps)
  H2: Why Buy From an Independent Parts Specialist
    H3: Genuine, OEM & Aftermarket
    H3: Pan-India Delivery
  H2: Can't Find the Part?
  H2: Luxury Car Parts: Common Questions
```

## Implementation notes

- Page 543 stores only the two banner cards. The H1, hero, brand grid and FAQs come from the theme or a plugin, so editing the page in WordPress will not change them.
- Not checked: rankings, search volume, competitors, Core Web Vitals, inbound links from other pages, Google's Rich Results Test, and whether the www and http versions redirect.

## Verify after deploy

- [ ] One H1, matching the proposed text, in the page source
- [ ] Product block present in the page source
- [ ] Schema names consistent and valid in the Rich Results Test
- [ ] Empty brand pages filled or set to noindex, and noindexed ones out of the sitemap
- [ ] Caches cleared
