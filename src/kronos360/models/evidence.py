# ARKHE-ZERO - CC BY-NC-ND 4.0 - (c) ARKHE-ZERO - 51% Humano / 49% IA - https://github.com/MarcoValdovinos/kronos-protocol
"""═══════════════════════════════════════════════════════
  ◢◤◥◣   K R O N O S   ·   A R K H E   ·   Z E R O   ◥◣◢◤
  ◯_●                                                 ◯_●
 
  [ 51% HUMANO ]  [ 49% IA ]  [ 100% REAL ]
 
  "El legado no se hereda. Se firma."
 ═══════════════════════════════════════════════════════"""

from __future__ import annotations

"""Modelos de datos para registros de evidencia con doble capa de hash.

Capa 1: payload_hash   -> huella del contenido unicamente.
Capa 2: hash_registro  -> huella del registro completo (incluye payload_hash
                          + metadatos). Es la que se firma.
"""


from dataclasses import dataclass, field


@dataclass(frozen=True)
class SignatureRecord:
    """Firma individual asociada a un registro de evidencia."""

    signer_id: str
    algorithm: str  # "Ed25519" | "ML-DSA-65"
    public_key_hex: str
    signature_hex: str


@dataclass(frozen=True)
class EvidenceRecord:
    """Registro con doble capa de integridad."""

    record_id: str
    tipo: str
    content: dict
    payload_hash: str  # Capa 1
    payload_hash_algo: str  # "SHA3-512" | "SHA-256"
    created_at: str
    responsable: dict
    prev_hash: str
    hash_registro: str  # Capa 2
    hash_algo: str  # algoritmo de hash_registro
    signatures: tuple[SignatureRecord, ...] = field(default_factory=tuple)
    migration_of: str | None = None
