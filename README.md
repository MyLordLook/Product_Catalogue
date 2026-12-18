# LORDLOOK Catalogue 2026

Static catalogue for GitHub Pages. The root-level `index.html`, CSS and JavaScript remain
the site architecture; no framework, backend, build process or hosting change is required.

## Source of truth

- `LORDLOOK_Catalogue_2026.pdf` is the supplied updated source PDF and is the website's
  PDF download/view file.
- `source/LORDLOOK_Catalogue_2026_source.pptx` and
  `source/LORDLOOK_Catalogue_2026_source.pdf` are retained source materials.
- `assets/slides/01.png`–`39.png` were re-rendered directly from the supplied source PDF.
- `product-data.json` drives product cards, detail slides, colours, swatches and variation
  image relationships.
- `catalogue-config.json` contains the PDF, size-chart and closing-slide paths.
- `assets/variants-webp/` contains the supplied colour-variation WebP images.

## Add products

See [PRODUCT_ADD_WORKFLOW.md](PRODUCT_ADD_WORKFLOW.md). Ordinary product additions require
only slide images/PDF pages, new variation assets and one product entry in `product-data.json`.
The existing site UI renders the product card, detail slides and swatches automatically.

## Local validation

```bash
python scripts/validate-catalogue.py
python -m pip install pymupdf
python scripts/render-pdf-slides.py
python -m http.server 8000
```

Open `http://localhost:8000`. GitHub Pages continues to serve the repository root directly
from `main`; no build command is needed.
