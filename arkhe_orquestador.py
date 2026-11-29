import pathlib, json, hashlib, subprocess, datetime
ROOT = pathlib.Path(".").resolve()
OUT = ROOT / "evidence"; OUT.mkdir(exist_ok=True)
SKIP = {".git", ".venv", "node_modules", "__pycache__", "evidence"}
def sh(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=30)
manifest = {"generated": datetime.datetime.now(datetime.timezone.utc).isoformat(), "pseudonimo": "ARKHE-ZERO", "gobernanza": "51% Humano / 49% IA", "files": []}
for p in sorted(ROOT.rglob("*")):
    if not p.is_file(): continue
    if any(s in p.parts for s in SKIP): continue
    manifest["files"].append({"path": str(p.relative_to(ROOT)), "sha256": hashlib.sha256(p.read_bytes()).hexdigest(), "bytes": p.stat().st_size})
(OUT / "MANIFEST.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False))
print(f"OK {len(manifest['files'])} archivos -> evidence/MANIFEST.json")
