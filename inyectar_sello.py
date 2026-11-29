import pathlib
HEADER="""# ARKHE-ZERO - (c) Autor Humano - CC BY-NC-ND 4.0 (contenido) / PolyForm Noncommercial 1.0 (codigo)
# Gobernanza: 51% Humano / 49% IA - IA propone, humano decide.
# Evidencia: SHA-256 + ML-DSA-65 + OpenTimestamps. No es constancia NOM-151.
"""
for p in pathlib.Path(".").rglob("*.py"):
    if ".git" in str(p) or ".venv" in str(p) or "evidence" in str(p): continue
    txt=p.read_text(encoding="utf-8", errors="ignore")
    if "ARKHE-ZERO" not in txt[:600]:
        p.write_text(HEADER+txt, encoding="utf-8")
        print(f"SELLADO: {p}")
print("OK sello")
