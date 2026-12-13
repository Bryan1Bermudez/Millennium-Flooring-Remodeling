# Millennium Flooring Remodeling

Website for Jacinto Bermudez's business: **floor tile**, **bathroom remodels** and **pools built from scratch** in South Florida.

**Live site:** https://bryan1bermudez.github.io/Millennium-Flooring-Remodeling/

## Design: "The Wall"

The whole site is laid out like a tiled wall: photos and colored tiles on a grid, with light
"grout" gaps between them. Colors are terracotta, navy, sand and pool blue. Headings use
Rozha One and body text uses Work Sans. To tweak colors or fonts, edit the variables in the
`:root` block at the top of `css/styles.css`.

## How it's built

Plain HTML, CSS and JavaScript, plus one small Python script that writes the two pages.

```
build.py            writes index.html and work.html (edit this, not the .html files)
css/styles.css      all styling
js/main.js          photo viewer, work filters, contact form
images/             project photos (.webp), favicon, share image
marketing/          QR code and printable 4x6 QR card
CONTENT-NEEDED.md   checklist of info still to collect
```

Pages:
- `index.html`: home (the wall, services, about, how it works, contact)
- `work.html`: every project photo, with filters

## Adding photos

1. Compress the photo to WebP (max 1400px on the long side) and put it in `images/`.
2. Add a line to the `PHOTOS` list in `build.py` (file name, tile size, category, caption, alt text, width, height, show on home page or not).
3. Add the file name to `WORK_ORDER` where you want it to appear on the Work page.
4. Run `python3 build.py`.

Categories: `tile`, `bath`, `pool`.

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
- [ ] Pool photos and an owner photo
- [ ] Real customer reviews
- [ ] Connect the contact form to an email service (e.g. [Formspree](https://formspree.io), free tier)
- [ ] Google Business Profile, linked from the site
- [ ] Optional: Spanish version of the site
