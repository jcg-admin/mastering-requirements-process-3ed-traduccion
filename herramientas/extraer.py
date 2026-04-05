#!/usr/bin/env python3
"""
extraer.py  —  FASE 0: Extraer epub desde AZW3 y preparar epub_extraido/
==========================================================================
Lee el AZW3 desde epub_original/, lo convierte a epub (via librería mobi),
y extrae todos los splits HTML + imágenes a epub_extraido/.

También genera un CAPITULO_MAP preliminar basado en el toc.ncx o nav.xhtml.

Uso:
    python3 herramientas/extraer.py
    python3 herramientas/extraer.py --solo-info      # solo muestra info, no extrae
    python3 herramientas/extraer.py --map-caps       # solo muestra capítulos detectados

Prerequisito: AZW3 debe estar en epub_original/
"""

import re
import sys
import shutil
import zipfile
import tempfile
from pathlib import Path

try:
    import mobi
except ImportError:
    print("ERROR: 'mobi' no está instalado.")
    print("       pip install mobi --break-system-packages")
    sys.exit(1)

BASE       = Path(__file__).parent.parent
ORIG_DIR   = BASE / 'epub_original'
EE_DIR     = BASE / 'epub_extraido'

# ─── Buscar AZW3 ─────────────────────────────────────────────────────────────

def buscar_azw3() -> Path:
    candidatos = list(ORIG_DIR.glob('*.azw3')) + list(ORIG_DIR.glob('*.AZW3'))
    if not candidatos:
        print(f"ERROR: No se encontró ningún archivo AZW3 en {ORIG_DIR}/")
        print()
        print("Sube el AZW3 al sistema y cópialo a:")
        print(f"  {ORIG_DIR}/nombre_del_libro.azw3")
        sys.exit(1)
    if len(candidatos) > 1:
        print(f"Múltiples AZW3 encontrados: {[c.name for c in candidatos]}")
        print(f"Usando: {candidatos[0].name}")
    return candidatos[0]

# ─── Convertir AZW3 → epub ───────────────────────────────────────────────────

def convertir_azw3(azw3_path: Path) -> Path:
    print(f"Convirtiendo AZW3 → epub: {azw3_path.name}")
    tempdir, epub_path = mobi.extract(str(azw3_path))
    epub_path = Path(epub_path)
    print(f"  epub generado en: {epub_path}")
    print(f"  tamaño: {epub_path.stat().st_size / 1024 / 1024:.1f} MB")
    return epub_path

# ─── Extraer epub → epub_extraido/ ───────────────────────────────────────────

def extraer_epub(epub_path: Path) -> dict:
    """
    Extrae el epub a epub_extraido/.
    Retorna un dict con info del epub extraído.
    """
    print(f"\nExtrayendo {epub_path.name} → epub_extraido/")
    EE_DIR.mkdir(parents=True, exist_ok=True)

    # Limpiar epub_extraido/ (excepto imágenes ya excluidas)
    for f in EE_DIR.iterdir():
        if f.is_file():
            f.unlink()
        elif f.is_dir() and f.name not in ('images', 'Images', 'OEBPS'):
            shutil.rmtree(f)

    with zipfile.ZipFile(epub_path, 'r') as zf:
        entries = zf.namelist()
        for entry in entries:
            data = zf.read(entry)
            dest = EE_DIR / entry
            if entry.endswith('/'):
                dest.mkdir(parents=True, exist_ok=True)
            else:
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(data)

    # Inventario
    htmls  = sorted(EE_DIR.rglob('*.html')) + sorted(EE_DIR.rglob('*.xhtml'))
    imgs   = sorted(f for f in EE_DIR.rglob('*')
                    if f.suffix.lower() in ('.jpg','.jpeg','.png','.gif','.svg'))
    opfs   = sorted(EE_DIR.rglob('*.opf'))
    ncx    = sorted(EE_DIR.rglob('*.ncx'))

    print(f"  {len(htmls)} archivos HTML/XHTML")
    print(f"  {len(imgs)} imágenes")
    print(f"  OPF: {[f.name for f in opfs]}")
    print(f"  NCX: {[f.name for f in ncx]}")

    return {
        'htmls': htmls,
        'imgs':  imgs,
        'opfs':  opfs,
        'ncx':   ncx,
        'total': len(entries),
    }

