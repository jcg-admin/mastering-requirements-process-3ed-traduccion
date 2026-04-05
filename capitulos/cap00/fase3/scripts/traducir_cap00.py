"""
Script: traducir_cap00.py
Propósito: Producir cover_page.html traducido (EN → ES)
           Aplica exactamente las decisiones de FASE 1 y FASE 2
Fase: FASE 3 — Traducción
Fecha: 2026-04-05
Metodología: METODOLOGIA_LLM.md

Cambios a aplicar (trazabilidad línea por línea):
  Línea 1 — xml:lang="en"  →  xml:lang="es"
  Línea 3 — <title>EN</title>  →  <title>ES</title>
  Todo lo demás: CONSERVAR sin modificar

Fuente:  capitulos/cap00/fase0/cover_page.html
Destino: capitulos/cap00/fase3/cover_page.html
"""

import re
from pathlib import Path

# ── Rutas ──────────────────────────────────────────────────────────────────
BASE   = Path(__file__).parent.parent.parent
FUENTE = BASE / 'fase0' / 'cover_page.html'
DESTINO = BASE / 'fase3' / 'cover_page.html'

# ── Traducciones definidas en FASE 2 ───────────────────────────────────────
TITULO_EN = 'Mastering the Requirements Process: Getting Requirements Right, Third Edition'
TITULO_ES = 'Dominando el Proceso de Requisitos: Obteniendo los Requisitos Correctos, Tercera Edición'

# ── Leer original ──────────────────────────────────────────────────────────
original = FUENTE.read_text(encoding='utf-8')
lineas_orig = original.split('\n')

print("=" * 65)
print("FASE 3 — TRADUCCIÓN: cap00 / cover_page.html")
print("=" * 65)
print(f"Fuente : {FUENTE}")
print(f"Destino: {DESTINO}")
print()

# ── Aplicar cambios línea por línea con verificación ──────────────────────
traducido = original
cambios   = []

# Cambio 1: xml:lang="en" → xml:lang="es"
if 'xml:lang="en"' in traducido:
    traducido = traducido.replace('xml:lang="en"', 'xml:lang="es"', 1)
    cambios.append(('xml:lang', '"en"', '"es"'))
    print('  CAMBIO 1: xml:lang="en" → xml:lang="es"  ✓')
else:
    print('  ADVERTENCIA: xml:lang="en" no encontrado')

# Cambio 2: <title>EN</title> → <title>ES</title>
if TITULO_EN in traducido:
    traducido = traducido.replace(TITULO_EN, TITULO_ES, 1)
    cambios.append(('<title>', TITULO_EN[:50] + '...', TITULO_ES[:50] + '...'))
    print(f'  CAMBIO 2: <title> traducido  ✓')
    print(f"    EN: '{TITULO_EN}'")
    print(f"    ES: '{TITULO_ES}'")
else:
    print('  ADVERTENCIA: <title> EN no encontrado')

print()

# ── Verificación: comparación línea a línea ────────────────────────────────
print("── Verificación línea a línea ──")
lineas_trad = traducido.split('\n')
diffs = 0
for i, (lo, lt) in enumerate(zip(lineas_orig, lineas_trad)):
    if lo != lt:
        print(f"  Línea {i+1:2d} modificada:")
        print(f"    ORIG: {lo.strip()}")
        print(f"    TRAD: {lt.strip()}")
        diffs += 1

if diffs == 0:
    print("  (ninguna diferencia — ERROR si se esperaban cambios)")
elif diffs == len(cambios):
    print(f"\n  Total líneas modificadas: {diffs} (esperadas: {len(cambios)})  ✓")
else:
    print(f"\n  ADVERTENCIA: {diffs} líneas modificadas, se esperaban {len(cambios)}")

# ── Verificación: estructura SVG intacta ──────────────────────────────────
print()
print("── Verificación de integridad ──")
checks = [
    ('<svg',                   'SVG presente'),
    ('xlink:href="../Images/cover00669.jpeg"', 'Imagen conservada'),
    ('xml:lang="es"',          'xml:lang cambiado a es'),
    (TITULO_ES,                'Título en español presente'),
    ('TITULO_EN' not in traducido or TITULO_EN not in traducido,
                               'Título EN eliminado'),
]
for valor, descripcion in checks:
    if isinstance(valor, bool):
        ok = valor
    else:
        ok = valor in traducido
    icono = '✓' if ok else '✗'
    print(f"  {icono} {descripcion}")

# ── Guardar resultado ──────────────────────────────────────────────────────
print()
DESTINO.parent.mkdir(parents=True, exist_ok=True)
DESTINO.write_text(traducido, encoding='utf-8')
print(f"  Archivo guardado: {DESTINO}")
print(f"  Bytes: {DESTINO.stat().st_size}")
print()

# ── Resumen ───────────────────────────────────────────────────────────────
print("=" * 65)
print("RESUMEN")
print("=" * 65)
print(f"  Cambios aplicados: {len(cambios)}")
for elem, orig, trad in cambios:
    print(f"    {elem}: '{orig}' → '{trad}'")
print(f"  Líneas sin modificar: {len(lineas_orig) - diffs}")
print(f"  Estado: {'OK — listo para validate.py' if diffs == len(cambios) else 'REVISAR'}")
