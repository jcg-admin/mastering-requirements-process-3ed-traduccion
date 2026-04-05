#!/usr/bin/env python3
"""
detect.py  —  FASE 1: ANALIZAR — Detectar problemas en las traducciones
=========================================================================
Mastering the Requirements Process (EN→ES)

Checks:
  P1  Párrafos idénticos original=traducción (texto sin traducir)
  P3  Hrefs extra en traducción (no estaban en original)
  P5  Spans semánticos: diff > ±10
  P7  Inglés residual en texto plano (palabras funcionales EN no esperadas)
  P9  Truncamiento: ratio < 0.20 y traducción termina sin puntuación de cierre

ESTADO: Operativo — adaptar CAPITULO_MAP en _lib.py primero

Uso:
    python3 herramientas/detect.py --all
    python3 herramientas/detect.py --cap cap01
"""

import re
import sys
from pathlib import Path
from typing import Iterator

BASE = Path(__file__).parent.parent
sys.path.insert(0, str(BASE / 'herramientas'))
from _lib import (CAPITULO_MAP, CAP_DIR, ORIG_DIR, leer_html,
                  extraer_parrafos, extraer_hrefs, contar_spans_semanticos,
                  tiene_ingles_residual)

# ─── Helpers ──────────────────────────────────────────────────────────────────

def problema(codigo, desc, parrafo=None, orig='', trad='') -> dict:
    return {'codigo': codigo, 'desc': desc,
            'parrafo': parrafo, 'orig': orig, 'trad': trad}

# ─── Checks ───────────────────────────────────────────────────────────────────

def check_identicos(po, pt) -> Iterator[dict]:
    """P1: Párrafos sin traducir (texto idéntico al original EN)."""
    for p_o, p_t in zip(po, pt):
        if (p_o.texto == p_t.texto
                and len(p_o.texto) > 20
                and re.search(r'\b(the|requirements?|shall|must)\b',
                              p_o.texto, re.I)):
            yield problema('P1', 'Párrafo no traducido (idéntico al original)',
                           p_o.indice, p_o.texto[:50], p_t.texto[:50])

def check_hrefs_extra(ho, ht) -> Iterator[dict]:
    """P3: Hrefs extra en la traducción."""
    hrefs_o = set(h for h in extraer_hrefs(ho) if not h.startswith('http'))
    hrefs_t = set(h for h in extraer_hrefs(ht) if not h.startswith('http'))
    for href in sorted(hrefs_t - hrefs_o):
        yield problema('P3', f"Href extra: {href!r}", orig='', trad=href)

def check_spans(po, pt) -> Iterator[dict]:
    """P5: Diferencia > ±10 en spans semánticos."""
    n_o = sum(contar_spans_semanticos(p.html) for p in po)
    n_t = sum(contar_spans_semanticos(p.html) for p in pt)
    if abs(n_o - n_t) > 10:
        yield problema('P5',
                       f"Span semántico: orig={n_o} trad={n_t} (diff={n_t-n_o:+d})",
                       orig=str(n_o), trad=str(n_t))

def check_ingles(po) -> Iterator[dict]:
    """P7: Inglés residual en texto plano."""
    # Términos técnicos que se conservan intencionalmente
    CONSERVADOS = {
        'requirements', 'stakeholder', 'use case', 'use cases',
        'sprint', 'backlog', 'volere', 'shall', 'business analyst',
    }
    patron = re.compile(
        r'\b(the|requirements?|stakeholder|shall|must|should|'
        r'whereas|furthermore|nevertheless|thereof|herein|'
        r'whereby|notwithstanding)\b', re.I)

    for p_t in po:
        palabras = patron.findall(p_t.texto)
        reales   = [w for w in palabras if w.lower() not in CONSERVADOS]
        if len(reales) > 3:
            yield problema('P7',
                           f"Inglés residual ({len(reales)} palabras): "
                           f"{reales[:4]}",
                           p_t.indice, '', p_t.texto[:50])

