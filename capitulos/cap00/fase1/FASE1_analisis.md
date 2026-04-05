# FASE 1: Extracción y análisis de estructura
# Capítulo: cap00 — Portada (cover_page)
# Fecha: 2026-04-05
# Script: fase1/scripts/analisis_estructura_cap00.py
# Output: fase1/scripts/analisis_estructura_cap00.output.txt

---

## Resultado del inventario exhaustivo

| Elemento | Cantidad | Detalle |
|---|---|---|
| `<h1>` / `<h2>` / `<h3>` | 0 | Ninguno |
| Párrafos `<p>` | 0 | Ninguno |
| Imágenes | 1 | SVG xlink:href line 12 |
| IDs (anclas) | 0 | Ninguno |
| `<title>` | 1 | Línea 3 |
| `xml:lang` | 1 | Línea 1 (`en`) |
| SVG | 1 | Portada embebida |
| CSS inline | 1 | 85 chars (centrado) |

## Mapa de acciones para FASE 3

| Línea | Elemento | Acción | EN → ES |
|---|---|---|---|
| 1 | `xml:lang="en"` | CAMBIAR | `xml:lang="es"` |
| 3 | `<title>` | TRADUCIR | ver abajo |
| 11-14 | SVG completo | CONSERVAR | sin modificar |

### Traducción del `<title>`

**Original (EN):**
`Mastering the Requirements Process: Getting Requirements Right, Third Edition`

**Traducción (ES):**
`Dominando el Proceso de Requisitos: Obteniendo los Requisitos Correctos, Tercera Edición`

Nota: El título visible en la portada es la imagen JPEG — no se modifica.
El `<title>` es solo el metadata HTML del documento.

## Complejidad de la traducción

Muy baja — 1 elemento de texto + 1 atributo de idioma.
No hay párrafos, tablas, figuras con alt text ni anclas que gestionar.

## Checklist

- [x] Inventario exhaustivo de elementos completado
- [x] Mapa de acciones definido (línea por línea)
- [x] Traducción del `<title>` decidida
- [x] Output guardado en `scripts/analisis_estructura_cap00.output.txt`
- [ ] Traducción ejecutada (FASE 3)
