#!/usr/bin/env python3
"""
ensamblar.py  —  Gate + Ensamblado + Epub
==========================================
Mastering the Requirements Process (EN→ES)

Flujo:
  fase3/ → [gate validate.py] → version_completa/ → epub

ESTADO: PLANTILLA — la estructura de version_completa/ se adapta
        según el epub extraído (OEBPS/ o plana).
        Completar las secciones marcadas con TODO tras ejecutar extraer.py.

Uso:
    python3 herramientas/ensamblar.py                # flujo completo
    python3 herramientas/ensamblar.py --gate-only
    python3 herramientas/ensamblar.py --ensamblar
    python3 herramientas/ensamblar.py --epub-only
"""

import re
import sys
import shutil
import zipfile
import subprocess
from pathlib import Path
from datetime import datetime

BASE         = Path(__file__).parent.parent
FASE3_BASE   = BASE / 'capitulos'
EPUB_EXTRAIDO = BASE / 'epub_extraido'
VC           = BASE / 'version_completa'
OUTPUTS      = Path('/mnt/user-data/outputs')
HERRAMIENTAS = BASE / 'herramientas'

sys.path.insert(0, str(HERRAMIENTAS))
from _lib import CAPITULO_MAP

# TODO: actualizar con el nombre del epub final
EPUB_NOMBRE = 'Mastering-Requirements-Process-ES.epub'

# TODO: actualizar con los metadatos reales del epub extraído
# (pueden ser raíz plana o OEBPS/ según el epub)
METADATOS: list[str] = []  # PENDIENTE: completar tras extraer.py

def log(msg):
    print(f"  [{datetime.now().strftime('%H:%M:%S')}] {msg}")

def abort(msg):
    print(f"\n  ABORTADO: {msg}\n", file=sys.stderr)
    sys.exit(1)

# ─── Paso A: Gate ─────────────────────────────────────────────────────────────

def paso_a_gate():
    print("\n── Paso A: Gate (validate.py) ──")
    if not CAPITULO_MAP:
        abort("CAPITULO_MAP vacío — completar _lib.py primero")
    cmd = [sys.executable, str(HERRAMIENTAS/'validate.py'), '--all']
    r   = subprocess.run(cmd, capture_output=True, text=True)
    print(r.stdout)
    if 'FAIL' in r.stdout and r.returncode != 0:
        abort("Gate fallido. Corregir en FASE 3 antes de ensamblar.")
    log("Gate PASS")

# ─── Paso B: Ensamblar ────────────────────────────────────────────────────────

def paso_b_ensamblar():
    print("\n── Paso B: Ensamblar version_completa/ ──")

    if not METADATOS:
        abort("METADATOS vacío — completar ensamblar.py tras ejecutar extraer.py")

    VC.mkdir(parents=True, exist_ok=True)

    # Copiar metadatos
    log("Copiando metadatos...")
    for fname in METADATOS:
        src = EPUB_EXTRAIDO / fname
        dst = VC / fname
        if not src.exists():
            abort(f"Metadato no encontrado: {src}")
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        log(f"  {fname}  ({dst.stat().st_size:,} bytes)")

    # TODO: copiar imágenes según estructura (OEBPS/ o raíz)
    log("Copiar imágenes: TODO — completar según estructura epub_extraido/")

    # Copiar splits de fase3/
    log("Copiando splits de fase3/...")
    copiados = 0
    for cap, indices in CAPITULO_MAP.items():
        for item in indices:
            if isinstance(item, int):
                fname = f'index_split_{item:03d}.html'
            else:
                fname = item
            src = FASE3_BASE / cap / 'fase3' / fname
            dst = VC / fname  # TODO: ajustar ruta según estructura
            if src.exists():
                shutil.copy2(src, dst)
                copiados += 1
    log(f"  {copiados} splits copiados")

# ─── Paso C: Epub ─────────────────────────────────────────────────────────────

def paso_c_epub():
    print("\n── Paso C: Generar epub ──")

    dest = OUTPUTS / EPUB_NOMBRE
    OUTPUTS.mkdir(parents=True, exist_ok=True)

    log(f"Empaquetando → {dest.name}")
    with zipfile.ZipFile(dest, 'w', zipfile.ZIP_DEFLATED) as zf:
        mime = VC / 'mimetype'
        if mime.exists():
            zf.write(mime, 'mimetype', compress_type=zipfile.ZIP_STORED)
        n = 0
        for f in sorted(VC.rglob('*')):
            if f.is_file() and f.name != 'mimetype':
                # TODO: ajustar arcname según estructura (plana o OEBPS)
                zf.write(f, f.relative_to(VC))
                n += 1
    size_mb = dest.stat().st_size / 1024 / 1024
    log(f"  {n+1} archivos  ({size_mb:.1f} MB)")

    # Verificar
    r = subprocess.run(
        [sys.executable, str(HERRAMIENTAS/'verify_epub.py'), str(dest)],
        capture_output=True, text=True)
    print(r.stdout)
    if r.returncode != 0:
        abort("verify_epub.py FAIL")
    return dest

# ─── CLI ──────────────────────────────────────────────────────────────────────

def main():
    args = sys.argv[1:]
    print(f"\n{'='*55}\n  ensamblar.py — Mastering Requirements Process\n{'='*55}")

    if '--gate-only' in args:
        paso_a_gate()
    elif '--ensamblar' in args:
        paso_a_gate(); paso_b_ensamblar()
    elif '--epub-only' in args:
        paso_c_epub()
    else:
        paso_a_gate(); paso_b_ensamblar(); epub = paso_c_epub()
        print(f"\n{'='*55}\n  COMPLETADO: {epub.name}  ({epub.stat().st_size/1024/1024:.1f} MB)\n{'='*55}\n")


if __name__ == '__main__':
    main()
