# FASE 0: Preparación y línea base
# Capítulo: cap00 — Portada (cover_page)
# Archivo: cover_page.xhtml → cover_page.html
# Fecha: 2026-04-05

---

## Descripción

Portada del libro. Contiene únicamente una imagen SVG con la portada JPEG.
No hay párrafos de texto, tablas ni contenido narrativo.

## Línea base

| Métrica | Valor |
|---|---|
| Archivo original | cover_page.xhtml (656 bytes) |
| Párrafos `<p>` | 0 |
| Imágenes | 1 (cover00669.jpeg via SVG) |
| Texto traducible | Solo el `<title>` del head |

## Elementos del archivo

| Elemento | Contenido | Acción |
|---|---|---|
| `<title>` | Mastering the Requirements Process: Getting Requirements Right, Third Edition | TRADUCIR |
| `xml:lang` | en | CAMBIAR → es |
| SVG + imagen | cover00669.jpeg | CONSERVAR tal cual |
| CSS interno | centrado de la imagen | CONSERVAR |

## Traducción del título

**Original:**
`Mastering the Requirements Process: Getting Requirements Right, Third Edition`

**Traducción:**
`Dominando el Proceso de Requisitos: Obteniendo los Requisitos Correctos, Tercera Edición`

Nota: "Mastering" es difícil de traducir literalmente. Opciones:
- "Dominando el Proceso de Requisitos" — más natural en español
- "El Proceso de Requisitos: Guía Completa" — más libre
- Conservar el título en inglés (como es habitual en libros técnicos)

Decisión adoptada: traducir el `<title>` HTML pero conservar el título
en la portada visual (que es la imagen JPEG — no modificable).

## Checklist

- [x] Original copiado a fase0/
- [x] Análisis de contenido completado
- [x] Elementos traducibles identificados
- [ ] Traducción completada (FASE 3)
- [ ] Validación PASS (FASE 4)
- [ ] Resultados documentados (FASE 5)
