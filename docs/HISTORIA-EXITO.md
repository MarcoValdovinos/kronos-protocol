# Historia de Exito - ARKHE-ZERO / KRONOS
> De 1 repo caotico a 1 ecosistema verificable. 5018 archivos. 121M. 60 duplicados. 0 secretos filtrados.
## Linea de tiempo
- 2026-07-14 Genesis
- 2026-08-01 Primera obra
- 2026-09-01 Primeros 100
- 2026-10-07 Kintsugi
- 2026-10-15 Sesion fundacional + sello + OTS + minisign
- 2026-11-01 Consorcio global
- 2026-11-29 Hoy: inventario + investigacion antes de decidir. 1 core + complementos.
## Ecosistema
- Core: kronos-protocol - guardians + evidence + src
- Docs: kronos-docs - lo que explica
- Lore: arkhe-lore - lo que narra
- Movimiento: kronos-movimiento - lo que convoca
## Verificar
- evidence/MANIFEST.json
- ots verify evidence/MANIFEST.json.ots

## Regla Termux 2026-11-30
- Orquestador SIEMPRE con Python del sistema: /data/data/com.termux/files/usr/bin/python3
- Nunca con .venv, .venv no ve liboqs-python ni cryptography
- Passphrase en misma linea: ARKHE_PASSPHRASE='...' ARKHE_SKIP_GPG=1 python3 arkhe_orquestador.py README.md
- OTS VERIFY:1 = Pending, no error. Hacer ots upgrade en horas.

## Regla Git 2026-11-30
- git config commit.gpgsign false en este repo
- Siempre: git commit --no-gpg-sign -m "..."
- GPG de commits esta roto por Bad passphrase, no usar hasta arreglar llave.
