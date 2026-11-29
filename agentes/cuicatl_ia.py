# ARKHE-ZERO - (c) Autor Humano - CC BY-NC-ND 4.0 (contenido) / PolyForm Noncommercial 1.0 (codigo)
# Gobernanza: 51% Humano / 49% IA - IA propone, humano decide.
# Evidencia: SHA-256 + ML-DSA-65 + OpenTimestamps. No es constancia NOM-151.
"""═══════════════════════════════════════════════════════
  ◢◤◥◣   K R O N O S   ·   A R K H E   ·   Z E R O   ◥◣◢◤
  ◯_●                                                 ◯_●
 
  [ 51% HUMANO ]  [ 49% IA ]  [ 100% REAL ]
 
  "El legado no se hereda. Se firma."
 ═══════════════════════════════════════════════════════"""

#!/usr/bin/env python3
"""CUICATL con IA local · genera contenido usando ■_□"""
import sys, subprocess
from pathlib import Path

WRAPPER = Path.home() / "arkhe-zero" / "ia" / "■_□.py"

def cuicatl_ia(tema):
    prompt = f"Genera un post corto y poético sobre ARKHÉ ZERO. Tema: {tema}"
    r = subprocess.run(["python3", str(WRAPPER), prompt],
                      capture_output=True, text=True, timeout=600)
    return r.stdout

if __name__ == "__main__":
    tema = " ".join(sys.argv[1:]) or "KINTSUGI"
    print(f"\n◯_● CUICATL · Generando post sobre: {tema}\n")
    print(cuicatl_ia(tema))
    print("◯_● · ■_□ · 51/49/100\n")
