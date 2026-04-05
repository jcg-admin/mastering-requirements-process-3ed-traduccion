#!/usr/bin/env python3
"""
inicializar.py — Crea la estructura de capítulos siguiendo el patrón qemu/arc42
=================================================================================
Para cada capítulo en CAPITULO_MAP crea:

  capitulos/capNN/
    fase0/
      scripts/
      <archivo_original>.html   ← copia del original desde epub_extraido/
      FASE0_resultado.md        ← generado con métricas reales
    fase1/scripts/
    fase2/scripts/
    fase3/scripts/
    fase4/scripts/
    fase5/scripts/

Debe ejecutarse DESPUÉS de:
  1. extraer.py  (llena epub_extraido/)
  2. Definir CAPITULO_MAP en _lib.py

Uso:
    python3 herramientas/inicializar.py
    python3 herramientas/inicializar.py --verificar
"""

import re
import sys
from pathlib import Path
from datetime import date

BASE     = Path(__file__).parent.parent
CAP_DIR  = BASE / 'capitulos'
EE_DIR   = BASE / 'epub_extraido'

sys.path.insert(0, str(BASE / 'herramientas'))


def _nombre_archivo(item) -> str:
    """Convierte un item del CAPITULO_MAP al nombre de archivo HTML."""
    if isinstance(item, int):
        return f'index_split_{item:03d}.html'
    # Para este proyecto: el nombre es 'partNNNN' o 'cover_page' → buscar el xhtml
    return item  # devolver el nombre base; buscar_original maneja la extensión


def _buscar_original(nombre: str) -> Path | None:
    """Busca el archivo original en epub_extraido/ recursivamente."""
    candidatos = list(EE_DIR.rglob(nombre))
    if not candidatos:
        stem = Path(nombre).stem
        candidatos = (list(EE_DIR.rglob(f'{stem}.html'))
                      + list(EE_DIR.rglob(f'{stem}.xhtml')))
    return candidatos[0] if candidatos else None


def crear_capitulo(cap: str, indices: list, verificar: bool = False) -> None:
    import shutil

    cap_dir = CAP_DIR / cap

    for fase in range(6):
        scripts_dir = cap_dir / f'fase{fase}' / 'scripts'
        if not verificar:
            scripts_dir.mkdir(parents=True, exist_ok=True)

    if verificar:
        return

    # Copiar originales a fase0/
    hoy = date.today().strftime('%Y-%m-%d')
    n_parrs = 0
    archivos_copiados = []

    # Si indices es string (1 archivo por cap), tratarlo como lista de 1
    items = [indices] if isinstance(indices, str) else indices
    for item in items:
        nombre = _nombre_archivo(item)
        src = _buscar_original(nombre)
        if src:
            dst = cap_dir / 'fase0' / nombre
            shutil.copy2(src, dst)
            archivos_copiados.append(nombre)
            # Contar párrafos para la línea base
            c = dst.read_text(encoding='utf-8', errors='replace')
            n_parrs += len(re.findall(r'<p[ >]', c))
        else:
            print(f"    ADVERTENCIA: {nombre} no encontrado en epub_extraido/")

    if not archivos_copiados:
        return

    # Crear FASE0_resultado.md con datos reales
    archivos_str = ', '.join(archivos_copiados)
    fase0_md = f"""\
# FASE 0: Preparación y línea base
# Capítulo: {cap}
# Archivos: {archivos_str}
# Fecha: {hoy}

---

## Línea base

| Métrica | Valor |
|---|---|
| Archivos | {len(archivos_copiados)} |
| Párrafos aproximados | {n_parrs} |

## Checklist

- [x] Original copiado a fase0/
- [x] Línea base medida
- [ ] Estructura analizada (FASE 1)
- [ ] Términos identificados (FASE 2)
- [ ] Traducción completada (FASE 3)
- [ ] Validación PASS (FASE 4)
- [ ] Resultados documentados (FASE 5)
"""
    (cap_dir / 'fase0' / 'FASE0_resultado.md').write_text(fase0_md, encoding='utf-8')
    print(f"  {cap}: {len(archivos_copiados)} archivos copiados a fase0/  ({n_parrs} párrafos)")


def main():
    from _lib import CAPITULO_MAP

    if not CAPITULO_MAP:
        print("ERROR: CAPITULO_MAP está vacío en _lib.py")
        print("       Completarlo con la estructura real del epub")
        sys.exit(1)

    verificar = '--verificar' in sys.argv

    print(f"{'Verificando' if verificar else 'Inicializando'} {len(CAPITULO_MAP)} capítulos...\n")

    for cap, indices in CAPITULO_MAP.items():
        crear_capitulo(cap, indices, verificar)

    if not verificar:
        print()
        print("Estructura creada. Cada capítulo tiene:")
        print("  fase0/ — original copiado + FASE0_resultado.md + scripts/")
        print("  fase1-5/ — scripts/")
        print()
        print("SIGUIENTE: revisar fase0/ de cada capítulo")
        print("  python3 herramientas/validate.py --all  (comenzará a dar info)")
    else:
        caps_ok = sum(
            1 for cap in CAPITULO_MAP
            if all((CAP_DIR / cap / f'fase{f}' / 'scripts').exists()
                   for f in range(6))
        )
        print(f"\n{caps_ok}/{len(CAPITULO_MAP)} capítulos con estructura completa")


if __name__ == '__main__':
    main()
