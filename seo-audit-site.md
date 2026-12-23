## SEO Audit Report

**Site**: onlineautopartscart.com
**Date**: 23 December 2026
**Pages Analyzed**: 379 (299 non-product pages from the sitemaps plus 80 randomly sampled products), with `/shop/` checked separately, out of 6,443 URLs in the sitemaps
**Overall Score**: 56/100 (needs significant work)

The score is a judgement, not a tool reading. The score is from before any fixes. Search Console and traffic data were not available, so this covers what is wrong on the site, not how it currently ranks.

### Critical Issues (must fix)

- [x] **FIXED 23 December 2026: all 130 vehicle pagination links now work.** As found: **every "page 2" link on brand and model pages is a 404.** All 74 such links found return "Page not found", across 42 pages. Pagination works on generation pages (56 of 56), categories (66 of 66) and `/brand/` pages (44 of 44). Example: https://onlineautopartscart.com/vehicles/bmw/page/2/, where the page links on to page 74.
  - Cause: `wp-content/plugins/oapc-core/includes/routes.php:24-31`. The general three- and four-part rules sit above the pagination rules, so `/vehicles/ford/page/2/` is read as model "page", generation "2".
  - Fix applied: pagination rules now come first, and the plugin refreshes its URL rules once by itself.
  - Still open, minor: vehicle page numbers past the end, such as `/vehicles/bmw/7-series/g11/page/99/`, return 200 instead of 404. Nothing found links to them.
- [ ] **Two legal pages are live with unfilled template text.** Both show visitors "Site owner: replace the bracketed placeholders on this page... before you publish it."
  - https://onlineautopartscart.com/privacy-policy/ : date, business name, registered address, three retention periods
  - https://onlineautopartscart.com/terms-and-conditions/ : date, business name, quotation validity, court city
- [ ] **6,141 of 6,142 products have no photo.** They show an "Awaiting product image" placeholder. That rules them out of image results and weakens every product page.
- [ ] **3,890 of 6,142 products have no price.** In the sample, unpriced products carried no Product structured data (30 of 80 had it), so they cannot earn price and stock details in Google results.
- [ ] **67 of 244 vehicle pages are empty but indexable and in the sitemap.** They say "We have not published parts...". Eleven are whole brands: MINI, Lexus, Maserati, Bentley, Rolls-Royce, Ferrari, Lamborghini, Aston Martin, McLaren, Lotus and Kia. 55 of the 67 have descriptions starting "Buy...".
  - **Kia fixed 23 December 2026.** None of its 56 products names a car model, so no fitment could be recorded. `/vehicles/kia/` now lists all 56 and asks customers to confirm the model. No fitment was claimed.
  - Still open: 66 empty pages. Noindex them until they have parts or useful content.
- [x] **FIXED 23 December 2026: products missing from their brand's car page.** The full count was 369 once Mercedes-Benz (55) and BMW (7) were included. 346 now appear in a separate "confirm your model first" section across 18 brands. The other 23 carried the wrong brand; they were corrected the same day and now appear under the right one (list at the end).

### Warnings (should fix)

- [ ] **Two competing pages per brand.** All 26 `/brand/` pages (e.g. `/brand/bmw/`) overlap with `/vehicles/` pages. The `/brand/` ones have no meta description and default titles such as "Isuzu Archives". Keep `/vehicles/` as the main version and noindex or redirect `/brand/`, but only after pagination and Kia are fixed.
- [ ] **Unreliable prices are live.** 608 products are listed for checking in `suspicious-prices.xlsx`, and priced products feed those prices to Google.
- [ ] **Vehicle pages are thin.** Median 101 words on model pages, mostly product names.
- [ ] **Messy product names.** For example "Renault PULSE FASCIA - FR BMPR, NO". Titles on many of these are cut mid-word: "Buy Car Spare Parts Onl". 66 products share a name with another product.
- [ ] **Product text is templated.** Two sampled product pages typically share 59% of their wording, including common page blocks.
- [ ] **144 vehicle URLs and `/shop/` are listed in two sitemaps.** Harmless for ranking, but it muddies Search Console reports.
- [ ] **Pages are not cached.** Every page tested was built from scratch (`x-hcdn-cache-status: DYNAMIC`), with a first response of about 0.55 to 1.15 seconds.
- [ ] **WhatsApp price buttons are hard to read.** White on light green has a contrast of 1.98:1; the minimum is 4.5:1.
- [ ] **Payment wording conflicts.** Cash on delivery is the only method the store reports, but the FAQ, shipping and terms pages never mention it, and product pages talk about "cleared payment".

### Opportunities (nice to have)

