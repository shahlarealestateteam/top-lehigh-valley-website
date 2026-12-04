# Top Lehigh Valley Homes — Website Spec

Custom-coded (HTML/CSS/JS, no WordPress) website for **Shahla Davies, MBA, REALTOR®**,
eXp Realty | The Eric T. Neith Team, at **toplehighvalleyhomes.com**.

## Hosting / workflow
- Code lives in GitHub repo `shahlarealestateteam/top-lehigh-valley-website` (branch: `main`).
- Hostinger (PHP/HTML web hosting) auto-deploys the repo into `public_html` on every push
  (hPanel → Advanced → GIT + Auto Deployment webhook).
- Domain: toplehighvalleyhomes.com (currently on the BoldTrail agent site). Point DNS to Hostinger only at launch.
- Photos come from the Google Drive folder **SHAHLA PHOTOS**.
- Shahla requests changes as prompts; Claude edits the source, rebuilds, commits to GitHub, and the site updates.
- Pages are generated from `_src/` by `python3 build.py`. Edit `_src/`, never the generated `.html` files.

## Contact & compliance (must appear site-wide)
- Shahla Davies, MBA, REALTOR® — eXp Realty, LLC | The Eric T. Neith Team
- Cell 484-547-8259 **and** Office 888-397-7352. Whenever the cell number appears, the office number appears too.
- sdavies.realestate@gmail.com
- 1306 Hamilton St, 2nd Floor, Allentown, PA 18102
- Brokerage name and office number in the footer; Equal Housing Opportunity logo; REALTOR® mark.
- Google reviews: https://g.page/r/CYZmOkEJjnH7EBM/review · Google profile: https://share.google/T0n7nGEnEhdpYwefN
- eXp agent site: https://shahladavies.exprealty.com/

## Positioning
A Lehigh Valley native with an MBA (William & Mary) and 22 years in financial services and tech,
including Silicon Valley, who brings business-level strategy, data and calm guidance to life's big moves.
Home base: Nazareth / Upper Nazareth Township.

## Service area
Primary: Nazareth, Easton, Allentown, Bethlehem, the wider Lehigh Valley, PA.
Also serves: the Poconos, Berks County and Bucks County.

## Specialties ("How can I help?" replaces "Find your agent")
Probate & estate sales · Downsizing & 55+ moves · Divorce real estate · VA & military buyers ·
Building lots & land · First-time buyers · Relocation to the Lehigh Valley

## Homepage (top to bottom)
1. Full-screen hero: Shahla portrait, tagline, two buttons: "Search Homes" and "What's My Home Worth?"
2. Results bar: animated stats. Shahla's own numbers (homes sold, sales volume, Google rating)
   are set in `_src/data.py` and stay hidden until filled in. Always shown: 22 years finance & tech, MBA, Lehigh Valley native.
3. "How can I help?" specialty cards
4. Recently sold and under contract homes (manual for now; IDX later)
5. Video spotlight: home tours and market updates (placeholders until videos exist)
6. Credentials and affiliations strip
7. Shahla's story + "Meet Shahla" button
8. Client reviews: link to Google reviews (real reviews only, embed widget later)
9. Lehigh Valley market snapshot (Greater Lehigh Valley REALTORS® figures)
10. Communities grid: Nazareth, Easton, Allentown, Bethlehem
11. FAQ (for SEO, with FAQ schema)
12. Contact form + footer with brokerage disclosure and Equal Housing logo

## Pages
- About: Shahla's story, credentials, The Eric T. Neith Team, reviews, Join eXp, contact
- Buy: buyer process, Search Homes (IDX placeholder)
- Sell: seller process, home valuation form
- Specialties: one section per specialty
- Properties: under contract and sold portfolio
- Communities: Nazareth, Easton, Allentown, Bethlehem (+ Poconos/Berks/Bucks note)
- Resources: market updates, blog, video tours
- Contact, Thank-you, Privacy, 404

## Brand
- Navy/white with gold used sparingly (matches eXp navy and the Top Lehigh Valley Homes gold):
  #0C0F24 dark navy (header, footer, hero overlays), #FFFFFF, #F5F3EF warm off-white (alternating sections),
  #C9A54C muted gold (buttons, stat numbers, thin dividers, icons), text #1A1A1A / #5F6170
- Headings: Cormorant Garamond; body and UI: Manrope (Shahla's brand font)
- Generous white space, thin gold lines, subtle fade-in on scroll, square-ish corners
- Logo: serif "SHAHLA DAVIES" wordmark with gold rule; "Top Lehigh Valley Homes" and eXp logos to be added as files

## Functionality
- Lead forms (contact, home valuation) post to `forms/submit.php`, which emails
  sdavies.realestate@gmail.com and, once an API key is added, creates the lead in Follow Up Boss.
  The API key lives in `fub-config.php` *above* `public_html`, never in the repo.
- Search Homes page and listing blocks built with placeholders so an IDX feed
  (Greater Lehigh Valley REALTORS® MLS via eXp/BoldTrail or another IDX vendor) can be dropped in without a redesign.
- SEO: unique titles and descriptions, RealEstateAgent local-business schema, FAQ schema, sitemap.xml, robots.txt,
  Google Analytics (GA4 ID in `_src/data.py`), Search Console, Google Business Profile link.
- Fully responsive, fast, accessible (alt text, contrast, keyboard focus, reduced-motion support).

## Still needed from Shahla
- Homes sold, sales volume, Google rating and review count
- 3–6 Google reviews she wants featured (copied from Google, with first name + initial)
- Logo files (Top Lehigh Valley Homes badge, eXp, Eric T. Neith Team, signature logo)
- YouTube links for video tours / market updates
- GA4 measurement ID; Follow Up Boss API key (entered on the server, not sent in chat)
- Community photos, or approval for Claude to use free Wikimedia Commons photos
- Final domain choice and when to move it off BoldTrail
