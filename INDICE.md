# Mastering the Requirements Process — Traducción EN→ES
# Edición: 3ra (2012/2014)
# Directorio: mastering-requirements-process-3ed-traduccion/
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

---

## Estado del proyecto

| Elemento | Estado |
|---|---|
| AZW3 original | PENDIENTE — subir al sistema |
| epub extraído | PENDIENTE — ejecutar extraer.py |
| CAPITULO_MAP | PENDIENTE — definir en _lib.py tras extraer |
| Herramientas | LISTAS |
| Capítulos inicializados | PENDIENTE — ejecutar inicializar.py |
| Traducción | NO INICIADA |

---

## Estructura de cada capítulo (patrón qemu/arc42)

```
capitulos/capNN/
  fase0/
    scripts/
    chapNN.html           ← ORIGINAL EN (copia de epub_extraido/)
    FASE0_resultado.md    ← métricas de línea base
  fase1/scripts/          ← análisis de estructura
  fase2/scripts/          ← análisis de términos
  fase3/
    scripts/              ← scripts de traducción por bloques
    chapNN.html           ← TRADUCCIÓN ES (fuente de verdad)
  fase4/scripts/          ← validación
  fase5/scripts/          ← resultados
```

El archivo original de cada capítulo se copia a su `fase0/` propio.
Eso permite trabajar el capítulo de forma autónoma sin depender de epub_extraido/.

---

## Flujo de trabajo

```
[1] Subir AZW3 → epub_original/
         ↓
[2] python3 herramientas/extraer.py
    → convierte AZW3 → epub
    → extrae splits + imágenes → epub_extraido/
    → detecta capítulos del TOC
         ↓
[3] Definir CAPITULO_MAP en herramientas/_lib.py
         ↓
[4] python3 herramientas/inicializar.py
    → crea capitulos/capNN/faseX/scripts/
    → copia original de cada cap a su fase0/
    → genera FASE0_resultado.md por cap
         ↓
[5] Por capítulo (cap por cap):
    FASE 1: Análisis de estructura HTML
    FASE 2: Identificación de términos
    FASE 3: Traducción (por bloques de ~15 párrafos)
             → detect.py --cap capNN    (0 problemas P9/P7)
             → validate.py --cap capNN  (PASS)
         ↓
[6] python3 herramientas/ensamblar.py
    → gate validate.py --all
    → copia fase3/ → version_completa/
    → genera epub
         ↓
[7] python3 herramientas/verify_epub.py *.epub
    → E1-E7 PASS
```

---

## Notas sobre el formato AZW3

El AZW3 (Kindle Format 8) se convierte a epub con la librería `mobi`:

```python
import mobi
tempdir, epub_path = mobi.extract('libro.azw3')
```

La estructura resultante puede ser OEBPS/ o plana según el libro.
Se determina al ejecutar `extraer.py`.

---

## Diferencias con proyectos anteriores

| Aspecto | arc42 | basiswissen | qemu | **mastering** |
|---|---|---|---|---|
| Formato orig | epub | epub | epub | **AZW3** |
| Idioma | EN | DE | ZH | **EN** |
| Estructura | 1 xhtml/cap | splits múltiples | 1 xhtml/cap | **por determinar** |
| fase0/ | html+xhtml | FASE0_resultado | xhtml+scripts | **html+scripts** |
