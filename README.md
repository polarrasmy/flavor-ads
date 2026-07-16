# Flavor — Creative Ad Agency

Single-page bilingual (AR/EN) site for **Flavor**, a creative advertising agency in Maadi, Cairo.

> الإعلان زي الأكل، لو مالوش طعم بيتنسي. We add the flavor your brand needs.

## Live site
Published via GitHub Pages → https://polarrasmy.github.io/flavor-ads/

## Structure
- `index.html` — the entire site (self-contained: inline CSS/JS, SVG logo, Google Fonts + YouTube + Google Maps embeds via CDN).

## Editing
Open `index.html` and edit directly. Sections: Home, Work, Services, Packages, Insights, About, Team, Contact.

### Known TODOs
- **Showreel video** — set `SHOWREEL_YT` (near the bottom of `index.html`) to the YouTube video ID. Empty = "Showreel coming soon".
- **Social share image** — add an approved `og-image.png` (1200×630), then restore the Open Graph/Twitter image metadata.

## Verification
Run `python3 scripts/check_site.py` after editing. It checks HTML ids, local references, reduced-motion support, bilingual document defaults, and known unsupported proof.
