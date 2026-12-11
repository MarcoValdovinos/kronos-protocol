# ARKHE-ZERO - CC BY-NC-ND 4.0 - (c) ARKHE-ZERO - 51% Humano / 49% IA - https://github.com/MarcoValdovinos/kronos-protocol
"""═══════════════════════════════════════════════════════
  ◢◤◥◣   K R O N O S   ·   A R K H E   ·   Z E R O   ◥◣◢◤
  ◯_●                                                 ◯_●
 
  [ 51% HUMANO ]  [ 49% IA ]  [ 100% REAL ]
 
  "El legado no se hereda. Se firma."
 ═══════════════════════════════════════════════════════"""

"""
Atribución — Robotics.

Interfaz con hardware físico.

Módulos:
    drivers    → ROS2, MQTT, Modbus
    identity   → hardware_id (TPM), DID del robot, proof-of-presence
    perception → vision, lidar, audio
    actuation  → motors, servos, safety

Filosofía: cada robot es un ciudadano Kronos con DID,
proof-of-physical-presence y contrato de atribución.
"""

__version__ = "0.1.0"
