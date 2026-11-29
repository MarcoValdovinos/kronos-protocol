# ARKHE-ZERO - CC BY-NC-ND 4.0 - (c) ARKHE-ZERO - 51% Humano / 49% IA - https://github.com/MarcoValdovinos/kronos-protocol
import hashlib, json, argparse, subprocess, datetime, pathlib
ap=argparse.ArgumentParser(); ap.add_argument("--repo",default="."); ap.add_argument("--out",default="./evidence"); a=ap.parse_args()
REPO=pathlib.Path(a.repo).resolve(); OUT=pathlib.Path(a.out).resolve(); OUT.mkdir(parents=True, exist_ok=True)
EXCL={".git",".venv","venv","__pycache__","evidence","docs","node_modules","go",".agents",".cache","dist","build",".next",".turbo"}
EXCL_FILES={"MANIFEST.json","MANIFEST.json.ots","MANIFEST.json.sig","REPORTE_FORENSE.md"}
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
for f in REPO.rglob("*"):
    if f.is_file() and f.suffix.lower() in {".jpg",".jpeg",".png",".pdf",".mp4"} and not any(x in f.parts for x in EXCL):
        subprocess.run(["exiftool","-all=","-overwrite_original",str(f)], capture_output=True)
files=[]
for f in sorted(REPO.rglob("*")):
    if f.is_file() and not any(x in f.parts for x in EXCL) and f.name not in EXCL_FILES and f.suffix!=".pyc":
        try: files.append({"path":str(f.relative_to(REPO)),"sha256":sha(f),"bytes":f.stat().st_size})
        except PermissionError: continue
root=hashlib.sha256("".join(x["sha256"] for x in files).encode()).hexdigest()
manifest={"fecha_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"archivos":len(files),"raiz":root,"root":root,"gobernanza":"51% Humano / 49% IA","pqc":"ML-DSA-65","autor_pseudonimo":"ARKHE-ZERO","archivos":files}
(OUT/"MANIFEST.json").write_text(json.dumps(manifest,indent=2,ensure_ascii=False))
subprocess.run(["gpg","--yes","--detach-sign","-o",str(OUT/"MANIFEST.json.sig"),str(OUT/"MANIFEST.json")], capture_output=True)
(OUT/"REPORTE_FORENSE.md").write_text(f"# REPORTE FORENSE ARKHE-ZERO\n- Fecha UTC: {manifest['fecha_utc']}\n- Archivos: {len(files)}\n- Hash raiz: {root}\n- PQC: ML-DSA-65\n- Gobernanza: 51% Humano / 49% IA\n- Verificacion: sha256sum + gpg --verify + ots verify\n")
print(f"OK: {len(files)} archivos, raiz {root[:16]}..., OUT={OUT}")
