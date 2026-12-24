# On-Page SEO Audit: https://vrikshaangan.in/

**Target query:** buy plants online (the focus keyword already set in Yoast for this page)
**Page role:** Commercial (store homepage)
**Audit date:** 2026-12-24
**Method:** live HTML, rendered mobile and desktop views, WordPress/Yoast data, and a request to all 160 internal URLs linked from the page

---

## Summary

The technical base is sound: indexable, self-canonical, one H1, valid schema, no broken links. The shop behind it is not ready. Not one product has a photo, 62 of the 100 store category pages linked from the homepage are empty, and the Contact page shows an unfinished admin message to the public. Fix those three before touching a title tag.

**Overall score:** Needs work

| Dimension | Score | One-line note |
|---|---|---|
| Title tag | Needs work | Query leads, but 80 characters; `/plants/` targets the same phrase |
| Meta description | Needs work | Good content, 164 characters, slightly long |
| Header structure | Needs work | One good H1, but 34 product names are H2s |
| Body content | Needs work | Good FAQs; copy promises stock the store lacks; no customer proof |
| Internal links | Fail | No broken links, but 62 lead to empty categories |
| Images and media | Fail | 34 of 37 images are the same placeholder |
| URL slug | Pass | Clean root URL; `www` redirects with a 301 |
| On-page schema | Needs work | Valid, but the address is incomplete and entities are not joined |

---

## Critical fixes

### 1. No product has a photo
- **Current:** 34 of the 37 homepage images are `placeholder.svg` with empty alt text. The hero is a drawing. All 50 product pages also use the placeholder.
- **Problem:** Nobody pays ₹939 for a grafted mango they cannot see. There is also nothing for Google Images or product results to show.
- **Fix:** Photograph the real stock. Start with the 25 distinct products on the homepage, then the other 25. Use WebP, a filename such as `mango-alphonso-grafted-plant.webp`, and alt text such as "Grafted Alphonso mango plant in nursery bag". Replace the hero with a real nursery photo.

### 2. 62 linked category pages are empty
- **Current:** 62 of 100 linked store category pages say "No products were found". Five are tiles in the page body: Herbs and Vegetable Plants, Grow Bags, Gardening Tools, Plant Fertilizers, Watering Equipment. The rest are in the navigation.
- **Problem:** Shoppers hit dead ends, and Google is sent to dozens of thin, indexable pages. The sitemap already leaves these pages out, but the links and `index` tags contradict it.
- **Fix:** Remove the five tiles and hide empty categories from the menu until stocked. Set them to `noindex, follow` meanwhile, and reverse both when products go live.

### 3. The Contact page shows an admin instruction
- **Current:** Under "Nursery", visitors read "Add your nursery address in Vrikshaangan > Settings".
- **Problem:** It undercuts the homepage's "one of the largest nurseries in Delhi" claim. This is off the homepage, but it damages trust in every order.
- **Fix:** Enter the real address in the theme settings. Use the same address in the schema and Google Business Profile.

---

## Important fixes

### 1. The homepage competes with `/plants/`
- **Current:** The homepage title starts "Buy Plants Online in India". The `/plants/` title is "Buy Plants Online in India | Vrikshaangan".
- **Problem:** Two of your own pages target one query.
- **Fix:** Keep the query on the homepage and retitle `/plants/` (draft below).

### 2. Title is too long
- **Current:** 80 characters, so the brand is likely to be cut off.
- **Fix:** Use the 49-character draft below.

### 3. Copy promises products you do not list
- **Current:** The text offers aloe vera, giloy, grow bags, vermicompost, organic fertilisers and tools. The matching categories are empty.
- **Problem:** The page does not deliver what it says.
- **Fix:** Stock them or cut them. Do the same with "one of the largest nurseries in Delhi": back it with acreage, plant count or years in business, or drop it. The store lists 50 products.

### 4. No customer proof
- **Current:** The testimonials, projects, blog and Instagram sections are placed on the page but output nothing. The blog has no posts.
- **Fix:** Collect genuine reviews from real orders and add photos of finished garden projects. Never invent them. Publish the first few care guides and link them to matching products.

### 5. Product names are H2s
- **Current:** 52 H2s, of which 34 are product cards, many repeated. They sit level with section titles such as "Best Selling Plants".
- **Fix:** Output product card titles as H3 in the theme's WooCommerce loop. The footer headings can stop being H2s too.

### 6. Schema address and entities
- **Current:** `GardenStore` has only "New Delhi, 110001" with no street, opening hours or price range. It is not linked to Yoast's `Organization`.
- **Fix:** Add `streetAddress`, the correct postcode, `openingHours` and `priceRange`. Point both blocks at one `@id`. Leave the street out if customers cannot visit.

### 7. No social sharing image
- **Current:** `og:image` is missing, though the Twitter card asks for a large image.
- **Fix:** Add a 1200 x 630 nursery photo in Yoast. This matters for WhatsApp, which is your main contact channel.

---

## Nice-to-have polish

- Cut repeats: the Winter Sowing block repeats eight products already shown above it. Your own FAQ says winter vegetables are sown September to November, so switch this block to the February to April range.
- The mobile page is about 17,600 pixels tall. Removing repeats fixes much of that.
- "Learn more" is used for eight service links. Use "Book a maali", "See terrace gardens" and so on.
- Set the site language to `en-IN` instead of `en-US`.
- The Shop page has the title "Shop - Vrikshaangan" and no description.
- Keep the FAQ content for readers, but do not count on FAQ rich results from its schema. Google restricted those to a narrow set of sites.

---

## Drafted replacements

### Title tag
> **Current:** Buy Plants Online in India | Plants, Seeds & Gardening Essentials | Vrikshaangan (80)
> **Proposed:** Buy Plants & Seeds Online in India | Vrikshaangan (49)

### Meta description
> **Current:** Buy indoor, outdoor, flowering, fruit and medicinal plants, seeds and gardening essentials online from one of Delhi's largest nurseries. Safe delivery across India. (164)
> **Proposed:** Buy plants online from our Delhi nursery: indoor, flowering, fruit and tulsi plants, plus seeds and potting mix. Packed with care and delivered across India. (157)

### H1
> **Keep:** Buy Plants, Seeds and Gardening Essentials Online

### `/plants/` title
> **Current:** Buy Plants Online in India | Vrikshaangan
> **Proposed:** Live Plants for Home, Balcony & Garden | Vrikshaangan (53)

### Header outline
```
H1: Buy Plants, Seeds and Gardening Essentials Online
  H2: Shop by Category
  H2: Best Selling Plants
    H3: [product names]
  H2: Shop Vegetable Seeds
    H3: [product names]
  H2: Shop Flower Seeds
    H3: [product names]
  H2: Why Choose Vrikshaangan?
  H2: Our Gardening Services
  H2: Customer Reviews (once you have real ones)
  H2: Buy Plants Online in India from a Trusted Delhi Nursery
  H2: Frequently Asked Questions
```

### URL
No change. No redirect required.

---

## Implementation notes

- Titles, descriptions and the sharing image are Yoast fields on page ID 9.
- The five empty tiles come from the `slugs` lists in the two `[vrk_categories]` shortcodes on page 9.
- Product heading level and the `GardenStore` block come from the custom theme, so back up the theme before editing.

## Not checked

- Search Console rankings, clicks and indexing
- Core Web Vitals field data
- Search volume and competitor depth for the target query

## Verify after deploy

- [ ] New title and description appear in the page source
- [ ] No linked category says "No products were found"
- [ ] Contact page shows the real address
- [ ] Every product has a photo and alt text
- [ ] Schema passes Google's Rich Results Test
