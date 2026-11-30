#!/usr/bin/env python3
# ARKHE-ZERO - PolyForm Noncommercial 1.0.0 - 51% Humano / 49% IA - Gobernanza algoritmica, propuesta, no coautoria legal
import pathlib, os, stat, tempfile, shutil
ROOT = pathlib.Path(".")
HEADER_PY = "# ARKHE-ZERO - PolyForm Noncommercial 1.0.0 - 51% Humano / 49% IA - Gobernanza algoritmica, propuesta, no coautoria legal\n"
HEADER_MD = "<!-- ARKHE-ZERO - CC BY-NC-ND 4.0 - 51% Humano / 49% IA - Gobernanza algoritmica, propuesta, no coautoria legal -->\n"
SKIP = {".git", "node_modules", ".venv", "__pycache__", ".tmp", "evidence"}
EXTS = {".py": HEADER_PY, ".sh": HEADER_PY, ".js": "// ARKHE-ZERO - PolyForm Noncommercial 1.0.0 - 51% Humano / 49% IA - Gobernanza algoritmica, propuesta, no coautoria legal\n", ".md": HEADER_MD, ".html": "<!-- ARKHE-ZERO - CC BY-NC-ND 4.0 - 51% Humano / 49% IA - Gobernanza algoritmica, propuesta, no coautoria legal -->\n"}
def is_binary(p: pathlib.Path):
    try:
        with open(p, "rb") as f: return b"\x00" in f.read(1024)
    except Exception: return True
for f in ROOT.rglob("*"):
    if any(part in SKIP for part in f.parts) or not f.is_file() or f.suffix not in EXTS or is_binary(f): continue
    try: txt = f.read_text(encoding="utf-8")
    except Exception: continue
    if "ARKHE-ZERO" in txt: continue
    bak = f.with_suffix(f.suffix + ".bak")
    shutil.copy2(f, bak)
    lines = txt.splitlines(keepends=True)
    header = EXTS[f.suffix]
    new = (lines[0] + header + "".join(lines[1:])) if lines and lines[0].startswith("#!") else (header + txt)
    mode = stat.S_IMODE(os.stat(f).st_mode)
    fd, tmp = tempfile.mkstemp(dir=str(f.parent), prefix=".tmp-seal-")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as out: out.write(new)
        os.chmod(tmp, mode); os.replace(tmp, f)
    except Exception:
        try: os.unlink(tmp)
        except Exception: pass
        raise
    print(f"SELLADO {f} backup={bak}")
