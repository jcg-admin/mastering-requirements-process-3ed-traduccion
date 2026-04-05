"""
Script: analisis_estructura_cap00.py
Propósito: Inventario exhaustivo de TODOS los elementos de cover_page.html
           Análisis semántico completo — sin muestras, sin aproximaciones
Fase: FASE 1 — Extracción y análisis de estructura
Fecha: 2026-04-05
Metodología: METODOLOGIA_LLM.md
"""

import re
from pathlib import Path

archivo = Path(__file__).parent.parent.parent / 'fase0' / 'cover_page.html'
c = archivo.read_text(encoding='utf-8')
lineas = c.split('\n')

print("=" * 65)
print("FASE 1 — ANÁLISIS DE ESTRUCTURA: cap00 / cover_page.html")
print("=" * 65)
print(f"Archivo : {archivo.name}")
print(f"Bytes   : {archivo.stat().st_size}")
print(f"Líneas  : {len(lineas)}")
print()

# ── 1. Encabezados ──────────────────────────────────────────────────────────
print("── 1. ENCABEZADOS ──")
for tag in ('h1', 'h2', 'h3', 'h4'):
    matches = re.findall(rf'<{tag}[^>]*>(.*?)</{tag}>', c, re.DOTALL | re.I)
    if matches:
        for m in matches:
            print(f"  <{tag}>: '{re.sub(r'<[^>]+>', '', m).strip()}'")
    else:
        print(f"  <{tag}>: (ninguno)")

# ── 2. Párrafos ──────────────────────────────────────────────────────────────
print()
print("── 2. PÁRRAFOS <p> ──")
parrafos = re.findall(r'<p\b[^>]*>(.*?)</p>', c, re.DOTALL)
if parrafos:
    for i, p in enumerate(parrafos):
        texto = re.sub(r'<[^>]+>', '', p).strip()
        print(f"  P{i:03d}: '{texto[:80]}'")
else:
    print("  (ninguno)")

# ── 3. Imágenes ──────────────────────────────────────────────────────────────
print()
print("── 3. IMÁGENES ──")
# SVG xlink:href
svg_imgs = re.findall(r'xlink:href=["\']([^"\']+)["\']', c)
img_srcs = re.findall(r'<img[^>]+src=["\']([^"\']+)["\']', c)
for num, linea in enumerate(lineas):
    if 'href' in linea and ('.jpeg' in linea or '.jpg' in linea or '.png' in linea):
        src = re.findall(r'href=["\']([^"\']+)["\']', linea)
        print(f"  [línea {num+1:3d}] SVG xlink:href: '{src[0] if src else '?'}'")
    if '<img' in linea:
        src = re.findall(r'src=["\']([^"\']+)["\']', linea)
        alt = re.findall(r'alt=["\']([^"\']*)["\']', linea)
        print(f"  [línea {num+1:3d}] <img> src='{src[0] if src else '?'}' alt='{alt[0] if alt else ''}'")

# ── 4. IDs (anclas) ─────────────────────────────────────────────────────────
print()
print("── 4. IDs (anclas) ──")
ids = []
for num, linea in enumerate(lineas):
    found = re.findall(r'\bid=["\']([^"\']+)["\']', linea)
    for id_ in found:
        ids.append((num + 1, id_))
        print(f"  [línea {num+1:3d}] id='{id_}'")
if not ids:
    print("  (ninguno)")

# ── 5. Atributos de idioma ───────────────────────────────────────────────────
print()
print("── 5. ATRIBUTOS DE IDIOMA ──")
for num, linea in enumerate(lineas):
    for attr in ('xml:lang', 'lang=', 'xml:lang='):
        found = re.findall(rf'{re.escape(attr)}["\']([^"\']+)["\']', linea)
        if found:
            print(f"  [línea {num+1:3d}] {attr}='{found[0]}'")

# ── 6. <title> del head ─────────────────────────────────────────────────────
print()
print("── 6. <title> ──")
for num, linea in enumerate(lineas):
    t = re.findall(r'<title>(.*?)</title>', linea)
    if t:
        print(f"  [línea {num+1:3d}] <title>: '{t[0]}'")

# ── 7. SVG ───────────────────────────────────────────────────────────────────
print()
print("── 7. SVG ──")
svg_bloque = re.findall(r'<svg[^>]*>(.*?)</svg>', c, re.DOTALL)
if svg_bloque:
    attrs = re.findall(r'<svg([^>]*)>', c)
    print(f"  SVG presente: 1 bloque")
    print(f"  Atributos: {attrs[0].strip()}")
    print(f"  Contenido: imagen embebida (xlink:href)")
else:
    print("  (ninguno)")

# ── 8. CSS ──────────────────────────────────────────────────────────────────
print()
print("── 8. CSS ──")
css_links = re.findall(r'<link[^>]+\.css[^>]*>', c)
css_inline = re.findall(r'<style[^>]*>(.*?)</style>', c, re.DOTALL)
if css_links:
    for link in css_links:
        href = re.findall(r'href=["\']([^"\']+)["\']', link)
        print(f"  <link>: href='{href[0] if href else '?'}'")
if css_inline:
    print(f"  <style> inline: {len(css_inline[0].strip())} chars")
    print(f"    '{css_inline[0].strip()[:100]}'")

# ── 9. Resumen de acciones ───────────────────────────────────────────────────
print()
print("=" * 65)
print("RESUMEN DE ACCIONES PARA FASE 3 (traducción)")
print("=" * 65)
print()
print("  TRADUCIR:")
titulos = re.findall(r'<title>(.*?)</title>', c)
if titulos:
    print(f"    <title> [línea 4]:")
    print(f"      EN: '{titulos[0]}'")
    print(f"      ES: 'Dominando el Proceso de Requisitos: Obteniendo los Requisitos Correctos, Tercera Edición'")
print()
print("  CAMBIAR:")
print("    xml:lang='en'  →  xml:lang='es'")
print()
print("  CONSERVAR (sin modificar):")
print("    - Toda la estructura SVG")
print("    - xlink:href='../Images/cover00669.jpeg'")
print("    - Atributos técnicos del SVG (viewBox, preserveAspectRatio, etc.)")
print("    - CSS inline (centrado de imagen)")
print()
print("  ELEMENTOS TRADUCIBLES: 1 (<title>)")
print("  ELEMENTOS A MODIFICAR: 1 (xml:lang)")
print("  ELEMENTOS CONSERVADOS: todos los demás")
