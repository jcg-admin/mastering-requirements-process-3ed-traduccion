"""
Script: linea_base_cap01.py
Propósito: Medir línea base de part0000.html (cap01 — Title Page)
           Análisis semántico completo — sin muestras, sin aproximaciones
Fase: FASE 0 — Preparación y línea base
Fecha: 2026-04-05
Metodología: METODOLOGIA_LLM.md
"""

import re
from pathlib import Path

archivo = Path(__file__).parent.parent / 'part0000.html'
c = archivo.read_text(encoding='utf-8')
lineas = c.split('\n')

print("=" * 65)
print("FASE 0 — LÍNEA BASE: cap01 / part0000.html (Title Page)")
print("=" * 65)
print(f"Archivo : {archivo.name}")
print(f"Bytes   : {archivo.stat().st_size}")
print(f"Líneas  : {len(lineas)}")
print()

# ── Encoding ─────────────────────────────────────────────────────────────────
enc = re.findall(r'encoding=["\']([^"\']+)["\']', c)
print(f"Encoding    : {enc}")

# ── Párrafos ─────────────────────────────────────────────────────────────────
parrafos = re.findall(r'<p\b([^>]*)>(.*?)</p>', c, re.DOTALL)
print(f"Párrafos <p>: {len(parrafos)}")
for i, (attrs, contenido) in enumerate(parrafos):
    texto = re.sub(r'<[^>]+>', '', contenido).strip()
    texto = texto.replace('\r', '').replace('\n', ' ')
    clase = re.findall(r'class=["\']([^"\']+)["\']', attrs)
    print(f"  P{i:03d} class='{clase[0] if clase else ''}': '{texto[:70]}'")

# ── Headings ─────────────────────────────────────────────────────────────────
print()
h_tags = re.findall(r'<(h[1-6])\b([^>]*)>(.*?)</h[1-6]>', c, re.DOTALL)
print(f"Headings    : {len(h_tags)}")
for tag, attrs, contenido in h_tags:
    texto = re.sub(r'<[^>]+>', '', contenido).strip()
    id_   = re.findall(r'\bid=["\']([^"\']+)["\']', attrs)
    print(f"  <{tag}> id='{id_[0] if id_ else ''}': '{texto}'")

# ── Imágenes ─────────────────────────────────────────────────────────────────
print()
imgs = re.findall(r'<img\b([^>]*)>', c, re.DOTALL)
print(f"Imágenes    : {len(imgs)}")
for attrs in imgs:
    src = re.findall(r'src=["\']([^"\']+)["\']', attrs)
    alt = re.findall(r'alt=["\']([^"\']*)["\']', attrs)
    print(f"  src='{src[0] if src else '?'}'  alt='{alt[0] if alt else ''}'")

# ── IDs ──────────────────────────────────────────────────────────────────────
print()
ids = re.findall(r'\bid=["\']([^"\']+)["\']', c)
print(f"IDs (anclas): {ids}")

# ── CSS ──────────────────────────────────────────────────────────────────────
print()
css = re.findall(r'<link[^>]+href=["\']([^"\']+\.css)["\']', c)
xpgt = re.findall(r'href=["\']([^"\']+\.xpgt)["\']', c)
print(f"CSS links   : {css}")
print(f"XPGT (Adobe): {xpgt}")

# ── Title ────────────────────────────────────────────────────────────────────
print()
titulo = re.findall(r'<title>(.*?)</title>', c)
print(f"<title>     : '{titulo[0] if titulo else ''}'")

# ── Entidades HTML ───────────────────────────────────────────────────────────
print()
entidades = re.findall(r'&#\d+;', c)
print(f"Entidades   : {set(entidades)}")
# &#8226; = • (bullet), &#160; = NBSP

# ── Caracteres especiales (<br/>) ────────────────────────────────────────────
brs = len(re.findall(r'<br\s*/>', c))
print(f"<br/>       : {brs}")

# ── Resumen ──────────────────────────────────────────────────────────────────
print()
print("=" * 65)
print("RESUMEN")
print("=" * 65)
print(f"  Párrafos      : {len(parrafos)}")
print(f"  Headings      : {len(h_tags)}")
print(f"  Imágenes      : {len(imgs)}")
print(f"  IDs (anclas)  : {len(ids)}")
print(f"  <br/>         : {brs}")
print(f"  Entidades HTML: {set(entidades)}")
print()

# Clasificación preliminar de elementos
print("  Elementos traducibles:")
print("    <title>: 'Title Page'")
for tag, attrs, contenido in h_tags:
    texto = re.sub(r'<[^>]+>', '', contenido).strip()
    print(f"    <{tag}>: '{texto}'  → EVALUAR")
for i, (attrs, contenido) in enumerate(parrafos):
    texto = re.sub(r'<[^>]+>', '', contenido).strip().replace('\r','').replace('\n',' ')
    clase = re.findall(r'class=["\']([^"\']+)["\']', attrs)
    print(f"    P{i:03d} [{clase[0] if clase else ''}]: '{texto[:60]}'  → EVALUAR")
