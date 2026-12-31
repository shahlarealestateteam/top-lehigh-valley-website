# Top Lehigh Valley Homes

Website for Shahla Davies, MBA, REALTOR® (eXp Realty | The Eric T. Neith Team).
Hosted on Hostinger, auto-deployed from this repo's `main` branch into `public_html`.

## How changes work
1. Content lives in `_src/data.py`; page layouts live in `build.py`; styles in `assets/css/site.css`.
2. Run `python3 build.py` to regenerate the `.html` pages, `sitemap.xml` and `robots.txt`.
3. Commit and push to `main`. Hostinger pulls the update automatically.

## Lead forms
`forms/submit.php` emails leads to shahla@toplehighvalleyhomes.com. Rockin Rescues signups use the same handler and are emailed only. To also send leads to Follow Up Boss,
create `fub-config.php` on the server **one folder above `public_html`** (never commit it):

```php
<?php
define('FUB_API_KEY', 'paste-your-follow-up-boss-api-key');
```

## Placeholders to fill
See "Still needed from Shahla" in `SITE-SPEC.md`. IDX widgets go where the `IDX SEARCH` and
`IDX FEATURED LISTINGS` comments are (`buy.html` / `properties.html`, via `build.py`).
Community photos: add `assets/img/communities/<nazareth|easton|allentown|bethlehem>.webp` and rebuild.

## Sales history
Add one row per closed sale to `_src/sold.csv` (address, city, price, details, side) and rebuild. The Properties page lists them in a table.
