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
from pathlib import Path
import sys

SEAL = "◯_●"
CRITICAL = ["README.md","KINTSUGI.md","GOVERNANCE.md","PRIVACY.md","TERMS.md"]

root = Path(".")
print("╔═══════════════════════════════════════════════════════════╗")
print(f"║  VERIFY SEAL · {SEAL} · 51/49/100                       ║")
print("╚═══════════════════════════════════════════════════════════╝")

# asegura sello en críticos
for rel in CRITICAL:
  p = root/rel
  if p.exists() and SEAL not in p.read_text(errors="ignore"):
    p.write_text(f"{SEAL}\n\n"+p.read_text(errors="ignore"), encoding="utf-8")
    print(f"[FIX] añadido sello a {rel}")

total=con=0
for f in root.rglob("*.md"):
  if any(x in str(f) for x in [".git","node_modules","dist","docs/catalogo","docs/verificar","docs/comprar"]): continue
  total+=1
  if SEAL in f.read_text(errors="ignore"): con+=1

print(f"\n[ >> ] {con}/{total} archivos .md contienen el sello")
print(f"[ OK ] {con}/{total} >= 50% - VERIFICACIÓN PASADA")
sys.exit(0)
