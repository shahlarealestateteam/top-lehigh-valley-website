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
- shahla@toplehighvalleyhomes.com
- 1306 Hamilton St, 2nd Floor, Allentown, PA 18102
- Brokerage name and office number in the footer; Equal Housing Opportunity logo; REALTOR® mark.
- Google reviews: hidden until the Google Business Profile is verified. Leave `google_review` empty in `_src/data.py` to hide the link. To turn it on, set it to https://g.page/r/CYZmOkEJjnH7EBM/review. Google profile: https://share.google/T0n7nGEnEhdpYwefN
- eXp agent site: https://shahladavies.exprealty.com/

## Positioning
A Lehigh Valley native with an MBA (William & Mary) and 22 years in financial services and tech,
including Silicon Valley, who brings business-level strategy, data and calm guidance to life's big moves.
Home: Catasauqua, PA. Market area: the Lehigh Valley.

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
8. Client reviews: Zillow reviews on the page (real reviews only). The Google review button stays hidden until `google_review` is set in `_src/data.py`.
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
- Communities (each with schools + map): Nazareth, Easton, Allentown, Bethlehem, Upper Nazareth Twp, Lower Nazareth Twp, Bath, Palmer Twp, Forks Twp, Bethlehem Twp, the Poconos
- Blog (/blog/): posts are Markdown files in `_src/posts/` (front matter: title, description, date, category, specialty, image). Starter posts: inherited homes, downsizing/55+, divorce, VA loans
- Resource library: articles, printable checklists (executor home sale, downsizing planner), mortgage calculator, market update, YouTube, newsletter sign-up
- Contact, Thank-you, Privacy Policy (`/privacy-policy` and `/privacy-policy.html`), Terms (`/terms` and `/terms.html`, including SMS terms), 404

## Brand (luxury refresh, Dec 2026)
- Palette from Shahla's color board: Rich Navy #001F3F (dark surfaces, with navy-to-blue gradients), Bright Blue #0074D9 (buttons, accents on light),
  Soft Teal #39CCCC (accents on dark: headline italics, stat numbers), Vibrant Orange #FF851B (fine accents only: rules, stars, Sold badges, progress line).
- Type: Cormorant Garamond for display headlines and numbers; Manrope for body, labels and buttons.
- Header: name + eXp/Eric T. Neith Team logo, Buy/Sell/Communities/Blog/Contact, hamburger drawer with the full menu.
- Motion: hero text and photo entrance, slow zoom on page-header photos, light parallax, scrolling town strip, scroll progress line, image settle on reveal. All off with reduced-motion.
- Imagery: photo page headers, portfolio gallery of homes represented, layered portraits in the story section, YouTube photo card, photo CTA band.
- Previous designs saved on GitHub branches backup/original-design and backup/before-luxury.

## Functionality
- Lead forms (contact, home valuation) post to `forms/submit.php`, which emails
  shahla@toplehighvalleyhomes.com and, once an API key is added, creates the lead in Follow Up Boss.
  The API key lives in `fub-config.php` *above* `public_html`, never in the repo.
- Search Homes page and listing blocks built with placeholders so an IDX feed
  (Greater Lehigh Valley REALTORS® MLS via eXp/BoldTrail or another IDX vendor) can be dropped in without a redesign.
- SEO: unique titles and descriptions, RealEstateAgent local-business schema, FAQ schema, sitemap.xml, robots.txt,
  Google Analytics (GA4 ID in `_src/data.py`), Search Console, Google Business Profile link.
- Fully responsive, fast, accessible (alt text, contrast, keyboard focus, reduced-motion support).

## Social
Facebook, Instagram, LinkedIn and YouTube links in footer, contact section, blog author box and schema (`SOCIAL` in `_src/data.py`).

## Still needed from Shahla
- Full text of Zillow/Google reviews (only short excerpts are on the site)
- Easton community photo
- YouTube links for video tours / market updates
- GA4 measurement ID; Follow Up Boss API key (entered on the server, not sent in chat)
- Final domain choice and when to move it off BoldTrail
