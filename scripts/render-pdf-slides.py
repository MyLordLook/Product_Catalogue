#!/usr/bin/env python3
"""Render every page of the source catalogue PDF to assets/slides/NN.png.

Usage:
  python scripts/render-pdf-slides.py [source.pdf]

Requires PyMuPDF: python -m pip install pymupdf
"""
from pathlib import Path
import argparse
import fitz

ROOT = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument("pdf", nargs="?", default=str(ROOT / "LORDLOOK_Catalogue_2026.pdf"))
parser.add_argument("--scale", type=float, default=1.5, help="Render scale; 1.5 gives 1440x810 for 16:9 pages")
args = parser.parse_args()

source = Path(args.pdf).resolve()
if not source.is_file():
    raise SystemExit(f"PDF not found: {source}")

out = ROOT / "assets" / "slides"
out.mkdir(parents=True, exist_ok=True)
doc = fitz.open(source)
for page_no, page in enumerate(doc, start=1):
    pix = page.get_pixmap(matrix=fitz.Matrix(args.scale, args.scale), alpha=False, colorspace=fitz.csRGB)
    pix.save(out / f"{page_no:02d}.png")

print(f"Rendered {len(doc)} pages from {source.name} into {out}")