- [ ] Link to `/oem-part-number-search/`: no crawled page links to it.
- [ ] Lengthen the 100 vehicle-page descriptions that are under 120 characters.
- [ ] Nine style and script files block first display. On a simulated slow phone, main content appeared in 2.2 to 3.7 seconds (one run per page; Google's "good" limit is 2.5).
- [ ] Add width and height to the main product image. No visible layout shift was measured, so this is low priority.
- [ ] Menus put over 100 links on every page. Acceptable for a store, but worth trimming.
- [ ] Shorten the homepage title (over 60 characters) and rename the "Shop" heading to describe the products.
- [ ] Fix two skipped heading levels: `/request-a-spare-part/` and `/service-kit-builder/`.
- [ ] Use "Online Auto Parts Cart" in the site's organization data instead of "Onlineautopartscart".
- [ ] Remove the one-time "Content Installer" plugin; its own description says to delete it after use.

### Passing

- robots.txt and sitemaps are present and block nothing important
- Every page has a self-referencing canonical, one H1, a mobile viewport and social sharing tags
- No duplicate titles or descriptions across the pages crawled
- Cart, account, search and tag pages are correctly set to noindex
- Missing pages return a real 404
- Every image has alt text; breadcrumb data is present on every page
- No sideways scrolling, unlabelled form fields or script errors on the five mobile pages tested; page weight 244 to 486 KB
- No broken links in a sample of 120 other internal links; all category and `/brand/` pagination works

### Fix order

1. ~~Pagination rule~~ (done)
2. Legal page details (needs your business information)
3. ~~Kia, Honda and other missing products~~ (done); ~~correct the 23 wrong brands~~ (done), then noindex the empty vehicle pages
4. Prices, then photos, starting with the parts you most want to sell
5. `/brand/` duplicates, page caching and button contrast

### Method and limits

- Product findings on titles, structured data and wording come from a random sample of about 80; photo and price counts cover the whole catalogue.
- Speed was measured in a lab, not from real visitors.
- The http-to-https redirect could not be tested from here.
- Backlinks, rankings and actual Google indexing were not checked.

### Products that were under the wrong brand (FIXED 23 December 2026)

Brand, name, descriptions, tag, Make attribute, search title and search description were corrected, judged from the car named in the title. Web addresses, SKUs, prices, stock and categories were not changed. The old values are saved in the site option `oapc_core_rebrand_backup`.

| ID | Old name | Correct brand |
|---|---|---|
| 6041 | Mercedes-Benz 320LD G28 SALOON LCI FR BRAKE PAD SENSOR | BMW |
| 6042 | Mercedes-Benz 320LD G28 SALOON LCI FR BRAKE PAD SET | BMW |
| 6127 | Mercedes-Benz X1 E84 ADJUSTER WITH BEARING | BMW |
| 6128 | Mercedes-Benz X1 E84 FAN BELT | BMW |
| 6129 | Mercedes-Benz X1 E84 IDLER BEARING | BMW |
| 6125 | Mercedes-Benz TRIBER FUSE BOX BODY | Renault |
| 6144 | Nissan KIGER MIRROR OTR | Renault |
| 6145 | Nissan KIGER PAD-FR BRAKE | Renault |
| 6146 | Nissan KIGER ROD ASSY – TORQUE | Renault |
| 6147 | Nissan KWID FIN – FR FOG LAMP | Renault |
| 6189 | Nissan PULSE LAMP ASSY – HEAD, RH | Renault |
| 6204 | Nissan TRIBER FRONT GRILL | Renault |
| 5374 | Ford ALCAZAR 1ST GEN 2.0L PIECE-FR FOG LAMP NO.1 RH | Hyundai |
| 5375 | Ford ALCAZAR 1ST GEN 2.0L PIECE-FR FOG LAMP NO.1,LH | Hyundai |
| 5531 | Ford MAGNITE BRACKET-FRONT B | Nissan |
| 5532 | Ford MAGNITE FASCIA FR BUMPER | Nissan |
| 6265 | Renault KICKS CLUTCH SET | Nissan |
| 6266 | Renault KICKS CLUTCH SLAVE CYLINDER | Nissan |
| 6377 | Renault MAGNITE 1.0L INSULATOR ASSY – STRUT MOUNTING | Nissan |
| 6539 | Tata Motors INNOVA CRYSTA SEAL FENDER COWL LH | Toyota |
| 6607 | Toyota EECO RADIATOR-ASSY | Maruti Suzuki |
| 6758 | Volkswagen RAPID 1ST GEN F/L 1.5L MOUNTING FOR MAIN BEAM HEADL. R/H | Skoda |
| 6759 | Volkswagen RAPID SILL TRIM STRIP | Skoda |

Also fixed: 7 Datsun parts (IDs 6137 to 6143) were moved from Nissan to Datsun, and "Nissan DATSUN" in their names became "Datsun". Old values are in the site option `oapc_core_rebrand_backup_datsun`.
