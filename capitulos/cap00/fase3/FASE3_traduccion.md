# FASE 3: Traducción
# Capítulo: cap00 — Portada (cover_page)
# Fecha: 2026-04-05
# Script: fase3/scripts/traducir_cap00.py
# Output: fase3/scripts/traducir_cap00.output.txt

---

## Cambios aplicados

Exactamente 2 modificaciones, línea por línea:

| Línea | Elemento | Original EN | Traducción ES |
|---|---|---|---|
| 1 | `xml:lang` | `"en"` | `"es"` |
| 3 | `<title>` | `Mastering the Requirements Process: Getting Requirements Right, Third Edition` | `Dominando el Proceso de Requisitos: Obteniendo los Requisitos Correctos, Tercera Edición` |

Las 14 líneas restantes: **sin modificar**.

## Verificación

| Herramienta | Resultado |
|---|---|
| `detect.py --cap cap00` | 0 problemas ✓ |
| `validate.py --cap cap00` | PASS (0p orig / 0p trad) ✓ |

## Archivo producido

`capitulos/cap00/fase3/cover_page.html` — 668 bytes

```xml
<?xml version="1.0" encoding="utf-8"?><!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xml:lang="es">
<head>
  <title>Dominando el Proceso de Requisitos: Obteniendo los Requisitos Correctos, Tercera Edición</title>
  ...
  [SVG con imagen de portada — sin modificar]
  ...
</html>
```

## Checklist

- [x] Script de traducción ejecutado
- [x] Diferencias verificadas: exactamente 2 líneas modificadas
- [x] `detect.py`: 0 problemas
- [x] `validate.py`: PASS
- [x] Outputs guardados en `scripts/`
