# ARKHE-ZERO - (c) Autor Humano - CC BY-NC-ND 4.0 (contenido) / PolyForm Noncommercial 1.0 (codigo)
# Gobernanza: 51% Humano / 49% IA - IA propone, humano decide.
# Evidencia: SHA-256 + ML-DSA-65 + OpenTimestamps. No es constancia NOM-151.
"""═══════════════════════════════════════════════════════
  ◢◤◥◣   K R O N O S   ·   A R K H E   ·   Z E R O   ◥◣◢◤
  ◯_●                                                 ◯_●
 
  [ 51% HUMANO ]  [ 49% IA ]  [ 100% REAL ]
 
  "El legado no se hereda. Se firma."
 ═══════════════════════════════════════════════════════"""

"""Esquemas Pydantic del API de Atribución."""

from api.schemas.action import (
    ActionRequest,
    ActionResponse,
    AnchorInfo,
    ComplianceStatus,
    HumanApproval,
    SignatureInfo,
    TimestampInfo,
)

__all__ = [
    "ActionRequest",
    "ActionResponse",
    "AnchorInfo",
    "ComplianceStatus",
    "HumanApproval",
    "SignatureInfo",
    "TimestampInfo",
]
