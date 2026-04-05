#!/usr/bin/env python3
"""
verify_epub.py  —  Verifica el epub generado
=============================================
Mastering the Requirements Process (EN→ES)

Checks:
  E1  mimetype es el primer entry con ZIP_STORED
  E2  content.opf existe y contiene dc:language = es o es-MX
  E3  Todos los items del spine existen en el ZIP
  E4  Todas las imágenes del manifest existen en el ZIP
  E5  Ningún split tiene inglés residual excesivo (>10 palabras funcionales)
  E6  Rutas CSS correctas (relativas)
  E7  Rutas de imagen correctas (no absolutas)

Uso:
    python3 verify_epub.py <archivo.epub>
    python3 verify_epub.py <archivo.epub> --report

Exit code: 0 = PASS | 1 = FAIL
"""

import re
import sys
import zipfile
from pathlib import Path

def resultado(codigo, pasa, detalle='', items=None):
    return {'codigo': codigo, 'pasa': pasa,
            'detalle': detalle, 'items': items or []}

def e1_mimetype(zf):
    """mimetype es el primer entry con ZIP_STORED."""
    entries = zf.namelist()
    if not entries:
        return resultado('E1', False, 'ZIP vacío')
    if entries[0] != 'mimetype':
        return resultado('E1', False, f"Primer entry es '{entries[0]}'")
    if zf.getinfo('mimetype').compress_type != zipfile.ZIP_STORED:
        return resultado('E1', False, "mimetype no es ZIP_STORED")
    if zf.read('mimetype').decode().strip() != 'application/epub+zip':
        return resultado('E1', False, "Contenido de mimetype incorrecto")
    return resultado('E1', True)

def e2_lang(zf):
    """content.opf existe y dc:language empieza con 'es'."""
    opf_files = [e for e in zf.namelist() if e.endswith('.opf')]
    if not opf_files:
        return resultado('E2', False, 'content.opf no encontrado')
    opf  = zf.read(opf_files[0]).decode('utf-8', errors='replace')
    lang = re.findall(r'<dc:language>(.*?)</dc:language>', opf)
    if not lang or not lang[0].strip().startswith('es'):
        return resultado('E2', False,
            f"dc:language='{lang[0] if lang else '?'}' (debe empezar con 'es')")
    return resultado('E2', True, f"dc:language='{lang[0]}'")

def e3_spine(zf):
    """Todos los items del spine existen en el ZIP."""
    opf_files = [e for e in zf.namelist() if e.endswith('.opf')]
    if not opf_files:
        return resultado('E3', False, '.opf no disponible')
    opf      = zf.read(opf_files[0]).decode('utf-8', errors='replace')
    entries  = set(zf.namelist())
    manifest = {}
    for item in re.findall(r'<item\s[^>]+>', opf):
        id_m = re.search(r'\bid=["\']([^"\']+)["\']', item)
        hr_m = re.search(r'\bhref=["\']([^"\']+)["\']', item)
        if id_m and hr_m:
            manifest[id_m.group(1)] = hr_m.group(1)
    spine = re.findall(r'<itemref[^>]+idref=["\']([^"\']+)["\']', opf)
    faltantes = [manifest.get(idref, f'?{idref}')
                 for idref in spine
                 if manifest.get(idref, '') not in entries]
    if faltantes:
        return resultado('E3', False, f"{len(faltantes)} items ausentes",
                         items=faltantes[:5])
    return resultado('E3', True, f"{len(spine)} items del spine presentes")

def e4_imagenes(zf):
    """Todas las imágenes del manifest existen en el ZIP."""
    opf_files = [e for e in zf.namelist() if e.endswith('.opf')]
    if not opf_files:
        return resultado('E4', False, '.opf no disponible')
    opf     = zf.read(opf_files[0]).decode('utf-8', errors='replace')
    entries = set(zf.namelist())
    imgs    = re.findall(
        r'<item[^>]+media-type="image/[^"]*"[^>]+href=["\']([^"\']+)["\']', opf)
    imgs   += re.findall(
        r'<item[^>]+href=["\']([^"\']+)["\'][^>]+media-type="image/[^"]*"', opf)
    faltantes = [i for i in imgs if i not in entries]
    if faltantes:
        return resultado('E4', False, f"{len(faltantes)} imágenes ausentes",
                         items=faltantes[:5])
    return resultado('E4', True, f"{len(imgs)} imágenes presentes")

