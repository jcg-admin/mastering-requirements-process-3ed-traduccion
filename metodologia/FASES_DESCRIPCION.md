# Metodología: Descripción de Fases
# Proyecto: Mastering the Requirements Process (EN→ES)
# Versión: 1.0


---

## Metodología de análisis aplicada

Ver **METODOLOGIA_LLM.md** para el estándar completo. Resumen:
- Análisis semántico completo (sin muestras ni aproximaciones)
- Inventario exhaustivo de TODOS los elementos del archivo
- Trazabilidad línea por línea: cada script produce `nombre.output.txt`
- Reporte con correspondencias exactas y sin falsos positivos

**Regla invariante:** `python3 script.py 2>&1 | tee script.output.txt`

---


---

## Flujo completo

```
AZW3 → extraer.py → epub_extraido/ → [FASE 0-5 por cap] → ensamblar.py → epub
```

## FASE 0 — Preparación y línea base

**Objetivo:** Conocer la estructura del original antes de traducir.

Acciones:
- Contar párrafos, headings, imágenes, tablas
- Identificar secciones que NO se traducen (código, nombres, URLs)
- Crear `FASE0_resultado.md` con métricas

Herramienta: `python3 herramientas/extraer.py --solo-info`

## FASE 1 — Extracción de estructura

**Objetivo:** Mapear la estructura HTML para preservarla en la traducción.

Acciones:
- Identificar H1, H2, H3 por capítulo
- Mapear IDs de ancla relevantes
- Identificar tablas y figuras con caption

Resultado: `capitulos/capNN/fase1/FASE1_analisis.md`

## FASE 2 — Terminología

**Objetivo:** Establecer el glosario antes de traducir.

Acciones:
- Identificar términos técnicos a conservar en inglés
- Definir traducciones para términos que sí se traducen
- Actualizar `glosario/GLOSARIO_EN_INGLES.md` y `GLOSARIO_TRADUCIDOS.md`

Regla clave: términos del Volere template se conservan en inglés
(Requirement, Stakeholder, Fit Criterion, Rationale…).
Ver `metodologia/CRITERIO_TERMINOS.md`.

## FASE 3 — Traducción

**Objetivo:** Producir el HTML traducido preservando toda la estructura.

Acciones por split:
1. Copiar split original a `capitulos/capNN/fase3/`
2. Traducir párrafo a párrafo (no globalmente)
3. Verificar: `python3 herramientas/detect.py --cap capNN`
4. Corregir problemas detectados
5. Validar: `python3 herramientas/validate.py --cap capNN` → debe dar PASS

Reglas de oro:
- NUNCA modificar atributos id, class, href de elementos HTML
- NUNCA eliminar `<span>`, `<b>`, `<i>` — preservar estructura semántica
- Los términos del glosario EN se conservan tal cual
- Las figuras y tablas: traducir solo el texto, no el código circundante

## FASE 4 — Validación

**Objetivo:** Confirmar que la traducción pasa el gate de integridad.

```bash
python3 herramientas/validate.py --cap capNN    # PASS obligatorio
python3 herramientas/detect.py --cap capNN      # 0 problemas P9/P7
```

Si hay FAIL: volver a FASE 3.

## FASE 5 — Ensamblado y epub

**Objetivo:** Generar el epub traducido final.

```bash
python3 herramientas/ensamblar.py               # flujo completo
python3 herramientas/verify_epub.py *.epub      # E1-E7 PASS
```

---

## Reglas invariantes

1. `fase3/` es la única fuente de verdad de la traducción
2. Ningún split entra a `version_completa/` sin `validate.py PASS`
3. El epub se genera siempre desde `version_completa/` sin transformaciones
4. Ningún epub se entrega sin `verify_epub.py` E1-E7 PASS
5. Todo error nuevo se documenta en `errores/` antes de continuar
