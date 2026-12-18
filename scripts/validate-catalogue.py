#!/usr/bin/env python3
"""Validate product-data.json references and product/colour relationships."""
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "product-data.json"
products = json.loads(DATA.read_text(encoding="utf-8"))
errors = []
codes, names = set(), set()

for index, product in enumerate(products, start=1):
    code = product.get("code")
    name = product.get("name")
    if not code or code in codes:
        errors.append(f"Product {index}: missing or duplicate code {code!r}")
    if not name or name in names:
        errors.append(f"Product {index}: missing or duplicate name {name!r}")
    codes.add(code); names.add(name)

    colors = product.get("colors", [])
    swatches = product.get("swatch_colors", [])
    galleries = product.get("variant_gallery_assets", [])
    variants = product.get("variant_assets", [])
    if not colors:
        errors.append(f"{code}: no colours configured")
    if len(colors) != len(swatches):
        errors.append(f"{code}: {len(colors)} colours but {len(swatches)} swatch colours")
    if len(colors) != len(variants):
        errors.append(f"{code}: {len(colors)} colours but {len(variants)} variant assets")
    if galleries and len(colors) != len(galleries):
        errors.append(f"{code}: gallery count does not match colour count")

    image_paths = list(product.get("detail_images", []))
    if product.get("card_image"):
        image_paths.append(product["card_image"])
    image_paths.extend(variants)
    for gallery in galleries:
        image_paths.extend(gallery)
    for relative in image_paths:
        if not (ROOT / relative).is_file():
            errors.append(f"{code}: missing asset {relative}")

if errors:
    print("Catalogue validation FAILED:")
    print("\\n".join(f"- {item}" for item in errors))
    sys.exit(1)

print(f"Catalogue validation passed: {len(products)} products, {sum(len(p.get('colors', [])) for p in products)} colour variants.")