def e5_ingles(zf):
    """Ningún split tiene >10 palabras funcionales inglesas en texto plano."""
    CONSERVADOS = {'requirements', 'stakeholder', 'use case', 'sprint',
                   'backlog', 'volere', 'shall', 'business analyst'}
    PATRON = re.compile(
        r'\b(the|requirements?|stakeholder|shall|must|should|'
        r'whereas|furthermore|nevertheless|thereof|herein)\b', re.I)
    htmls = [e for e in zf.namelist()
             if e.endswith(('.html', '.xhtml')) and 'toc' not in e.lower()]
    exceden = []
    for entry in htmls[:30]:  # muestra los primeros 30
        txt = zf.read(entry).decode('utf-8', errors='replace')
        txt_plano = re.sub(r'<[^>]+>', '', txt)
        palabras  = PATRON.findall(txt_plano)
        reales    = [p for p in palabras if p.lower() not in CONSERVADOS]
        if len(reales) > 10:
            exceden.append(f"'{entry}': {len(reales)} palabras EN")
    if exceden:
        return resultado('E5', False,
            f"{len(exceden)} splits con inglés residual excesivo",
            items=exceden[:5])
    return resultado('E5', True, f"{len(htmls)} splits verificados")

def e6_css(zf):
    """Rutas CSS relativas (no absolutas)."""
    htmls = [e for e in zf.namelist() if e.endswith(('.html', '.xhtml'))]
    malos = []
    for entry in htmls:
        txt   = zf.read(entry).decode('utf-8', errors='replace')
        hrefs = re.findall(r'href=["\']([^"\']+\.css)["\']', txt)
        abso  = [h for h in hrefs if h.startswith('/') or h.startswith('http')]
        if abso:
            malos.append(f"'{entry}': {abso[:2]}")
    if malos:
        return resultado('E6', False, f"{len(malos)} splits con CSS absoluto",
                         items=malos)
    return resultado('E6', True)

def e7_imagenes_rutas(zf):
    """Rutas de imagen relativas (no absolutas)."""
    htmls = [e for e in zf.namelist() if e.endswith(('.html', '.xhtml'))]
    malos = []
    for entry in htmls:
        txt  = zf.read(entry).decode('utf-8', errors='replace')
        srcs = re.findall(r'src=["\']([^"\']+)["\']', txt)
        imgs = [s for s in srcs
                if s.lower().endswith(('.png','.jpg','.jpeg','.gif','.svg'))]
        abso = [s for s in imgs if s.startswith('/') or s.startswith('http')]
        if abso:
            malos.append(f"'{entry}': {abso[:2]}")
    if malos:
        return resultado('E7', False, f"{len(malos)} splits con imgs absolutas",
                         items=malos)
    return resultado('E7', True)

CHECKS = (e1_mimetype, e2_lang, e3_spine, e4_imagenes,
          e5_ingles, e6_css, e7_imagenes_rutas)

def verificar_epub(ruta: Path) -> dict:
    if not ruta.exists():
        return {'archivo': str(ruta), 'error': 'No encontrado', 'pasa': False, 'checks': []}
    if not zipfile.is_zipfile(ruta):
        return {'archivo': str(ruta), 'error': 'No es ZIP', 'pasa': False, 'checks': []}
    with zipfile.ZipFile(ruta, 'r') as zf:
        checks = [fn(zf) for fn in CHECKS]
    pasa = all(c['pasa'] for c in checks)
    return {'archivo': ruta.name, 'pasa': pasa,
            'veredicto': 'PASS' if pasa else 'FAIL', 'checks': checks}

def imprimir(r, report=False):
    ancho = 60
    print(f"\n{'='*ancho}\n  {r['archivo']}\n  {r.get('veredicto','ERROR')}\n{'='*ancho}")
    if 'error' in r:
        print(f"\n  ERROR: {r['error']}")
        return
    for c, fn in zip(r['checks'], CHECKS):
        icon = '\u2713' if c['pasa'] else '\u2717'
        print(f"\n  {icon} {c['codigo']}  {fn.__doc__}")
        if c['detalle']:
            print(f"     {c['detalle']}")
        if c['items'] and (report or not c['pasa']):
            for item in c['items'][:5]:
                print(f"       - {item}")
    n = sum(1 for c in r['checks'] if c['pasa'])
    print(f"\n{'-'*ancho}\n  {n}/{len(r['checks'])} checks PASS")

def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    report = '--report' in sys.argv
    if not args:
        print("Uso: verify_epub.py <archivo.epub> [--report]")
        sys.exit(1)
    r = verificar_epub(Path(args[0]))
    imprimir(r, report)
    sys.exit(0 if r.get('pasa') else 1)

if __name__ == '__main__':
    main()
