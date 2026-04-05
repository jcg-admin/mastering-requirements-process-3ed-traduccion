"""
Script: validar_cap00.py
Propósito: Validación exhaustiva de cover_page.html traducido
           Verificación punto a punto de todos los requisitos
Fase: FASE 4 — Validación
Fecha: 2026-04-05
Metodología: METODOLOGIA_LLM.md

Fuente comparación:
  Original EN: capitulos/cap00/fase0/cover_page.html
  Traducido ES: capitulos/cap00/fase3/cover_page.html
"""

import re
from pathlib import Path

BASE   = Path(__file__).parent.parent.parent
ORIG   = BASE / 'fase0' / 'cover_page.html'
TRAD   = BASE / 'fase3' / 'cover_page.html'

orig = ORIG.read_text(encoding='utf-8')
trad = TRAD.read_text(encoding='utf-8')

lineas_o = orig.split('\n')
lineas_t = trad.split('\n')

ok      = []
errores = []

def check(nombre, condicion, detalle=''):
    if condicion:
        ok.append(nombre)
    else:
        errores.append((nombre, detalle))

print("=" * 65)
print("FASE 4 — VALIDACIÓN: cap00 / cover_page.html")
print("=" * 65)
print()

# ── 1. Estructura del archivo ────────────────────────────────────────────────
print("── 1. ESTRUCTURA HTML ──")

check("Declaración XML presente",
      '<?xml version="1.0" encoding="utf-8"?>' in trad)

check("DOCTYPE presente",
      '<!DOCTYPE html>' in trad)

check("Namespace XHTML presente",
      'xmlns="http://www.w3.org/1999/xhtml"' in trad)

check("Tag <head> presente",
      '<head>' in trad)

check("Tag <body> presente",
      '<body>' in trad)

check("Tag </html> presente",
      '</html>' in trad)

check("Número de líneas conservado",
      len(lineas_o) == len(lineas_t),
      f"orig={len(lineas_o)} trad={len(lineas_t)}")

for r in ok[-7:] + []:
    print(f"  ✓ {r}")

# ── 2. Cambios requeridos ────────────────────────────────────────────────────
print()
print("── 2. CAMBIOS REQUERIDOS (FASE 2 → FASE 3) ──")

# xml:lang cambiado
check("xml:lang cambiado de 'en' a 'es'",
      'xml:lang="es"' in trad and 'xml:lang="en"' not in trad)

# Título traducido
TITULO_ES = 'Dominando el Proceso de Requisitos: Obteniendo los Requisitos Correctos, Tercera Edición'
TITULO_EN = 'Mastering the Requirements Process: Getting Requirements Right, Third Edition'

check("<title> en español presente",
      TITULO_ES in trad)

check("<title> en inglés eliminado",
      TITULO_EN not in trad)

# ── 3. Elementos conservados ────────────────────────────────────────────────
print()
print("── 3. ELEMENTOS CONSERVADOS SIN MODIFICAR ──")

# SVG intacto
svg_o = re.findall(r'<svg([^>]*)>', orig)
svg_t = re.findall(r'<svg([^>]*)>', trad)
check("SVG atributos conservados",
      svg_o == svg_t,
      f"orig={svg_o} trad={svg_t}")

# Imagen conservada
img_o = re.findall(r'xlink:href=["\']([^"\']+)["\']', orig)
img_t = re.findall(r'xlink:href=["\']([^"\']+)["\']', trad)
check("xlink:href imagen conservada",
      img_o == img_t,
      f"orig={img_o} trad={img_t}")

check("Referencia a cover00669.jpeg presente",
      '../Images/cover00669.jpeg' in trad)

# CSS inline conservado
css_o = re.findall(r'<style[^>]*>(.*?)</style>', orig, re.DOTALL)
css_t = re.findall(r'<style[^>]*>(.*?)</style>', trad, re.DOTALL)
check("CSS inline conservado",
      css_o == css_t)

# viewBox conservado
vb_o = re.findall(r'viewBox=["\']([^"\']+)["\']', orig)
vb_t = re.findall(r'viewBox=["\']([^"\']+)["\']', trad)
check("viewBox SVG conservado",
      vb_o == vb_t,
      f"orig={vb_o} trad={vb_t}")

# preserveAspectRatio
par_o = re.findall(r'preserveAspectRatio=["\']([^"\']+)["\']', orig)
par_t = re.findall(r'preserveAspectRatio=["\']([^"\']+)["\']', trad)
check("preserveAspectRatio conservado",
      par_o == par_t)

# ── 4. Verificaciones de calidad ─────────────────────────────────────────────
print()
print("── 4. CALIDAD DE LA TRADUCCIÓN ──")

# Sin inglés residual en texto visible
texto_plano = re.sub(r'<[^>]+>', '', trad)
texto_plano = re.sub(r'\s+', ' ', texto_plano).strip()
# Eliminar el CSS inline del texto plano
texto_plano = re.sub(r'svg\s*\{.*?\}', '', texto_plano)
texto_plano = re.sub(r'body\s*\{.*?\}', '', texto_plano)

check("Texto plano está en español (sin inglés residual)",
      'Mastering' not in texto_plano and 'Getting Requirements Right' not in texto_plano)

check("Título ES contiene acentos correctos",
      'Dominando' in trad and 'Requisitos' in trad and 'Edición' in trad)

check("Encoding UTF-8 válido (acentos presentes)",
      'Dominando el Proceso de Requisitos' in trad)

# ── 5. Verificación contra herramientas del proyecto ────────────────────────
print()
print("── 5. GATE detect.py + validate.py ──")

import subprocess, sys
HERRA = Path(__file__).parent.parent.parent.parent.parent / 'herramientas'

r_detect = subprocess.run(
    [sys.executable, str(HERRA / 'detect.py'), '--cap', 'cap00'],
    capture_output=True, text=True,
    cwd=str(HERRA.parent)
)
check("detect.py: 0 problemas",
      '0 con problemas' in r_detect.stdout or 'archivos OK' in r_detect.stdout)

r_valid = subprocess.run(
    [sys.executable, str(HERRA / 'validate.py'), '--cap', 'cap00'],
    capture_output=True, text=True,
    cwd=str(HERRA.parent)
)
check("validate.py: PASS",
      'PASS' in r_valid.stdout and 'FAIL' not in r_valid.stdout)

# ── Imprimir resultados ──────────────────────────────────────────────────────
print()
print("=" * 65)
print("RESULTADO FINAL")
print("=" * 65)
print()

total = len(ok) + len(errores)

for nombre in ok:
    print(f"  ✓ {nombre}")

if errores:
    print()
    for nombre, detalle in errores:
        print(f"  ✗ {nombre}")
        if detalle:
            print(f"      {detalle}")

print()
print(f"  Validaciones OK  : {len(ok)}/{total}")
print(f"  Errores          : {len(errores)}/{total}")
print()

if not errores:
    print("  ESTADO: APROBADO — listo para FASE 5")
else:
    print("  ESTADO: RECHAZADO — corregir errores y re-validar")
