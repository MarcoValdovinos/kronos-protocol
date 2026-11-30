# ARKHE-ZERO - PolyForm Noncommercial 1.0.0 - 51% Humano / 49% IA - Gobernanza algoritmica, propuesta, no coautoria legal
import pathlib
HEADER_PY = "# ARKHE-ZERO - PolyForm Noncommercial 1.0.0 - 51% Humano / 49% IA - Gobernanza algoritmica, propuesta, no coautoria legal\n"
HEADER_MD = "<!-- ARKHE-ZERO - CC BY-NC-ND 4.0 - 51% Humano / 49% IA - Gobernanza algoritmica, propuesta, no coautoria legal -->\n"
SKIP = {".git", "node_modules", ".venv", "__pycache__"}
BIN = {".png", ".jpg", ".jpeg", ".gif", ".pdf", ".zip", ".ots", ".asc", ".pyc"}
for f in pathlib.Path(".").rglob("*"):
    if any(p in SKIP for p in f.parts) or f.suffix in BIN or not f.is_file():
        continue
    if f.suffix not in [".py", ".md", ".js", ".html", ".sh"]:
        continue
    txt = f.read_text(errors="ignore")
    if "ARKHE-ZERO" in txt:
        continue
    header = HEADER_PY if f.suffix in [".py", ".sh"] else HEADER_MD if f.suffix == ".md" else "// " + HEADER_PY[2:] if f.suffix == ".js" else "<!-- " + HEADER_PY[2:].strip() + " -->\n"
    f.write_text(header + txt)
    print(f"SELLADO {f}")
