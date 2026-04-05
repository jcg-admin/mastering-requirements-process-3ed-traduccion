"""
Script: linea_base_cap00.py
Propósito: Medir línea base de cover_page.xhtml (cap00)
Fase: FASE 0 — Preparación y línea base
Fecha: 2026-04-05
"""

import re
from pathlib import Path

archivo = Path(__file__).parent.parent / 'cover_page.html'
c = archivo.read_text(encoding='utf-8')

bytes_    = len(c.encode('utf-8'))
lineas    = c.count('\n')
parrafos  = len(re.findall(r'<p[ >]', c))
imagenes  = re.findall(r'(?:href|src)=["\']([^"\']+\.jpeg)["\']', c)
svg       = '<svg' in c
titulo    = re.findall(r'<title>(.*?)</title>', c)
xml_lang  = re.findall(r'xml:lang=["\']([^"\']+)["\']', c)
ids       = re.findall(r'\bid=["\']([^"\']+)["\']', c)
h2        = re.findall(r'<h2[^>]*>(.*?)</h2>', c, re.DOTALL)
h3        = re.findall(r'<h3[^>]*>(.*?)</h3>', c, re.DOTALL)

print(f"Archivo      : {archivo.name}")
print(f"Bytes        : {bytes_}")
print(f"Líneas       : {lineas}")
print(f"Párrafos <p> : {parrafos}")
print(f"Imágenes     : {imagenes}")
print(f"SVG          : {svg}")
print(f"<title>      : {titulo}")
print(f"xml:lang     : {xml_lang}")
print(f"IDs          : {ids}")
print(f"H2           : {h2}")
print(f"H3           : {h3}")
print()
print("--- Contenido traducible ---")
print(f"  <title>  : '{titulo[0] if titulo else ''}' → TRADUCIR")
print(f"  xml:lang : '{xml_lang[0] if xml_lang else ''}' → cambiar a 'es'")
print(f"  Imagen   : '{imagenes[0] if imagenes else ''}' → CONSERVAR")
print()
print("--- Decisión ---")
print("  Archivo de portada visual. Sin párrafos de texto.")
print("  Solo se modifica <title> y xml:lang.")
