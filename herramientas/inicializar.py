#!/usr/bin/env python3
"""
inicializar.py  —  Crea directorios de capítulos tras definir CAPITULO_MAP
===========================================================================
Debe ejecutarse DESPUÉS de:
  1. extraer.py       (extrae epub_extraido/)
  2. Definir CAPITULO_MAP en _lib.py

Crea la estructura:
  capitulos/
    capNN/
      fase0/ scripts/
      fase1/ scripts/
      fase2/ scripts/
      fase3/ scripts/   ← aquí van los splits traducidos
      fase4/ scripts/
      fase5/ scripts/

Uso:
    python3 herramientas/inicializar.py
    python3 herramientas/inicializar.py --verificar   # solo verificar
"""

import sys
from pathlib import Path

BASE    = Path(__file__).parent.parent
CAP_DIR = BASE / 'capitulos'

sys.path.insert(0, str(BASE / 'herramientas'))

def main():
    from _lib import CAPITULO_MAP

    if not CAPITULO_MAP:
        print("ERROR: CAPITULO_MAP está vacío en _lib.py")
        print("       Completarlo primero con la estructura real del epub")
        sys.exit(1)

    verificar = '--verificar' in sys.argv

    print(f"{'Verificando' if verificar else 'Creando'} estructura de {len(CAPITULO_MAP)} capítulos...")

    for cap in CAPITULO_MAP:
        for fase in range(6):
            d = CAP_DIR / cap / f'fase{fase}' / 'scripts'
            if not verificar:
                d.mkdir(parents=True, exist_ok=True)
            estado = 'OK' if d.exists() else 'FALTA'
            if not d.exists() or not verificar:
                print(f"  {cap}/fase{fase}/scripts  {estado if verificar else 'creado'}")

    if not verificar:
        print("\nEstructura creada.")
        print("SIGUIENTE: iniciar FASE 0 por capítulo")
    else:
        caps_ok = sum(
            1 for cap in CAPITULO_MAP
            if all((CAP_DIR/cap/f'fase{f}'/'scripts').exists() for f in range(6))
        )
        print(f"\n{caps_ok}/{len(CAPITULO_MAP)} capítulos con estructura completa")


if __name__ == '__main__':
    main()
