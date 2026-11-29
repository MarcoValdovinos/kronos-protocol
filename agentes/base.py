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
"""ARKHÉ ZERO · Base de Agente"""
import os, json, hashlib
from datetime import datetime

class Agente:
    def __init__(self, nombre, rol):
        self.nombre = nombre
        self.rol = rol
        self.home = os.path.expanduser("/root/kronos-protocol")
        self.logs = os.path.join(self.home, "logs")
        os.makedirs(self.logs, exist_ok=True)

    def log(self, mensaje, tipo="INFO"):
        ts = datetime.now().isoformat(timespec="seconds")
        linea = f"[{ts}] [{self.nombre}] [{tipo}] {mensaje}"
        print(linea)
        with open(os.path.join(self.logs, f"{self.nombre.lower()}.log"), "a") as f:
            f.write(linea + "\n")

    def sha256(self, ruta):
        h = hashlib.sha256()
        with open(ruta, "rb") as f:
            for chunk in iter(lambda: f.read(8192), b""):
                h.update(chunk)
        return h.hexdigest()

    def sello(self):
        return "◯_● · 51/49/100 · KINTSUGI"
