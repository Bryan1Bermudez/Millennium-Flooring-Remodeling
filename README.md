# Millennium Flooring Remodeling

Website for Jacinto Bermudez's business: **floor tile**, **bathroom remodels** and **pools built from scratch** in South Florida.

**Live site:** https://bryan1bermudez.github.io/Millennium-Flooring-Remodeling/

## Design

Warm terracotta, cream and deep green, with Fraunces (serif) headings and Source Sans 3 body
text. To tweak colors or fonts, edit the variables in the `:root` block at the top of
`css/styles.css`.

## How it's built

Plain HTML, CSS and JavaScript. No build tools.

```
index.html          home page (services, a few favorite photos, about, contact)
work.html           every project photo, with Floor Tile / Bathrooms / Pools filters
css/styles.css      all styling
js/main.js          mobile menu, photo filters, photo viewer, contact form
images/             project photos (.webp) and share image
marketing/          QR code and printable 4x6 QR card
CONTENT-NEEDED.md   checklist of info still to collect
```

## Adding photos

1. Compress the photo to WebP (max 1400px on the long side) and put it in `images/`.
2. Copy one `<figure class="shot">` block in `work.html`, change the file name, alt text,
   caption and size. `data-cat` can hold any of `tile`, `bath`, `pool` (space separated).
3. To show it on the home page too, copy the same block into the gallery in `index.html`.

## Viewing it locally

```bash
python3 -m http.server 8000
```

Then open http://localhost:8000.

## Publishing

GitHub Pages serves the **`gh-pages`** branch. To publish, commit to `main` and push it to both branches:

```bash
git push origin main main:gh-pages
```

A custom domain (for example `millenniumflooring.com`, about $10–20 a year) can be connected later under **Settings → Pages**.

## Still to do
- [x] Pool photos
- [ ] An owner photo
- [ ] Real customer reviews
- [ ] Connect the contact form to an email service (e.g. [Formspree](https://formspree.io), free tier)
- [ ] Google Business Profile, linked from the site
- [ ] Optional: Spanish version of the site
