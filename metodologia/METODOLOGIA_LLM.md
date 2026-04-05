# METODOLOGÍA LLM — Análisis y Traducción
# Proyecto: Mastering the Requirements Process (EN→ES)
# Versión: 1.0 | Fecha: 2026-04-05

---

## Principio fundamental

El análisis asistido por LLM no es una heurística estadística sino un
**análisis semántico completo** sobre cada archivo. Cada salida Python
queda guardada en `.output.txt` para trazabilidad permanente.

---

## Metodología LLM aplicada en cada fase

### Análisis semántico completo

No se trabaja con muestras ni aproximaciones.
Cada script analiza **todo** el archivo — cada párrafo, cada tag,
cada atributo — y reporta el inventario completo.

```python
# MAL: aproximación
n_parrafos = len(re.findall(r'<p>', html))   # ignora <p class="...">

# BIEN: exhaustivo
n_parrafos = len(re.findall(r'<p\b[^>]*>', html))
parrafos   = re.findall(r'<p\b[^>]*>(.*?)</p>', html, re.DOTALL)
```

### Inventario exhaustivo de TODOS los elementos

El script de línea base de FASE 0 reporta:

| Elemento | Qué se mide |
|---|---|
| `<p>` | Todos los párrafos, con su contenido y posición |
| `<h1>` `<h2>` `<h3>` | Todos los encabezados con texto |
| `<table>` | Todas las tablas, filas y columnas |
| `<figure>` `<img>` | Todas las imágenes con su `src` y `alt` |
| `id=` | Todas las anclas — crítico para hipervínculos |
| `href=` | Todos los enlaces internos y externos |
| `<em>` `<strong>` `<code>` | Todos los tags semánticos |
| `<span>` | Todos los spans con su clase |
| CSS inline | Cualquier estilo que afecte la presentación del texto |
| Texto no envuelto | Texto fuera de `<p>` (en divs, td, li, etc.) |

### Trazabilidad línea por línea

Cada script produce un reporte con **número de línea o índice** de cada
elemento para que sea reproducible y auditable.

```
P000 (línea 42): "in which we consider the essential contribution..."
P001 (línea 45): "Truth 1"
P002 (línea 47): "The most important property of software..."
```

### Reporte detallado con correspondencias exactas

En FASE 1 (estructura) el reporte incluye:
- Índice del elemento
- Línea en el archivo fuente
- Contenido original completo
- Tipo de elemento (párrafo, heading, celda, etc.)
- Acción requerida (TRADUCIR / CONSERVAR / IGNORAR)

En FASE 3 (traducción) el reporte incluye:
- Párrafo original EN
- Traducción ES producida
- Términos del glosario aplicados
- Flags si hay dudas o decisiones especiales

### Sin falsos positivos

Antes de reportar un problema, el script verifica:
1. ¿El texto detectado como "no traducido" es un término conservado en inglés? → No es error.
2. ¿La diferencia de longitud es por densidad del inglés? → Aplicar umbral calibrado.
3. ¿El href "extra" apunta a un anchor que existe? → Falso positivo documentado.

Todo lo que se reporta como problema tiene evidencia directa en el texto.

---

## Flujo de trabajo por fase con trazabilidad

```
FASE 0
  └── scripts/linea_base_capNN.py          → linea_base_capNN.output.txt
  └── FASE0_resultado.md                    (análisis manual basado en output)

FASE 1
  └── scripts/analisis_estructura_capNN.py → analisis_estructura_capNN.output.txt
  └── FASE1_analisis.md                     (decisiones basadas en output)

FASE 2
  └── scripts/analisis_terminos_capNN.py   → analisis_terminos_capNN.output.txt
  └── FASE2_terminos.md                     (glosario del capítulo)

FASE 3
  └── scripts/traducir_capNN_bXX_pYYY_pZZZ.py  → traducir_capNN_bXX_pYYY_pZZZ.output.txt
  └── partNNNN.html                              (resultado final ensamblado)

FASE 4
  └── scripts/validar_capNN.py             → validar_capNN.output.txt
  └── FASE4_validacion.md                   (resumen del gate)

FASE 5
  └── FASE5_resultados.md                   (métricas finales y lecciones)
```

---

## Reglas de nombrado de scripts y outputs

```
linea_base_capNN.py           → linea_base_capNN.output.txt
analisis_estructura_capNN.py  → analisis_estructura_capNN.output.txt
analisis_terminos_capNN.py    → analisis_terminos_capNN.output.txt
traducir_capNN_b01_p000_p015.py → traducir_capNN_b01_p000_p015.output.txt
validar_capNN.py              → validar_capNN.output.txt
```

Regla: **nombre_script.py → nombre_script.output.txt**
Siempre en el mismo directorio `scripts/`.
Siempre con `python3 script.py 2>&1 | tee script.output.txt`

---

## Por qué guardar el output como archivo

1. **Trazabilidad permanente**: el output del análisis queda en git,
   asociado al commit donde se realizó el trabajo.
2. **Reproducibilidad**: se puede verificar que el análisis fue correcto
   sin tener que re-ejecutar el script.
3. **Auditoría de errores**: si validate.py detecta un problema posterior,
   se puede comparar con el output de análisis para entender qué se vio
   y qué se pasó por alto.
4. **Contexto para el LLM**: en sesiones futuras, el output.txt es
   una fuente de verdad inmediata sin necesidad de re-analizar.

---

## Ejemplo de output bien formateado (FASE 0)

```
=== LÍNEA BASE: cap08 — part0007 (Ch. 1: Some Fundamental Truths) ===

Archivo      : part0007.html
Bytes        : 30,891
Líneas       : 312
Párrafos <p> : 94

--- Encabezados ---
H2 [línea  5]: "1. Some Fundamental Truths"
H3 [línea  8]: "Truth 1"
H3 [línea 22]: "Truth 2"
...

--- Imágenes ---
[línea 45]: src="../Images/image00485.jpeg"  alt=""
[línea 78]: src="../Images/image00486.jpeg"  alt=""

--- IDs (anclas) ---
[línea  5]: id="ch01"
[línea  8]: id="ch01lev1sec1"
...

--- Contenido por párrafo ---
P000 [línea 6 ]: <em>in which we consider the essential contribution...</em>
P001 [línea 10]: "Truth 1"
P002 [línea 11]: "The most important property of software is not the..."
...
```
