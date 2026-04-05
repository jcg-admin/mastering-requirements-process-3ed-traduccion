"""
Script: analisis_terminos_cap00.py
Propósito: Inventario exhaustivo de términos del cover_page.html
           Clasificación: conservar EN / traducir ES / nombre propio
Fase: FASE 2 — Análisis de terminología
Fecha: 2026-04-05
Metodología: METODOLOGIA_LLM.md
"""

import re
from pathlib import Path

archivo = Path(__file__).parent.parent.parent / 'fase0' / 'cover_page.html'
c = archivo.read_text(encoding='utf-8')

# Texto plano total
texto_plano = re.sub(r'<[^>]+>', '', c).strip()
texto_plano = re.sub(r'\s+', ' ', texto_plano)

print("=" * 65)
print("FASE 2 — ANÁLISIS DE TERMINOLOGÍA: cap00 / cover_page.html")
print("=" * 65)
print()

# ── 1. Todo el texto extraíble ──────────────────────────────────────────────
print("── 1. TEXTO COMPLETO EXTRAÍBLE ──")
print(f"  '{texto_plano}'")
print()

# ── 2. Título del documento ──────────────────────────────────────────────────
print("── 2. ELEMENTO <title> ──")
titulo = re.findall(r'<title>(.*?)</title>', c)[0]
print(f"  Texto completo: '{titulo}'")
print()

# Descomponer el título en tokens
tokens = re.split(r'[\s:,]+', titulo)
tokens = [t for t in tokens if t]
print("  Tokens del título:")
for i, t in enumerate(tokens):
    print(f"    [{i:02d}] '{t}'")
print()

# ── 3. Clasificación término a término ──────────────────────────────────────
print("── 3. CLASIFICACIÓN DE TÉRMINOS ──")
print()

terminos = [
    ("Mastering",    "the",      "TRADUCIR",       "Dominando"),
    ("the",          "",         "TRADUCIR",       "el"),
    ("Requirements", "",         "CONSERVAR_EN",   "Requirements (término técnico central)"),
    ("Process",      "",         "TRADUCIR",       "Proceso"),
    ("Getting",      "",         "TRADUCIR",       "Obteniendo"),
    ("Requirements", "",         "CONSERVAR_EN",   "Requirements (ídem)"),
    ("Right",        "",         "TRADUCIR",       "Correctos"),
    ("Third",        "",         "TRADUCIR",       "Tercera"),
    ("Edition",      "",         "TRADUCIR",       "Edición"),
]

print(f"  {'Token':<15} {'Acción':<16} {'Resultado / Razón'}")
print(f"  {'-'*14} {'-'*15} {'-'*35}")
for token, _, accion, resultado in terminos:
    print(f"  {token:<15} {accion:<16} {resultado}")

print()

# ── 4. Decisión de traducción del título ────────────────────────────────────
print("── 4. OPCIONES DE TRADUCCIÓN DEL TÍTULO ──")
print()

opciones = [
    ("A — Traducción literal",
     "Dominando el Proceso de Requisitos: Obteniendo los Requisitos Correctos, Tercera Edición",
     "Fiel al original. 'Mastering' → 'Dominando' es la opción más directa."),
    ("B — Traducción adaptada",
     "El Proceso de Requisitos: Guía para Obtener los Requisitos Correctos, Tercera Edición",
     "'Mastering' se neutraliza. Más natural pero pierde la fuerza del original."),
    ("C — Conservar título en inglés",
     "Mastering the Requirements Process: Getting Requirements Right, Third Edition",
     "Práctica común en libros técnicos. Mantiene reconocimiento del título original."),
]

for letra, texto, razon in opciones:
    print(f"  {letra}:")
    print(f"    '{texto}'")
    print(f"    → {razon}")
    print()

print("  DECISIÓN ADOPTADA: Opción A — Traducción literal")
print("  Razón: La portada visual (imagen JPEG) no se modifica.")
print("         El <title> es solo metadata HTML — puede ser más libre.")
print("         Se adopta A para coherencia con el resto del proyecto.")
print()

# ── 5. Términos que se conservan en inglés (glosario) ──────────────────────
print("── 5. TÉRMINOS CONSERVADOS EN INGLÉS (del glosario) ──")
print()
conservados = [
    ("Requirements", "Término técnico central del libro y del proceso Volere"),
]
for termino, razon in conservados:
    print(f"  '{termino}': {razon}")

print()
print("  NOTA: En el título HTML se decide TRADUCIR 'Requirements Process'")
print("  como 'Proceso de Requisitos' porque es metadata, no contenido.")
print("  En el cuerpo del libro (cap08+) 'Requirements' se conserva en inglés")
print("  según metodologia/CRITERIO_TERMINOS.md")
print()

# ── 6. Resumen ───────────────────────────────────────────────────────────────
print("=" * 65)
print("RESUMEN PARA FASE 3")
print("=" * 65)
print()
print("  Elemento    : <title>")
print("  Original EN : 'Mastering the Requirements Process: Getting Requirements Right, Third Edition'")
print("  Traducción  : 'Dominando el Proceso de Requisitos: Obteniendo los Requisitos Correctos, Tercera Edición'")
print()
print("  Atributo    : xml:lang")
print("  Original    : en")
print("  Traducción  : es")
print()
print("  Términos EN conservados en este archivo: 0")
print("  (Requirements en el <title> se traduce por ser metadata)")
