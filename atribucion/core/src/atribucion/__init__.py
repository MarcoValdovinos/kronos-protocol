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
Atribución — Core criptográfico y de identidad.

Protocolo de certificación de agentes IA para compliance
con EU AI Act (Art. 12, 14, 22).

Módulos:
    crypto    → Firmas híbridas ECDSA + ML-DSA
    did       → Identidad descentralizada (W3C DID)
    contract  → Contrato de Atribución
    vc        → Credenciales verificables (W3C VC 2.0)
    merkle    → Árboles Merkle para anclaje eficiente
    anchor    → Anclaje a Ethereum (mock / real)
    tsa       → Sellado de tiempo RFC 3161
"""

__version__ = "0.1.0"
__author__ = "Marco Antonio Rojas Valdivín"
__license__ = "MIT OR Apache-2.0"

__all__ = [
    "anchor",
    "contract",
    "crypto",
    "did",
    "merkle",
    "tsa",
    "vc",
]
