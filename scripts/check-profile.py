"""Comprobaciones del README de perfil.

- Cada imagen local referenciada existe.
- Toda imagen declara texto alternativo.
- No hay emojis (solo iconos reales: SVG, imagenes o insignias).
- Los SVG son XML valido.
"""

import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = (ROOT / "README.md").read_text(encoding="utf-8")
EMOJI = re.compile("[\U0001F300-\U0001FAFF\u2600-\u26FF\u2705\u274C\u2728\u2B50]")
errors: list[str] = []

for ref in re.findall(r'(?:src|href)="([^"]+)"', README):
    if ref.startswith(("http", "mailto:", "#")):
        continue
    if not (ROOT / ref).exists():
        errors.append(f"README: archivo inexistente: {ref}")

for tag in re.findall(r"<img\b[^>]*>", README):
    if ' alt="' not in tag:
        errors.append(f"README: imagen sin alt: {tag[:70]}")

for n, line in enumerate(README.splitlines(), 1):
    if EMOJI.search(line):
        errors.append(f"README:{n}: emoji encontrado")

for svg in sorted((ROOT / "assets").glob("*.svg")):
    try:
        ET.parse(svg)
    except ET.ParseError as exc:
        errors.append(f"{svg.name}: SVG invalido ({exc})")
    if EMOJI.search(svg.read_text(encoding="utf-8")):
        errors.append(f"{svg.name}: emoji encontrado")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print("Perfil correcto.")