def check_truncamiento(po, pt) -> Iterator[dict]:
    """P9: Truncamiento real (frase cortada sin puntuación de cierre)."""
    CIERRE = {'.', ':', '»', '"', ')', ']', '!', '?', '°', '…', ';'}
    if len(po) != len(pt):
        return
    for p_o, p_t in zip(po, pt):
        if p_o.html == p_t.html:
            continue
        if not p_o.texto or not p_t.texto:
            continue
        if len(p_o.texto) <= 30:
            continue
        orig_norm = re.sub(r'\s+', ' ', p_o.texto).strip()
        trad_norm = re.sub(r'\s+', ' ', p_t.texto).strip()
        ratio = len(trad_norm) / len(orig_norm) if orig_norm else 1
        if ratio >= 0.20:
            continue
        fin = trad_norm.rstrip()[-1] if trad_norm.rstrip() else ''
        if fin not in CIERRE:
            yield problema('P9',
                           f"Truncamiento (ratio={ratio:.2f}, termina en "
                           f"'...{trad_norm[-20:]}')",
                           p_o.indice, orig_norm[:50], trad_norm[:50])

CHECKS = [check_identicos, check_hrefs_extra, check_spans,
          check_ingles, check_truncamiento]

# ─── Analizar split ───────────────────────────────────────────────────────────

def _get_orig_path(nombre_split: str) -> Path:
    candidatos = list(ORIG_DIR.rglob(nombre_split))
    if not candidatos:
        base = Path(nombre_split).stem
        candidatos = (list(ORIG_DIR.rglob(f'{base}.html'))
                      + list(ORIG_DIR.rglob(f'{base}.xhtml')))
    return candidatos[0] if candidatos else None

def analizar_split(cap: str, nombre_split: str) -> list[dict]:
    orig_p = _get_orig_path(nombre_split)
    trad_p = CAP_DIR / cap / 'fase3' / nombre_split
    if orig_p is None or not trad_p.exists():
        return []

    ho = leer_html(orig_p); ht = leer_html(trad_p)
    po = extraer_parrafos(ho); pt = extraer_parrafos(ht)

    problemas = []
    for fn in CHECKS:
        sig = fn.__code__.co_varnames[:fn.__code__.co_argcount]
        if set(sig) <= {'po', 'pt'}:
            problemas.extend(fn(po, pt))
        elif set(sig) <= {'ho', 'ht'}:
            problemas.extend(fn(ho, ht))
        elif set(sig) <= {'po'}:
            problemas.extend(fn(pt))
        else:
            # función con múltiples args
            try:
                problemas.extend(fn(po, pt, ho, ht))
            except TypeError:
                pass
    return problemas

# ─── CLI ──────────────────────────────────────────────────────────────────────

def _nombre_split(item) -> str:
    if isinstance(item, int):
        return f'index_split_{item:03d}.html'
    return item if item.endswith(('.html','.xhtml')) else f'{item}.xhtml'

def main():
    args = sys.argv[1:]

    if not CAPITULO_MAP:
        print("CAPITULO_MAP vacío — ejecutar extraer.py y definir _lib.py primero")
        sys.exit(1)

    caps_target = list(CAPITULO_MAP.keys())
    if '--cap' in args:
        caps_target = [args[args.index('--cap') + 1]]

    total_ok = total_all = 0
    resumen  = []

    for cap in caps_target:
        valor   = CAPITULO_MAP.get(cap)
        indices = [valor] if isinstance(valor, str) else (valor or [])
        splits  = [_nombre_split(i) for i in indices]
        cap_problemas = 0
        cap_ok = 0

        for split in splits:
            probs = analizar_split(cap, split)
            total_all += 1
            if probs:
                cap_problemas += len(probs)
                print(f"\n  {split}  [{len(probs)} problema(s)]")
                for p in probs:
                    loc = f" P{p['parrafo']:03d}" if p['parrafo'] is not None else ''
                    print(f"    [{p['codigo']}]{loc} {p['desc']}")
                    if p['orig']:
                        print(f"      (orig='{p['orig']}' → trad='{p['trad']}')")
            else:
                cap_ok += 1
                total_ok += 1

        icon = '✓' if cap_problemas == 0 else '✗'
        msg  = (f"{icon} {cap}: {cap_ok}/{len(splits)} archivos OK"
                + (f"  — {cap_problemas} problema(s)" if cap_problemas else ''))
        resumen.append(msg)

    print('\n' + '═' * 55)
    for r in resumen:
        print(f"  {r}")
    print('─' * 55)
    print(f"  Total: {total_ok}/{total_all} OK | "
          f"{total_all - total_ok} con problemas")


if __name__ == '__main__':
    main()
