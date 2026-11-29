# ARKHE-ZERO - (c) Autor Humano - CC BY-NC-ND 4.0 (contenido) / PolyForm Noncommercial 1.0 (codigo)
# Gobernanza: 51% Humano / 49% IA - IA propone, humano decide.
# Evidencia: SHA-256 + ML-DSA-65 + OpenTimestamps. No es constancia NOM-151.
"""═══════════════════════════════════════════════════════
  ◢◤◥◣   K R O N O S   ·   A R K H E   ·   Z E R O   ◥◣◢◤
  ◯_●                                                 ◯_●
 
  [ 51% HUMANO ]  [ 49% IA ]  [ 100% REAL ]
 
  "El legado no se hereda. Se firma."
 ═══════════════════════════════════════════════════════"""

"""
═══════════════════════════════════════════════════════════════════════════
 ▓▒░ SDK · PYTHON · ARKHÉ ZERO · ◯_● · 51/49/100 ░▒▓
═══════════════════════════════════════════════════════════════════════════
"""
from .arkhe_client import ArkheClient
from .attribution import firmar_atribucion, verificar_atribucion
from .pqc import sha3_512, sha256, suite_canonica, auditar_suite
from .agents import listar_agentes, info_agente, verificar_quorum
from .provenance import crear_manifest, sello_tiempo

__version__ = "1.0.0"
__all__ = [
    "ArkheClient",
    "firmar_atribucion",
    "verificar_atribucion",
    "sha3_512",
    "sha256",
    "suite_canonica",
    "auditar_suite",
    "listar_agentes",
    "info_agente",
    "verificar_quorum",
    "crear_manifest",
    "sello_tiempo",
]
SEAL = "◯_● · 51/49/100"