# ─── Detectar capítulos ───────────────────────────────────────────────────────

def detectar_capitulos(info: dict) -> list[dict]:
    """
    Lee toc.ncx o nav.xhtml para obtener los capítulos.
    Retorna lista de dicts {titulo, href, nivel}.
    """
    caps = []

    # Intentar desde NCX
    if info['ncx']:
        ncx = info['ncx'][0].read_text(encoding='utf-8', errors='replace')
        for m in re.finditer(
                r'<navPoint[^>]*>.*?<text>(.*?)</text>.*?<content\s+src=["\']([^"\']+)["\']',
                ncx, re.DOTALL):
            titulo = re.sub(r'<[^>]+>', '', m.group(1)).strip()
            href   = m.group(2).split('#')[0]
            caps.append({'titulo': titulo, 'href': href, 'nivel': 1})
        if caps:
            return caps

    # Intentar desde OPF spine
    if info['opfs']:
        opf = info['opfs'][0].read_text(encoding='utf-8', errors='replace')
        spine_ids = re.findall(r'<itemref[^>]+idref=["\']([^"\']+)["\']', opf)
        manifest  = {}
        for item in re.findall(r'<item\s[^>]+>', opf):
            id_m = re.search(r'\bid=["\']([^"\']+)["\']', item)
            hr_m = re.search(r'\bhref=["\']([^"\']+)["\']', item)
            if id_m and hr_m:
                manifest[id_m.group(1)] = hr_m.group(1)
        for idref in spine_ids:
            href = manifest.get(idref, '')
            if href:
                caps.append({'titulo': idref, 'href': href, 'nivel': 1})

    return caps

# ─── Mostrar CAPITULO_MAP sugerido ───────────────────────────────────────────

def mostrar_capitulo_map(caps: list[dict], htmls: list[Path]) -> None:
    print("\n=== Estructura detectada ===\n")
    print(f"Archivos HTML: {len(htmls)}")
    for h in htmls[:10]:
        print(f"  {h.relative_to(EE_DIR)}")
    if len(htmls) > 10:
        print(f"  ... y {len(htmls)-10} más")

    print(f"\nCapítulos en TOC: {len(caps)}")
    for i, c in enumerate(caps[:20]):
        print(f"  [{i:02d}] {c['titulo'][:60]:<60}  → {c['href']}")
    if len(caps) > 20:
        print(f"  ... y {len(caps)-20} más")

    print()
    print("PRÓXIMO PASO:")
    print("  Revisar la estructura anterior y definir CAPITULO_MAP en herramientas/_lib.py")
    print("  Ejecutar: python3 herramientas/inicializar.py")

# ─── CLI ─────────────────────────────────────────────────────────────────────

def main():
    args = sys.argv[1:]

    azw3 = buscar_azw3()
    epub = convertir_azw3(azw3)

    info = extraer_epub(epub)
    caps = detectar_capitulos(info)

    if '--solo-info' in args or '--map-caps' in args:
        mostrar_capitulo_map(caps, info['htmls'])
        return

    mostrar_capitulo_map(caps, info['htmls'])

    print(f"\nExtracción completada.")
    print(f"  epub_extraido/ tiene {info['total']} archivos")
    print(f"\nSIGUIENTE:")
    print(f"  1. Revisar estructura en epub_extraido/")
    print(f"  2. Definir CAPITULO_MAP en herramientas/_lib.py")
    print(f"  3. python3 herramientas/inicializar.py")


if __name__ == '__main__':
    main()
