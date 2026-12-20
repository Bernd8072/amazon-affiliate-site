#!/usr/bin/env python3
"""Baut die Produktfotos in die Bestseller-Tabellen ein.

Erwartet:
  products.json           – Produktliste mit ASIN, Zieldatei und Bildpfad
  img/...                 – die Bilddateien (relativ zum Repo-Root)
  img/products/<ASIN>.jpg – alternativ: Bilder pro ASIN im Unterordner

Ein Produkt ohne Bilddatei wird übersprungen und auf der Konsole aufgeführt.
So bleibt die Seite auch dann sauber, wenn noch keine lizenzierte Fotos vorliegen.
"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "products.json"

ROW_RE = re.compile(r"<tr>\s*<td([^>]*)>.*?</tr>", re.S)
TD_OPEN_RE = re.compile(r"<td([^>]*)>")
THUMB_RE = re.compile(r'<img class="product-thumb"')


def build_tag(product: dict, src: str) -> str:
    alt = html.escape(product["alt"], quote=True)
    return (
        '<img class="product-thumb" src="' + src + '" width="96" height="96" '
        f'loading="lazy" alt="{alt}">'
    )


def add_thumbnail(html_text: str, product: dict, src: str) -> tuple[str, int, int]:
    tag = build_tag(product, src)
    inserted = 0
    already = 0

    def replace(match: re.Match) -> str:
        nonlocal inserted, already
        row = match.group(0)
        if product["asin"] not in row:
            return row
        if THUMB_RE.search(row):
            already += 1
            return row
        td = TD_OPEN_RE.search(row)
        if not td:
            return row
        inserted += 1
        return row[: td.end()] + tag + row[td.end() :]

    new_text, _ = ROW_RE.subn(replace, html_text)
    if inserted + already != 1:
        raise RuntimeError(
            f"Erwartet 1 Zeile mit {product['asin']}, gefunden "
            f"{inserted + already} (neu: {inserted}, vorhanden: {already})"
        )
    return new_text, inserted, already


def resolve_image(product: dict) -> Path | None:
    if product.get("image"):
        path = ROOT / product["image"]
        if path.exists():
            return path
    for ext in (".jpg", ".jpeg", ".png", ".webp"):
        path = ROOT / "img" / "products" / (product["asin"] + ext)
        if path.exists():
            return path
    return None


def main() -> int:
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    products = data["products"]

    changed_files: dict[str, int] = {}
    already_files: dict[str, int] = {}
    missing: list[str] = []
    errors: list[str] = []

    for product in products:
        html_path = ROOT / product["file"]
        if not html_path.exists():
            errors.append(f"Datei nicht gefunden: {product['file']}")
            continue

        text = html_path.read_text(encoding="utf-8")
        image_path = resolve_image(product)

        if image_path:
            src = os_relpath(image_path, html_path.parent)
            new_text, inserted, already = add_thumbnail(text, product, src)
            if inserted:
                html_path.write_text(new_text, encoding="utf-8")
                changed_files[product["file"]] = changed_files.get(product["file"], 0) + inserted
            if already:
                already_files[product["file"]] = already_files.get(product["file"], 0) + already
        else:
            missing.append(f'{product["asin"]} – {product["title"]}')

    print(f"Produkte gesamt: {len(products)}")
    print(f"Mit Foto eingesetzt: {sum(changed_files.values())}")
    for path, n in sorted(changed_files.items()):
        print(f"  {path}: {n}")
    if already_files:
        print(f"Bereits vorhanden: {sum(already_files.values())}")
        for path, n in sorted(already_files.items()):
            print(f"  {path}: {n}")
    print(f"Ohne Foto (übersprungen): {len(missing)}")
    for item in missing:
        print(f"  - {item}")
    if errors:
        print("Fehler:", file=sys.stderr)
        for item in errors:
            print(f"  - {item}", file=sys.stderr)
        return 1
    return 0


def os_relpath(image_path: Path, start: Path) -> str:
    import os

    return os.path.relpath(image_path, start).replace(os.sep, "/")


if __name__ == "__main__":
    raise SystemExit(main())