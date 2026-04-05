#!/usr/bin/env python3
"""
validate.py  —  FASE 3: VERIFICAR — Gate de integridad
========================================================
Mastering the Requirements Process (EN→ES)

Verifica que los splits traducidos preservan la integridad estructural
del original inglés.

Reglas:
  R1  Mismo número de párrafos <p>
  R2  Mismo número de anclas id=
  R3  Mismo conjunto de hrefs internos (hacia otros splits del libro)
  R4  Mismo número de tags semánticos <b>, <i>, <a>
  R5  Mismo número de spans semánticos (con clase)
  R6  Mismo conjunto de src de imágenes
  R7  Sin inglés residual excesivo (>10 palabras funcionales inglesas)

ESTADO: Operativo — adaptar CAPITULO_MAP en _lib.py primero

Uso:
    python3 herramientas/validate.py --all
    python3 herramientas/validate.py --cap cap01
    python3 herramientas/validate.py --split index_split_003.html
"""

import re
import sys
from pathlib import Path
from typing import Iterator

BASE = Path(__file__).parent.parent
sys.path.insert(0, str(BASE / 'herramientas'))
from _lib import (CAPITULO_MAP, CAP_DIR, ORIG_DIR, leer_html,
                  extraer_parrafos, extraer_ids, extraer_hrefs,
                  extraer_srcs, contar_tag, contar_spans_semanticos,
                  tiene_ingles_residual)

# ─── Reglas ──────────────────────────────────────────────────────────────────

def r1_parrafos(po, pt):
    if len(po) != len(pt):
        return f"R1 Párrafos: orig={len(po)} trad={len(pt)}"

def r2_anclas(ho, ht):
    ids_o = set(extraer_ids(ho))
    ids_t = set(extraer_ids(ht))
    diff  = ids_o - ids_t
    if diff:
        return f"R2 Anclas perdidas: {list(diff)[:5]}"

def r3_hrefs(ho, ht):
    # Solo hrefs internos (relativos, sin http)
    def internos(h):
        return {x for x in extraer_hrefs(h) if not x.startswith('http')}
    perdidos = internos(ho) - internos(ht)
    if perdidos:
        return f"R3 Hrefs perdidos: {list(perdidos)[:3]}"

def r4_tags(po, pt):
    for tag, label in [('<b', 'b'), ('<i', 'i'), ('<a ', 'a')]:
        n_o = sum(contar_tag(p.html, tag) for p in po)
        n_t = sum(contar_tag(p.html, tag) for p in pt)
        if n_o != n_t:
            return f"R4 <{label}>: orig={n_o} trad={n_t}"

def r5_spans(po, pt):
    n_o = sum(contar_spans_semanticos(p.html) for p in po)
    n_t = sum(contar_spans_semanticos(p.html) for p in pt)
    if n_o != n_t:
        return f"R5 Tags semánticos: orig={n_o} trad={n_t} (diff={n_t-n_o:+d})"

def r6_imagenes(ho, ht):
    srcs_o = set(extraer_srcs(ho))
    srcs_t = set(extraer_srcs(ht))
    perdidas = srcs_o - srcs_t
    if perdidas:
        return f"R6 Imágenes perdidas: {list(perdidas)[:3]}"

def r7_ingles(po):
    texto_total = ' '.join(p.texto for p in po)
    if tiene_ingles_residual(texto_total):
        return "R7 Inglés residual detectado (>3 palabras funcionales inglesas)"

REGLAS = [r1_parrafos, r2_anclas, r3_hrefs, r4_tags, r5_spans, r6_imagenes]

# ─── Validar un split ─────────────────────────────────────────────────────────

def _get_orig_path(cap: str, nombre_split: str) -> Path:
    """Encuentra el archivo original en epub_extraido/ (búsqueda recursiva)."""
    candidatos = list(ORIG_DIR.rglob(nombre_split))
    if not candidatos:
        # Buscar sin extensión (xhtml vs html)
        base = Path(nombre_split).stem
        candidatos = (list(ORIG_DIR.rglob(f'{base}.html'))
                      + list(ORIG_DIR.rglob(f'{base}.xhtml')))
    return candidatos[0] if candidatos else None

