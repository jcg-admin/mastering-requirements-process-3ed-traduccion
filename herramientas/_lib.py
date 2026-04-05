#!/usr/bin/env python3
"""
_lib.py  —  Funciones puras compartidas
=========================================
Mastering the Requirements Process: Getting Requirements Right (3ra ed.)
James Robertson, Suzanne Robertson — Pearson Education / Addison-Wesley

Estructura del epub:
  OEBPS/Text/       → 36 xhtml (cover_page + part0000-part0038)
  OEBPS/Images/     → 187 jpeg  (rutas: ../Images/imageNNNNN.jpeg)
  OEBPS/Styles/     → style0001.css  (rutas: ../Styles/style0001.css)
"""

import re
from pathlib import Path
from typing import NamedTuple

BASE     = Path(__file__).parent.parent
ORIG_DIR = BASE / 'epub_extraido' / 'OEBPS' / 'Text'
CAP_DIR  = BASE / 'capitulos'

CAPITULO_MAP = {
    'cap00': 'cover_page',
    'cap01': 'part0000',
    'cap02': 'part0001',
    'cap03': 'part0002',
    'cap04': 'part0003',
    'cap05': 'part0004',
    'cap06': 'part0005',
    'cap07': 'part0006',
    'cap08': 'part0007',
    'cap09': 'part0008',
    'cap10': 'part0009',
    'cap11': 'part0010',
    'cap12': 'part0011',
    'cap13': 'part0012',
    'cap14': 'part0013',
    'cap15': 'part0014',
    'cap16': 'part0015',
    'cap17': 'part0016',
    'cap18': 'part0017',
    'cap19': 'part0018',
    'cap20': 'part0019',
    'cap21': 'part0020',
    'cap22': 'part0021',
    'cap23': 'part0022',
    'cap24': 'part0023',
    'cap25': 'part0024',
    'cap26': 'part0025',
    'cap27': 'part0026',
    'cap28': 'part0027',
    'cap29': 'part0028',
    'cap30': 'part0029',
    'cap31': 'part0030',
    'cap32': 'part0031',
    'cap33': 'part0036',
    'cap34': 'part0037',
    'cap35': 'part0038',
}

class Par(NamedTuple):
    indice: int
    html:   str
    texto:  str

def leer_html(ruta: Path) -> str:
    return ruta.read_text(encoding='utf-8', errors='replace')

def extraer_parrafos(html: str) -> list:
    return [
        Par(i, m.group(1), re.sub(r'<[^>]+>', '', m.group(1)).strip())
        for i, m in enumerate(re.finditer(r'<p\b[^>]*>(.*?)</p>', html, re.DOTALL))
    ]

def extraer_ids(html: str) -> list:
    return re.findall(r'\bid=["\']([^"\']+)["\']', html)

def extraer_hrefs(html: str) -> list:
    return re.findall(r'\bhref=["\']([^"\']+)["\']', html)

def extraer_srcs(html: str) -> list:
    return re.findall(r'\bsrc=["\']([^"\']+)["\']', html)

def contar_tag(html: str, tag: str) -> int:
    return html.count(tag)

def contar_spans_semanticos(html: str) -> int:
    return len(re.findall(r'<span\b[^>]*class=["\'][^"\']+["\']', html))

TERMINOS_CONSERVADOS = {
    'requirements', 'requirement', 'stakeholder', 'stakeholders',
    'use case', 'use cases', 'volere', 'sprint', 'backlog',
    'business analyst', 'fit criterion', 'rationale', 'trawling',
    'shall', 'agile', 'scrum', 'kanban', 'user story',
}

_PATRON_EN = re.compile(
    r'\b(the\s|requirements?\s|stakeholders?\s|'
    r'whereas\b|furthermore\b|nevertheless\b|'
    r'thereof\b|herein\b|whereby\b)\b',
    re.IGNORECASE
)

def tiene_ingles_residual(texto: str) -> bool:
    palabras = _PATRON_EN.findall(texto)
    reales   = [p for p in palabras if p.strip().lower() not in TERMINOS_CONSERVADOS]
    return len(reales) > 3

def es_ruta_imagen_valida(src: str) -> bool:
    return src.startswith('../Images/') and not src.startswith('/')

def es_ruta_css_valida(href: str) -> bool:
    return (href.startswith('../Styles/')
            or href == 'page-template.xpgt'
            or not href.startswith('/'))
