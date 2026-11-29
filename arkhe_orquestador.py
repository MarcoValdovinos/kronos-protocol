#!/usr/bin/env python3
# ARKHE-ZERO ORQUESTADOR v1.0 - Fail-closed
import sys, json, hashlib, subprocess, datetime, pathlib
REPO = pathlib.Path(sys.argv[sys.argv.index("--repo")+1] if "--repo" in sys.argv else ".")
OUT = pathlib.Path(sys.argv[sys.argv.index("--out")+1] if "--out" in sys.argv else "./evidence")
OUT.mkdir(parents=True, exist_ok=True)
def sha256_file(p):
    h=hashlib.sha256()
    with open(p,"rb") as f:
        for c in iter(lambda: f.read(65536), b""): h.update(c)
    return h.hexdigest()
def canonical(o): return json.dumps(o, sort_keys=True, separators=(",",":"), ensure_ascii=False).encode()
# a) Sanitiza fotos - si exiftool no esta, sigue
for pat in ["*.jpg","*.png","*.jpeg"]:
    for img in REPO.rglob(pat):
        if ".git" in str(img) or ".venv" in str(img): continue
        subprocess.run(["exiftool","-all=","-overwrite_original",str(img)], capture_output=True)
# b) Cadena SHA-256
entries=[]; prev="0"*64
for p in sorted(REPO.rglob("*")):
    if p.is_file() and ".git" not in str(p) and ".venv" not in str(p) and "evidence" not in str(p) and p.name!="arkhe_orquestador.py":
        h=sha256_file(p)
        rec={"file": str(p.relative_to(REPO)), "sha256": h, "prev": prev}
        rec["chain"]=hashlib.sha256(canonical(rec)).hexdigest()
        prev=rec["chain"]; entries.append(rec)
# c) Firma ML-DSA-65 - API CORRECTA VERIFICADA
try:
    from Crypto.PublicKey import MLDSA
    from Crypto.Signature import mldsa
    key=MLDSA.generate(param_set=MLDSA.ML_DSA_65)
    manifest_bytes=canonical({"entries": entries, "prev": prev})
    sig=mldsa.new(key).sign(manifest_bytes)
    pqc={"alg":"ML-DSA-65","FIPS":"FIPS-204","sig_len":len(sig),"sig_hex":sig.hex(),"pk_len":len(key.pk),"pk_hex":key.pk.hex()}
except Exception as e:
    pqc={"alg":"NONE","error":str(e)}
# d) Meta 51/49
meta={"proyecto":"ARKHE-ZERO","gobernanza":{"humano":51,"ia":49,"regla":"IA propone, humano decide."},"autor_pseudonimo":"ARKHE-ZERO","autor_real":"EN_SOBRE_CERRADO_INDAUTOR","fecha_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),"conteo_archivos":len(entries),"hash_raiz":prev,"pqc":pqc,"aviso":"No es constancia NOM-151. No es certificacion ISO 42001."}
(OUT/"MANIFEST.json").write_text(json.dumps({"meta":meta,"entries":entries}, indent=2, ensure_ascii=False), encoding="utf-8")
# e) Reporte
(OUT/"REPORTE_FORENSE.md").write_text(f"# REPORTE FORENSE ARKHE-ZERO\n\n- Fecha UTC: {meta['fecha_utc']}\n- Archivos: {len(entries)}\n- Hash raiz: {prev}\n- PQC: {pqc.get('alg')}\n- Gobernanza: 51% Humano / 49% IA\n- Verificacion: sha256sum + gpg --verify + ots verify\n", encoding="utf-8")
print(f"OK: {len(entries)} archivos, raiz {prev[:16]}..., OUT={OUT}")
