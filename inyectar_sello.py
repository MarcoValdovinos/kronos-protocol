import pathlib
SELLO='# ARKHE-ZERO - CC BY-NC-ND 4.0 - (c) ARKHE-ZERO - 51% Humano / 49% IA - https://github.com/MarcoValdovinos/kronos-protocol\n'
EXCL={"node_modules","go",".git",".venv","venv","__pycache__","evidence","docs","dist","build",".agents","test-npm","valdovinos-oficial","ARKHSYMBIKROVOXAVORKRA","attestation-check"}
for p in pathlib.Path(".").rglob("*.py"):
    if any(x in p.parts for x in EXCL): continue
    try: t=p.read_text(errors="ignore")
    except: continue
    if "ARKHE-ZERO" not in t[:500]:
        try: p.write_text(SELLO+t); print(f"SELLADO: {p}")
        except PermissionError: print(f"SKIP PERM: {p}"); continue
