# FASE 2: Análisis de terminología
# Capítulo: cap00 — Portada (cover_page)
# Fecha: 2026-04-05
# Script: fase2/scripts/analisis_terminos_cap00.py
# Output: fase2/scripts/analisis_terminos_cap00.output.txt

---

## Texto completo del archivo (excluyendo tags y CSS)

```
Mastering the Requirements Process: Getting Requirements Right, Third Edition
```

Un único elemento de texto: el `<title>` del head.

---

## Clasificación token a token del título

| Token | Acción | Resultado |
|---|---|---|
| Mastering | TRADUCIR | Dominando |
| the | TRADUCIR | el |
| Requirements | CONSERVAR_EN* | Requirements |
| Process | TRADUCIR | Proceso |
| Getting | TRADUCIR | Obteniendo |
| Requirements | CONSERVAR_EN* | Requisitos** |
| Right | TRADUCIR | Correctos |
| Third | TRADUCIR | Tercera |
| Edition | TRADUCIR | Edición |

\* `Requirements` es término técnico central (ver `CRITERIO_TERMINOS.md`).
\*\* Excepción documentada: en el `<title>` (metadata HTML) se traduce
como "Requisitos" para que el título sea completamente legible en español.

---

## Decisión de traducción

**Opción adoptada: A — Traducción literal**

| | |
|---|---|
| **Original EN** | `Mastering the Requirements Process: Getting Requirements Right, Third Edition` |
| **Traducción ES** | `Dominando el Proceso de Requisitos: Obteniendo los Requisitos Correctos, Tercera Edición` |

**Razón:** El `<title>` es metadata HTML, no contenido visible del libro.
La portada visual es la imagen JPEG — no se modifica. Se adopta traducción
completa para coherencia del metadata del epub.

---

## Excepción al criterio general de términos

En el cuerpo del libro (cap08–cap24), `Requirements` se conserva en inglés
según `metodologia/CRITERIO_TERMINOS.md`.

En este archivo (cap00), `Requirements` se traduce como `Requisitos`
**únicamente** en el `<title>` porque:
1. Es metadata del documento, no contenido técnico
2. El lector no lo ve como parte del texto del libro
3. Los motores de búsqueda y lectores de pantalla lo usan como título de la página

Esta excepción queda documentada aquí y NO aplica al resto del proyecto.

---

## Términos conservados en inglés en este archivo

Ninguno — el único texto (`<title>`) se traduce completamente.

---

## Checklist

- [x] Texto completo inventariado
- [x] Clasificación token a token completada
- [x] Decisión de traducción documentada con razón
- [x] Excepción al criterio general documentada
- [x] Output guardado en `scripts/analisis_terminos_cap00.output.txt`
- [ ] Traducción ejecutada (FASE 3)