def validar_split(cap: str, nombre_split: str, verbose: bool = True) -> bool:
    orig_p = _get_orig_path(cap, nombre_split)
    # La traducción puede ser .html aunque el original sea .xhtml
    trad_p = CAP_DIR / cap / 'fase3' / nombre_split
    if not trad_p.exists():
        trad_alt = trad_p.with_suffix('.html')
        if trad_alt.exists():
            trad_p = trad_alt

    if orig_p is None:
        if verbose:
            print(f"  ✗ {nombre_split}: original no encontrado en epub_extraido/")
        return False
    if not trad_p.exists():
        if verbose:
            print(f"  ✗ {nombre_split}: traducción no encontrada en capitulos/{cap}/fase3/")
        return False

    ho = leer_html(orig_p)
    ht = leer_html(trad_p)
    po = extraer_parrafos(ho)
    pt = extraer_parrafos(ht)

    errores = []
    errores.append(r1_parrafos(po, pt))
    errores.append(r2_anclas(ho, ht))
    errores.append(r3_hrefs(ho, ht))
    errores.append(r4_tags(po, pt))
    errores.append(r5_spans(po, pt))
    errores.append(r6_imagenes(ho, ht))
    errores.append(r7_ingles(pt))
    errores = [e for e in errores if e]

    if verbose:
        if errores:
            print(f"  ✗ {nombre_split}: FAIL")
            for e in errores:
                print(f"    [FAIL] {e}")
        else:
            n_p = len(po)
            print(f"  ✓ {nombre_split}: PASS  ({n_p}p orig / {len(pt)}p trad)")

    return len(errores) == 0

# ─── Validar capítulo ─────────────────────────────────────────────────────────

def validar_capitulo(cap: str) -> tuple[int, int]:
    """Retorna (n_pass, n_total)."""
    valor = CAPITULO_MAP.get(cap)
    if valor is None:
        print(f"  {cap}: no definido en CAPITULO_MAP")
        return 0, 0
    # Normalizar: string → [string]  |  lista → lista
    indices = [valor] if isinstance(valor, str) else valor

    print(f"\n── {cap} ──")
    ok = total = 0
    for item in indices:
        # item puede ser int (índice de split) o str (nombre de archivo)
        if isinstance(item, int):
            nombre = f'index_split_{item:03d}.html'
        else:
            nombre = item if item.endswith(('.html','.xhtml')) else f'{item}.xhtml'
        total += 1
        if validar_split(cap, nombre):
            ok += 1
    return ok, total

# ─── CLI ──────────────────────────────────────────────────────────────────────

def main():
    args = sys.argv[1:]

    if not CAPITULO_MAP:
        print("CAPITULO_MAP vacío — ejecutar extraer.py y definir _lib.py primero")
        sys.exit(1)

    if '--all' in args:
        total_ok = total_all = 0
        resumen = []
        for cap in CAPITULO_MAP:
            ok, total = validar_capitulo(cap)
            total_ok  += ok
            total_all += total
            icon = '✓' if ok == total else '✗'
            resumen.append(f"  {icon} {cap}: {ok}/{total} PASS")

        print('\n' + '=' * 55)
        for r in resumen:
            print(r)
        print('-' * 55)
        label = 'PASS' if total_ok == total_all else 'FAIL'
        print(f"  {label}: {total_ok}/{total_all} archivos")

    elif '--cap' in args:
        idx = args.index('--cap')
        cap = args[idx + 1]
        ok, total = validar_capitulo(cap)
        print(f"\n  {ok}/{total} PASS en {cap}")

    elif '--split' in args:
        idx   = args.index('--split')
        split = args[idx + 1]
        # Buscar en qué cap está
        for cap in CAPITULO_MAP:
            trad_p = CAP_DIR / cap / 'fase3' / split
            if trad_p.exists():
                validar_split(cap, split)
                break
        else:
            print(f"Split '{split}' no encontrado en ningún capítulo")
            sys.exit(1)

    else:
        print(__doc__)
        sys.exit(0)


if __name__ == '__main__':
    main()
