# Mastering the Requirements Process — Traducción EN→ES
# Directorio: mastering-requirements-process-traduccion/
# Fecha inicio: 2026-04-04

---

## Datos del libro

| Campo | Valor |
|---|---|
| Título original | Mastering the Requirements Process: Getting Requirements Right |
| Autores | James Robertson, Suzanne Robertson |
| Edición | 3ra (2012 / 2014) |
| Editorial | Pearson Education / Addison-Wesley |
| Formato original | AZW3 (Kindle Format 8) |
| Idioma original | Inglés |
| Idioma destino | Español |
| ISBN (aprox.) | 978-0-321-81574-3 |

---

## Estado del proyecto

| Elemento | Estado |
|---|---|
| AZW3 original | PENDIENTE — debe subirse al sistema |
| epub extraído | PENDIENTE — se genera al subir el AZW3 |
| CAPITULO_MAP | PENDIENTE — se define tras extraer el epub |
| Herramientas | LISTAS — adaptadas de proyectos anteriores |
| Traducción | NO INICIADA |

---

## Flujo de trabajo

```
[1] Subir AZW3 → epub_original/
         ↓
[2] python3 herramientas/extraer.py
    → convierte AZW3 → epub (via librería mobi)
    → extrae splits HTML + imágenes → epub_extraido/
    → genera CAPITULO_MAP automáticamente
         ↓
[3] Definir capitulos/ por capítulo
         ↓
[4] FASE 0: Análisis de estructura por capítulo
[5] FASE 1: Extracción de términos clave
[6] FASE 2: Traducción (split por split)
    → detect.py → corrección → validate.py (por split)
         ↓
[7] python3 herramientas/ensamblar.py
    → gate validate.py → version_completa/ → epub
         ↓
[8] python3 herramientas/verify_epub.py
```

---

## Notas sobre el formato AZW3

El AZW3 (Kindle Format 8) es un formato propietario de Amazon.
Se convierte a epub usando la librería `mobi` (Python):

```python
import mobi
tempdir, epub_path = mobi.extract('libro.azw3')
# epub_path apunta al epub generado en tempdir/mobi8/
```

El epub generado puede tener una estructura distinta a epub producidos
directamente por herramientas como Calibre. La extracción puede generar:
- Una sola página HTML grande (mobi7) o
- Múltiples splits (mobi8/KF8)

Se preferirá la versión KF8 (epub con splits) si está disponible.

---

## Diferencias clave vs proyectos anteriores

| Aspecto | arc42 | basiswissen | **mastering-requirements** |
|---|---|---|---|
| Formato original | epub | epub | **AZW3** |
| Idioma orig | EN | DE | **EN** |
| Estructura | 1 xhtml/cap | múltiples splits | **por determinar** |
| Imágenes | OEBPS/Images/ | raíz plana | **por determinar** |

---

## Pendientes antes de iniciar traducción

1. Subir `Robertson_Mastering_Requirements_3ed.azw3` (o nombre equivalente)
   al sistema como upload
2. Ejecutar `python3 herramientas/extraer.py` para extraer el epub
3. Revisar estructura del epub extraído
4. Definir CAPITULO_MAP en `herramientas/_lib.py`
5. Crear directorios de capítulos con `herramientas/inicializar.py`
