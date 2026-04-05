#!/usr/bin/env python3
"""
_lib.py  —  Funciones puras compartidas
=========================================
Mastering the Requirements Process (EN→ES)

ESTADO: PLANTILLA — completar CAPITULO_MAP y rutas tras ejecutar extraer.py
"""

import re
from pathlib import Path
from typing import NamedTuple, Iterator

# ─── Rutas base ───────────────────────────────────────────────────────────────

BASE     = Path(__file__).parent.parent
ORIG_DIR = BASE / 'epub_extraido'      # splits originales EN
CAP_DIR  = BASE / 'capitulos'          # trazabilidad por capítulo

# ─── CAPITULO_MAP ─────────────────────────────────────────────────────────────
# PENDIENTE: Completar después de ejecutar extraer.py y revisar la estructura.
#
# Formato para splits múltiples (como basiswissen):
#   'cap01': [0, 1, 2],           # splits 000, 001, 002
#
# Formato para archivo único (como qemu-kvm):
#   'cap01': 'chapter001',        # un solo xhtml
#
# Ejemplo tentativo basado en la estructura típica de libros Pearson/AW:
# (REEMPLAZAR con el mapeo real tras extraer.py)

CAPITULO_MAP: dict = {}  # PENDIENTE — definir tras extraer.py

# ─── Tipo Par ────────────────────────────────────────────────────────────────

class Par(NamedTuple):
    indice: int
    html:   str
    texto:  str

# ─── Funciones de lectura ─────────────────────────────────────────────────────

def leer_html(ruta: Path) -> str:
    return ruta.read_text(encoding='utf-8', errors='replace')

def extraer_parrafos(html: str) -> list[Par]:
    """Extrae párrafos <p> del HTML con índice, html interno y texto plano."""
    parrafos = []
    for i, m in enumerate(re.finditer(r'<p\b[^>]*>(.*?)</p>', html, re.DOTALL)):
        inner = m.group(1)
        texto = re.sub(r'<[^>]+>', '', inner).strip()
        parrafos.append(Par(i, inner, texto))
    return parrafos

def extraer_ids(html: str) -> list[str]:
    return re.findall(r'\bid=["\']([^"\']+)["\']', html)

def extraer_hrefs(html: str) -> list[str]:
    return re.findall(r'\bhref=["\']([^"\']+)["\']', html)

def extraer_srcs(html: str) -> list[str]:
    return re.findall(r'\bsrc=["\']([^"\']+)["\']', html)

def contar_tag(html: str, tag: str) -> int:
    return html.count(tag)

def contar_spans_semanticos(html: str) -> int:
    return len(re.findall(r'<span\b[^>]*class=["\'][^"\']+["\']', html))

# ─── Detectores de idioma ─────────────────────────────────────────────────────

def tiene_ingles_residual(texto: str) -> bool:
    """
    Detecta inglés residual en traducciones EN→ES.
    Heurística: presencia de palabras funcionales inglesas comunes
    en contexto donde deberían estar en español.
    """
    # Palabras que casi nunca aparecen en español
    patron = re.compile(
        r'\b(the|requirements?|stakeholder|shall|must|should|'
        r'whereas|furthermore|nevertheless|thereof|herein|'
        r'whereby|notwithstanding)\b',
        re.IGNORECASE
    )
    # Excluir términos técnicos que se conservan (de glosario)
    conservados = {'requirements', 'stakeholder', 'use case', 'sprint'}
    palabras = patron.findall(texto)
    reales   = [p for p in palabras if p.lower() not in conservados]
    return len(reales) > 3

def es_ruta_imagen_valida(src: str) -> bool:
    """
    Valida rutas de imagen según la estructura del epub.
    Se actualiza tras conocer la estructura real del epub extraído.
    """
    # Patrones comunes en epubs Pearson/AW
    return (
        src.startswith('../images/')
        or src.startswith('../Images/')
        or src.startswith('images/')
        or (not src.startswith('/') and not src.startswith('http'))
    )
