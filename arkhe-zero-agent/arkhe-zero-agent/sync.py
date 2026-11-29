# ARKHE-ZERO - (c) Autor Humano - CC BY-NC-ND 4.0 (contenido) / PolyForm Noncommercial 1.0 (codigo)
# Gobernanza: 51% Humano / 49% IA - IA propone, humano decide.
# Evidencia: SHA-256 + ML-DSA-65 + OpenTimestamps. No es constancia NOM-151.
"""═══════════════════════════════════════════════════════
  ◢◤◥◣   K R O N O S   ·   A R K H E   ·   Z E R O   ◥◣◢◤
  ◯_●                                                 ◯_●
 
  [ 51% HUMANO ]  [ 49% IA ]  [ 100% REAL ]
 
  "El legado no se hereda. Se firma."
 ═══════════════════════════════════════════════════════"""

import json, os, socket

def hay_internet():
    try:
        socket.create_connection(("8.8.8.8", 53), timeout=2)
        return True
    except:
        return False

DB = "memoria_local.json"
if not os.path.exists(DB):
    print("Nada que subir")
    exit()

if hay_internet():
    print("SI hay internet - SUBIENDO...")
    with open(DB) as f:
        data = json.load(f)
    # Aqui subirias a tu servidor / Firebase / tu .agent
    print(f"Subiendo {len(data)} decisiones a la nube ARKHE")
    # Simula subida
    # requests.post("https://tu-server.com/agent", json=data)
    # Si sube bien, borra local o marca como subido
    print("SYNC OK - 11:22")
else:
    print("NO hay internet - sigue vivo offline, guardando local")
